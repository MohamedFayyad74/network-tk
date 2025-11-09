# Apache Deployment Guide for Flask-SocketIO Application

## Prerequisites

1. Apache web server installed
2. Python 3.x installed
3. mod_wsgi module for Apache
4. Virtual environment with dependencies installed

## Installation Steps

### 1. Install Apache and mod_wsgi

**On Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install apache2 libapache2-mod-wsgi-py3
```

**On CentOS/RHEL:**
```bash
sudo yum install httpd mod_wsgi
```

### 2. Enable Required Apache Modules

```bash
sudo a2enmod wsgi
sudo a2enmod proxy
sudo a2enmod proxy_http
sudo a2enmod proxy_wstunnel
sudo a2enmod headers
sudo a2enmod rewrite
sudo systemctl restart apache2
```

### 3. Configure Apache

1. Copy `apache_config.conf` to your Apache configuration directory:
   - Ubuntu/Debian: `/etc/apache2/sites-available/flaskapp.conf`
   - CentOS/RHEL: `/etc/httpd/conf.d/flaskapp.conf`

2. Edit the configuration file and update these paths:
   - Replace `/path/to/farha` with your actual project path (e.g., `/var/www/farha` or `E:/farha`)
   - Replace `your-domain.com` with your actual domain name
   - Update SSL certificate paths if using HTTPS

3. Enable the site (Ubuntu/Debian):
   ```bash
   sudo a2ensite flaskapp.conf
   sudo systemctl reload apache2
   ```

### 4. Important Notes for Flask-SocketIO

Flask-SocketIO requires special handling with Apache because WebSocket support in mod_wsgi is limited. You have two options:

#### Option A: Run SocketIO on Separate Process (Recommended)

1. Create a separate SocketIO server file (`socketio_server.py`):
   ```python
   from game import create_app, socketio
   app = create_app()
   socketio.run(app, host='127.0.0.1', port=5001)
   ```

2. Run it as a service (using systemd, supervisor, or screen):
   ```bash
   python socketio_server.py
   ```

3. Update Apache config to proxy WebSocket connections:
   ```apache
   ProxyPass /socket.io/ ws://localhost:5001/socket.io/
   ProxyPassReverse /socket.io/ ws://localhost:5001/socket.io/
   ```

#### Option B: Use Eventlet/Gevent with mod_wsgi

Modify `wsgi.py` to use eventlet:
```python
import eventlet
eventlet.monkey_patch()
from game import create_app, socketio
application = create_app()
```

And install eventlet:
```bash
pip install eventlet
```

### 5. Set Proper Permissions

```bash
sudo chown -R www-data:www-data /path/to/farha
sudo chmod -R 755 /path/to/farha
```

### 6. Test Configuration

```bash
# Test Apache configuration
sudo apache2ctl configtest  # Ubuntu/Debian
sudo httpd -t                # CentOS/RHEL

# Restart Apache
sudo systemctl restart apache2  # Ubuntu/Debian
sudo systemctl restart httpd    # CentOS/RHEL
```

### 7. Check Logs

Monitor Apache error logs:
```bash
sudo tail -f /var/log/apache2/error.log  # Ubuntu/Debian
sudo tail -f /var/log/httpd/error_log   # CentOS/RHEL
```

## Troubleshooting

1. **502 Bad Gateway**: Check that mod_wsgi is properly installed and the Python path is correct
2. **WebSocket not working**: Ensure proxy_wstunnel module is enabled and SocketIO server is running
3. **Permission errors**: Check file ownership and permissions
4. **Module not found**: Verify virtual environment path in WSGIDaemonProcess

## Development vs Production

- **Development**: Use `python run.py` (runs Flask development server)
- **Production**: Use Apache with `wsgi.py` (runs via mod_wsgi)

