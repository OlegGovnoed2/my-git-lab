FROM docker:27-cli AS dockercli
FROM jenkins/jenkins:lts-jdk21
USER root
COPY --from=dockercli /usr/local/bin/docker /usr/local/bin/docker
COPY --from=dockercli /usr/local/libexec/docker/cli-plugins/docker-compose /usr/local/libexec/docker/cli-plugins/docker-compose
USER jenkins
RUN jenkins-plugin-cli --plugins workflow-aggregator git docker-workflow timestamper
COPY init.groovy /usr/share/jenkins/ref/init.groovy.d/training.groovy
