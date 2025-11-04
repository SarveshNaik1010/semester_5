import java.io.*;
import java.util.*;

public class Analyzer {
    // Simple keyword list
    static final Set<String> keywords = new HashSet<>(Arrays.asList(
        "int", "float", "char", "if", "else", "while", "for", "return", "void", "double"
    ));

    // Simple operator list
    static final Set<String> operators = new HashSet<>(Arrays.asList(
        "+", "-", "*", "/", "=", "==", "!=", "<", ">", "<=", ">=", "++", "--"
    ));

    public static void main(String[] args) {
        try {
            BufferedReader reader = new BufferedReader(new FileReader("c_program.txt"));
            String line;
            int lineNumber = 1;

            while ((line = reader.readLine()) != null) {
                System.out.println("Line " + lineNumber++ + ": " + line);

                // Split tokens using regex to separate words, numbers, symbols
                String[] tokens = line.split("[\\s\\(\\)\\{\\};,]+");

                for (String token : tokens) {
                    if (token.isEmpty()) continue;

                    if (keywords.contains(token)) {
                        System.out.println("  Keyword: " + token);
                    } else if (token.matches("[0-9]+")) {
                        System.out.println("  Number: " + token);
                    } else if (operators.contains(token)) {
                        System.out.println("  Operator: " + token);
                    } else {
                        System.out.println("  Identifier: " + token);
                    }
                }
            }

            reader.close();
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}
