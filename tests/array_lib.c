#include <stdio.h>

void double_array(int* arr, int size) {
    for (int i = 0; i < size; i++) {
        // accessing memory via pointer arithmetic or index
        arr[i] = arr[i] * 2;
        printf("Element %d doubled to %d\n", i, arr[i]);
    }
}