pipeline {
  agent any
  options { timestamps() }
  stages {
    stage('Clone Repository') {
      steps {
        deleteDir()
        dir('app') {
          git branch: 'django-deploy', url: 'https://github.com/OlegGovnoed2/my-git-lab.git'
        }
      }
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

