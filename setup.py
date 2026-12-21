from setuptools import setup, find_packages
import os

with open(os.path.join(os.path.dirname(__file__), 'README.rst')) as readme:
    README = readme.read()

# allow setup.py to be run from any path
os.chdir(os.path.normpath(os.path.join(os.path.abspath(__file__), os.pardir)))

# Dynamically calculate the version based on django.VERSION.
version = __import__('django_ajax').get_version()

setup(
    name='djangoajax',

    # Versions should comply with PEP440.  For a discussion on single-sourcing
    # the version across setup.py and the project code, see
    # https://packaging.python.org/en/latest/single_source_version.html
    version=version,
    
    description='Powerful and easy AJAX framework for django applications.',
    long_description=README,
    long_description_content_type='text/x-rst',
    
    # The project's main homepage.
    url='https://github.com/yceruto/django-ajax',
    
    # Author details
    author='Yonel Ceruto Glez',
    author_email='yonelceruto@gmail.com',
    
    license='MIT',
    
    classifiers=[
        'Environment :: Web Environment',
        'Framework :: Django',
        'Framework :: Django :: 5.2',
        'Framework :: Django :: 6.0',
        'Framework :: Django :: 6.1',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3 :: Only',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Programming Language :: Python :: 3.15',
        'Topic :: Internet :: WWW/HTTP',
        'Topic :: Internet :: WWW/HTTP :: Dynamic Content',
    ],
    
    keywords='ajax django-ajax json',
    
    packages=find_packages(exclude=['tests', 'tests.*']),

    platforms=['OS Independent'],
    
    python_requires='>=3.11',

    install_requires=[
        'django>=5.2',
    ],

    include_package_data=True,
    zip_safe=False
)
