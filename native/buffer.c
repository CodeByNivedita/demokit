/* FIXTURE: deliberate C defects. */
#include <stddef.h>

int ratio(int total) {
    /* BUG (NUM001): literal zero divisor. */
    return total / 0;
}

int pick(int *value, int fallback) {
    /* BUG (COND001): assignment inside the condition. */
    if (*value = fallback) {
        return *value;
    }
    return 0;
}
