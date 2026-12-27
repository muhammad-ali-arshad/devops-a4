pipeline {
    agent any
    options { disableConcurrentBuilds() }
    triggers { githubPush() }
    environment {
        IMAGE = 'ali024024/a4-web'
        KUBECONFIG = '/var/lib/jenkins/.kube/k3s.yaml'
    }
    stages {
        stage('Build') { steps { sh 'docker build -t $IMAGE:build-$BUILD_NUMBER .' } }
        stage('Push')  { steps { sh 'docker push $IMAGE:build-$BUILD_NUMBER' } }
        stage('Deploy') {
            steps {
                sh 'kubectl set image deployment/web web=$IMAGE:build-$BUILD_NUMBER'
                sh 'kubectl rollout status deployment/web --timeout=180s'
            }
        }
    }
}
