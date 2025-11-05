# AWS Resource Lister

This Python script is designed to be deployed as an AWS Lambda function to identify a list of active resources within an AWS account. The script uses `boto3` to list resources and generates a JSON object as the output.

## Deployment to AWS Lambda

To deploy this script to AWS Lambda, follow these steps:

1.  **Create a Lambda Function:**
    *   In the AWS Management Console, navigate to the Lambda service.
    *   Click "Create function".
    *   Select "Author from scratch".
    *   Enter a function name (e.g., `list-active-resources`).
    *   Choose a Python runtime (e.g., Python 3.9).
    *   For the execution role, create a new role with basic Lambda permissions. You will attach the required IAM policies in the next step.

2.  **Upload the Code:**
    *   Copy the code from `aws_resource_lister.py`.
    *   In the Lambda function's "Code source" editor, paste the code.
    *   Save the changes.

3.  **Configure the Handler:**
    *   The default handler is `lambda_function.lambda_handler`. Make sure your file and function are named accordingly, or update the handler in the Lambda configuration to match your script (e.g., `aws_resource_lister.lambda_handler`).

## IAM Permissions

The Lambda function's execution role needs the following IAM permissions to list the resources:

*   `ec2:DescribeInstances`
*   `s3:ListAllMyBuckets`
*   `rds:DescribeDBInstances`
*   `lambda:ListFunctions`

You can create a new IAM policy with these permissions and attach it to the Lambda function's execution role. Below is an example policy:

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ec2:DescribeInstances",
                "s3:ListAllMyBuckets",
                "rds:DescribeDBInstances",
                "lambda:ListFunctions"
            ],
            "Resource": "*"
        }
    ]
}
```

Attach this policy to the role associated with your Lambda function.
