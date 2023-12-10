from threading import Thread
from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
from werkzeug.serving import make_server
import os
import amqp
import json


