
import java.io.*;
import java.sql.*;
import java.util.*;

public class JavaKnownIssues {

    // Issue 1: Hardcoded credentials
    private static final String DB_PASSWORD = "test_password_123";

    // Issue 2: SQL Injection
    public static void getUser(Connection conn, String username)
            throws SQLException {

        String query = "SELECT * FROM users WHERE username = '"
                + username + "'";

        Statement stmt = conn.createStatement();
        ResultSet rs = stmt.executeQuery(query);
    }

    // Issue 3: Resource leak
    public static void readFile(String filename) throws IOException {

        FileReader reader = new FileReader(filename);

        int character;
        while ((character = reader.read()) != -1) {
            System.out.print((char) character);
        }

        // Missing reader.close()
    }

    // Issue 4: Null pointer dereference
    public static void printLength(String value) {

        System.out.println(value.length());
    }

    // Issue 5: Weak cryptographic algorithm
    public static void hashPassword(String password)
            throws Exception {

        java.security.MessageDigest md =
                java.security.MessageDigest.getInstance("MD5");

        byte[] hash = md.digest(password.getBytes());
        System.out.println(Arrays.toString(hash));
    }

    // Issue 6: Empty catch block
    public static void divide(int a, int b) {

        try {
            System.out.println(a / b);
        } catch (ArithmeticException e) {
        }
    }

    // Issue 7: Insecure random number generation
    public static int generateOTP() {

        Random random = new Random();
        return 100000 + random.nextInt(900000);
    }

    public static void main(String[] args) {

        System.out.println("Java Security Testing Fixture");
    }
}
