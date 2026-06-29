#!/usr/bin/env bash
# Helper to run a TensorFlow tutorial script with the right env.
# Usage: ./run.sh 01_beginner_quickstart.py
set -e
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$HERE/.venv/bin/activate"
# python.org framework Python ships without root certs; use certifi's bundle
# so Keras dataset downloads (e.g. MNIST) pass SSL verification.
export SSL_CERT_FILE="$(python -c 'import certifi; print(certifi.where())')"
export REQUESTS_CA_BUNDLE="$SSL_CERT_FILE"
exec python "$HERE/${1:-01_beginner_quickstart.py}"
