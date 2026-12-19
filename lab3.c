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

void Split(Elem *source, Elem **front, Elem **back) {
    Elem *middle = source;
    Elem *current = source->link;

    while (current != NULL) {
        current = current->link;

        if (current != NULL) {
            middle = middle->link;
            current = current->link;
        }
    }

    *front = source;
    *back = middle->link;
    middle->link = NULL;
}

Elem *Merge(Elem *first, Elem *second) {
    Elem temporary;
    Elem *last = &temporary;

    temporary.link = NULL;

    while (first != NULL && second != NULL) {
        if (first->inf <= second->inf) {
            last->link = first;
            first = first->link;
        } else {
            last->link = second;
            second = second->link;
        }

        last = last->link;
    }

    if (first != NULL) {
        last->link = first;
    } else {
        last->link = second;
    }

    return temporary.link;
}

Elem *MergeSort(Elem *head) {
    if (head == NULL || head->link == NULL) {
        return head;
    }

    if (head->link->link == NULL) {
        if (head->inf <= head->link->inf) {
            return head;
        }

        Elem *second = head->link;
        second->link = head;
        head->link = NULL;

        return second;
    }

    Elem *firstPart;
    Elem *secondPart;

    Split(head, &firstPart, &secondPart);

    firstPart = MergeSort(firstPart);
    secondPart = MergeSort(secondPart);

    return Merge(firstPart, secondPart);
}

void SortMerge(Elem **Top) {
    if (Top == NULL) {
        return;
    }

    *Top = MergeSort(*Top);
}