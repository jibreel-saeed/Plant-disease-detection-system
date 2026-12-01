---
title: Plant Disease Detection API
emoji: 🌿
colorFrom: green
colorTo: blue
sdk: docker
pinned: false
---

# Plant Disease Detection API

Deep learning-based API for detecting plant leaf diseases using MobileNetV2.

Features:
- 15 disease classes (Pepper, Potato, Tomato)
- MobileNetV2 with transfer learning
- 96.46% validation accuracy

API Endpoint:
- POST /api/predict — upload leaf image, get prediction
- GET /api/health — check status