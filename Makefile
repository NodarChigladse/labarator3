.PHONY: all run

all: lab3.exe
lab3.exe: main.o stack.o sort.o timer.o
	gcc main.o stack.o sort.o timer.o -o lab3.exe
main.o: main.c stack.h sort.h
	gcc -c main.c -o main.o
stack.o: stack.c stack.h
	gcc -c stack.c -o stack.o
sort.o: sort.c sort.h stack.h
	gcc -c sort.c -o sort.o
timer.o: timer.c timer.h
	gcc -c timer.c
run: lab3.exe
	./lab3.exe	

