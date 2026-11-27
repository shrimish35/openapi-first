.PHONY: generate

generate:
	docker run --rm -v "$(CURDIR):/local" openapitools/openapi-generator-cli generate -i /local/openapi.yaml -g python-fastapi -o /local/generated-server