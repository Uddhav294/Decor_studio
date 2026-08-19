from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/index', methods=['POST'])
def handle_order():
    order_data = request.json
    
    item = order_data.get('item')
    name = order_data.get('name')
    insta = order_data.get('instagram')
    
    print(f"NEW ORDER RECEIVED: {name} (@{insta}) ordered {item}")
    
    return jsonify({
        "status": "success", 
        "message": f"Thanks {name}! We will DM you on Instagram (@{insta}) to confirm."
    })