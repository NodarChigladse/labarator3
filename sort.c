#include "sort.h"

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