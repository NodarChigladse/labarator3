#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
#include "stack.h"
#include "sort.h"

int ReadChoice() {
    char buf[64];
    int c;

    if (fgets(buf, sizeof(buf), stdin) == NULL) {
        return -1;
    }

    if (strchr(buf, '\n') == NULL) {
        while ((c = getchar()) != '\n' && c != EOF) {
        }
        return -1;
    }

    if (buf[1] != '\n' || buf[0] < '0' || buf[0] > '2') {
        return -1;
    }

    return buf[0] - '0';
}


int ReadSequence(FILE *stream, Elem **Top) {
    Elem *temp = NULL;
    int ch, sign, val, count = 0;
    unsigned long long number, limit;

    while (1) {
        ch = fgetc(stream);

        while (ch == ' ' || ch == '\t' || ch == '\r') {
            ch = fgetc(stream);
        }

        if (ch == '\n' || ch == EOF) {
            break;
        }

        sign = 1;

        if (ch == '-') {
            sign = -1;
            ch = fgetc(stream);
        } else if (ch == '+') {
            ch = fgetc(stream);
        }

        if (ch < '0' || ch > '9') {
            while (ch != '\n' && ch != EOF) {
                ch = fgetc(stream);
            }

            while (Pop(&temp, &val) == 1) {
            }

            return 0;
        }

        if (sign == -1) {
            limit = (unsigned long long)INT_MAX + 1;
        } else {
            limit = INT_MAX;
        }

        number = 0;

        while (ch >= '0' && ch <= '9') {
            if (number > (limit - (ch - '0')) / 10) {
                while (ch != '\n' && ch != EOF) {
                    ch = fgetc(stream);
                }

                while (Pop(&temp, &val) == 1) {
                }

                return 0;
            }

            number = number * 10 + (ch - '0');
            ch = fgetc(stream);
        }

        if (ch != ' ' && ch != '\t' && ch != '\r' &&
            ch != '\n' && ch != EOF) {
            while (ch != '\n' && ch != EOF) {
                ch = fgetc(stream);
            }

            while (Pop(&temp, &val) == 1) {
            }

            return 0;
        }

        if (sign == -1) {
            if (number == (unsigned long long)INT_MAX + 1) {
                val = INT_MIN;
            } else {
                val = -(int)number;
            }
        } else {
            val = (int)number;
        }

        Push(&temp, val);
        count++;

        if (ch == '\n' || ch == EOF) {
            break;
        }
    }

    if (count == 0) {
        return 0;
    }

    while (Pop(&temp, &val) == 1) {
        Push(Top, val);
    }

    return 1;
}

char *StackToString(Elem *Top) {
    Elem *p = Top;
    int length = 1;
    int pos = 0;
    int size;
    char *str;

    while (p != NULL) {
        size = snprintf(NULL, 0, "%d", p->inf);

        if (size < 0) {
            return NULL;
        }

        length += size + 1;
        p = p->link;
    }

    str = (char *)malloc(length);

    if (str == NULL) {
        return NULL;
    }

    p = Top;

    while (p != NULL) {
        if (pos > 0) {
            str[pos++] = ' ';
        }

        pos += sprintf(str + pos, "%d", p->inf);
        p = p->link;
    }

    str[pos] = '\0';

    return str;
}

void ShowSavedFile(char *filename) {
    FILE *file;
    int ch;

    file = fopen(filename, "r");

    if (file == NULL) {
        printf("Не удалось открыть файл %s\n", filename);
        return;
    }

    while ((ch = fgetc(file)) != EOF) {
        putchar(ch);
    }

    if (ferror(file)) {
        printf("\nОшибка при чтении файла.\n");
    }

    fclose(file);
}

int main(int argc, char *argv[]) {
    Elem *Top = NULL;
    int choice, val;
    char *original;
    char *sorted;
    FILE *file;

    if (argc == 3 && strcmp(argv[1], "--file") == 0) {
        ShowSavedFile(argv[2]);
        return 0;
    }

    if (argc != 1) {
        printf("Использование: program или program --file имя_файла\n");
        return 1;
    }

    while (1) {
        printf("\nВыберите сортировку:\n");
        printf("1 - Сортировка вставками\n");
        printf("2 - Сортировка слиянием\n");
        printf("0 - Выход\n");
        printf("Ваш выбор: ");
        fflush(stdout);

        choice = ReadChoice();

        if (choice == -1) {
            printf("Неверный ввод.\n");
            continue;
        }

        if (choice == 0) {
            break;
        }

        printf("Введите последовательность целых чисел через пробел:\n");

        if (ReadSequence(stdin, &Top) == 0) {
            printf("Ошибка ввода последовательности.\n");
            continue;
        }

        original = StackToString(Top);

        if (original == NULL) {
            printf("Ошибка выделения памяти.\n");

            while (Pop(&Top, &val) == 1) {
            }

            continue;
        }

        if (choice == 1) {
            SortInsertion(&Top);
        } else {
            MergeSort(&Top);
        }

        sorted = StackToString(Top);

        if (sorted == NULL) {
            printf("Ошибка выделения памяти.\n");

            free(original);

            while (Pop(&Top, &val) == 1) {
            }

            continue;
        }

        printf("\nИсходный ряд: %s\n", original);
        printf("Отсортированный ряд: %s\n", sorted);

        file = fopen("result.txt", "w");

        if (file == NULL) {
            printf("Не удалось создать файл result.txt\n");
        } else {
            fprintf(file, "Исходный ряд:\n%s\n", original);
            fprintf(file, "Отсортированный ряд:\n%s\n", sorted);

            if (fclose(file) != 0) {
                printf("Ошибка при закрытии файла.\n");
            } else {
                printf("Результат сохранен в result.txt\n");
            }
        }

        free(original);
        free(sorted);

        while (Pop(&Top, &val) == 1) {
        }
    }

    return 0;
}
