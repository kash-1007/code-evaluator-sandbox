# Code Evaluator Sandbox

A Docker-based sandbox to execute and evaluate AI-generated code safely.

## Current Features

- Docker isolated execution
- Test case based evaluation
- Runtime error handling
- Timeout protection
- Reward score generation

## Architecture

Problem Statement
        |
        ↓
Generated Code
        |
        ↓
Docker Container
        |
        ↓
Evaluator
        |
        ↓
Reward Score


## Run Locally

Build Docker image:

```bash
docker build -t coder-evaluator .