stages:
  - build
  - test

compil-app:
  stage: build
  image: maven:3.9.8-eclipse-temurin-21
  script:
    - mvn -B -Dmaven.repo.local=.m2/repository clean install -DskipTests
  artifacts:
    paths:
      - target/

verif-compil:
  stage: test
  image: maven:3.9.8-eclipse-temurin-21
  dependencies:
    - compil-app
  script:
    - test -f target/spring-api-testing-no-security-0.0.1-SNAPSHOT.jar
    - echo "JAR généré avec succès"
    - jar tf target/*.jar | grep -i "\.class" | head

test-app:
  stage: test
  image: maven:3.9.8-eclipse-temurin-21
  script:
    - mvn B -Dmaven.repo.local=.m2/repository -Dmaven.test.failure.ignore=false verify
  artifacts:
    paths:
      - target/site/jacoco/
      - target/surefire-reports/
    reports:
      junit: target/surefire-reports/TEST-*.xml