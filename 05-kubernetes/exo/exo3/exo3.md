
# Créer un cluster et l'utiliser
minikube start -p mysql-lab / kind create cluster --name mysql-lab
kubectl config current-context
kubectl config context

# Créer l'archi projet standard

├── k8s/
│   ├── mysql-configmap.yaml
│   ├── mysql-secret.yaml
│   ├── mysql-deployment.yaml
│   ├── mysql-service.yaml
│   └── mysql-pvc.yaml
├── cluster/chiffrement


# Exécuter 
kubectl apply -f k8s/
kubectl port-forward service/mysql-service 3306:3306

# Vérification
kubectl get pods
kubectl get pvc
kubectl get svc
kubectl get deployment


