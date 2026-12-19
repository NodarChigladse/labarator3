#ifndef LAB3_H
#define LAB3_H



typedef struct elem {
    int inf;
    struct elem *link;
} Elem;

void Push(Elem **Top, int val);
int Pop(Elem **Top, int *val);
void Print(Elem *Top);
void SortInsertion(Elem **Top);
void SortMerge(Elem **Top);

#endif 