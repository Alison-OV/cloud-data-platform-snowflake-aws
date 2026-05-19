import os

def download_dataset():
    os.makedirs("data/raw", exist_ok=True)

    os.system(
        "kaggle datasets download -d olistbr/brazilian-ecommerce -p data/raw --unzip"
    )

if __name__ == "__main__":
    download_dataset()