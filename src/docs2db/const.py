DATABASE_SCHEMA_VERSION = "1.0.0"  # Codex database schema version
CHUNKING_SCHEMA_VERSION = "1.0"  # Increment when chunking metadata schema changes
EMBEDDING_SCHEMA_VERSION = "1.0"  # Increment when embedding metadata schema changes

# IMPORTANT: The tokenizer_model should match your embedding model to ensure
# token counts align properly between chunking and embedding phases.
# Default: sentence-transformers/all-MiniLM-L6-v2 (matches embedding default)
CHUNKING_CONFIG = {
    "max_tokens": 512,
    "merge_peers": True,
    "chunker_class": "HybridChunker",
    "tokenizer_model": "sentence-transformers/all-MiniLM-L6-v2",  # Default tokenizer
}
