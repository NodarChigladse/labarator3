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

char Print(Elem *Top) {
    Elem *p = Top;

    while (p != NULL) {
        printf("%d ", p->inf);
        p = p->link;
    }

    printf("\n");
}

///принт лучше токок в мейне типо принтом зздесь возврашать чисто и в принте лучше возравшать строку и тпио так улчше 
//еще в  в сортировке нельяз бегать по линкам можно поуклчать следушее только pop и так далее .
