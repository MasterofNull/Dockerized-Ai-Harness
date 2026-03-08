#!/bin/sh
set -eu

runtime_notice_path="/state/llama-cpp-runtime-notice.txt"
gpu_mode="${AIH_GPU_MODE:-auto}"
gpu_layers="${LLAMA_N_GPU_LAYERS:--1}"

mkdir -p /state

set -- \
  --model "${LLAMA_MODEL_PATH:?LLAMA_MODEL_PATH is required}" \
  --host "${LLAMA_HOST:-0.0.0.0}" \
  --port "${LLAMA_PORT:-8080}" \
  --ctx-size "${LLAMA_CTX_SIZE:-8192}" \
  --threads "${LLAMA_THREADS:-0}" \
  --batch-size "${LLAMA_BATCH_SIZE:-512}" \
  --ubatch-size "${LLAMA_UBATCH_SIZE:-128}" \
  --parallel "${LLAMA_PARALLEL:-4}" \
  --cache-type-k "${LLAMA_CACHE_TYPE_K:-q4_0}" \
  --cache-type-v "${LLAMA_CACHE_TYPE_V:-q4_0}"

if [ "${LLAMA_ENABLE_METRICS:-1}" = "1" ]; then
  set -- "$@" --metrics
fi

if [ "${LLAMA_ENABLE_EMBEDDINGS:-1}" = "1" ]; then
  set -- "$@" --embeddings
fi

use_gpu=0
if [ "$gpu_mode" = "force" ]; then
  use_gpu=1
elif [ "$gpu_mode" = "auto" ] && { [ -e /dev/dri/renderD128 ] || [ -e /dev/kfd ] || [ -n "${CUDA_VISIBLE_DEVICES:-}" ]; }; then
  use_gpu=1
fi

if [ "$use_gpu" = "1" ]; then
  set -- "$@" --n-gpu-layers "$gpu_layers"
  printf '%s\n' "gpu mode active (${gpu_mode}) with n-gpu-layers=${gpu_layers}" > "$runtime_notice_path"
else
  set -- "$@" --n-gpu-layers 0
  printf '%s\n' "gpu acceleration unavailable; falling back to cpu-safe mode" > "$runtime_notice_path"
fi

if [ -n "${LLAMA_EXTRA_ARGS:-}" ]; then
  # shellcheck disable=SC2086
  set -- "$@" ${LLAMA_EXTRA_ARGS}
fi

exec llama-server "$@"
