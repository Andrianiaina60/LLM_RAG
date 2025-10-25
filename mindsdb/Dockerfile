# FROM mindsdb/mindsdb:v24.12.2.0
# FROM mindsdb/mindsdb:v24.9.3.0
FROM mindsdb/mindsdb:latest

# Installer pymilvus compatible avec Milvus 2.6
# RUN pip install --no-cache-dir --upgrade pymilvus==2.6.*
RUN pip install --no-cache-dir --upgrade pymilvus

# ========================================
# Dépendances pour Embeddings (Hugging Face)
# ========================================
# RUN pip install --no-cache-dir \
#     transformers>=4.35.0 \
#     torch>=2.0.0 \
#     sentence-transformers>=2.2.0 \
#     accelerate>=0.25.0
RUN pip install --no-cache-dir \
    transformers \
    torch \
    sentence-transformers \
    accelerate \
    evaluate \
    datasets \
    tokenizers

# ========================================
# Vérifications
# ========================================
RUN python -c 'import pymilvus; print("✓ PyMilvus:", pymilvus.__version__)'
RUN python -c 'import transformers; print("✓ Transformers:", transformers.__version__)'
RUN python -c 'import torch; print("✓ PyTorch:", torch.__version__)'
RUN python -c 'from sentence_transformers import SentenceTransformer; print("✓ Sentence Transformers OK")'