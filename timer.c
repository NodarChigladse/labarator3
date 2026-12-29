#include <windows.h>
#include "timer.h"

double StartTimer() {
    LARGE_INTEGER time;

    QueryPerformanceCounter(&time);

    return (double)time.QuadPart;
}

double StopTimer(double start) {
    LARGE_INTEGER time, frequency;

    QueryPerformanceCounter(&time);
    QueryPerformanceFrequency(&frequency);

    return (time.QuadPart - start) * 1000000.0 / frequency.QuadPart;
}