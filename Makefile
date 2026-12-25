.PHONY: all run clean

all: lab3.exe
lab3.exe: main.o stack.o sort.o
	gcc main.o stack.o sort.o -o lab3.exe
main.o: main.c stack.h sort.h
	gcc -c main.c -o main.o
stack.o: stack.c stack.h
	gcc -c stack.c -o stack.o
sort.o: sort.c sort.h stack.h
	gcc -c sort.c -o sort.o
run: lab3.exe
	./lab3.exe
clean:
	rm -f main.o stack.o sort.o lab3.exe