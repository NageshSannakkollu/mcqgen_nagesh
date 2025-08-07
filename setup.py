from setuptools import find_packages,setup

setup(
    name='mcqgenrator',
    version='0.0.1',
    author='nagesh sannakkollu',
    author_email='nagesh4a2@gmail.com',
    install_requires=["openai","langchain","streamlit","python-dotenv","PyPDF2"],
    packages=find_packages()
)