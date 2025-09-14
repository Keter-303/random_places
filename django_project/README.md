# Favorite Places

This is a Django project to manage a list of your favorite places.

## How to run the project

1.  **Set up the virtual environment:**
    ```
    python -m venv venv
    ```

2.  **Activate the virtual environment:**
    - On Windows:
        ```
        venv\Scripts\activate
        ```
    - On macOS and Linux:
        ```
        source venv/bin/activate
        ```

3.  **Install the dependencies:**
    ```
    pip install -r requirements.txt
    ```

4.  **Run the migrations:**
    ```
    python manage.py migrate
    ```

5.  **Create a superuser:**
    ```
    python manage.py createsuperuser
    ```
    And follow the prompts.

6.  **Run the development server:**
    ```
    python manage.py runserver
    ```

Now you can open your browser and go to `http://127.0.0.1:8000/`.
