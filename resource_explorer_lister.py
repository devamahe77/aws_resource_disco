import json
import boto3
from collections import defaultdict

def get_all_resources_from_explorer():
    """
    Identifies a list of all resources within an AWS Account using AWS Resource Explorer.
    """
    # Use defaultdict to automatically handle creation of new resource types
    resources = defaultdict(list)

    # Initialize the Resource Explorer client
    # Note: Resource Explorer must be enabled in your AWS account,
    # and you should query the region where your aggregator index is located.
    # Replace 'us-east-1' with your aggregator index region if it's different.
    try:
        re_client = boto3.client('resource-explorer-2', region_name='us-east-1')
    except Exception as e:
        print(f"Error creating Resource Explorer client: {e}")
        print("Please ensure you have configured your AWS credentials and specified the correct region.")
        return resources

    # A generic query to find all resources.
    query_string = "region:*"

    try:
        paginator = re_client.get_paginator('search')
        pages = paginator.paginate(QueryString=query_string)

        for page in pages:
            for resource in page['Resources']:
                resource_type = resource['ResourceType']
                arn = resource['Arn']

                # A more robust way to get the resource identifier from the ARN
                if '/' in arn:
                    identifier = arn.split('/')[-1]
                else:
                    identifier = arn.split(':')[-1]

                resources[resource_type].append(identifier)

    except Exception as e:
        print(f"An error occurred while querying AWS Resource Explorer: {e}")
        print("Please ensure Resource Explorer is enabled and the aggregator index is in the specified region.")


    return dict(resources) # Convert defaultdict to a regular dict for the JSON output

def lambda_handler(event, context):
    """
    Lambda handler function.
    """
    active_resources = get_all_resources_from_explorer()
    return {
        'statusCode': 200,
        'body': json.dumps(active_resources, indent=4)
    }

if __name__ == '__main__':
    # For local testing
    # Note: This requires AWS credentials to be configured and Resource Explorer to be enabled.
    print(json.dumps(get_all_resources_from_explorer(), indent=4))
