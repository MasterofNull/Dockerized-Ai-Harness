ARG LLAMA_CPP_BASE_IMAGE=ghcr.io/ggml-org/llama.cpp:server
FROM ${LLAMA_CPP_BASE_IMAGE}

WORKDIR /app

COPY services/llama-cpp/entrypoint.sh /app/bin/entrypoint.sh

RUN chmod +x /app/bin/entrypoint.sh

ENTRYPOINT ["/app/bin/entrypoint.sh"]
