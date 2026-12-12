import mysql.connector

#Database connection Details 
def get_database_connection():

    connection =mysql.connector.connect(

    host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
    user="24uaQVq1v1B7jn4",
    password="1PKxMvWdGMt9BOdM",
    database="Student_task_Manager",
    Port="4000"

    )

    return connection







