//import {connect} from 'amqplib'

const amqplib = require('amqplib');

async function consume() {
    try {
        const connection = await amqplib.connect('amqp://localhost'); // Connect to RabbitMQ server
        const channel = await connection.createChannel(); // Create a channel

        const queue = 'message';
        await channel.assertQueue(queue, { durable: false }); // Ensure the queue exists

        console.log(" [*] Waiting for messages in %s. To exit press CTRL+C", queue);
        
        channel.consume(queue, (msg) => {
            if (msg !== null) {
                const message = msg.content.toString();
                console.log(`[x] Received ${message}`);
                channel.ack(msg); // Acknowledge the message
            }
        });
    } catch (error) {
        console.error('Error in consume:', error);
    }
}

consume();
