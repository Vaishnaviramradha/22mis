
predicted_requests = 450
current_capacity = 300

if predicted_requests > current_capacity:
    replicas = 6
else:
    replicas = 2

print("Scaling deployment to", replicas, "pods")

print("Run command:")
print(f"kubectl scale deployment autoscale-app --replicas={replicas}")
