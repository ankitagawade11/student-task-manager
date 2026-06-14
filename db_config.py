import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="2pXgCHy6gp6mQqJ.root",
        password="BuQ1fECk3AY0dkPc",
        database="student_task_manager",
        port=4000
    )

    return connection