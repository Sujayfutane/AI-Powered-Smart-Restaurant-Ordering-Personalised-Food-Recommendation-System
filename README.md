# 🍽️ AI-Powered Smart Restaurant Ordering & Personalised Food Recommendation System

### An Intelligent, AI-Driven Restaurant Ordering, Mood Analysis & Personalised Food Recommendation Platform

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![AI](https://img.shields.io/badge/Artificial_Intelligence-AI-purple)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-Recommendation-green)
![Status](https://img.shields.io/badge/Project-In_Development-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

# 📌 1. Project Overview

The **AI-Powered Smart Restaurant Ordering & Personalised Food Recommendation System** is an intelligent restaurant management and food recommendation platform designed to improve the dining experience through artificial intelligence, personalised recommendations, dietary analysis, and automated digital ordering.

The project focuses on a single-hotel/single-restaurant environment where customers can interact with a digital ordering interface, select their dining table, provide personal preferences, describe their current mood, receive personalised food recommendations, explore recipes, and place orders.

Unlike traditional restaurant ordering applications, this system incorporates multiple specialised AI agents to analyse customer preferences and support different stages of the food selection and ordering process.

The system uses:

- Python for backend development.
- Streamlit for the interactive customer dashboard.
- SQLite for database management.
- Pandas for dataset processing.
- Plotly for interactive visualisation.
- Multiple specialised AI agents for intelligent decision-making.
- CSV datasets for menu, recipes, and nutritional information.

The initial implementation uses a rule-based multi-agent architecture, providing a foundation for future integration with advanced AI frameworks such as LangGraph and Large Language Models (LLMs).

---

# 🎯 2. Project Objectives

The major objectives are:

1. Develop an intelligent digital restaurant ordering platform.
2. Implement personalised food recommendation capabilities.
3. Analyse customer moods and food preferences.
4. Recommend meals based on dietary requirements.
5. Consider food allergies and nutritional preferences.
6. Provide detailed food recipes and preparation instructions.
7. Develop a digital restaurant menu.
8. Implement an interactive shopping cart and ordering system.
9. Maintain customer, table, session, and order information.
10. Introduce a multi-agent architecture for modular restaurant operations.
11. Store restaurant transactions in a structured SQLite database.
12. Build a foundation for future kitchen management and restaurant automation.

---

# 💡 3. Problem Statement

Traditional restaurant ordering systems generally depend on static menus and manual customer selection.

They do not necessarily consider:

- Customer mood.
- Personal food preferences.
- Dietary restrictions.
- Food allergies.
- Nutritional requirements.
- Individual food recommendations.
- Personalised recipe suggestions.

Additionally, restaurant ordering processes frequently involve manual communication between customers and restaurant staff.

This project addresses these limitations through an intelligent digital restaurant ordering platform.

The system combines customer profiling, mood analysis, dietary filtering, food recommendation, recipe guidance, and order management within one application.

---

# 🚀 4. Key Features

## 4.1 Digital Restaurant Ordering

- Digital restaurant interface.
- Table selection.
- Customer registration and profiling.
- Interactive food menu.
- Food selection.
- Shopping cart.
- Order placement.
- Order information management.

## 4.2 AI-Based Food Recommendation

The recommendation system considers:

- Customer food preferences.
- Food categories.
- Mood information.
- Dietary preferences.
- Nutritional information.
- Food suitability.

## 4.3 Mood-Based Food Recommendation

Customers can provide information about their current mood.

The Mood Analysis Agent processes the supplied information and supports personalised food suggestions.

The objective is to recommend suitable meals based on the customer's current preferences and mood.

## 4.4 Dietary and Allergy Management

The platform incorporates dietary preference and allergy-related filtering.

This functionality helps identify food options that better match customer requirements.

Examples of supported recommendation considerations include:

- Vegetarian preferences.
- Dietary restrictions.
- Food allergies.
- Nutritional preferences.
- Food suitability.

Actual allergy safety must be verified against restaurant ingredient and cross-contamination information.

## 4.5 Digital Menu

Customers can:

- Explore available food items.
- View food descriptions.
- Browse food categories.
- Review available meal options.
- Select items for ordering.

## 4.6 Recipe Guide

One important feature of this project is the recipe guide.

Customers can explore food preparation information, including:

- Recipe name.
- Ingredients.
- Preparation instructions.
- Step-by-step cooking guidance.
- Associated food information.

## 4.7 Order Management

The ordering functionality supports:

- Customer identification.
- Table identification.
- Selected food items.
- Order creation.
- Total order amount.
- Order retrieval.
- Order details.
- Order status updates.

## 4.8 Database Management

SQLite provides persistent storage for restaurant information.

The database layer supports customer records, restaurant tables, menu information, recipes, orders, order items, feedback, and related operational information.

## 4.9 Multi-Agent Architecture

The application uses seven specialised agents.

Each agent is responsible for a particular task within the restaurant ordering workflow.

---

# 🧠 5. Multi-Agent AI Architecture

The project follows a modular multi-agent architecture.

Instead of implementing every operation inside one large Python file, different responsibilities are separated into specialised agents.

### Seven Implemented Agents

| No. | Agent | Responsibility |
|---|---|---|
| 1 | Customer Agent | Customer information and profile management |
| 2 | Mood Analysis Agent | Analyses customer mood information |
| 3 | Dietary Agent | Processes dietary preferences and restrictions |
| 4 | Recommendation Agent | Generates personalised food suggestions |
| 5 | Recipe Agent | Provides recipe and preparation information |
| 6 | Order Agent | Handles restaurant ordering operations |
| 7 | Feedback Agent | Supports customer feedback processing |

### Agent 1: Customer Agent

Responsible for customer-related operations.

Main responsibilities:

- Customer registration.
- Customer identification.
- Customer profile management.
- Customer information handling.

### Agent 2: Mood Analysis Agent

Responsible for processing customer mood information.

Main responsibilities:

- Mood input processing.
- Mood classification using the implemented rules.
- Supporting mood-based food recommendations.

### Agent 3: Dietary Agent

Responsible for dietary preference processing.

Main responsibilities:

- Dietary preference identification.
- Dietary restriction handling.
- Allergy-related filtering.
- Food suitability evaluation.

### Agent 4: Recommendation Agent

Responsible for personalised food recommendations.

Main responsibilities:

- Processing customer preferences.
- Considering mood information.
- Applying dietary suitability.
- Generating food recommendations.

### Agent 5: Recipe Agent

Responsible for recipe-related operations.

Main responsibilities:

- Retrieving recipe information.
- Providing ingredients.
- Displaying preparation instructions.
- Supporting step-by-step recipe guidance.

### Agent 6: Order Agent

Responsible for restaurant order management.

The Order Agent is implemented as a separate module.

Its interface includes:

- `place_order()`
- Customer identification.
- Table identification.
- Selected food items.
- Total order amount.
- Database order integration.

The agent uses database operations imported from:

`database.db_manager`

The database functions used in the order workflow include:

- `create_order()`
- `get_orders()`
- `get_order_details()`
- `update_order_status()`

### Agent 7: Feedback Agent

Responsible for customer feedback operations.

Its intended responsibilities include:

- Collecting customer feedback.
- Processing customer ratings.
- Maintaining feedback information.
- Supporting future recommendation improvements.

---

# 🏗️ 6. System Architecture

The application follows a layered architecture.

```text
             CUSTOMER
                |
                |
                v
       STREAMLIT APPLICATION
                |
                |
       CUSTOMER INTERFACE
                |
       +--------+---------+
       |                  |
       v                  v
 CUSTOMER PROFILE     TABLE SELECTION
       |
       v
 MOOD & PREFERENCES
       |
       v
   AI AGENT LAYER
       |
       +-----------------------+
       |                       |
       v                       v
  MOOD ANALYSIS           DIETARY AGENT
       |                       |
       +-----------+-----------+
                   |
                   v
          RECOMMENDATION AGENT
                   |
                   v
             DIGITAL MENU
                   |
             +-----+-----+
             |           |
             v           v
         RECIPE       SHOPPING
          AGENT         CART
             |           |
             +-----+-----+
                   |
                   v
               ORDER AGENT
                   |
                   v
             DATABASE LAYER
                   |
                   v
                SQLITE
                   |
                   v
          CUSTOMER / ORDERS /
          MENU / RECIPES /
          FEEDBACK / HISTORY
```

---

# 🗂️ 7. Project Directory Structure

The project follows a modular Python application structure.

```text
AI-Powered Smart Restaurant Ordering &
Personalised Food Recommendation System/
│
├── app.py
├── config.py
├── requirements.txt
│
├── database/
│   ├── db_manager.py
│   ├── test_database.py
│   └── restaurant.db
│
├── data/
│   ├── create_datasets.py
│   ├── menu.csv
│   ├── recipes.csv
│   └── nutrition.csv
│
├── agents/
│   ├── customer_agent.py
│   ├── mood_agent.py
│   ├── dietary_agent.py
│   ├── recommendation_agent.py
│   ├── recipe_agent.py
│   ├── order_agent.py
│   └── feedback_agent.py
│
├── modules/
│   ├── recommendation_engine.py
│   ├── mood_analysis.py
│   ├── dietary_filter.py
│   └── recipe_manager.py
│
├── pages/
│   ├── welcome.py
│   ├── customer_profile.py
│   ├── recommendations.py
│   ├── digital_menu.py
│   ├── recipe_guide.py
│   └── shopping_cart.py
│
├── assets/
│   ├── images/
│   └── styles/
│
├── utils/
│   └── helpers.py
│
├── tests/
│   └── test_agents.py
│
└── README.md
```

**Note:** This represents the logical project organisation discussed during development. Some dashboard functionality is currently integrated directly into `app.py`, and optional folders or files should only be added to the repository if they exist in the actual project.

---

# 🗄️ 8. Database Design

The application uses SQLite as its relational database.

SQLite was selected because it is lightweight, requires no separate database server, and provides persistent storage for restaurant operations.

### Database File

```text
database/restaurant.db
```

### Database Responsibilities

The database layer handles:

- Customer information.
- Restaurant table information.
- Customer sessions.
- Menu information.
- Recipe information.
- Nutritional information.
- Orders.
- Order items.
- Customer feedback.
- Analytics-related information.

### Database Manager

Main database module:

```text
database/db_manager.py
```

The module provides reusable database operations.

Important order-related functions include:

```python
create_order()
get_orders()
get_order_details()
update_order_status()
```

The database manager is responsible for communicating with SQLite and maintaining consistent order operations.

### Database Testing

Database initialisation and testing were performed using:

```powershell
python database/test_database.py
```

Successful execution produced:

```text
Database initialized successfully.
```

The database and dataset initialisation were tested during development.

---

# 📊 9. Dataset Development

The project uses locally generated restaurant datasets.

A dataset-generation script was created to initialise the sample restaurant data.

### Dataset Generation Script

```text
data/create_datasets.py
```

### 1. Menu Dataset

File:

```text
data/menu.csv
```

Contains restaurant menu information.

The initial dataset was developed with 30 menu items.

It provides the food information required for digital menu display and recommendation processing.

### 2. Recipe Dataset

File:

```text
data/recipes.csv
```

Contains recipe-related information.

The initial dataset includes 30 recipes.

It supports recipe retrieval and food preparation guidance.

### 3. Nutrition Dataset

File:

```text
data/nutrition.csv
```

Contains nutritional information used to support dietary filtering and food recommendations.

### Dataset Initialisation

Run:

```powershell
python data/create_datasets.py
```

The generated CSV files provide sample data for testing and demonstrating the application.

---

# 🖥️ 10. Streamlit Application

The main application is developed using Streamlit.

Main file:

```text
app.py
```

The dashboard provides a customer-facing digital restaurant ordering experience.

### Implemented Dashboard Sections

| Section | Description |
|---|---|
| Welcome | Initial customer interface |
| Table Selection | Select restaurant table |
| Customer Profile | Customer registration and profile |
| Mood & Preferences | Enter mood and food preferences |
| AI Recommendations | View personalised food suggestions |
| Digital Menu | Browse restaurant menu |
| Recipe Guide | Explore recipes and preparation instructions |
| My Cart | Review selected items and place orders |

### Customer Workflow

The intended customer journey is:

**Step 1: Welcome**

Customer opens the restaurant application.

**Step 2: Table Selection**

Customer selects the restaurant table.

**Step 3: Customer Profile**

Customer provides the required profile information.

**Step 4: Mood & Preferences**

Customer provides mood and food preference information.

**Step 5: AI Recommendations**

The recommendation agents process available customer information and generate food suggestions.

**Step 6: Digital Menu**

Customer explores the available restaurant menu.

**Step 7: Recipe Guide**

Customer can explore ingredients and preparation instructions.

**Step 8: Shopping Cart**

Customer selects food items and reviews the cart.

**Step 9: Order Placement**

The Order Agent communicates with the database layer to create and retrieve order information.

---

# ⚙️ 11. Technologies and Libraries

| Technology | Purpose |
|---|---|
| Python 3.13 | Main programming language |
| Streamlit | Interactive dashboard |
| SQLite | Relational database |
| Pandas | Dataset processing |
| Plotly | Interactive visualisation |
| Pillow | Image processing |
| CSV | Dataset storage |
| Multi-Agent Architecture | Modular intelligent operations |

### Development Environment

The project was developed using:

- Windows operating system.
- Visual Studio Code.
- PowerShell terminal.
- Python 3.13.
- Local SQLite database.

---

# 📦 12. Installation and Setup

Follow these instructions to run the project locally.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to Project Directory

```bash
cd "AI-Powered Smart Restaurant Ordering & Personalised Food Recommendation System"
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install --upgrade pip
```

```bash
python -m pip install -r requirements.txt
```

### Step 6: Generate Restaurant Datasets

```bash
python data/create_datasets.py
```

### Step 7: Initialise Database

```bash
python database/db_manager.py
```

### Step 8: Test Database

```bash
python database/test_database.py
```

### Step 9: Test AI Agents

```bash
python test_agents.py
```

If the test script is located in another directory, use its actual project path.

### Step 10: Run Streamlit Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

Default local address:

```text
http://localhost:8501
```

---

# 📋 13. Requirements

Create or maintain the following `requirements.txt`:

```text
streamlit
pandas
plotly
pillow
```

SQLite is included in Python's standard library.

Install the packages using:

```bash
python -m pip install -r requirements.txt
```

---

# 🔄 14. Complete Application Workflow

The system follows this processing pipeline:

```text
Customer Registration
        |
        v
Table Selection
        |
        v
Customer Profile
        |
        v
Mood Information
        |
        v
Dietary Preferences
        |
        v
Allergy Considerations
        |
        v
AI Recommendation Agents
        |
        v
Personalised Food Suggestions
        |
        v
Digital Restaurant Menu
        |
        v
Recipe Information
        |
        v
Shopping Cart
        |
        v
Order Agent
        |
        v
SQLite Database
        |
        v
Order Information
```

The modular architecture allows individual components to be improved without redesigning the entire application.

---

# 🛠️ 15. Development and Debugging

During development, several integration and runtime issues were identified and addressed.

### Issue 1: Database Initialisation

The database module and database testing script were developed and executed.

Successful initialisation confirmed:

```text
Database initialized successfully.
```

### Issue 2: Dataset Generation

The initial menu, recipe, and nutrition datasets were generated locally.

The dataset-generation script was executed successfully.

### Issue 3: Streamlit Column Layout

A layout-related error was encountered:

```text
ValueError: too many values to unpack (expected 2)
```

The issue occurred because the number of assigned column variables did not match the number of columns created using `st.columns()`.

The layout was reviewed to align column assignments with the number of returned columns.

### Issue 4: Order Creation Integration

An order creation error was encountered:

```text
TypeError: create_order() got an unexpected keyword argument 'total_amount'
```

This identified a mismatch between the arguments supplied by the Order Agent and the database function interface.

The Order Agent and database manager were subsequently reviewed to align the order creation interface.

### Issue 5: Order Management Integration

The Order Agent was developed around the database operations:

```python
create_order()
get_orders()
get_order_details()
update_order_status()
```

This established the database integration structure for restaurant order management.

These debugging activities helped improve consistency between the Streamlit interface, agent layer, and database layer.

---

# 📈 16. Current Development Status

| Component | Development Status |
|---|---|
| Project architecture | Completed |
| Project folder organisation | Established |
| SQLite database | Initialised and tested |
| Database manager | Developed |
| Menu dataset | Generated |
| Recipe dataset | Generated |
| Nutrition dataset | Generated |
| Customer Agent | Implemented |
| Mood Analysis Agent | Implemented |
| Dietary Agent | Implemented |
| Recommendation Agent | Implemented |
| Recipe Agent | Implemented |
| Order Agent | Developed and integration refined |
| Feedback Agent | Implemented |
| Streamlit customer dashboard | Developed |
| Customer profile workflow | Developed |
| Mood and preferences workflow | Developed |
| Digital menu | Developed |
| Recipe guide | Developed |
| Shopping cart | Developed |
| Order management integration | Under final integration verification |
| Admin dashboard | Planned |
| Kitchen management dashboard | Planned |
| Payment gateway | Planned |
| LangGraph orchestration | Future enhancement |
| LLM integration | Future enhancement |

---

# 🔮 17. Future Enhancements

The project provides a foundation for additional intelligent restaurant management capabilities.

The following features are planned for future development.

### 1. Restaurant Admin Dashboard

Develop an administrative dashboard for restaurant management.

Potential functionality:

- Total orders.
- Revenue monitoring.
- Menu management.
- Customer management.
- Order history.
- Sales analytics.

### 2. Kitchen Management Dashboard

Develop a kitchen-facing dashboard.

Potential functionality:

- Incoming order notifications.
- Pending orders.
- Food preparation status.
- Order completion.
- Kitchen workflow management.

### 3. Advanced Multi-Agent Orchestration

Integrate LangGraph to coordinate specialised agents.

Potential improvements:

- Agent-to-agent communication.
- Conditional execution.
- Workflow management.
- State management.
- Improved task coordination.

### 4. Large Language Model Integration

Integrate an LLM to provide more flexible customer interactions.

Potential functionality:

- Natural-language food recommendations.
- Conversational ordering.
- Intelligent food explanations.
- Recipe assistance.
- Personalised food suggestions.

### 5. Payment Gateway

Integrate a payment provider for secure online transactions.

### 6. Advanced Recommendation Engine

Improve recommendations using:

- Collaborative filtering.
- Content-based filtering.
- Hybrid recommendation algorithms.
- Customer interaction history.
- Food popularity.
- Nutritional preferences.

### 7. Analytics and Reporting

Introduce advanced restaurant analytics:

- Daily sales.
- Monthly revenue.
- Popular food items.
- Customer preferences.
- Order trends.
- Recommendation performance.

### 8. Voice-Based Ordering

Introduce voice interaction for customers.

### 9. Customer Feedback Learning

Use customer ratings and feedback to improve recommendation quality.

---

# 🔐 18. Security and Data Management

Future production deployment should incorporate:

- Secure customer information storage.
- Input validation.
- Database transaction management.
- Role-based access control.
- Secure payment processing.
- Protection against SQL injection.
- Proper allergy and ingredient verification.
- Backup and recovery mechanisms.

The current implementation is a development prototype and should not be treated as a production payment or food-allergy safety system without additional validation.

---

# 🎓 19. Academic and Research Scope

This project demonstrates the practical application of Artificial Intelligence and multi-agent systems in the hospitality and restaurant industry.

It combines multiple areas of computer science:

- Artificial Intelligence.
- Multi-Agent Systems.
- Recommendation Systems.
- Natural Language Processing (future integration).
- Data Analytics.
- Database Management.
- Human-Computer Interaction.
- Intelligent Decision Support Systems.

The project can serve as a foundation for further research into personalised food recommendation and intelligent restaurant automation.

---

# 👨‍💻 20. Author and Project Information

**Project Title:**

AI-Powered Smart Restaurant Ordering & Personalised Food Recommendation System

**Project Category:**

Artificial Intelligence / Machine Learning / Multi-Agent Systems / Restaurant Automation

**Primary Language:**

Python

**Frontend:**

Streamlit

**Database:**

SQLite

**Architecture:**

Modular Multi-Agent Architecture

**Development Environment:**

Visual Studio Code

**Development Date:**

December 2026

---

# 📜 21. License

This project is intended for educational, academic, and research purposes.

The repository can use the MIT License if the author chooses to distribute it under that license.

---

# ⭐ 22. Project Highlights

- Intelligent restaurant ordering platform.
- Seven specialised AI agents.
- Mood-based food recommendations.
- Dietary preference processing.
- Allergy-related food filtering.
- Personalised food suggestions.
- Digital restaurant menu.
- Recipe and cooking guidance.
- SQLite database integration.
- Automated order management architecture.
- Interactive Streamlit dashboard.
- Locally generated restaurant datasets.
- Modular and extensible architecture.

---

## 🍽️ Final Note

The **AI-Powered Smart Restaurant Ordering & Personalised Food Recommendation System** aims to transform conventional restaurant ordering into an intelligent, personalised, and data-driven dining experience.

By combining specialised AI agents, customer preferences, mood analysis, dietary considerations, recipe information, and digital ordering, the system establishes a foundation for next-generation smart restaurant applications.

**From understanding customer preferences to recommending food and managing orders — making restaurant dining smarter through Artificial Intelligence.**
