# Smart Electricity Recommendation Service

A Django-based service that provides electricity usage recommendations for Finnish households based on simulated real-time data from Nord Pool (spot prices) and Fingrid (consumption load).

## Features
- **Data Fetching**: Simulates retrieval of electricity prices and total consumption load.
- **Advice API**: Returns recommendation to save energy or go ahead with usage.

## API Endpoint
`GET /advice/`
- Returns: JSON object with timestamp, price, load, and advice string.

## Running Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run migrations (optional for this simple version):
   ```bash
   python manage.py migrate
   ```
3. Start server:
   ```bash
   python manage.py runserver
   ```

## Running with Docker

### Using Docker Compose (Recommended)
This is the easiest way to run the service.

1. **Build and Run**:
   ```bash
   docker-compose up --build
   ```
   This will build the image and start the container on port 8000.

2. **Access**:
   Go to `http://localhost:8000/advice/`

3. **Stop**:
   Press `Ctrl+C` or run:
   ```bash
   docker-compose down
   ```

### Using standard Docker commands

1. **Build the image**:
   ```bash
   docker build -t smart_electricity .
   ```

2. **Run the container**:
   ```bash
   docker run -p 8000:8000 smart_electricity
   ```

docker build   -t    roshankjose/getdata:2
docker push roshankjose/getdata:2