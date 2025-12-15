import sys
import boto3

DEFAULT_REGION = "eu-central-1"
AMI_ID = "ami-015f3aa67b494b27e"
INSTANCE_TYPE = "t3.micro"


def main():
    print("AWS EC2 VM Creator (minimal)\n")

    region = input(f"AWS region (blank = AWS CLI default) [{DEFAULT_REGION}]: ").strip()
    if not region:
        region = None

    session = boto3.Session(region_name=region)
    ec2_resource = session.resource("ec2")

    try:
        params = {
            "ImageId": AMI_ID,
            "InstanceType": INSTANCE_TYPE,
            "MinCount": 1,
            "MaxCount": 1,
            "TagSpecifications": [
                {"ResourceType": "instance", "Tags": [{"Key": "Name", "Value": "assignment-vm"}]}
            ],
        }

        instance = ec2_resource.create_instances(**params)[0]
        print(f"\nLaunching instance: {instance.id}")

        instance.wait_until_running()
        instance.reload()

        print("\nInstance is running.")
        print(f"Instance ID: {instance.id}")
        print(f"Public IP  : {instance.public_ip_address}")
        print(f"Public DNS : {instance.public_dns_name}")
        print("\nCleanup: terminate the instance when finished to avoid charges.")

    except Exception as e:
        print(f"\nERROR: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
