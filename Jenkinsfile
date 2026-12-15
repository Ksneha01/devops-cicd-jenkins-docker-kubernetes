pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        timestamps()
        timeout(time: 15, unit: 'MINUTES')
    }

    environment {
        APP_NAME = 'devops-cicd-demo'
        IMAGE_NAME = 'devops-cicd-demo'
        IMAGE_TAG = "build-${BUILD_NUMBER}"
        HOST_PORT = '5001'
        CONTAINER_PORT = '5000'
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
                    docker build \
                      -t ${IMAGE_NAME}:${IMAGE_TAG} \
                      -t ${IMAGE_NAME}:latest \
                      -f docker/Dockerfile .
                '''
            }
        }
        

        stage('Trivy Image Security Scan') {
            steps {
                sh '''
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

        stage('Deploy Application') {
            steps {
                sh '''
                    docker rm -f ${APP_NAME} || true

                    docker run -d \
                      --name ${APP_NAME} \
                      --restart unless-stopped \
                      -p ${HOST_PORT}:${CONTAINER_PORT} \
                      ${IMAGE_NAME}:${IMAGE_TAG}
                '''
            }
        }

        stage('Health Check') {
            steps {
                sh '''
                    set -eu

                    for attempt in $(seq 1 15); do
                        if curl -fsS \
                          http://localhost:${HOST_PORT}/health; then
                            echo "Application health check successful."
                            exit 0
                        fi

                        echo "Waiting for application... attempt ${attempt}"
                        sleep 2
                    done

                    echo "Application health check failed."
                    docker logs ${APP_NAME}
                    exit 1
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
