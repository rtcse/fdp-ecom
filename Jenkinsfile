pipeline {
    agent any

    environment {
        IMAGE_NAME = 'fdp-ecom:v1'
    }

    stages {
        stage('1. Checkout Code') {
            steps {
                git branch: 'main', url: 'https://github.com/nbms12/fdp-ecom.git'
            }
        }

        

        stage('3. Build Fresh Docker Image') {
            steps {
                sh 'docker build --no-cache -t ${IMAGE_NAME} .'
            }
        }

        stage('4. Load Image into Minikube') {
            steps {
                sh 'minikube image load ${IMAGE_NAME}'
            }
        }

        stage('5. Deploy & Wait for Pod') {
            steps {
                sh '''
                kubectl apply -f ecom-k8s.yaml
                kubectl port-forward --address 0.0.0.0 svc/ecom-service 30090:80 &
             
                '''
            }
        }
    }

    post {
        success {
            echo 'Build succeeded! Old pod/image cleaned and fresh fdp-ecom:v1 deployed to Minikube.'
        }
        failure {
            echo 'Pipeline failed. Check the Jenkins console output.'
        }
    }
}
