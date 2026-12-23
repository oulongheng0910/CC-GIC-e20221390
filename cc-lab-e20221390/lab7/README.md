# Cloud Lab 7 Submission — API Gateway and DynamoDB

- **Student name: Heng Oulong**
- **Student ID: e20221390**
- **Learner Lab user name: HENG_OULONG**
- **Date completed: 23/12**

---

## 1. DynamoDB table

![Fruits table](images/01-dynamodb-table.png)

## 2. Table items

![Items in the Fruits table](images/02-dynamodb-items.png)

## 3. REST API resources

![API resources and methods](images/03-api-resources.png)

## 4. GET mapping template

![GET mapping template](images/04-get-mapping-template.png)

## 5. POST /fruit

![POST request](images/05-post-request.png)

## 5.1 Verifying

![POST request](images/08-verified-fruits.png)

## 6. GET /fruit/{name}

![GET request](images/06-get-request.png)

## 7. Stage and Invoke URL

![Stage v1](images/07-stage.png)

## Scripts

- [populate_table.py](populate_table.py)
- [get_fruit.py](get_fruit.py)
- [add_fruit.py](add_fruit.py)

---

## Questions

### 1. `Apple / Red` and `Apple / Green` are two separate items. Why does DynamoDB accept two items with the same `Name`?

Because the table uses a **composite primary key**: `Name` is the
partition key and `Color` is the sort key. The complete key is the
combination of both values, so `Apple / Red` and `Apple / Green` are
different items.

### 2. Your API's `GET` method sends a `POST` request to DynamoDB. Explain why.

`GET` is the method used by the API client to request data. API Gateway
uses `POST` internally to send the service request to DynamoDB. The
DynamoDB operation is still `GetItem`, so it retrieves data rather than
inserting it.

### 3. What does a mapping template do? Use your GET template as the example: where does each value come from?

A mapping template converts the incoming API request into the JSON
format expected by DynamoDB. In the GET template: - `TableName` is the
fixed value `Fruits`. - `Name` comes from the URL path parameter, such
as `/fruit/Apple`. - `Color` comes from the query string parameter, such
as `?color=Red`.

The template places these values in the `Key` object for DynamoDB's
`GetItem` operation.

### 4. What happened when you called `GET /fruit/Apple` **without** the `color` parameter? Why?

The request was rejected because the `color` query string parameter was
configured as **required** in the GET method request. Without it, API
Gateway cannot build the complete DynamoDB key, because the table
requires both `Name` and `Color`.

### 5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.

**Advantage:** It avoids maintaining a server or Lambda function, so the
architecture is simpler and has less application code to manage.

**Limit:** The integration is less flexible for complex business logic
or custom processing. Those tasks may require a Lambda function or
another backend.

