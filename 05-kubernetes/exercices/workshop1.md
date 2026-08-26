## Atelier 1

Sujet :
Vous venez de créer un cluster Kubernetes. Votre mission est de prendre en main `kubectl` et de déployer un premier Pod.

Travail attendu :

1. Créez un namespace `lab`.

```bash
kubectl create namespace lab
kubectl get namespaces --> retrouver 'lab' dans la liste 
```

2. Déployez un Pod **Ghost Blog** (`ghost:5-alpine`) dans ce namespace.
```bash
kubectl apply -f ghost.yaml
kubectl port-forward pod/ghost-app 2368:2368 -n lab
```
3. Vérifiez son état (`kubectl get pods`, `describe`).
```bash
kubectl get pods -n lab
kubectl describe pod ghost-app -n lab
```


4. Testez l’accès local avec `kubectl port-forward`.
```bash
kubectl port-forward pod/ghost-app 2368:2368 -n lab
```


d-admin-training/05-kubernetes/exercices$ kubectl get pods -n lab
NAME        READY   STATUS    RESTARTS   AGE
ghost-app   1/1     Running   0          9m4s

droide@Salle3-1-3:/mnt/c/Users/Administrateur/Documents/cloud-admin-training/05-kubernetes/exercices$ kubectl describe pod ghost-app -n lab
Show details of a specific resource or group of resources.

 Print a detailed description of the selected resources, including related resources such as events or controllers. You may select a single object by name, all objects of that type, provide a name prefix, or label selector. For example:

        $ kubectl describe TYPE NAME_PREFIX
        
 will first check for an exact match on TYPE and NAME_PREFIX. If no such resource exists, it will output details for every resource that has a name prefixed with NAME_PREFIX.

Use "kubectl api-resources" for a complete list of supported resources.

Examples:
  # Describe a node
  kubectl describe nodes kubernetes-node-emt8.c.myproject.internal
  
  # Describe a pod
  kubectl describe pods/nginx
  
  # Describe a pod identified by type and name in "pod.json"
  kubectl describe -f pod.json
  
  # Describe all pods
  kubectl describe pods
  
  # Describe pods by label name=myLabel
  kubectl describe pods -l name=myLabel
  
  # Describe all pods managed by the 'frontend' replication controller
  # (rc-created pods get the name of the rc as a prefix in the pod name)
  kubectl describe pods frontend

Options:
    -A, --all-namespaces=false:
        If present, list the requested object(s) across all namespaces. Namespace in current context is ignored even if specified with --namespace.

    --chunk-size=500:
        Return large lists in chunks rather than all at once. Pass 0 to disable.

    -f, --filename=[]:
        Filename, directory, or URL to files containing the resource to describe

    -k, --kustomize='':
        Process the kustomization directory. This flag can't be used together with -f or -R.

    -R, --recursive=false:
        Process the directory used in -f, --filename recursively. Useful when you want to manage related manifests organized within the same directory.

    -l, --selector='':
        Selector (label query) to filter on, supports '=', '==', '!=', 'in', 'notin'.(e.g. -l key1=value1,key2=value2,key3 in (value3)). Matching objects must satisfy all of the specified label constraints.

    --show-events=true:
        If true, display events related to the described object. Defaults to true for a single object, false for multiple objects and prefix matching.

Usage:
  kubectl describe (-f FILENAME | TYPE [NAME_PREFIX | -l label] | TYPE/NAME) [options]

Use "kubectl options" for a list of global command-line options (applies to all commands).
droide@Salle3-1-3:/mnt/c/Users/Administrateur/Documents/cloud-admin-training/05-kubernetes/exercices$ kubectl describe pod ghost-app -n lab
Name:             ghost-app
Namespace:        lab
Priority:         0
Service Account:  default
Node:             salle3-1-3/172.21.187.74
Start Time:       Wed, 26 Aug 2026 15:13:53 +0200
Labels:           app.kubernetes.io/name=ghost-app
Annotations:      <none>
Status:           Running
IP:               10.244.0.20
IPs:
  IP:  10.244.0.20
Init Containers:
  init-ghost:
    Container ID:  containerd://e66efe9f0b64fced9d054fcdc3484aa69d5c92165cfa594095faefacd652804a
    Image:         busybox:latest
    Image ID:      docker.io/library/busybox@sha256:dc2d74b28e4cf8984fa52af1f39bc7c3d9c73760b41a74d629f5d11b1ab28616
    Port:          <none>
    Host Port:     <none>
    Command:
      sh
      -c
      mkdir -p /var/lib/ghost/content/data
    State:          Terminated
      Reason:       Completed
      Exit Code:    0
      Started:      Wed, 26 Aug 2026 15:13:56 +0200
      Finished:     Wed, 26 Aug 2026 15:13:56 +0200
    Ready:          True
    Restart Count:  0
    Environment:    <none>
    Mounts:
      /var/lib/ghost/content from ghost-content (rw)
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-lkczf (ro)
Containers:
  ghost-app:
    Container ID:   containerd://6bd793940d976cd7c825d6fc8d32cfb94c1589e4c5da1e839a96e9b0e4c4f43e
    Image:          ghost:5-alpine
    Image ID:       docker.io/library/ghost@sha256:a0506f3f05f5bdc6c950c5113cdcdb1e1f96fbf15f6dc0a39fc093c25348bdb5
    Port:           2368/TCP
    Host Port:      0/TCP
    State:          Running
      Started:      Wed, 26 Aug 2026 15:14:10 +0200
    Ready:          True
    Restart Count:  0
    Environment:
      database__client:                sqlite3
      database__connection__filename:  /var/lib/ghost/content/data/ghost.db
    Mounts:
      /var/lib/ghost/content from ghost-content (rw)
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-lkczf (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True 
  Initialized                 True 
  Ready                       True 
  ContainersReady             True 
  PodScheduled                True 
Volumes:
  ghost-content:
    Type:       EmptyDir (a temporary directory that shares a pod's lifetime)
    Medium:     
    SizeLimit:  <unset>
  kube-api-access-lkczf:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type    Reason     Age   From               Message
  ----    ------     ----  ----               -------
  Normal  Scheduled  13m   default-scheduler  Successfully assigned lab/ghost-app to salle3-1-3
  Normal  Pulling    13m   kubelet            spec.initContainers{init-ghost}: Pulling image "busybox:latest"
  Normal  Pulled     13m   kubelet            spec.initContainers{init-ghost}: Successfully pulled image "busybox:latest" in 1.919s (1.919s including waiting). Image size: 2236931 bytes.
  Normal  Created    13m   kubelet            spec.initContainers{init-ghost}: Container created
  Normal  Started    13m   kubelet            spec.initContainers{init-ghost}: Container started
  Normal  Pulling    13m   kubelet            spec.containers{ghost-app}: Pulling image "ghost:5-alpine"
  Normal  Pulled     12m   kubelet            spec.containers{ghost-app}: Successfully pulled image "ghost:5-alpine" in 13.46s (13.46s including waiting). Image size: 176160638 bytes.
  Normal  Created    12m   kubelet            spec.containers{ghost-app}: Container created
  Normal  Started    12m   kubelet            spec.containers{ghost-app}: Container started
