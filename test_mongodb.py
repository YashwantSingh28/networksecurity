from pymongo import MongoClient
uri = "mongodb+srv://ys28012002_db_user:<password>@cluster0.uwwjkrp.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()
except Exception as e:
    raise Exception("The following error occurred: ", e)