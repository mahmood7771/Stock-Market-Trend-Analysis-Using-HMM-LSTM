# Reproducibility checklist and instructions

This file documents how to reproduce the experiments and run a smoke test with small sample data.

1) Environment

- Python 3.6 virtual environment is recommended.
- Install pinned dependencies:

    pip install -r requirements.txt

2) Prepare data

- The repository expects raw China A-share market data used by the original experiments. Place your raw data where dataset_code/process_on_raw_data.py expects it (inspect that script to see filenames and locations). For a quick smoke test you can create a small sample using dataset_code/generate_sample_data.py.

3) Run training (from repository root)

    mkdir -p save
    python main_train_model.py

Models and intermediate files will be written to ./save/ by default.

4) Notes

- A Dockerfile is included to build a consistent environment. Build with:

    docker build -t hmm-lstm-reproducible:latest .

Then run the container (mount data and save folder as needed).

- The repository now sets a global seed (config.SEED) and uses a deterministic RNG for random cuts. However, exact bitwise reproducibility across different GPUs or TensorFlow builds is not guaranteed; the Docker image reduces that variability.
