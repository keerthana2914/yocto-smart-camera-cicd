
          
     
                

pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Check Environment') {
            steps {
                sh '''
                    python3 --version
                    gst-launch-1.0 --version
                    gst-inspect-1.0 videotestsrc
                    gst-inspect-1.0 x264enc
                    gst-inspect-1.0 h264parse
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Run Automated Tests') {
            steps {
                sh '''
                    mkdir -p reports
                    venv/bin/pytest -v \
                    --html=reports/test_report.html \
                    --self-contained-html \
                    --junitxml=reports/junit.xml
                '''
            }
        }
    }

    post {
        always {
            junit 'reports/junit.xml'

            archiveArtifacts artifacts: 'reports/test_report.html',
                             allowEmptyArchive: true

            publishHTML(target: [
                reportDir: 'reports',
                reportFiles: 'test_report.html',
                reportName: 'Camera Test HTML Report',
                keepAll: true,
                alwaysLinkToLastBuild: true,
                allowMissing: true
            ])
        }

        success {
            echo 'All camera software validation tests passed!'
        }

        failure {
            echo 'CI/CD pipeline failed. Check the console output.'
        }
    }
}
