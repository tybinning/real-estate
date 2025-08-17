FROM python:3.11-slim
# Set working directory 
WORKDIR /REAL-ESTATE
# Copy requirements first for better caching 
COPY requirements.txt . 
# Install Python dependencies 
RUN pip install --no-cache-dir -r requirements.txt 
# Copy the rest of your project code 
COPY . . 
# Default command: run training script 
CMD ["python"]