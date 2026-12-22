#include <iostream>
#include <string_view>

int main(int argc, char** argv) {
    const std::string_view name = argc > 1 ? argv[1] : "developer";
    std::cout << "Hello, " << name << "! C++20 starter is running.\n";
    return 0;
}
