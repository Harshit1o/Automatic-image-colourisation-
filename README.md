# Automatic Image Colorization with Django & Deep Learning

This project is a web-based application that automatically colorizes black and white images using Deep Learning. It is built with **Django** and utilizes **OpenCV** with a pre-trained **Caffe model** (Zhang et al., ECCV 2016).

## Features

*   **Automatic Colorization:** Converts grayscale images to plausible colorful images using a Convolutional Neural Network (CNN).
*   **Drag & Drop Interface:** Modern, user-friendly upload area supporting drag-and-drop functionality.
*   **Side-by-Side Comparison:** View the original black & white image next to the generated color version.
*   **Auto-Download Models:** Automatically fetches the required pre-trained model weights on the first run.

## Tech Stack

*   **Backend:** Django (Python)
*   **Image Processing:** OpenCV, NumPy, Scikit-image
*   **Deep Learning Model:** Colorful Image Colorization (Zhang et al., ECCV 2016)
*   **Frontend:** HTML5, CSS3, Bootstrap 5

## Installation & Setup

### Prerequisites

*   Python 3.8 or higher
*   pip (Python package manager)

### Steps

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd DLV
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**
    *   **Windows:**
        ```powershell
        .\venv\Scripts\Activate
        ```
    *   **Mac/Linux:**
        ```bash
        source venv/bin/activate
        ```

4.  **Install dependencies:**
    ```bash
    pip install django opencv-python numpy scikit-image
    ```

5.  **Apply database migrations:**
    ```bash
    python manage.py migrate
    ```

6.  **Run the development server:**
    ```bash
    python manage.py runserver
    ```

7.  **Access the application:**
    Open your web browser and navigate to `http://127.0.0.1:8000/`.

## Usage

1.  **Upload:** Drag and drop a black and white image onto the upload area, or click to select a file from your computer.
2.  **Process:** Click the "Colorize" button.
    *   *Note:* The first time you run this, the application will download the model files (approx. 130MB). This may take a minute depending on your internet connection. Check your terminal for progress.
3.  **Result:** Once processed, you will see the original and colorized images side-by-side. You can then upload another image.

## Project Structure

```
DLV/
├── colorizer/              # Main application app
│   ├── model_data/         # Stores downloaded Caffe model files
│   ├── templates/          # HTML templates for the app
│   ├── utils.py            # Core colorization logic & model downloader
│   ├── views.py            # View functions handling requests
│   └── ...
├── dlv_project/            # Project configuration
├── media/                  # Stores uploaded and processed images
│   ├── colorized/
│   └── uploads/
├── templates/              # Base templates
├── manage.py
└── db.sqlite3
```

## Credits

*   **Model:** [Colorful Image Colorization](https://github.com/richzhang/colorization) by Richard Zhang, Phillip Isola, and Alexei A. Efros (ECCV 2016).
*   **Framework:** [Django](https://www.djangoproject.com/).
