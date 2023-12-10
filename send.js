//import {connect} from 'amqplib'
const {connect} = require('amqplib');

async function sendToQueue() {
  try {
    const connection = await connect('amqp://localhost'); // Connect to RabbitMQ server
    const channel = await connection.createChannel();     // Create a channel

    const queue = 'message';
    await channel.assertQueue(queue, { durable: false }); // Ensure the queue exists


    //multiple queue sample
    const queue2 = 'logs';
    const queue3 = 'fanout';
//    await channel.assertQueue(queue2, queue3, { durable: false }); // Ensure the queue exists
//    await channel.bindQueue(queue, queue, ''); // Ensure the queue exists
//    channel.publish(queue2, '' , Buffer.from('hello consumer'))

    const message = 'hello consumer';
    channel.sendToQueue(queue, Buffer.from(message));     // Send message to queue

    console.log(" [x] Sent '%s'", message);

    // Close the channel and connection
    setTimeout(() => {
      channel.close();
      connection.close();
    }, 500); // Close after a short delay to ensure message is sent

  } catch (error) {
    console.error('Error in sendToQueue:', error);
  }
}

sendToQueue();
