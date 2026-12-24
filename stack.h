#ifndef STACK_H
#define STACK_H

typedef struct elem {
    int inf;
    struct elem *link;
} Elem;

void Push(Elem **Top, int val);
int Pop(Elem **Top, int *val);
char Print(Elem *Top);

#endif