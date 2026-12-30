# Cloud Lab 9 Submission — Amazon ECS


- **Student name: Heng Oulong**
- **Student ID: e20221390**
- **Learner Lab user name: HENG_OULONG**
- **Build environment used:** EC2 instance
- **Date completed: 30/12/2026**

---

## 1. Image in ECR

![ECR repository with the latest image](images/01-ecr-image.png)

## 2. Target group health

![Two healthy targets](images/02-target-health.png)

## 3. ECS service

![ecs-demo-service with 2 running tasks](images/03-ecs-service.png)

## 4. Load balancer

![ecs-demo-alb details](images/04-load-balancer.png)

## 5–6. Application in two Availability Zones

![Zone us-east-1a](images/05-app-zone-a.png)

![Zone us-east-1b](images/06-app-zone-b.png)

## Application files

- [app/app.py](app/app.py)
- [app/Dockerfile](app/Dockerfile)

---

## Questions

1. **Put these in the order they happen and say what each does: `docker push`, `docker build`, `docker login`, `docker tag`.**

   In the lab workflow, the order is:
   1. **`docker login`**: Authenticates your Docker client to your private Amazon ECR registry using a temporary token from the AWS CLI so you have permission to upload images.
   2. **`docker build`**: Reads the `Dockerfile` and packages your application code (`app.py`) and its dependencies (`flask`, `requests`) into a local Docker image.
   3. **`docker tag`**: Gives your local image an alias matching your ECR repository URI and version tag (e.g., `:latest`) so Docker knows which remote repository to upload it to.
   4. **`docker push`**: Uploads the tagged Docker image from your build machine to your private Amazon ECR repository.

   *(Note: Technically, `docker login` only needs to happen before `docker push`, so running `build` → `tag` → `login` → `push` also works.)*

2. **What is the difference between the ECR repository, the ECS task definition, a task and the ECS service?**

   - **ECR repository (`ecs-container-repo`)**: The private storage location where your versioned Docker images are stored and pulled from.
   - **ECS task definition (`ecs-demo-task`)**: The JSON blueprint that describes *how* to run your container—including the ECR image URI, CPU/memory size, ports, and IAM roles (`LabRole`).
   - **Task**: A single running instance created from a task definition (one running copy of your container inside the cluster).
   - **ECS service (`ecs-demo-service`)**: The controller that keeps a specified number of tasks running (in this lab, 2), spreads them across Availability Zones, restarts failed/stopped tasks, and registers them with the Application Load Balancer.

3. **`ecs-task-sg` allows port 5000 only from `alb-sg`. What would happen if you opened `http://<task-public-IP>:5000` directly in your browser? Why is this rule safer than allowing port 5000 from anywhere?**

   - **What happens:** The browser request will time out and fail to connect because `ecs-task-sg` drops incoming traffic on port 5000 from your computer's IP address—only traffic coming from `alb-sg` is allowed.
   - **Why it is safer:** It enforces a single controlled entry point through the Application Load Balancer, hiding your containers from direct internet access, preventing users from bypassing load balancing or health checks, and letting you terminate HTTPS/TLS and add firewalls (like AWS WAF) at the ALB layer instead of exposing application containers directly.

4. **Why must the target group use the target type IP addresses for Fargate tasks?**

   Because AWS Fargate is serverless—there are no EC2 instances for you to manage or register in a target group. Instead, each Fargate task receives its own elastic network interface (ENI) with a private IP address in your VPC, so the Application Load Balancer must route traffic directly to those task IP addresses.

5. **Stop one of the two tasks in the console (optional). What does the service do, and why?**

   When you stop one task, the ECS service detects that the running task count dropped from **2** to **1**, which is below the **desired count of 2**. To maintain the desired state and high availability across `us-east-1a` and `us-east-1b`, the service automatically launches a replacement task from `ecs-demo-task`, registers its new IP address with `ecs-target-group`, and waits for it to pass health checks.