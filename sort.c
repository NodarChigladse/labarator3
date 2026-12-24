#include "sort.h"

void SortInsertion(Elem **Top) {
    Elem *sorted = NULL;
    int current, val, count;

    while (Pop(Top, &current) == 1) {
        count = 0;

        while (Pop(&sorted, &val) == 1) {
            if (val < current) {
                Push(Top, val);
                count++;
            } else {
                Push(&sorted, val);
                break;
            }
        }

        Push(&sorted, current);

        while (count > 0) {
            Pop(Top, &val);
            Push(&sorted, val);
            count--;
        }
    }

    *Top = sorted;
}