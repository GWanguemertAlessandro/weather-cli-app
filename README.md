# Weather CLI App 🌦️

Simple command-line application that shows the current weather for a given city using the OpenWeather API.

## Features

- Fetches real-time weather data
- Displays temperature and weather description
- Uses environment variables for API security

## Requirements

- Python 3.10+
- OpenWeather API key

## Setup

Clone the repository

```bash
git clone https://github.com/GWanguemertAlessandro/weather-cli-app.git
```
Create a .env file

```bash
cp .env.example .env
```
Add your API key to .env

```env
API_KEY=your_api_key_here
```

Install dependencies

```bash
pip install -r requirements.txt
```
Run the app

```bash
python main.py
```

## Example
```text
Enter city name: Madrid
Weather in Madrid
Temperature: 18°C
Description: cielo despejado
```
## Learning Goals

- Working with REST APIs
- Parsing JSON responses
- Using environment variables for security
- Building CLI applications in Python


