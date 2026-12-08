#include <stdint.h>
#include <errno.h>

#if defined(STM32F373xC)
/* Minimale Syscall-Stubs, damit newlib ohne libnosys linkt.
 * main.c liefert bereits _write und _close selbst. */

extern uint32_t _end;      /* Ende .bss, aus dem Linkerskript */
extern uint32_t _estack;   /* Ende RAM */

static uint8_t *heapEnd = 0;

void *_sbrk(int incr)
{
    if (heapEnd == 0) {
        heapEnd = (uint8_t *) &_end;
    }
    uint8_t *prev = heapEnd;
    uint8_t *next = heapEnd + incr;
    if (next > (uint8_t *) ((uint32_t) &_estack - 0x400)) {
        errno = ENOMEM;
        return (void *) -1;
    }
    heapEnd = next;
    return prev;
}

void _exit(int code)
{
    (void) code;
    while (1) {
        ;
    }
}
#endif
