package main;

public enum EnumExample {
    INSTANCE;

    public void Test(String[] args) {
        try {
        } catch (Exception error) {
            error.printStackTrace();
            System.err.println("Error: " + error.getMessage());

        } finally {
            System.out.println("Test completed.");
        }
    }
}
