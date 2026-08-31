## Sujet
 
Réaliser, via les deux approches de base de Kubernetes, un cluster généré avec Minikube ou KinD, un déploiement du jeu 2048 dockerisé.

### Approche cmd impératives

# Créer le cluster et vérifier que tout est ok
```bash
kind create cluster --name jeu2048
kubectl get nodes
kubectl config current-context
kubectl get pods -A
```

# Créer le deployment 2048
```bash
kubectl create deployment jeu2048 --image=oats87/2048
kubectl get deployments -o wide
kubectl get pods
```

# Exposer le deployment

```bash
kubectl expose deployment jeu2048 --port=80
kubectl port-forward service
curl http://localhost:8080/

```

### Approche déclarative
```bash
kubectl apply -f jeu2048.yaml
kubectl port-forward service/jeu2048 8081:80

```

