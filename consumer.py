from amqp import Connection
import time

def consume():
    try:
        # Establish a connection
        connection = Connection(host="localhost")
        connection.connect()

        # Create a channel
        channel = connection.channel()

        # Declare the queue
        queue_name = 'message'
        channel.queue_declare(queue=queue_name, durable=False, auto_delete=False) # Add other parameters as necessary

        # Define a callback for processing messages
        def callback(message):
            print(" [x] Received %r" % (message.body,))
            #message.ack()
            channel.basic_ack(message.delivery_tag)

        # Set up the consumer
        channel.basic_consume(queue=queue_name, callback=callback) #, no_ack=False

        print(' [*] Waiting for messages. To exit press CTRL+C')
        while True:
            connection.drain_events()

    except KeyboardInterrupt:
        connection.close()
        print(' [*] Consumer stopped.')

if __name__ == '__main__':
    consume()