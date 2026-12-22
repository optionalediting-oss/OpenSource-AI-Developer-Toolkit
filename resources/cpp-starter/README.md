# C++20 CMake starter

Requirements: CMake 3.20+ and a C++20 compiler.

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
```

Run `build/starter_app` (Windows multi-config generators may place it under `build/Release`). This is a minimal project skeleton; add tests, dependency management, and platform packaging as your project grows.
