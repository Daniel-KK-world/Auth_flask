![flask-auth1](https://github.com/user-attachments/assets/34e05b74-b2d6-4e5c-bbca-7774967f8957)
![flask-auth2](https://github.com/user-attachments/assets/32a88f1f-0121-4a7a-88ec-76fe56a02242)

Logging in with Flask
A lightweight web application demonstrating user authentication using Flask.

This project is a simple and secure implementation of user login functionality built with Flask, a lightweight Python web framework. It serves as a starting point for integrating user authentication into your Flask projects.

Features
- User Registration: Allow users to create accounts securely.
- Login System: Authenticate users and provide access to protected content.
- **Google OAuth Integration**: Sign in with your Google account for quick and secure authentication.
- Session Management: Use sessions to track logged-in users.
- Password Security: Store hashed passwords using best practices.
- Profile Pictures: Display user profile pictures from Google accounts.
Getting Started
Follow these steps to set up and run the project locally.

Prerequisites
Python 3.8+
Virtualenv (optional but recommended)
Installation
Clone the Repository


git clone https://github.com/yourusername/logging-in-with-flask.git  
cd logging-in-with-flask  
Set Up a Virtual Environment (Optional)


python3 -m venv venv  
source venv/bin/activate  # On Windows: venv\Scripts\activate  
Install Dependencies

```bash
pip install -r requirements.txt
```

Configure Environment Variables
Copy the example environment file and configure your Google OAuth credentials:

```bash
cp .env.example .env
```

Edit the `.env` file and add your Google OAuth credentials. See [GOOGLE_OAUTH_SETUP.md](GOOGLE_OAUTH_SETUP.md) for detailed setup instructions.

```env
GOOGLE_CLIENT_ID=your_google_client_id_here
GOOGLE_CLIENT_SECRET=your_google_client_secret_here
SECRET_KEY=your_secret_key_here
```

Set Up the Database
The database will be automatically created when you run the application:

```bash
python main.py
```

The app will create an SQLite database at `instance/users.db`.

Run the Application

```bash
python main.py
```

Visit `http://localhost:5000` in your browser.



Usage

### Traditional Login
1. Visit the homepage to register a new account.
2. Log in with your credentials.
3. Access the protected dashboard.

### Google OAuth Login
1. Click the "Sign in with Google" button on the homepage.
2. Authorize the application to access your Google profile.
3. You'll be automatically logged in and redirected to the dashboard.
4. Your profile picture will be displayed if available.

**Note**: For Google OAuth to work, you must configure your credentials in the `.env` file. See [GOOGLE_OAUTH_SETUP.md](GOOGLE_OAUTH_SETUP.md) for detailed instructions.

Project Structure
logging-in-with-flask/  
├── app/  
│   ├── __init__.py    # Application factory  
│   ├── routes.py      # Defines routes  
│   ├── models.py      # Database models  
│   ├── forms.py       # WTForms for login and registration  
│   ├── templates/     # HTML templates  
│   └── static/        # CSS, JavaScript, images  
├── migrations/        # Database migrations  
├── requirements.txt   # Python dependencies  
├── config.py          # Configuration settings  
└── run.py             # Application entry point  
Technologies Used
- **Backend**: Flask
- **Authentication**: Flask-Login, Authlib (Google OAuth)
- **Database**: SQLAlchemy with SQLite (default)
- **Frontend**: HTML, CSS (custom styling)
- **Security**: Werkzeug password hashing, python-dotenv for environment management
Contributing
Contributions are welcome! To contribute:

Fork the repository.
Create a feature branch (git checkout -b feature-name).
Commit your changes (git commit -m "Add feature-name").
Push to the branch (git push origin feature-name).
Open a pull request.
License
This project is licensed under the MIT License. See the LICENSE file for details.

Acknowledgments
Flask Documentation: https://flask.palletsprojects.com

