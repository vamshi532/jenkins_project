pipeline {
    agent any

    environment {
        VENV_DIR = "${WORKSPACE}/venv"
    }

    stages {

        stage('Checkout SCM') {
            steps {
                git(
                    url: 'https://github.com/vamshi532/jenkins_project.git',
                    branch: 'main'
                )
            }
        }

        stage('Setup Python') {
            steps {
                sh '''
                python3 -m venv $VENV_DIR
                . $VENV_DIR/bin/activate
                pip install --upgrade pip
                pip install -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                . $VENV_DIR/bin/activate
                # Add project folders to PYTHONPATH so Python can find src and routes
                export PYTHONPATH=$PWD:$PWD/src:$PWD/routes
                mkdir -p reports
                pytest --junitxml=reports/junit.xml -q
                '''
            }
            post {
                always {
                    junit 'reports/junit.xml'
                }
            }
        }

        stage('Build') {
            steps {
                sh '''
                . $VENV_DIR/bin/activate
                echo "Build steps go here"
                '''
            }
        }

        stage('Archive') {
            steps {
                archiveArtifacts artifacts: '**/reports/*', allowEmptyArchive: true
            }
        }

    }

    post {
        always { echo 'Pipeline finished' }
        success { echo 'Pipeline succeeded!' }
        failure { echo 'Pipeline failed!' }
    }
}
