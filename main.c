#include "stack.h"
#include "sort.h"

int main(void) {
    Elem *Top = NULL;
    int val;

    Push(&Top, 7);
    Push(&Top, 3);
    Push(&Top, 9);
    Push(&Top, 2);
    Push(&Top, 5);

    Print(Top);

    MergeSort(&Top);

    Print(Top);

    while (Pop(&Top, &val) == 1) {
    }

    return 0;
}