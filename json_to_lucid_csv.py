import json
import csv

def convert_json_to_csv(json_data):
    """
    Converts a dynamic JSON data structure from the AWS resource lister into a CSV
    format compatible with Lucidchart's process diagram import.
    """
    header = [
        'Id', 'Name', 'Shape Type', 'Contained By', 'Line Source', 'Line Destination'
    ]

    rows = []

    # Add the main system boundary for the AWS Account
    aws_account_id = 'aws_account'
    rows.append([aws_account_id, 'AWS Account', 'Rectangle', None, None, None])

    current_id = 1
    # Dynamically iterate over the resource types found in the JSON data
    for resource_type, resources in json_data.items():
        if resources: # Only create a container if there are resources of this type
            # Add a container for the resource type
            container_id = f"container_{current_id}"
            # Use the resource_type as the display name for the container
            rows.append([container_id, resource_type, 'Rectangle', aws_account_id, None, None])
            current_id += 1

            # Add the individual resources inside the container
            for resource in resources:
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
        print("Error: resources.json not found. Please run a lister script first.")
        # Create a dummy file for demonstration purposes with a dynamic structure
        print("Creating a dummy resources.json for demonstration.")
        data = {
            "ec2:instance": ["i-1234567890abcdef0", "i-0987654321fedcba0"],
            "s3:bucket": ["my-test-bucket-1", "my-test-bucket-2"],
            "rds:db-instance": ["db-instance-1"],
            "lambda:function": ["my-lambda-function"],
            "iam:role": ["my-iam-role-1", "my-iam-role-2"]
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
