pipeline {
    agent any

    environment {
        IMAGE_NAME    = 'fdp-ecom:v1'
        MINIKUBE_HOME = '/var/lib/jenkins/.minikube'
        KUBECONFIG    = '/var/lib/jenkins/.kube/config'
    }

    stages {
        stage('1. Checkout Code') {
            steps {
                git branch: 'main', url: 'https://github.com/nbms12/fdp-ecom.git'
            }
        }

        stage('2. Build Fresh Docker Image') {
            steps {
                sh 'docker build --no-cache -t ${IMAGE_NAME} .'
            }
        }

        stage('3. Load Image into Minikube') {
            steps {
                sh '''   
            
                minikube image rm ${IMAGE_NAME} || true
                minikube image load ${IMAGE_NAME}
                '''
            }
        }

        stage('4. Deploy & Wait for Pod') {
            steps {
                sh '''
                kubectl delete pod ecom-pod --ignore-not-found=true
                kubectl apply -f ecom-k8s.yaml
                kubectl wait --for=condition=Ready pod/ecom-pod --timeout=120s
                '''
            }
        }

        stage('5. Expose Service') {
            steps {
                sh '''
                pkill -f "kubectl port-forward.*30090" || true
                JENKINS_NODE_COOKIE=dontKillMe nohup kubectl port-forward --address 0.0.0.0 svc/ecom-service 30090:80 > /tmp/ecom-pf.log 2>&1 < /dev/null &
                '''
            }
        }
    }

    post {
        success {
            echo 'Build succeeded! Fresh fdp-ecom:v1 deployed and exposed on port 30090.'
        }
        failure {
            echo 'Pipeline failed. Check the Jenkins console output.'
        }
    }
}
