// FIXTURE: deliberate Java defects.
public class Account {
    public boolean matches(String name) {
        // BUG (JAVA001): == compares references, not contents.
        return name == "admin";
    }

    public int share(int total) {
        // BUG (NUM001): literal zero divisor.
        return total / 0;
    }
}
