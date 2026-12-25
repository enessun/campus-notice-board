FROM jenkins/jenkins:2.580.3-lts-jdk21
USER root
RUN apt-get update && apt-get install -y python3 docker-cli
RUN jenkins-plugin-cli --plugins workflow-aggregator git pipeline-graph-view