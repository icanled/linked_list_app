# Linked List Visualizer — Development & Setup Guide

An interactive desktop graphical application built with Python and FreeSimpleGUI to visualize Linked List operations, featuring step-by-step animations for insertions and deletions.

---

## 📋 Prerequisites

Before setting up the project, ensure you have the following installed on your Windows machine:

* **Python 3.10+**: Download from python.org. During installation, make sure to check the box **"Add Python to PATH"**.
* **Git for Windows**: Download from git-scm.com.

To verify installation, open Command Prompt or PowerShell and run:
Python 3.12.5
git version 2.39.5

---

## 🚀 Quick Start (Windows Setup)

Follow these step-by-step commands in **Command Prompt (cmd.exe)** or **PowerShell**.

### Step 1: Clone the Repository

Clone the project from this repository and navigate into the project folder by entering this in the terminal:
```
git clone https://github.com/icanled/linked_list_app.git # Copy the code files to a folder linked_list_app
cd linked_list_app
```

---

### Step 2: Create a Virtual Environment

Isolate project dependencies by creating a local virtual environment named :

```
python -m venv .venv # or use 'py -m venv .venv'
```

---

### Step 3: Activate the Virtual Environment

Activate the virtual environment depending on your terminal application:

* **Command Prompt (cmd.exe)**:
  ```
  .venv\Scripts\activate.bat
  ```

* **PowerShell**:
  ```
  .\.venv\Scripts\Activate.psl
  ```
  

> 💡 **PowerShell Execution Policy Tip**: If PowerShell blocks script activation with an execution policy error, run this command first before activating:
```
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```
> 

**How to know it worked:** Your terminal prompt line will now start with **(.venv)** (e.g., `(.venv) C:\path\to\linked_list_app`).

To deactivate it later when you're done, simply type `deactivate`

---

### Step 4: Install Required Libraries

```
pip install FreeSimpleGUI pyinstaller
```

Requirement already satisfied: pip in /usr/local/lib/python3.12/site-packages (24.2)

---

### Step 5: Run the Application

Launch the visualizer GUI application:

```
python app.py
```

---


## 🛠️ Features

* **Interactive Controls**: Insert nodes by value (and optional index), delete nodes by value, or clear the list.
* **Animated Step Transitions**: Visualizes node hover placement, pointer adjustments, and detachment steps during insertion and deletion.
* **Scrollable Canvas**: Supports horizontal scrolling and responsive window resizing for long node chains.

---

## ❓ Troubleshooting (Windows)

* **Python Not Found For Commands**:
  Re-run the Python installer, choose **Modify**, and ensure **"Add Python to environment variables"** is selected.

* **Module Import Errors**:
  Verify your virtual environment is active by running . The output path should point inside .
