
public class Nested {
    
    enum ERROR {
        JSON_CANT_BE_ENCRYPTED,
        STRING_CANT_BE_DECRYPTED,
        JSON_MAPPER_FAILED,
        STRING_TO_JSON_FAILED
    }

    public static void main(String[] args) {
        // Aquí puedes probar el uso del enum
        try {}
        catch (ERROR err) {
            System.out.println("Error: " + err);
        }
    }
}