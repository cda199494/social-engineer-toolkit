# 🏠 AI Storage Server - Setup Guide

## What This Is

A personal web-based file storage server that runs on your local machine. It provides:
- **File Upload/Download** - Store and retrieve files through a web interface
- **Storage Monitoring** - Real-time disk and RAM usage statistics
- **Beautiful UI** - Modern, responsive web interface with drag-and-drop support
- **REST API** - Full API for programmatic access

---

## 📋 Requirements

- **Python 3.7+** (already installed on Amazon Linux 2023)
- **Flask** (web framework)
- **psutil** (system monitoring)

---

## 🚀 Quick Start - Copy & Paste Commands

### Option 1: Automatic Start (Recommended)

```bash
cd /vercel/sandbox
./start_server.sh
```

### Option 2: Manual Start

```bash
cd /vercel/sandbox
pip install flask psutil
python3 storage_server.py
```

---

## 🌐 Accessing Your Server

Once started, the server will be available at:

- **Local Access**: http://localhost:5000
- **Network Access**: http://YOUR_IP_ADDRESS:5000

To find your IP address:
```bash
hostname -I
```

---

## 📁 File Structure

```
/vercel/sandbox/
├── storage_server.py       # Main server application
├── start_server.sh         # Startup script
├── templates/
│   └── index.html          # Web interface
└── ai_storage/             # Your uploaded files (auto-created)
```

---

## 🎯 Features

### Web Interface
- **Drag & Drop Upload** - Drag files directly into the browser
- **File Management** - View, download, and delete files
- **Real-time Stats** - Monitor disk space and RAM usage
- **Responsive Design** - Works on desktop and mobile

### API Endpoints

#### Get System Statistics
```bash
curl http://localhost:5000/api/stats
```

#### Upload a File
```bash
curl -X POST -F "file=@/path/to/file.txt" http://localhost:5000/api/upload
```

#### List All Files
```bash
curl http://localhost:5000/api/files
```

#### Download a File
```bash
curl -O http://localhost:5000/api/download/filename.txt
```

#### Delete a File
```bash
curl -X DELETE http://localhost:5000/api/delete/filename.txt
```

---

## 🔧 Configuration

Edit `storage_server.py` to customize:

### Change Port (default: 5000)
```python
app.run(host='0.0.0.0', port=8080, debug=True)
```

### Change Storage Location
```python
UPLOAD_FOLDER = '/path/to/your/storage'
```

### Increase Max File Size (default: 100MB)
```python
MAX_CONTENT_LENGTH = 500 * 1024 * 1024  # 500MB
```

### Add More Allowed File Types
```python
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'mp4', 'zip', 'py', 'js'}
```

---

## 🛑 Stopping the Server

Press `CTRL + C` in the terminal where the server is running.

---

## 🔒 Security Notes

⚠️ **Important**: This server is designed for personal/local use.

For production use, consider:
- Adding authentication (username/password)
- Using HTTPS (SSL/TLS)
- Setting up a firewall
- Limiting file upload sizes
- Implementing rate limiting

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find process using port 5000
lsof -i :5000

# Kill the process
kill -9 <PID>
```

### Permission Denied
```bash
# Make script executable
chmod +x start_server.sh

# Or run with sudo
sudo python3 storage_server.py
```

### Can't Access from Other Devices
```bash
# Check firewall settings
sudo firewall-cmd --list-all

# Open port 5000 (if firewall is active)
sudo firewall-cmd --add-port=5000/tcp --permanent
sudo firewall-cmd --reload
```

---

## 📦 Installation Commands Summary

Here are ALL the commands you need (copy and paste):

```bash
# Navigate to project directory
cd /vercel/sandbox

# Install dependencies
pip install flask psutil

# Make startup script executable
chmod +x start_server.sh

# Start the server
./start_server.sh
```

Or as a single command:
```bash
cd /vercel/sandbox && pip install flask psutil && chmod +x start_server.sh && ./start_server.sh
```

---

## 🎨 Customization

### Change Color Scheme
Edit `templates/index.html` and modify the CSS gradient:
```css
background: linear-gradient(135deg, #YOUR_COLOR1 0%, #YOUR_COLOR2 100%);
```

### Add Custom Logo
Replace the emoji in the header:
```html
<h1>🏠 AI Storage Server</h1>
```

---

## 📊 Usage Examples

### Upload Multiple Files via Command Line
```bash
for file in *.txt; do
    curl -X POST -F "file=@$file" http://localhost:5000/api/upload
done
```

### Backup All Files
```bash
curl http://localhost:5000/api/files | jq -r '.[].name' | while read file; do
    curl -O "http://localhost:5000/api/download/$file"
done
```

### Monitor Storage in Real-time
```bash
watch -n 1 'curl -s http://localhost:5000/api/stats | jq'
```

---

## 🚀 Advanced: Run as Background Service

### Using systemd (Linux)

Create service file:
```bash
sudo nano /etc/systemd/system/ai-storage.service
```

Add content:
```ini
[Unit]
Description=AI Storage Server
After=network.target

[Service]
Type=simple
User=YOUR_USERNAME
WorkingDirectory=/vercel/sandbox
ExecStart=/usr/bin/python3 /vercel/sandbox/storage_server.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable ai-storage
sudo systemctl start ai-storage
sudo systemctl status ai-storage
```

---

## 📝 Notes

- Files are stored in the `ai_storage/` directory
- The server automatically creates the storage directory on first run
- Duplicate filenames are handled by adding timestamps
- All file operations are logged to the console
- The web interface auto-refreshes stats every 5 seconds

---

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the console output for error messages
3. Ensure all dependencies are installed correctly

---

## 📄 License

This is a personal storage server for educational and personal use.

---

**Enjoy your personal AI storage server! 🎉**
