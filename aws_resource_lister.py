import json
import boto3

def get_active_resources():
    """
    Identifies a list of active resources within an AWS Account.
    """
    resources = {
        "ec2_instances": [],
        "s3_buckets": [],
        "rds_instances": [],
        "lambda_functions": []
    }

    # EC2 Instances
    ec2 = boto3.client('ec2')
    try:
        instances = ec2.describe_instances(Filters=[{'Name': 'instance-state-name', 'Values': ['running']}])
        for reservation in instances['Reservations']:
            for instance in reservation['Instances']:
                resources["ec2_instances"].append(instance['InstanceId'])
    except Exception as e:
        print(f"Could not list EC2 instances: {e}")


    # S3 Buckets
    s3 = boto3.client('s3')
    try:
        buckets = s3.list_buckets()
        for bucket in buckets['Buckets']:
            resources["s3_buckets"].append(bucket['Name'])
    except Exception as e:
        print(f"Could not list S3 buckets: {e}")

    # RDS Instances
    rds = boto3.client('rds')
    try:
        db_instances = rds.describe_db_instances()
        for db_instance in db_instances['DBInstances']:
            if db_instance['DBInstanceStatus'] == 'available':
                resources["rds_instances"].append(db_instance['DBInstanceIdentifier'])
    except Exception as e:
        print(f"Could not list RDS instances: {e}")


    # Lambda Functions
    lambda_client = boto3.client('lambda')
    try:
        functions = lambda_client.list_functions()
        for function in functions['Functions']:
            resources["lambda_functions"].append(function['FunctionName'])
    except Exception as e:
        print(f"Could not list Lambda functions: {e}")


    return resources

def lambda_handler(event, context):
    """
    Lambda handler function.
    """
    active_resources = get_active_resources()
    return {
        'statusCode': 200,
        'body': json.dumps(active_resources, indent=4)
    }

if __name__ == '__main__':
    # For local testing
    print(json.dumps(get_active_resources(), indent=4))
