pipeline {
  agent any
  options { timestamps() }
  stages {
    stage('Clone Repository') {
      steps { deleteDir(); sh 'git -c safe.directory=/training/source clone /training/source app' }
    }
    stage('Build Docker Image') {
      steps { dir('app') { sh 'docker compose build' } }
    }
    stage('Run Tests') {
      steps { dir('app') { sh 'docker compose up -d db && docker compose run --rm web python manage.py test app -v 2' } }
    }
    stage('Deploy') {
      steps { dir('app') { sh 'docker compose up -d && docker compose ps' } }
    }
  }
  post {
    success { echo 'Deployment was successful!' }
    failure { echo 'Deployment failed.' }
  }
}

