import json
import csv

def convert_json_to_csv(json_data):
    """
    Converts JSON data from the AWS resource lister into a CSV format
    compatible with Lucidchart's process diagram import.
    """
    header = [
        'Id', 'Name', 'Shape Type', 'Contained By', 'Line Source', 'Line Destination'
    ]

    rows = []

    # Add the main system boundary
    aws_account_id = 'aws_account'
    rows.append([aws_account_id, 'AWS Account', 'Rectangle', None, None, None])

    resource_map = {
        'ec2_instances': 'EC2 Instances',
        's3_buckets': 'S3 Buckets',
        'rds_instances': 'RDS Instances',
        'lambda_functions': 'Lambda Functions'
    }

    current_id = 1
    for resource_type, display_name in resource_map.items():
        if json_data.get(resource_type):
            # Add a container for the resource type
            container_id = f"container_{current_id}"
            rows.append([container_id, display_name, 'Rectangle', aws_account_id, None, None])
            current_id += 1

            # Add the individual resources
            for resource in json_data[resource_type]:
                resource_id = f"resource_{current_id}"
                rows.append([resource_id, resource, 'Rectangle', container_id, None, None])
                current_id += 1

    return header, rows

def main():
    """
    Main function to read the JSON file and write the CSV.
    """
    try:
        with open('resources.json', 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        print("Error: resources.json not found. Please run the aws_resource_lister.py script first.")
        # Create a dummy file for demonstration purposes
        print("Creating a dummy resources.json for demonstration.")
        data = {
            "ec2_instances": ["i-1234567890abcdef0", "i-0987654321fedcba0"],
            "s3_buckets": ["my-test-bucket-1", "my-test-bucket-2"],
            "rds_instances": ["db-instance-1"],
            "lambda_functions": ["my-lambda-function"]
        }
        with open('resources.json', 'w') as f:
            json.dump(data, f, indent=4)


    header, rows = convert_json_to_csv(data)

    with open('aws_resources.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

    print("Successfully converted JSON to aws_resources.csv")

if __name__ == '__main__':
    main()
