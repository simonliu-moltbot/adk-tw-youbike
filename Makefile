.PHONY: build run dev clean

IMAGE_NAME = adk-tw-youbike
CONTAINER_NAME = adk-tw-youbike-container

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run --rm -it \
		--env-file .env \
		-p 8000:8000 \
		--name $(CONTAINER_NAME) \
		$(IMAGE_NAME)

dev:
	# Assumes you have 'adk' installed locally
	adk web tw_youbike --reload_agents

test:
	python3 -m unittest discover tests

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
