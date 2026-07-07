from flask import Flask, request, jsonify
from datetime import datetime
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Хранилище объявлений (в памяти)
ads = []
ad_id_counter = 1


# GET - получить все объявления или одно по ID
@app.route('/ads', methods=['GET'])
def get_ads():
    ad_id = request.args.get('id')
    
    if ad_id:
        # Найти конкретное объявление
        for ad in ads:
            if ad['id'] == int(ad_id):
                return jsonify(ad), 200
        return jsonify({'error': 'Объявление не найдено'}), 404
    
    # Вернуть все объявления
    return jsonify(ads), 200


# POST - создать объявление
@app.route('/ads', methods=['POST'])
def create_ad():
    global ad_id_counter
    
    data = request.get_json()
    
    # Проверяем обязательные поля
    if not data or 'title' not in data or 'owner' not in data:
        return jsonify({'error': 'Поля title и owner обязательны'}), 400
    
    # Создаём новое объявление
    new_ad = {
        'id': ad_id_counter,
        'title': data['title'],
        'description': data.get('description', ''),
        'owner': data['owner'],
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    
    ads.append(new_ad)
    ad_id_counter += 1
    
    return jsonify(new_ad), 201


# DELETE - удалить объявление
@app.route('/ads/<int:ad_id>', methods=['DELETE'])
def delete_ad(ad_id):
    global ads
    
    for i, ad in enumerate(ads):
        if ad['id'] == ad_id:
            deleted_ad = ads.pop(i)
            return jsonify({'message': f'Объявление {ad_id} удалено', 'deleted': deleted_ad}), 200
    
    return jsonify({'error': 'Объявление не найдено'}), 404


# PUT - обновить объявление (дополнительно)
@app.route('/ads/<int:ad_id>', methods=['PUT'])
def update_ad(ad_id):
    data = request.get_json()
    
    for ad in ads:
        if ad['id'] == ad_id:
            if 'title' in data:
                ad['title'] = data['title']
            if 'description' in data:
                ad['description'] = data['description']
            if 'owner' in data:
                ad['owner'] = data['owner']
            return jsonify(ad), 200
    
    return jsonify({'error': 'Объявление не найдено'}), 404


if __name__ == '__main__':
    app.run(debug=True, port=5000)