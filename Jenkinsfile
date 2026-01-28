pipeline {
    agent any

    stages {

        stage('Checkout Code') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/kusumrajput1998/user-management-3tier.git'
            }
        }

        stage('Deploy to App EC2') {
            steps {
                sh '''
                ssh ec2-user@44.211.230.194 "
                  cd ~/devops/user-management-3tier &&
                  git pull &&
                  docker-compose down &&
                  docker-compose up --build -d
                "
                '''
            }
        }
    }

    post {
        success {
            echo '✅ Deployment completed successfully'
        }
        failure {
            echo '❌ Deployment failed'
        }
    }
}


