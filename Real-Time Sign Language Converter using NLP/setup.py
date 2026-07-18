import setuptools

setuptools.setup(
    name='real-time-sign-language-converter-nlp',
    version='0.1.0',
    description='Python project',
    author='Sri Sivani Sudhira Vajapeyayajula',
    author_email='sudhiravss@gmail.com',
    url='https://github.com/Sudhira-Vajapeyayajula/Real-Time-Sign-Language-Converter-.git',
    packages=setuptools.find_packages(),
    setup_requires=['nltk', 'joblib','click','regex','sqlparse','setuptools'],
)