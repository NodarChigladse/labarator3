#include "LAB3_H"
#include <stdlib.h>

void Push(Elem **Top, int val) {
    Elem *p = (Elem*)malloc(sizeof(Elem));

    if (p == NULL) {
        return;
    }

    p->link = *Top;
    p->inf = val;
    *Top = p;
}

void Pop(Elem **Top, int *val) {
    if(*Top == NULL) {
        return 0;
    }

    Elem *p = *Top;
    *val = p->inf;
    *Top = p->link;

    free(p);

    return 1;
}

void Print(Elem *Top) {
    Elem *p = Top;

    while (p != NULL) {
        printf("%d ", p->inf);
        p = p->link;
    }

    printf("\n");
}

void SortInsertion(Elem **Top) {
    Elem *sorted = NULL;
    Elem *p;
    Elem *next;
    Elem *q;

    p = *Top;

    while (p != NULL) {
        next = p->link;

        if (sorted == NULL || p->inf < sorted->inf) {
            p->link = sorted;
            sorted = p;
        } else {
            q = sorted;

            while (q->link != NULL && q->link->inf <= p->inf) {
                q = q->link;
            }

            p->link = q->link;
            q->link = p;
        }

        p = next;
    }

    *Top = sorted;
}