#from threading import Thread
#from flask import Flask, request, send_file, jsonify
#from flask_cors import CORS
#from werkzeug.serving import make_server
#import os
#import amqp
import json


from amqp import Connection, Message

def send_to_queue():
    try:
        # Connect to RabbitMQ server
        connection = Connection(host='localhost')
        connection.connect()

        # Create a channel
        channel = connection.channel()

        # Declare the queue
        queue_name = 'message'
        channel.queue_declare(queue=queue_name, durable=False, auto_delete=False)

        # Message to be sent
        message = 'hello consumer'

        # Create a Message object
        msg = Message(message)

        # Send the message
        channel.basic_publish(msg, exchange='', routing_key=queue_name)
        print(f" [x] Sent '{message}'")

        # Close the connection
        connection.close()

    except Exception as e:
        print(f'An error occurred: {e}')

if __name__ == '__main__':
    send_to_queue()
