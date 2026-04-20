// ============================================================
// Jenkinsfile - TP1 Chaine CI/CD - Institut 2iE
// Auteur : BAKOUAN Ebenezer
// Pipeline Declaratif Jenkins
// ============================================================

pipeline {

    // Executer sur n'importe quel agent disponible
    agent any

    // Variables d'environnement globales du pipeline
    environment {
        APP_NAME        = "tp1-flask-api"
        DOCKER_IMAGE    = "bakouan/${APP_NAME}"
        DOCKER_TAG      = "${BUILD_NUMBER}"
        SONAR_PROJECT   = "tp1-cicd-2ie"
        // Credentials Jenkins pour SonarQube (configures dans Jenkins > Credentials)
        SONAR_TOKEN     = credentials('sonarqube-token')
    }

    // Options globales du pipeline
    options {
        // Conserver les 10 derniers builds
        buildDiscarder(logRotator(numToKeepStr: '10'))
        // Echec si le pipeline depasse 30 minutes
        timeout(time: 30, unit: 'MINUTES')
        // Horodatage de chaque ligne de log
        timestamps()
    }

    stages {

        // ----------------------------------------------------------
        // STAGE 1 : CHECKOUT
        // Recupere le code source depuis le depot Git
        // ----------------------------------------------------------
        stage('Checkout') {
            steps {
                echo '--- Recuperation du code source ---'
                // Dans un vrai projet, Jenkins clone le depot automatiquement.
                // La directive checkout scm utilise la configuration du job Jenkins.
                checkout scm
                echo "Branche : ${env.GIT_BRANCH}"
                echo "Commit  : ${env.GIT_COMMIT}"
            }
        }

        // ----------------------------------------------------------
        // STAGE 2 : BUILD (installation des dependances)
        // Installe les dependances Python dans un environnement virtuel
        // ----------------------------------------------------------
        stage('Build') {
            steps {
                echo '--- Installation des dependances Python ---'
                sh '''
                    # Creer un environnement virtuel isole
                    python3 -m venv venv

                    # Activer l'environnement et installer les dependances
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r app/requirements.txt

                    echo "Dependances installees avec succes."
                    pip list
                '''
            }
        }

        // ----------------------------------------------------------
        // STAGE 3 : TEST
        // Execute les tests unitaires avec pytest
        // Le pipeline echoue automatiquement si un test echoue
        // ----------------------------------------------------------
        stage('Test') {
            steps {
                echo '--- Execution des tests unitaires ---'
                sh '''
                    . venv/bin/activate
                    # --tb=short : affichage court des tracebacks
                    # --junitxml  : rapport XML pour Jenkins
                    pytest tests/ \
                        --tb=short \
                        --junitxml=reports/test-results.xml \
                        -v
                '''
            }
            post {
                always {
                    // Publier les resultats des tests dans l'interface Jenkins
                    junit 'reports/test-results.xml'
                }
                failure {
                    echo 'ECHEC : Un ou plusieurs tests ont echoue. Le pipeline est arrete.'
                }
            }
        }

        // ----------------------------------------------------------
        // STAGE 4 : ANALYSE SONARQUBE (SAST + Qualite du code)
        // Analyse statique : bugs, vulnerabilites, code duplique,
        // code smells. Le pipeline echoue si le Quality Gate n'est
        // pas franchi (vulnerabilite critique detectee ou note < A).
        // ----------------------------------------------------------
        stage('Analyse SonarQube') {
            steps {
                echo '--- Analyse statique SonarQube ---'
                withSonarQubeEnv('SonarQube') {
                    sh """
                        sonar-scanner \
                            -Dsonar.projectKey=${SONAR_PROJECT} \
                            -Dsonar.projectName="TP1 CI/CD 2iE" \
                            -Dsonar.projectVersion=1.0 \
                            -Dsonar.sources=app \
                            -Dsonar.tests=tests \
                            -Dsonar.python.version=3.9 \
                            -Dsonar.python.coverage.reportPaths=reports/coverage.xml \
                            -Dsonar.login=${SONAR_TOKEN}
                    """
                }
            }
        }

        // ----------------------------------------------------------
        // STAGE 5 : QUALITY GATE
        // Interroge SonarQube pour recuperer le resultat du Quality Gate.
        // Si le Quality Gate est FAILED (vulnerabilite critique ou
        // seuils de qualite non atteints), le pipeline echoue.
        // ----------------------------------------------------------
        stage('Quality Gate') {
            steps {
                echo '--- Verification du Quality Gate SonarQube ---'
                timeout(time: 5, unit: 'MINUTES') {
                    // Attendre la reponse du serveur SonarQube
                    waitForQualityGate abortPipeline: true
                }
            }
        }

        // ----------------------------------------------------------
        // STAGE 6 : BUILD IMAGE DOCKER
        // Construit l'image Docker de l'application
        // Ce stage n'est execute qu'apres validation de la qualite
        // ----------------------------------------------------------
        stage('Build Image Docker') {
            steps {
                echo '--- Construction de l image Docker ---'
                script {
                    def image = docker.build("${DOCKER_IMAGE}:${DOCKER_TAG}")
                    echo "Image construite : ${DOCKER_IMAGE}:${DOCKER_TAG}"

                    // Tagger egalement avec 'latest'
                    sh "docker tag ${DOCKER_IMAGE}:${DOCKER_TAG} ${DOCKER_IMAGE}:latest"
                }
            }
        }
    }

    // ----------------------------------------------------------
    // ACTIONS POST-PIPELINE
    // Executees quelle que soit l'issue du pipeline
    // ----------------------------------------------------------
    post {
        success {
            echo '============================================='
            echo ' PIPELINE REUSSI - Image Docker disponible  '
            echo '============================================='
        }
        failure {
            echo '============================================='
            echo ' PIPELINE ECHOUE - Consulter les logs       '
            echo '============================================='
        }
        always {
            // Nettoyer l'espace de travail apres execution
            cleanWs()
        }
    }
}
