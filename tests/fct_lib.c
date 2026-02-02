#include <stdio.h>

// this function will be exported to our DLL
void hello_from_c(int lucky_number) {
    printf("Hello from C! Your lucky number is: %d\n", lucky_number);
}

int add_numbers(int a, int b) {
    return a + b;
}