pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                sh 'python3 -m compileall app'
            }
        }
        stage('Test') {
            steps {
                sh 'python3 -m unittest discover -s tests'
            }
        }
        stage('Package') {
            steps {
                sh 'docker build -t notice-board .'
            }
        }
    }
}