from setuptools import setup
import os

version_path = os.path.join(os.path.abspath(os.path.dirname(__file__)),
                            "freecad", "sheet_stamping", "version.py")
with open(version_path) as fp:
    exec(fp.read())

setup(name='freecad.sheet_stamping',
      version=str(__version__),
      packages=['freecad',
                'freecad.sheet_stamping'],
      maintainer="me",
      maintainer_email="me@foobar.com",
      url="https://foobar.com/me/coolWB",
      description="sheet_stamping does something cool.",
      install_requires=['numpy',],
      include_package_data=True)
