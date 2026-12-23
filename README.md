# E-Commerce Website Testing Automation Framework

## Project Overview

This project is an automated testing framework developed to test the functionality of an e-commerce website using **Python, Selenium WebDriver, and Pytest**.

The framework automates important user workflows such as login, product listing, sorting, shopping cart operations, and checkout.

The project follows the **Page Object Model (POM)** design pattern to improve code reusability, maintainability, and readability.

**Application Under Test:** [SauceDemo](https://www.saucedemo.com/)

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- pytest-html
- pytest-order
- Git and GitHub
- Page Object Model (POM)

## Project Features

- Automated login testing with valid and invalid credentials.
- Product listing and product detail validation.
- Product sorting functionality testing.
- Add-to-cart and remove-from-cart testing.
- Checkout form validation.
- Successful checkout workflow testing.
- Reusable Page Object Model structure.
- Shared browser and login fixtures using Pytest.
- Automatic screenshot capture when a test fails.
- HTML test report generation.
- Test execution ordering.

## Project Structure

```text
E-Commerce_testing_automation/
│
├── pages/
│   ├── login_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── test_cases/
│   ├── test_login.py
│   ├── test_products.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── reports/
├── screenshots/
├── conftest.py
└── .gitignore
```

## Test Scenarios

The framework contains 21 automated test cases across four modules.

| Module | Test Cases |
|---|---:|
| Login Testing | 6 |
| Product Testing | 5 |
| Cart Testing | 5 |
| Checkout Testing | 5 |
| **Total** | **21** |

### 1. Login Testing
- Verify login with valid credentials.
- Verify login with invalid username.
- Verify login with invalid password.
- Verify login with empty username.
- Verify login with empty password.
- Verify locked-out user login.

### 2. Product Testing
- Verify product listing.
- Verify product name.
- Verify product price.
- Verify sorting products by price (low to high).
- Verify adding a product to the cart.

### 3. Cart Testing
- Verify cart page navigation.
- Verify product name in cart.
- Verify product price in cart.
- Verify product quantity.
- Verify removing a product from cart.

### 4. Checkout Testing
- Verify checkout page navigation.
- Validate empty first name.
- Validate empty last name.
- Validate empty postal code.
- Verify successful checkout.

## Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/E-Commerce-Testing-Automation.git
```

### Step 2: Navigate to the project folder

```bash
cd E-Commerce-Testing-Automation
```

### Step 3: Create a virtual environment

```bash
python -m venv selenium
```

### Step 4: Activate the virtual environment (Windows)

```powershell
.\selenium\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install selenium pytest pytest-html pytest-order
```

Make sure Google Chrome is installed.

## Running the Tests

Run all test cases:

```bash
python -m pytest -v -s
```

Run a specific test module:

```bash
python -m pytest test_cases/test_login.py -v -s
```

## Generate HTML Test Report

Create the reports directory if it does not exist:

```powershell
New-Item -ItemType Directory -Force reports
```

Execute tests and generate an HTML report:

```bash
python -m pytest -v -s --html=reports/report.html --self-contained-html
```

Open the generated report:

```powershell
Start-Process .\reports\report.html
```

## Screenshot on Test Failure

The framework automatically captures screenshots when a test fails.

Screenshots are saved in the `screenshots/` directory and attached to the HTML test report.

## Test Application Credentials

For the SauceDemo test application:

- Username: `standard_user`
- Password: `secret_sauce`

These are public demo credentials provided by the test application.

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Selenium WebDriver automation.
- Writing and organizing test cases using Pytest.
- Implementing the Page Object Model design pattern.
- Handling web elements and browser interactions.
- Using fixtures for reusable test setup and teardown.
- Generating HTML test reports.
- Capturing screenshots for failed test cases.
- Managing project versions using Git and GitHub.

## Future Enhancements

- Add cross-browser testing.
- Integrate test execution with GitHub Actions.
- Add more negative and edge-case scenarios.
- Improve test data management.

---

**Developed as a hands-on Software Testing Automation project using Python, Selenium, and Pytest.**