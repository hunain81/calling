"""ZEN Intelligence subclass of pipecat's Gemini Live Vertex AI LLM service.

Diamond inheritance: combines the ZEN Intelligence engine-integration overrides from
:class:`ZenGeminiLiveLLMService` with the Vertex-specific tweaks from
upstream's :class:`GeminiLiveVertexLLMService` (no history config,
``NON_BLOCKING`` tools disabled, service-account credentials).

MRO::

    ZenGeminiLiveVertexLLMService
      -> ZenGeminiLiveLLMService
      -> GeminiLiveVertexLLMService
      -> GeminiLiveLLMService
      -> LLMService
      -> ...
"""

from api.services.pipecat.realtime.gemini_live import ZenGeminiLiveLLMService
from pipecat.services.google.gemini_live.vertex.llm import (
    GeminiLiveVertexLLMService,
)


class ZenGeminiLiveVertexLLMService(
    ZenGeminiLiveLLMService,
    GeminiLiveVertexLLMService,
):
    """Vertex AI variant of Gemini Live with ZEN Intelligence integration quirks."""

    pass


# Guard against MRO regressions: a future refactor that flips inheritance
# order or breaks the diamond would silently bypass the ZEN Intelligence overrides.
_mro = ZenGeminiLiveVertexLLMService.__mro__
assert _mro[1] is ZenGeminiLiveLLMService, (
    f"Expected ZenGeminiLiveLLMService at MRO[1], got {_mro[1]}"
)
assert _mro[2] is GeminiLiveVertexLLMService, (
    f"Expected GeminiLiveVertexLLMService at MRO[2], got {_mro[2]}"
)
del _mro
