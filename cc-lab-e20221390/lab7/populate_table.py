import boto3

# Initializing the DynamoDB client
# Credentials come from CloudShell or ~/.aws/credentials, never from this file.
dynamodb = boto3.client('dynamodb', region_name='us-east-1')

# Define a function to insert items into the table using put_item.
def insert_fruit(name, color, flavor):
    dynamodb.put_item(
        TableName='Fruits',
        Item={
            'Name': {'S': name},
            'Color': {'S': color},
            'Flavor': {'S': flavor}
        }
    )

# Insert the three initial items.
insert_fruit('Apple', 'Red', 'Sweet')
insert_fruit('Apple', 'Green', 'Sour')
insert_fruit('Lemon', 'Yellow', 'Sour')

print('Table populated successfully.')
