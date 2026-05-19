download:
	python src/ingestion/kaggle_downloader.py

aws-setup:
	python src/infrastructure/aws_local/setup_buckets.py

bronze:
	python src/bronze/bronze_layer.py

silver:
	python src/silver/silver_layer.py

gold:
	python src/gold/gold_layer.py

pipeline: aws-setup bronze silver gold

test:
	pytest --cov=src