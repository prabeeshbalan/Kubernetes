FROM python:3.9-slim

WORKDIR /usr/src/app

# 1. Copy files as root first
COPY requirements.txt ./

# 2. Install dependencies as root
RUN pip install --no-cache-dir -r requirements.txt

# 3. Copy application code as root
COPY . .

# 4. Create user and set permissions AFTER copying
RUN useradd -m myuser && chown -R myuser:myuser /usr/src/app
USER myuser

EXPOSE 8000
CMD ["python", "./my-python-script.py"]