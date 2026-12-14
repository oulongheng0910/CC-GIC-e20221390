# Cloud Lab 6 Submission — S3 Events with AWS Lambda

- **Student name:** Heng Oulong
- **Student ID:** e20221390
- **Learner Lab user name:** HENG_OULONG
- **Bucket name:** my-bucket-808537390869
- **Date completed:** 14/12/2026

---



![Uploaded file moved into its type folder](images/01-s3-organized.png)

Which files did you upload, and which folders did the function create?

=> I upload the new_roadmap.png, then it groups as PNG folder.

## CloudWatch logs

![CloudWatch log events](images/02-cloudwatch-logs.png)

## Function code

My function code is in [lambda_function.py](lambda_function.py).

---

## Questions

1. Describe, step by step, what happens from the moment you click **Upload** until the log line appears in CloudWatch. Name each AWS service involved.

=> When I upload a file to S3, S3 detects the PUT event and triggers the Lambda function. Lambda reads the file name, copies it into the folder based on its extension, and deletes the original file. Finally, Lambda prints the result, which is stored in CloudWatch Logs.

2. Why was the trigger limited to **PUT** events? What would happen with **All object create events**?

=> We selected PUT to trigger the function only when a new file is uploaded. If we selected All object create events, other object creation operations could also trigger Lambda and cause unnecessary executions.

3. The function uses `LabRole`. Which two permissions does this role need for the function to work?

- S3 permissions: To list, copy, and delete objects in the bucket.
- CloudWatch Logs permissions: To create log groups, create log streams, and write log events.
  
4. You never started or stopped a server in this lab. Who runs your code, and what do you pay for?

=> AWS Lambda runs my code automatically without managing a server. I pay based on the number of requests and the execution time and memory used.

