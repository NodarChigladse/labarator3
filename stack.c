#include "stack.h"
#include <stdlib.h>
#include <stdio.h>

void Push(Elem **Top, int val) {
    Elem *p = (Elem*)malloc(sizeof(Elem));

    if (p == NULL) {
        return;
    }

    p->link = *Top;
    p->inf = val;
    *Top = p;
}

int Pop(Elem **Top, int *val) {
    if(*Top == NULL) {
        return 0;
    }


    

    Elem *p = *Top;
    *val = p->inf;
    *Top = p->link;

    free(p);

    return 1;
}
