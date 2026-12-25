#include "sort.h"
#include <stddef.h>

void SortInsertion(Elem **Top) {
    Elem *sorted = NULL ;
    int val, current, count;

    while(Pop(Top, &current) == 1) {
        count = 0;
        while(Pop(&sorted, &val) == 1) {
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
    *Top = sorted ;
}

void MergeStacks(Elem **Top, Elem **Left, Elem **Right) {
    Elem *temp = NULL;
    int l_val, r_val;
    int has_l = (Pop(Left, &l_val) == 1);
    int has_r = (Pop(Right, &r_val) == 1);

    while (has_l && has_r) {
        if (l_val <= r_val) {
            Push(&temp, l_val);
            has_l = (Pop(Left, &l_val) == 1);
        } else {
            Push(&temp, r_val);
            has_r = (Pop(Right, &r_val) == 1);
        }
    }

    while (has_l) {
        Push(&temp, l_val);
        has_l = (Pop(Left, &l_val) == 1);
    }

    while (has_r) {
        Push(&temp, r_val);
        has_r = (Pop(Right, &r_val) == 1);
    }

    while (Pop(&temp, &l_val) == 1) {
        Push(Top, l_val);
    }
}


void MergeSort(Elem **Top) {
    Elem *Left = NULL;
    Elem *Right = NULL;
    int val;
    int flag = 1;

    if ((*Top)->link == NULL) {
        return;
    }

    while (Pop(Top, &val) == 1) {
        if (flag) {
            Push(&Left, val);
            flag = 0;
        } else {
            Push(&Right, val);
            flag = 1;
        }
    }

    MergeSort(&Left);
    MergeSort(&Right);

    MergeStacks(Top, &Left, &Right);
}