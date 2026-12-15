
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        timestamps()
        timeout(time: 20, unit: 'MINUTES')
    }

    environment {
        IMAGE_NAME = 'devops-cicd-demo'
        IMAGE_TAG = "build-${BUILD_NUMBER}"
        KIND_CLUSTER = 'devops-lab'
        K8S_NAMESPACE = 'devops-demo'
        HELM_RELEASE = 'devops-demo'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code checked out successfully.'
            }
        }

        stage('Validate Source') {
            steps {
                sh '''
                    set -eu

                    test -f application/app.py
                    test -f application/requirements.txt
                    test -f docker/Dockerfile

                    python3 -m py_compile application/app.py

                    echo "Source validation successful."
                '''
            }
        }

        stage('Automated Tests & Coverage') {
            steps {
                sh '''
                    set -eu

                    python3 -m venv .ci-venv
                    .ci-venv/bin/python -m pip install -r requirements-dev.txt

                    .ci-venv/bin/python -m pytest \
                      --cov=app \
                      --cov-report=xml:coverage.xml \
                      --cov-report=term

                    test -s coverage.xml

                    echo "Automated tests and coverage generation successful."
                '''
            }
        }

        stage('SonarQube Code Analysis') {
            steps {
                script {
                    def scannerHome = tool 'SonarScanner'

                    withSonarQubeEnv('SonarQube') {
                        sh "${scannerHome}/bin/sonar-scanner"
                    }
                }
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    set -eu

                    docker build \
                      -t ${IMAGE_NAME}:${IMAGE_TAG} \
                      -t ${IMAGE_NAME}:latest \
                      -f docker/Dockerfile .

                    echo "Docker image built successfully."
                '''
            }
        }

        stage('Trivy Image Security Scan') {
            steps {
                sh '''
                    set -eu

                    echo "Scanning Docker image with Trivy..."

                    trivy image \
                      --scanners vuln \
                      --severity HIGH,CRITICAL \
                      --exit-code 0 \
                      ${IMAGE_NAME}:${IMAGE_TAG}

                    echo "Trivy security scan completed."
                '''
            }
        }

        stage('Load Image into Kind') {
            steps {
                sh '''
                    set -eu

                    echo "Loading Docker image into Kind..."

                    kind load docker-image ${IMAGE_NAME}:${IMAGE_TAG} \
                      --name ${KIND_CLUSTER}

                    echo "Docker image loaded into Kind successfully."
                '''
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh '''
                    set -eu

                    echo "Deploying application using Helm..."

                    helm upgrade --install ${HELM_RELEASE} ./helm/devops-demo \
                      --namespace ${K8S_NAMESPACE} \
                      --set image.repository=${IMAGE_NAME} \
                      --set image.tag=${IMAGE_TAG} \
                      --set image.pullPolicy=IfNotPresent

                    echo "Waiting for Kubernetes rollout..."

                    kubectl rollout status deployment/devops-demo \
                      -n ${K8S_NAMESPACE} \
                      --timeout=180s

                    echo "Kubernetes deployment completed successfully."
                '''
            }
        }

        stage('Kubernetes Health Check') {
            steps {
                sh '''
                    set -eu

                    echo "Verifying application health..."

                    POD=$(kubectl get pods \
                      -n ${K8S_NAMESPACE} \
                      -l app=devops-demo \
                      -o jsonpath='{.items[0].metadata.name}')

                    test -n "$POD"

                    kubectl exec -n ${K8S_NAMESPACE} "$POD" -- \
                      python -c "import urllib.request; print(urllib.request.urlopen('http://127.0.0.1:5000/health', timeout=5).read().decode())"

                    echo "Kubernetes application health check successful."
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD pipeline completed successfully!'
        }

        failure {
            echo 'CI/CD pipeline failed. Check the console output.'
        }

        always {
            echo 'Pipeline execution finished.'
        }
    }
}
