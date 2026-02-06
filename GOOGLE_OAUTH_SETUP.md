# Google OAuth Setup Guide

This guide will help you set up Google OAuth for the Flask authentication application.

## Prerequisites

- A Google account
- Python 3.x installed
- Flask application running

## Step 1: Create Google OAuth Credentials

1. Go to the [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the Google+ API:
   - Go to "APIs & Services" > "Library"
   - Search for "Google+ API" and enable it

4. Create OAuth 2.0 credentials:
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth client ID"
   - If prompted, configure the OAuth consent screen first:
     - Choose "External" user type
     - Fill in the required fields (App name, User support email, Developer contact)
     - Add scopes: `userinfo.email`, `userinfo.profile`, `openid`
     - Add test users if in testing mode
   
5. Configure OAuth Client ID:
   - Application type: **Web application**
   - Name: Choose any name (e.g., "Flask Auth App")
   - Authorized JavaScript origins:
     ```
     http://localhost:5000
     ```
   - Authorized redirect URIs:
     ```
     http://localhost:5000/authorize/google
     ```
   
6. Click "Create" and save your credentials:
   - Copy the **Client ID**
   - Copy the **Client Secret**

## Step 2: Configure Environment Variables

1. Open the `.env` file in the project root
2. Replace the placeholder values with your actual credentials:

```env
GOOGLE_CLIENT_ID=your_actual_client_id_here
GOOGLE_CLIENT_SECRET=your_actual_client_secret_here
SECRET_KEY=your_secret_key_here
FLASK_ENV=development
```

**Important**: Never commit the `.env` file to version control!

## Step 3: Install Dependencies

Run the following command to install required packages:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install flask flask-sqlalchemy flask-login authlib python-dotenv
```

## Step 4: Initialize Database

The application will automatically create the database when you run it for the first time. However, if you have an existing database, you may need to migrate it to support the new fields (email, google_id, profile_pic).

To manually create/update the database:

```python
from main import app, db
with app.app_context():
    db.create_all()
```

## Step 5: Run the Application

```bash
python main.py
```

The application will be available at `http://localhost:5000`

## Testing Google OAuth

1. Navigate to `http://localhost:5000`
2. Click the "Sign in with Google" button
3. You'll be redirected to Google's login page
4. After successful authentication, you'll be redirected back to the dashboard

## Troubleshooting

### Error: "redirect_uri_mismatch"
- Verify that the redirect URI in Google Console exactly matches: `http://localhost:5000/authorize/google`
- Make sure there are no trailing slashes or typos

### Error: "invalid_client"
- Check that your Client ID and Client Secret are correctly copied to the `.env` file
- Ensure there are no extra spaces or quotes around the values

### Error: "Access blocked: This app's request is invalid"
- Make sure you've configured the OAuth consent screen
- Add your test email to the test users list in Google Console
- Verify that required scopes are added (email, profile, openid)

### Database Issues
If you encounter database errors after updating:
1. Backup your existing database
2. Delete the `instance/users.db` file
3. Restart the application to create a fresh database with the new schema

## Production Deployment

For production deployment:

1. Update the redirect URI in Google Console to use your production domain
2. Update the `.env` file with production values
3. Set `FLASK_ENV=production`
4. Use a stronger `SECRET_KEY`
5. Consider using a production database (PostgreSQL, MySQL) instead of SQLite
6. Enable HTTPS for your domain

## Additional Resources

- [Google OAuth 2.0 Documentation](https://developers.google.com/identity/protocols/oauth2)
- [Authlib Documentation](https://docs.authlib.org/en/latest/)
- [Flask-Login Documentation](https://flask-login.readthedocs.io/)
