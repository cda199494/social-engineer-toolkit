#!/usr/bin/env python3
"""
AI Storage Server - A lightweight web-based file storage system
"""

from flask import Flask, render_template, request, send_file, jsonify, redirect, url_for
import os
import psutil
import shutil
from datetime import datetime
from werkzeug.utils import secure_filename
import json

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'ai_storage')
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'doc', 'docx', 'zip', 'json', 'csv', 'py', 'js', 'html', 'css'}
MAX_CONTENT_LENGTH = 100 * 1024 * 1024  # 100MB max file size

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

# Create storage directory if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def get_size_format(bytes_size):
    """Convert bytes to human readable format"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes_size < 1024.0:
            return f"{bytes_size:.2f} {unit}"
        bytes_size /= 1024.0
    return f"{bytes_size:.2f} PB"


def get_system_stats():
    """Get system storage and RAM statistics"""
    # Storage stats
    disk = psutil.disk_usage(UPLOAD_FOLDER)
    
    # RAM stats
    memory = psutil.virtual_memory()
    
    # Storage folder size
    storage_size = 0
    file_count = 0
    for root, dirs, files in os.walk(UPLOAD_FOLDER):
        for file in files:
            file_path = os.path.join(root, file)
            if os.path.exists(file_path):
                storage_size += os.path.getsize(file_path)
                file_count += 1
    
    return {
        'disk_total': get_size_format(disk.total),
        'disk_used': get_size_format(disk.used),
        'disk_free': get_size_format(disk.free),
        'disk_percent': disk.percent,
        'ram_total': get_size_format(memory.total),
        'ram_used': get_size_format(memory.used),
        'ram_free': get_size_format(memory.available),
        'ram_percent': memory.percent,
        'storage_size': get_size_format(storage_size),
        'file_count': file_count
    }


def get_files_list():
    """Get list of all stored files with metadata"""
    files_list = []
    for root, dirs, files in os.walk(UPLOAD_FOLDER):
        for file in files:
            file_path = os.path.join(root, file)
            if os.path.exists(file_path):
                stat = os.stat(file_path)
                files_list.append({
                    'name': file,
                    'size': get_size_format(stat.st_size),
                    'size_bytes': stat.st_size,
                    'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
                    'path': os.path.relpath(file_path, UPLOAD_FOLDER)
                })
    
    # Sort by modified date (newest first)
    files_list.sort(key=lambda x: x['modified'], reverse=True)
    return files_list


@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')


@app.route('/api/stats')
def api_stats():
    """API endpoint for system statistics"""
    return jsonify(get_system_stats())


@app.route('/api/files')
def api_files():
    """API endpoint for files list"""
    return jsonify(get_files_list())


@app.route('/api/upload', methods=['POST'])
def api_upload():
    """API endpoint for file upload"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        
        # Add timestamp if file already exists
        if os.path.exists(os.path.join(app.config['UPLOAD_FOLDER'], filename)):
            name, ext = os.path.splitext(filename)
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{name}_{timestamp}{ext}"
        
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        return jsonify({
            'success': True,
            'message': f'File {filename} uploaded successfully',
            'filename': filename
        })
    
    return jsonify({'error': 'File type not allowed'}), 400


@app.route('/api/download/<path:filename>')
def api_download(filename):
    """API endpoint for file download"""
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(filename))
    
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    
    return jsonify({'error': 'File not found'}), 404


@app.route('/api/delete/<path:filename>', methods=['DELETE'])
def api_delete(filename):
    """API endpoint for file deletion"""
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(filename))
    
    if os.path.exists(file_path):
        os.remove(file_path)
        return jsonify({
            'success': True,
            'message': f'File {filename} deleted successfully'
        })
    
    return jsonify({'error': 'File not found'}), 404


if __name__ == '__main__':
    print("=" * 60)
    print("AI Storage Server Starting...")
    print("=" * 60)
    print(f"Storage Directory: {UPLOAD_FOLDER}")
    print(f"Server will be available at: http://0.0.0.0:5000")
    print("Press CTRL+C to stop the server")
    print("=" * 60)
    
    app.run(host='0.0.0.0', port=5000, debug=True)
