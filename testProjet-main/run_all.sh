#!/usr/bin/env bash
set -e
echo "Installing requirements..."
pip install -r requirements.txt
echo "Running UI tests..."
pytest UI_Tests/ --alluredir=UI_Tests/reports || true
echo "Running API tests..."
pytest API_Tests/ --alluredir=API_Tests/reports || true
echo "Done. Use 'allure serve' to view reports if you have allure installed."
