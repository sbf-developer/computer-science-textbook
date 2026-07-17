#include <stdio.h>

int main(void) {
    int value = 42;
    int *address = &value;

    printf("value=%d\n", value);
    printf("same value through pointer=%d\n", *address);
    return 0;
}
