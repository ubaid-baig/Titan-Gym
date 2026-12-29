# Titan Gym — Fitness Website

A responsive four-page gym website recreated from the supplied Titan Gym website showcase. The project uses Flask to manage page routes and render HTML templates, with CSS for the dark navy and cyan-blue design.

## Features

- **Home:** welcome hero section, gym highlights and service cards.
- **About:** gym introduction, mission, vision and values.
- **Membership:** Basic, Standard and Premium membership plan cards.
- **Contact:** contact information and an enquiry form with demo feedback.

## Technologies

- Python 3
- Flask
- HTML5
- CSS3

## Project structure

```text
Titan-Gym/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── about.html
│   ├── membership.html
│   └── contact.html
└── static/
    ├── css/
    │   └── style.css
    └── images/
        ├── home-hero.jpg
        ├── about-gym.jpg
        ├── contact-gym.jpg
        └── *-reference.jpg
```

## Run locally (Windows)

1. Install Python 3 if it is not already installed.
2. Open PowerShell or Command Prompt in the project folder.
3. Create a virtual environment:

   ```powershell
   python -m venv .venv
   ```

4. Activate it:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, you can run the app using `.venv\Scripts\python` without activating the environment.

5. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

6. Start the Flask development server:

   ```powershell
   python app.py
   ```

7. Open **http://127.0.0.1:5000** in your browser.

## Notes

- The contact form is a demonstration form. It validates the fields and displays a confirmation message; it does not send or store email.
- The membership prices and contact details are sample content based on the supplied website showcase.
- Run this development project locally; do not use Flask's debug server as a production hosting server.
