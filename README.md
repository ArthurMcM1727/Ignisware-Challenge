# Ignisware Ignisware-Challenge

A Python-based DevOps project for retrieving Star Wars starship
information using the public Star Wars API.

## Requirements

-   Retrieve starship information from the Star Wars API.
-   Extract name, model, manufacturer, and starship class.
-   Display the information in a readable format.
-   Handle API pagination.
-   Implement error handling.
-   Package the application in an Ubuntu-based Docker container.
-   Automate testing and Docker image publishing using GitHub Actions.

## Technologies Used

-   Python 3
-   Requests
-   Docker
-   Ubuntu 24.04
-   pytest
-   GitHub Actions
-   GitHub Container Registry

## Project Structure

``` text
Ignisware-Challenge/
├── src/
│   └── starships.py
├── tests/
│   └── test_starships.py
├── .github/
│   └── workflows/
│       └── docker-build.yml
├── Dockerfile
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Running Locally

Clone the repository:

``` bash
git clone https://github.com/ArthurMcM1727/Ignisware-Challenge.git
cd Ignisware-Challenge
```

Create and activate a virtual environment:

``` bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

``` bash
pip install -r requirements.txt
```

Run the application:

``` bash
python3 src/starships.py

## Running with Docker

Build the Docker image:

``` bash
docker build -t star-wars-starships .
```

Run the container:

``` bash
docker run --rm star-wars-starships
```

## Running Tests

Install development dependencies:

``` bash
pip install -r requirements-dev.txt
```

Run automated tests:

``` bash
python3 -m pytest -v
```

The project currently includes four tests covering pagination, API
connection errors, invalid responses, and output formatting.

## GitHub Actions

GitHub Actions automates the following:

1.  Checks out the repository.
2.  Installs Python dependencies.
3.  Runs automated tests.
4.  Builds the Ubuntu Docker image.
5.  Publishes the image to GitHub Container Registry (GHCR).

The Docker image is only published if the automated tests pass.

## Docker Image

Pull the published image:

``` bash
docker pull ghcr.io/arthurmcm1727/ignisware-challenge:latest
```

Run the image:

``` bash
docker run --rm ghcr.io/arthurmcm1727/ignisware-challenge:latest
```

## Future Improvements

Potential production improvements include:

-   Container orchestration and scaling.
-   Application monitoring and centralized logging.
-   Additional security scanning.
-   Automated deployment.
-   Disaster recovery planning.

## Repository

https://github.com/ArthurMcM1727/Ignisware-Challenge.git


## Deployment explanation:

1. I am not familiar with kubernetes at the moment but I do plan on obtaining the certificate and training over the summer
2. For monitoring and logging I would use centralized logging and health monitoring to catch execution failures and track app health. For ease of use and automation I would incorperate previous automation tasks to send myself (development team) scheduled emails with detailed and prettified logs so that I am not having to dig through raw log files that would be buried either in the source code or some where that I might forget
3. CI/CD I would expand on the github actions to increase testing, include set actions for new contribors and pull requests.
4. For security I made sure that the container is run as a non-root user, rebuild the base image (something that CI/CD could automate), and Restrict network access to contributors. 
5. For disaster recovery I would likely implement scheduled backups at the same time that I rolled out logging/health reports emails and save the backup files somewhere outside of the source code and likely outside of the repo as well. I would also have a md file explicitely for deployment and recovery making sure that all contributors are familiar. 
