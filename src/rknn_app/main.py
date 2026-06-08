def rknn_version_print():
    from rknn.api import RKNN

    print("RKNN-Toolkit2 (Python) Version:", RKNN.__version__ if hasattr(RKNN, "__version__") else "0.0.0")


if __name__ == "__main__":
    rknn_version_print()
