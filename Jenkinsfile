pipeline {
    agent any

    options {
        disableConcurrentBuilds()
    }

    environment {
        IMAGE_NAME = "hello-devsecops"
        CONTAINER_NAME = "hello-test"
    }

    stages {
        stage('Build') {
            steps {
                echo 'Construyendo imagen Docker...'
                sh 'docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} -t ${IMAGE_NAME}:latest .'
            }
        }

        stage('Test') {
            steps {
                echo 'Ejecutando pruebas unitarias...'
                sh 'docker run --rm ${IMAGE_NAME}:latest python -m pytest -v'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Desplegando en entorno de prueba...'
                sh """
                    docker rm -f ${CONTAINER_NAME} || true
                    docker run -d --name ${CONTAINER_NAME} -p 5000:5000 ${IMAGE_NAME}:latest
                    sleep 3
                    curl -f http://host.docker.internal:5000 || echo 'Verifica manualmente en http://localhost:5000'
                """
            }
        }
    }

    post {
        success { echo 'Pipeline ejecutado correctamente' }
        failure { echo 'El pipeline fallo' }
    }
}
