package main;

import lombok.extern.slf4j.Slf4j;

public class ClassExample {
    public static final ClassExample INSTANCE = new ClassExample();

    public void Test(String[] args) {
        try {
        } catch (Exception err) {
            System.err.println("Error: " + err.getMessage());
            err.printStackTrace();
        } finally {
            System.out.println("Test completed.");
        }
    }
}
