#include <iostream>
#include <vector>
#include <cmath>

int main() {
    std::vector<int> primes;
    int n = 0;
    while (primes.size() <= 10000) {
        bool is_prime = true;
        for (int i = 2; i <= std::sqrt(n); ++i) {
            if (n % i == 0) {
                is_prime = false;
                break;
            }
        }
        if (is_prime && n > 1) {
            primes.push_back(n);
        }
        ++n;

        
    }
    std::cout << primes.size() << " ";
    std::cout << primes.back() << " ";
    


}