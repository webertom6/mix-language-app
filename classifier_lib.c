#include <stdio.h>
#include <stdlib.h>
#include <time.h>

// We expect a flattened array of 784 integers (28 * 28)
int classify_digit(int* grid, int rows, int cols) {
    printf("\n--- C Backend: Received Image ---\n");
    
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < cols; j++) {
            // Print '#' for drawn pixels, '.' for empty
            printf(grid[i * cols + j] > 0 ? "#" : ".");
        }
        printf("\n");
    }

    // Seed for "random" classification for now
    srand(time(NULL));
    int prediction = rand() % 10;
    
    printf("C Backend: Predicting digit... Result: %d\n", prediction);
    return prediction;
}