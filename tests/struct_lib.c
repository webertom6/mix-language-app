#include <stdio.h>

typedef struct {
    int id;
    float x;
    float y;
} Player;

// function to "move" the player
void move_player(Player* p, float dx, float dy) {
    p->x += dx;
    p->y += dy;
    printf("C Engine: Player %d moved to (%.2f, %.2f)\n", p->id, p->x, p->y);
}