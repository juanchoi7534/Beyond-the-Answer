# Upload this project to GitHub

1. Download and unzip `Beyond-the-Degree-GitHub-Progress.zip`.
2. Sign in to GitHub and choose **New repository**.
3. Give the repository a name such as `Beyond-the-Degree`.
4. Choose Public or Private according to your teacher's instructions.
5. Create the repository.
6. On the new repository page, choose **Add file → Upload files**.
7. Upload the contents inside the unzipped `Beyond-the-Degree-GitHub` folder (not the outer folder itself).
8. Commit the upload.

After uploading, `README.md` will appear on the repository home page.

## Running the Python analysis

Open a terminal in the repository folder and run:

```bash
pip install -r requirements.txt
python src/analyze_oecd.py
```

The script reads the cleaned data and updates the summary and chart files.

You can also open `notebooks/01_oecd_education_employment.ipynb` in Jupyter or Google Colab.
