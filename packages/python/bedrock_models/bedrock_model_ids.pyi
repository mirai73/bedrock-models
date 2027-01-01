from typing import Final, Optional

class BedrockModel(str):
    def cris(self, region: Optional[str] = None) -> str: ...
    def global_cris(self, region: Optional[str] = None) -> str: ...

class Models:

    AMAZON_ERGO_1_0: Final[BedrockModel]
    AMAZON_NOVA_2_5_SONIC: Final[BedrockModel]
    AMAZON_NOVA_2_LITE: Final[BedrockModel]
    AMAZON_NOVA_2_MULTIMODAL_EMBEDDINGS: Final[BedrockModel]
    AMAZON_NOVA_2_SONIC: Final[BedrockModel]
    AMAZON_NOVA_LITE: Final[BedrockModel]
    AMAZON_NOVA_MICRO: Final[BedrockModel]
    AMAZON_NOVA_PRO: Final[BedrockModel]
    AMAZON_RERANK: Final[BedrockModel]
    AMAZON_TITAN_EMBED_G1_TEXT_02: Final[BedrockModel]
    AMAZON_TITAN_EMBED_IMAGE: Final[BedrockModel]
    AMAZON_TITAN_EMBED_TEXT: Final[BedrockModel]
    ANTHROPIC_CLAUDE_FABLE_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_FABLE_5_1: Final[BedrockModel]
    ANTHROPIC_CLAUDE_FABLE_5_2: Final[BedrockModel]
    ANTHROPIC_CLAUDE_HAIKU_4_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_HAIKU_4_5_20251001: Final[BedrockModel]
    ANTHROPIC_CLAUDE_HAIKU_5_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_4_6: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_4_7: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_4_8: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_5_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_5_6: Final[BedrockModel]
    ANTHROPIC_CLAUDE_SONNET_4_6: Final[BedrockModel]
    ANTHROPIC_CLAUDE_SONNET_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_SONNET_5_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_SONNET_5_6: Final[BedrockModel]
    COHERE_EMBED: Final[BedrockModel]
    COHERE_EMBED_ENGLISH: Final[BedrockModel]
    COHERE_EMBED_MULTILINGUAL: Final[BedrockModel]
    COHERE_RERANK: Final[BedrockModel]
    DEEPSEEK_V3_1: Final[BedrockModel]
    DEEPSEEK_V3_2: Final[BedrockModel]
    GOOGLE_GEMMA_4_26B_A4B: Final[BedrockModel]
    GOOGLE_GEMMA_4_31B: Final[BedrockModel]
    GOOGLE_GEMMA_4_E2B: Final[BedrockModel]
    LUMA_RAY: Final[BedrockModel]
    MINIMAX_MINIMAX_M2_5: Final[BedrockModel]
    MISTRAL_MAGISTRAL_SMALL_2509: Final[BedrockModel]
    MISTRAL_MISTRAL_LARGE_2402: Final[BedrockModel]
    MISTRAL_MISTRAL_LARGE_2407: Final[BedrockModel]
    MISTRAL_MISTRAL_LARGE_3_675B_INSTRUCT: Final[BedrockModel]
    MISTRAL_MISTRAL_SMALL_2402: Final[BedrockModel]
    MISTRAL_PIXTRAL_LARGE_2502: Final[BedrockModel]
    MOONSHOTAI_KIMI_K2_THINKING: Final[BedrockModel]
    MOONSHOTAI_KIMI_K3: Final[BedrockModel]
    MOONSHOTAI_KIMI_K3_1: Final[BedrockModel]
    MOONSHOTAI_KIMI_K3_2_FLASH: Final[BedrockModel]
    NVIDIA_NEMOTRON_NANO_3_30B: Final[BedrockModel]
    NVIDIA_NEMOTRON_SUPER_3_120B: Final[BedrockModel]
    OPENAI_GPT_5_4: Final[BedrockModel]
    OPENAI_GPT_5_4_2026_03_05: Final[BedrockModel]
    OPENAI_GPT_5_5: Final[BedrockModel]
    OPENAI_GPT_5_5_2026_04_23: Final[BedrockModel]
    OPENAI_GPT_5_6_LUNA: Final[BedrockModel]
    OPENAI_GPT_5_6_SOL: Final[BedrockModel]
    OPENAI_GPT_5_6_TERRA: Final[BedrockModel]
    OPENAI_GPT_6_1_SOL: Final[BedrockModel]
    OPENAI_GPT_6_1_TERRA: Final[BedrockModel]
    OPENAI_GPT_6_2_ASTRA: Final[BedrockModel]
    OPENAI_GPT_6_2_SOL: Final[BedrockModel]
    OPENAI_GPT_6_3_ASTRA: Final[BedrockModel]
    OPENAI_GPT_6_ASTRA: Final[BedrockModel]
    OPENAI_GPT_6_LUNA: Final[BedrockModel]
    OPENAI_GPT_6_SOL: Final[BedrockModel]
    OPENAI_GPT_OSS_120B: Final[BedrockModel]
    OPENAI_GPT_OSS_20B: Final[BedrockModel]
    OPENAI_GPT_OSS_SAFEGUARD_120B: Final[BedrockModel]
    OPENAI_GPT_OSS_SAFEGUARD_20B: Final[BedrockModel]
    QWEN_QWEN3_235B_A22B_2507: Final[BedrockModel]
    QWEN_QWEN3_32B: Final[BedrockModel]
    QWEN_QWEN3_CODER_30B_A3B_INSTRUCT: Final[BedrockModel]
    QWEN_QWEN3_CODER_480B_A35B_INSTRUCT: Final[BedrockModel]
    QWEN_QWEN3_CODER_NEXT: Final[BedrockModel]
    QWEN_QWEN3_NEXT_80B_A3B: Final[BedrockModel]
    QWEN_QWEN3_NEXT_80B_A3B_INSTRUCT: Final[BedrockModel]
    QWEN_QWEN3_VL_235B_A22B: Final[BedrockModel]
    QWEN_QWEN3_VL_235B_A22B_INSTRUCT: Final[BedrockModel]
    TWELVELABS_PEGASUS_1_5: Final[BedrockModel]
    WRITER_PALMYRA_VISION_7B: Final[BedrockModel]
    XAI_GROK_4_3: Final[BedrockModel]
    XAI_GROK_4_6: Final[BedrockModel]
    XAI_GROK_4_7: Final[BedrockModel]
    ZAI_GLM_4_6: Final[BedrockModel]
    ZAI_GLM_5_3: Final[BedrockModel]
    ZAI_GLM_5_4: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_4_1_20250805: Final[BedrockModel]  # deprecated: Model 'anthropic.claude-opus-4-1-20250805-v1:0' has LEGACY status
    ANTHROPIC_CLAUDE_OPUS_4_5_20251101: Final[BedrockModel]  # deprecated: Model 'anthropic.claude-opus-4-5-20251101-v1:0' has LEGACY status
    ANTHROPIC_CLAUDE_SONNET_4_5_20250929: Final[BedrockModel]  # deprecated: Model 'anthropic.claude-sonnet-4-5-20250929-v1:0' has LEGACY status
    DEEPSEEK_R1: Final[BedrockModel]  # deprecated: Model 'deepseek.r1-v1:0' has LEGACY status
    DEEPSEEK_V3: Final[BedrockModel]  # deprecated: Model 'deepseek.v3-v1:0' has LEGACY status
    GOOGLE_GEMMA_3_12B_IT: Final[BedrockModel]  # deprecated: Model 'google.gemma-3-12b-it' has LEGACY status
    GOOGLE_GEMMA_3_27B_IT: Final[BedrockModel]  # deprecated: Model 'google.gemma-3-27b-it' has LEGACY status
    GOOGLE_GEMMA_3_4B_IT: Final[BedrockModel]  # deprecated: Model 'google.gemma-3-4b-it' has LEGACY status
    META_LLAMA3_1_70B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama3-1-70b-instruct-v1:0' has LEGACY status
    META_LLAMA3_1_8B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama3-1-8b-instruct-v1:0' has LEGACY status
    META_LLAMA3_3_70B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama3-3-70b-instruct-v1:0' has LEGACY status
    META_LLAMA3_70B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama3-70b-instruct-v1:0' has LEGACY status
    META_LLAMA3_8B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama3-8b-instruct-v1:0' has LEGACY status
    META_LLAMA4_MAVERICK_17B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama4-maverick-17b-instruct-v1:0' has LEGACY status
    META_LLAMA4_SCOUT_17B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama4-scout-17b-instruct-v1:0' has LEGACY status
    MINIMAX_MINIMAX_M2: Final[BedrockModel]  # deprecated: Model 'minimax.minimax-m2' has LEGACY status
    MINIMAX_MINIMAX_M2_1: Final[BedrockModel]  # deprecated: Model 'minimax.minimax-m2.1' has LEGACY status
    MISTRAL_DEVSTRAL_2_123B: Final[BedrockModel]  # deprecated: Model 'mistral.devstral-2-123b' has LEGACY status
    MISTRAL_MINISTRAL_3_14B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.ministral-3-14b-instruct' has LEGACY status
    MISTRAL_MINISTRAL_3_3B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.ministral-3-3b-instruct' has LEGACY status
    MISTRAL_MINISTRAL_3_8B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.ministral-3-8b-instruct' has LEGACY status
    MISTRAL_MISTRAL_7B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.mistral-7b-instruct-v0:2' has LEGACY status
    MISTRAL_MIXTRAL_8X7B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.mixtral-8x7b-instruct-v0:1' has LEGACY status
    MISTRAL_VOXTRAL_MINI_3B_2507: Final[BedrockModel]  # deprecated: Model 'mistral.voxtral-mini-3b-2507' has LEGACY status
    MISTRAL_VOXTRAL_SMALL_24B_2507: Final[BedrockModel]  # deprecated: Model 'mistral.voxtral-small-24b-2507' has LEGACY status
    MOONSHOTAI_KIMI_K2_5: Final[BedrockModel]  # deprecated: Model 'moonshotai.kimi-k2.5' has LEGACY status
    MOONSHOT_KIMI_K2_THINKING: Final[BedrockModel]  # deprecated: Model 'moonshot.kimi-k2-thinking' has LEGACY status
    NVIDIA_NEMOTRON_NANO_12B: Final[BedrockModel]  # deprecated: Model 'nvidia.nemotron-nano-12b-v2' has LEGACY status
    NVIDIA_NEMOTRON_NANO_9B: Final[BedrockModel]  # deprecated: Model 'nvidia.nemotron-nano-9b-v2' has LEGACY status
    QWEN_QWEN3_CODER_30B_A3B: Final[BedrockModel]  # deprecated: Model 'qwen.qwen3-coder-30b-a3b-v1:0' has LEGACY status
    QWEN_QWEN3_CODER_480B_A35B: Final[BedrockModel]  # deprecated: Model 'qwen.qwen3-coder-480b-a35b-v1:0' has LEGACY status
    STABILITY_SD3_5_LARGE: Final[BedrockModel]  # deprecated: Model 'stability.sd3-5-large-v1:0' has LEGACY status
    STABILITY_STABLE_CONSERVATIVE_UPSCALE: Final[BedrockModel]  # deprecated: Model 'stability.stable-conservative-upscale-v1:0' has LEGACY status
    STABILITY_STABLE_CREATIVE_UPSCALE: Final[BedrockModel]  # deprecated: Model 'stability.stable-creative-upscale-v1:0' has LEGACY status
    STABILITY_STABLE_FAST_UPSCALE: Final[BedrockModel]  # deprecated: Model 'stability.stable-fast-upscale-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_CONTROL_SKETCH: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-control-sketch-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_CONTROL_STRUCTURE: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-control-structure-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_CORE: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-core-v1:1' has LEGACY status
    STABILITY_STABLE_IMAGE_ERASE_OBJECT: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-erase-object-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_INPAINT: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-inpaint-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_REMOVE_BACKGROUND: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-remove-background-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_SEARCH_RECOLOR: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-search-recolor-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_SEARCH_REPLACE: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-search-replace-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_STYLE_GUIDE: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-style-guide-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_ULTRA: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-ultra-v1:1' has LEGACY status
    STABILITY_STABLE_OUTPAINT: Final[BedrockModel]  # deprecated: Model 'stability.stable-outpaint-v1:0' has LEGACY status
    STABILITY_STABLE_STYLE_TRANSFER: Final[BedrockModel]  # deprecated: Model 'stability.stable-style-transfer-v1:0' has LEGACY status
    TWELVELABS_MARENGO_EMBED_3_0: Final[BedrockModel]  # deprecated: Model 'twelvelabs.marengo-embed-3-0-v1:0' has LEGACY status
    TWELVELABS_PEGASUS_1_2: Final[BedrockModel]  # deprecated: Model 'twelvelabs.pegasus-1-2-v1:0' has LEGACY status
    WRITER_PALMYRA_X4: Final[BedrockModel]  # deprecated: Model 'writer.palmyra-x4-v1:0' has LEGACY status
    WRITER_PALMYRA_X5: Final[BedrockModel]  # deprecated: Model 'writer.palmyra-x5-v1:0' has LEGACY status
    ZAI_GLM_4_7: Final[BedrockModel]  # deprecated: Model 'zai.glm-4.7' has LEGACY status
    ZAI_GLM_4_7_FLASH: Final[BedrockModel]  # deprecated: Model 'zai.glm-4.7-flash' has LEGACY status
    ZAI_GLM_5: Final[BedrockModel]  # deprecated: Model 'zai.glm-5' has LEGACY status

class MantleModels:

    ANTHROPIC_CLAUDE_FABLE_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_HAIKU_4_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_4_7: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_4_8: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_5_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_SONNET_5: Final[BedrockModel]
    DEEPSEEK_V3_1: Final[BedrockModel]
    DEEPSEEK_V3_2: Final[BedrockModel]
    GOOGLE_GEMMA_4_26B_A4B: Final[BedrockModel]
    GOOGLE_GEMMA_4_31B: Final[BedrockModel]
    GOOGLE_GEMMA_4_E2B: Final[BedrockModel]
    MINIMAX_MINIMAX_M2_5: Final[BedrockModel]
    MISTRAL_MAGISTRAL_SMALL_2509: Final[BedrockModel]
    MISTRAL_MISTRAL_LARGE_3_675B_INSTRUCT: Final[BedrockModel]
    MOONSHOTAI_KIMI_K2_THINKING: Final[BedrockModel]
    NVIDIA_NEMOTRON_NANO_3_30B: Final[BedrockModel]
    NVIDIA_NEMOTRON_SUPER_3_120B: Final[BedrockModel]
    OPENAI_GPT_5_4: Final[BedrockModel]
    OPENAI_GPT_5_4_2026_03_05: Final[BedrockModel]
    OPENAI_GPT_5_5: Final[BedrockModel]
    OPENAI_GPT_5_5_2026_04_23: Final[BedrockModel]
    OPENAI_GPT_5_6_LUNA: Final[BedrockModel]
    OPENAI_GPT_5_6_SOL: Final[BedrockModel]
    OPENAI_GPT_5_6_TERRA: Final[BedrockModel]
    OPENAI_GPT_6_1_SOL: Final[BedrockModel]
    OPENAI_GPT_6_1_TERRA: Final[BedrockModel]
    OPENAI_GPT_6_2_ASTRA: Final[BedrockModel]
    OPENAI_GPT_6_2_SOL: Final[BedrockModel]
    OPENAI_GPT_6_3_ASTRA: Final[BedrockModel]
    OPENAI_GPT_6_ASTRA: Final[BedrockModel]
    OPENAI_GPT_6_LUNA: Final[BedrockModel]
    OPENAI_GPT_6_SOL: Final[BedrockModel]
    OPENAI_GPT_OSS_120B: Final[BedrockModel]
    OPENAI_GPT_OSS_20B: Final[BedrockModel]
    OPENAI_GPT_OSS_SAFEGUARD_120B: Final[BedrockModel]
    OPENAI_GPT_OSS_SAFEGUARD_20B: Final[BedrockModel]
    QWEN_QWEN3_235B_A22B_2507: Final[BedrockModel]
    QWEN_QWEN3_32B: Final[BedrockModel]
    QWEN_QWEN3_CODER_30B_A3B_INSTRUCT: Final[BedrockModel]
    QWEN_QWEN3_CODER_480B_A35B_INSTRUCT: Final[BedrockModel]
    QWEN_QWEN3_CODER_NEXT: Final[BedrockModel]
    QWEN_QWEN3_NEXT_80B_A3B_INSTRUCT: Final[BedrockModel]
    QWEN_QWEN3_VL_235B_A22B_INSTRUCT: Final[BedrockModel]
    WRITER_PALMYRA_VISION_7B: Final[BedrockModel]
    XAI_GROK_4_3: Final[BedrockModel]
    XAI_GROK_4_6: Final[BedrockModel]
    ZAI_GLM_4_6: Final[BedrockModel]
    GOOGLE_GEMMA_3_12B_IT: Final[BedrockModel]  # deprecated: Model 'google.gemma-3-12b-it' has LEGACY status
    GOOGLE_GEMMA_3_27B_IT: Final[BedrockModel]  # deprecated: Model 'google.gemma-3-27b-it' has LEGACY status
    GOOGLE_GEMMA_3_4B_IT: Final[BedrockModel]  # deprecated: Model 'google.gemma-3-4b-it' has LEGACY status
    MINIMAX_MINIMAX_M2: Final[BedrockModel]  # deprecated: Model 'minimax.minimax-m2' has LEGACY status
    MINIMAX_MINIMAX_M2_1: Final[BedrockModel]  # deprecated: Model 'minimax.minimax-m2.1' has LEGACY status
    MISTRAL_DEVSTRAL_2_123B: Final[BedrockModel]  # deprecated: Model 'mistral.devstral-2-123b' has LEGACY status
    MISTRAL_MINISTRAL_3_14B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.ministral-3-14b-instruct' has LEGACY status
    MISTRAL_MINISTRAL_3_3B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.ministral-3-3b-instruct' has LEGACY status
    MISTRAL_MINISTRAL_3_8B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.ministral-3-8b-instruct' has LEGACY status
    MISTRAL_VOXTRAL_MINI_3B_2507: Final[BedrockModel]  # deprecated: Model 'mistral.voxtral-mini-3b-2507' has LEGACY status
    MISTRAL_VOXTRAL_SMALL_24B_2507: Final[BedrockModel]  # deprecated: Model 'mistral.voxtral-small-24b-2507' has LEGACY status
    MOONSHOTAI_KIMI_K2_5: Final[BedrockModel]  # deprecated: Model 'moonshotai.kimi-k2.5' has LEGACY status
    NVIDIA_NEMOTRON_NANO_12B: Final[BedrockModel]  # deprecated: Model 'nvidia.nemotron-nano-12b-v2' has LEGACY status
    NVIDIA_NEMOTRON_NANO_9B: Final[BedrockModel]  # deprecated: Model 'nvidia.nemotron-nano-9b-v2' has LEGACY status
    ZAI_GLM_4_7: Final[BedrockModel]  # deprecated: Model 'zai.glm-4.7' has LEGACY status
    ZAI_GLM_4_7_FLASH: Final[BedrockModel]  # deprecated: Model 'zai.glm-4.7-flash' has LEGACY status
    ZAI_GLM_5: Final[BedrockModel]  # deprecated: Model 'zai.glm-5' has LEGACY status

class RuntimeModels:

    AMAZON_ERGO_1_0: Final[BedrockModel]
    AMAZON_NOVA_2_5_SONIC: Final[BedrockModel]
    AMAZON_NOVA_2_LITE: Final[BedrockModel]
    AMAZON_NOVA_2_MULTIMODAL_EMBEDDINGS: Final[BedrockModel]
    AMAZON_NOVA_2_SONIC: Final[BedrockModel]
    AMAZON_NOVA_LITE: Final[BedrockModel]
    AMAZON_NOVA_MICRO: Final[BedrockModel]
    AMAZON_NOVA_PRO: Final[BedrockModel]
    AMAZON_RERANK: Final[BedrockModel]
    AMAZON_TITAN_EMBED_G1_TEXT_02: Final[BedrockModel]
    AMAZON_TITAN_EMBED_IMAGE: Final[BedrockModel]
    AMAZON_TITAN_EMBED_TEXT: Final[BedrockModel]
    ANTHROPIC_CLAUDE_FABLE_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_FABLE_5_1: Final[BedrockModel]
    ANTHROPIC_CLAUDE_FABLE_5_2: Final[BedrockModel]
    ANTHROPIC_CLAUDE_HAIKU_4_5_20251001: Final[BedrockModel]
    ANTHROPIC_CLAUDE_HAIKU_5_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_4_6: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_4_7: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_4_8: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_5_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_5_6: Final[BedrockModel]
    ANTHROPIC_CLAUDE_SONNET_4_6: Final[BedrockModel]
    ANTHROPIC_CLAUDE_SONNET_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_SONNET_5_5: Final[BedrockModel]
    ANTHROPIC_CLAUDE_SONNET_5_6: Final[BedrockModel]
    COHERE_EMBED: Final[BedrockModel]
    COHERE_EMBED_ENGLISH: Final[BedrockModel]
    COHERE_EMBED_MULTILINGUAL: Final[BedrockModel]
    COHERE_RERANK: Final[BedrockModel]
    DEEPSEEK_V3_2: Final[BedrockModel]
    LUMA_RAY: Final[BedrockModel]
    MINIMAX_MINIMAX_M2_5: Final[BedrockModel]
    MISTRAL_MAGISTRAL_SMALL_2509: Final[BedrockModel]
    MISTRAL_MISTRAL_LARGE_2402: Final[BedrockModel]
    MISTRAL_MISTRAL_LARGE_2407: Final[BedrockModel]
    MISTRAL_MISTRAL_LARGE_3_675B_INSTRUCT: Final[BedrockModel]
    MISTRAL_MISTRAL_SMALL_2402: Final[BedrockModel]
    MISTRAL_PIXTRAL_LARGE_2502: Final[BedrockModel]
    MOONSHOTAI_KIMI_K3: Final[BedrockModel]
    MOONSHOTAI_KIMI_K3_1: Final[BedrockModel]
    MOONSHOTAI_KIMI_K3_2_FLASH: Final[BedrockModel]
    NVIDIA_NEMOTRON_NANO_3_30B: Final[BedrockModel]
    NVIDIA_NEMOTRON_SUPER_3_120B: Final[BedrockModel]
    OPENAI_GPT_5_4: Final[BedrockModel]
    OPENAI_GPT_5_5: Final[BedrockModel]
    OPENAI_GPT_5_6_LUNA: Final[BedrockModel]
    OPENAI_GPT_5_6_SOL: Final[BedrockModel]
    OPENAI_GPT_5_6_TERRA: Final[BedrockModel]
    OPENAI_GPT_6_1_SOL: Final[BedrockModel]
    OPENAI_GPT_6_1_TERRA: Final[BedrockModel]
    OPENAI_GPT_6_2_ASTRA: Final[BedrockModel]
    OPENAI_GPT_6_2_SOL: Final[BedrockModel]
    OPENAI_GPT_6_3_ASTRA: Final[BedrockModel]
    OPENAI_GPT_6_ASTRA: Final[BedrockModel]
    OPENAI_GPT_6_LUNA: Final[BedrockModel]
    OPENAI_GPT_6_SOL: Final[BedrockModel]
    OPENAI_GPT_OSS_120B: Final[BedrockModel]
    OPENAI_GPT_OSS_20B: Final[BedrockModel]
    OPENAI_GPT_OSS_SAFEGUARD_120B: Final[BedrockModel]
    OPENAI_GPT_OSS_SAFEGUARD_20B: Final[BedrockModel]
    QWEN_QWEN3_235B_A22B_2507: Final[BedrockModel]
    QWEN_QWEN3_32B: Final[BedrockModel]
    QWEN_QWEN3_CODER_NEXT: Final[BedrockModel]
    QWEN_QWEN3_NEXT_80B_A3B: Final[BedrockModel]
    QWEN_QWEN3_VL_235B_A22B: Final[BedrockModel]
    TWELVELABS_PEGASUS_1_5: Final[BedrockModel]
    WRITER_PALMYRA_VISION_7B: Final[BedrockModel]
    XAI_GROK_4_6: Final[BedrockModel]
    XAI_GROK_4_7: Final[BedrockModel]
    ZAI_GLM_5_3: Final[BedrockModel]
    ZAI_GLM_5_4: Final[BedrockModel]
    ANTHROPIC_CLAUDE_OPUS_4_1_20250805: Final[BedrockModel]  # deprecated: Model 'anthropic.claude-opus-4-1-20250805-v1:0' has LEGACY status
    ANTHROPIC_CLAUDE_OPUS_4_5_20251101: Final[BedrockModel]  # deprecated: Model 'anthropic.claude-opus-4-5-20251101-v1:0' has LEGACY status
    ANTHROPIC_CLAUDE_SONNET_4_5_20250929: Final[BedrockModel]  # deprecated: Model 'anthropic.claude-sonnet-4-5-20250929-v1:0' has LEGACY status
    DEEPSEEK_R1: Final[BedrockModel]  # deprecated: Model 'deepseek.r1-v1:0' has LEGACY status
    DEEPSEEK_V3: Final[BedrockModel]  # deprecated: Model 'deepseek.v3-v1:0' has LEGACY status
    GOOGLE_GEMMA_3_12B_IT: Final[BedrockModel]  # deprecated: Model 'google.gemma-3-12b-it' has LEGACY status
    GOOGLE_GEMMA_3_27B_IT: Final[BedrockModel]  # deprecated: Model 'google.gemma-3-27b-it' has LEGACY status
    GOOGLE_GEMMA_3_4B_IT: Final[BedrockModel]  # deprecated: Model 'google.gemma-3-4b-it' has LEGACY status
    META_LLAMA3_1_70B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama3-1-70b-instruct-v1:0' has LEGACY status
    META_LLAMA3_1_8B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama3-1-8b-instruct-v1:0' has LEGACY status
    META_LLAMA3_3_70B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama3-3-70b-instruct-v1:0' has LEGACY status
    META_LLAMA3_70B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama3-70b-instruct-v1:0' has LEGACY status
    META_LLAMA3_8B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama3-8b-instruct-v1:0' has LEGACY status
    META_LLAMA4_MAVERICK_17B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama4-maverick-17b-instruct-v1:0' has LEGACY status
    META_LLAMA4_SCOUT_17B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'meta.llama4-scout-17b-instruct-v1:0' has LEGACY status
    MINIMAX_MINIMAX_M2: Final[BedrockModel]  # deprecated: Model 'minimax.minimax-m2' has LEGACY status
    MINIMAX_MINIMAX_M2_1: Final[BedrockModel]  # deprecated: Model 'minimax.minimax-m2.1' has LEGACY status
    MISTRAL_DEVSTRAL_2_123B: Final[BedrockModel]  # deprecated: Model 'mistral.devstral-2-123b' has LEGACY status
    MISTRAL_MINISTRAL_3_14B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.ministral-3-14b-instruct' has LEGACY status
    MISTRAL_MINISTRAL_3_3B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.ministral-3-3b-instruct' has LEGACY status
    MISTRAL_MINISTRAL_3_8B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.ministral-3-8b-instruct' has LEGACY status
    MISTRAL_MISTRAL_7B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.mistral-7b-instruct-v0:2' has LEGACY status
    MISTRAL_MIXTRAL_8X7B_INSTRUCT: Final[BedrockModel]  # deprecated: Model 'mistral.mixtral-8x7b-instruct-v0:1' has LEGACY status
    MISTRAL_VOXTRAL_MINI_3B_2507: Final[BedrockModel]  # deprecated: Model 'mistral.voxtral-mini-3b-2507' has LEGACY status
    MISTRAL_VOXTRAL_SMALL_24B_2507: Final[BedrockModel]  # deprecated: Model 'mistral.voxtral-small-24b-2507' has LEGACY status
    MOONSHOTAI_KIMI_K2_5: Final[BedrockModel]  # deprecated: Model 'moonshotai.kimi-k2.5' has LEGACY status
    MOONSHOT_KIMI_K2_THINKING: Final[BedrockModel]  # deprecated: Model 'moonshot.kimi-k2-thinking' has LEGACY status
    NVIDIA_NEMOTRON_NANO_12B: Final[BedrockModel]  # deprecated: Model 'nvidia.nemotron-nano-12b-v2' has LEGACY status
    NVIDIA_NEMOTRON_NANO_9B: Final[BedrockModel]  # deprecated: Model 'nvidia.nemotron-nano-9b-v2' has LEGACY status
    QWEN_QWEN3_CODER_30B_A3B: Final[BedrockModel]  # deprecated: Model 'qwen.qwen3-coder-30b-a3b-v1:0' has LEGACY status
    QWEN_QWEN3_CODER_480B_A35B: Final[BedrockModel]  # deprecated: Model 'qwen.qwen3-coder-480b-a35b-v1:0' has LEGACY status
    STABILITY_SD3_5_LARGE: Final[BedrockModel]  # deprecated: Model 'stability.sd3-5-large-v1:0' has LEGACY status
    STABILITY_STABLE_CONSERVATIVE_UPSCALE: Final[BedrockModel]  # deprecated: Model 'stability.stable-conservative-upscale-v1:0' has LEGACY status
    STABILITY_STABLE_CREATIVE_UPSCALE: Final[BedrockModel]  # deprecated: Model 'stability.stable-creative-upscale-v1:0' has LEGACY status
    STABILITY_STABLE_FAST_UPSCALE: Final[BedrockModel]  # deprecated: Model 'stability.stable-fast-upscale-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_CONTROL_SKETCH: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-control-sketch-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_CONTROL_STRUCTURE: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-control-structure-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_CORE: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-core-v1:1' has LEGACY status
    STABILITY_STABLE_IMAGE_ERASE_OBJECT: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-erase-object-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_INPAINT: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-inpaint-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_REMOVE_BACKGROUND: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-remove-background-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_SEARCH_RECOLOR: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-search-recolor-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_SEARCH_REPLACE: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-search-replace-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_STYLE_GUIDE: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-style-guide-v1:0' has LEGACY status
    STABILITY_STABLE_IMAGE_ULTRA: Final[BedrockModel]  # deprecated: Model 'stability.stable-image-ultra-v1:1' has LEGACY status
    STABILITY_STABLE_OUTPAINT: Final[BedrockModel]  # deprecated: Model 'stability.stable-outpaint-v1:0' has LEGACY status
    STABILITY_STABLE_STYLE_TRANSFER: Final[BedrockModel]  # deprecated: Model 'stability.stable-style-transfer-v1:0' has LEGACY status
    TWELVELABS_MARENGO_EMBED_3_0: Final[BedrockModel]  # deprecated: Model 'twelvelabs.marengo-embed-3-0-v1:0' has LEGACY status
    TWELVELABS_PEGASUS_1_2: Final[BedrockModel]  # deprecated: Model 'twelvelabs.pegasus-1-2-v1:0' has LEGACY status
    WRITER_PALMYRA_X4: Final[BedrockModel]  # deprecated: Model 'writer.palmyra-x4-v1:0' has LEGACY status
    WRITER_PALMYRA_X5: Final[BedrockModel]  # deprecated: Model 'writer.palmyra-x5-v1:0' has LEGACY status
    ZAI_GLM_4_7: Final[BedrockModel]  # deprecated: Model 'zai.glm-4.7' has LEGACY status
    ZAI_GLM_4_7_FLASH: Final[BedrockModel]  # deprecated: Model 'zai.glm-4.7-flash' has LEGACY status
    ZAI_GLM_5: Final[BedrockModel]  # deprecated: Model 'zai.glm-5' has LEGACY status
