pipeline {
  agent any
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Setup Python') {
      steps {
        sh '''
          python3 -m venv venv
          . venv/bin/activate
          pip install --upgrade pip
          pip install -r requirements.txt
        '''
      }
    }
    stage('Test') {
      steps {
        sh '''
          . venv/bin/activate
          mkdir -p reports
          pytest --junitxml=reports/junit.xml -q
        '''
      }
      post {
        always { junit 'reports/junit.xml' }
      }
    }
    stage('Build') {
      steps {
        sh 'mkdir -p build && tar -czf build/app.tar.gz src'
      }
    }
    stage('Archive') {
      steps { archiveArtifacts artifacts: 'build/app.tar.gz', fingerprint: true }
    }
  }
}