# TensorFlow Tutorials

Local workspace for working through the official TensorFlow tutorials
(https://www.tensorflow.org/tutorials).

## Setup (already done)

A virtualenv lives in `.venv/` with TensorFlow 2.21.0 (Python 3.13, CPU).

To recreate it from scratch:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install tensorflow matplotlib ipykernel
# register the kernel used by the notebooks:
python -m ipykernel install --user --name tf-tutorials --display-name "Python (tf-tutorials)"
```

## Running a tutorial

### As a script
Use the helper script (sets up SSL certs for dataset downloads):

```bash
./run.sh 01_beginner_quickstart.py
```

Or manually:

```bash
source .venv/bin/activate
export SSL_CERT_FILE="$(python -c 'import certifi; print(certifi.where())')"
python 01_beginner_quickstart.py
```

### As a notebook
The notebook sets the SSL cert env vars in its first code cell, so no extra
setup is needed — just select the right kernel.

- **VS Code:** open `01_beginner_quickstart.ipynb`, then pick the
  **Python (tf-tutorials)** kernel in the top-right kernel picker. No venv
  activation needed.
- **JupyterLab:** the venv doesn't include JupyterLab; install it first, then
  launch and select the **Python (tf-tutorials)** kernel:

  ```bash
  source .venv/bin/activate
  pip install jupyterlab
  jupyter lab            # then open 01_beginner_quickstart.ipynb
  ```

## Tutorials

| File | Tutorial | Notes |
|------|----------|-------|
| `01_beginner_quickstart.py` | [Beginner quickstart](https://www.tensorflow.org/tutorials/quickstart/beginner) | MNIST classifier, ~97.6% test accuracy |
| `01_beginner_quickstart.ipynb` | Beginner quickstart (notebook) | Same, with explanations + digit visualizations |

## Environment gotchas on this Mac

1. **Don't run from `~/Documents/work`** — that dir contains a `tensorflow/`
   source repo that shadows the real package (`import tensorflow` would have no
   `__version__`). Run from inside this folder instead.
2. **SSL cert errors** on dataset downloads come from the python.org framework
   Python lacking root certs. Fixed by pointing `SSL_CERT_FILE` at certifi's
   bundle (handled automatically by `run.sh`).
