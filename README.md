# 🔐 Password Generator

A simple, secure, and easy-to-use command-line password generator written in Python. Generate strong, random passwords of any length you want!

## 📖 Description

This project provides a lightweight script to generate highly secure passwords. It combines uppercase letters, lowercase letters, digits, and punctuation to ensure maximum entropy and security for your accounts. 

## ✨ Features

- **Custom Length**: Generate a password as long as you need (recommended 8+ characters).
- **Cryptographically Secure**: Uses Python's built-in `secrets` module, which is designed for cryptography and generating strong random numbers (rather than the standard `random` module).
- **Input Validation**: Handles invalid inputs gracefully, prompting the user to enter a valid positive integer if they make a mistake.

## 🛠️ Prerequisites

- Python 3.x installed on your system.

## 🚀 Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/mana9m/password-generator.git
   cd password-generator
