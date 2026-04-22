import java.sql.*;

import java.util.Scanner;

public class Main {

    static final String URL = "jdbc:mysql://localhost:3306/student_db";

    static final String USER = "root";

    static final String PASSWORD = "1234";

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        while (true) {

            System.out.println("\n1-Қосу  2-Көру  3-Жаңарту  4-Өшіру  0-Шығу");

            int c = sc.nextInt();

            sc.nextLine();

            try (Connection conn = DriverManager.getConnection(URL, USER, PASSWORD)) {

                if (c == 1) {

                    System.out.print("Аты: ");

                    String name = sc.nextLine();

                    System.out.print("Жасы: ");

                    int age = sc.nextInt();

                    sc.nextLine();

                    System.out.print("Email: ");

                    String email = sc.nextLine();

                    PreparedStatement ps = conn.prepareStatement(

                        "INSERT INTO students(name,age,email) VALUES(?,?,?)");

                    ps.setString(1, name);

                    ps.setInt(2, age);

                    ps.setString(3, email);

                    ps.executeUpdate();

                    System.out.println("Қосылды");

                } else if (c == 2) {

                    ResultSet rs = conn.createStatement()

                        .executeQuery("SELECT * FROM students");

                    while (rs.next()) {

                        System.out.println(

                            rs.getInt("id")+" | "+

                            rs.getString("name")+" | "+

                            rs.getInt("age")+" | "+

                            rs.getString("email"));

                    }

                } else if (c == 3) {

                    System.out.print("ID: ");

                    int id = sc.nextInt(); sc.nextLine();

                    System.out.print("Жаңа аты: ");

                    String name = sc.nextLine();

                    System.out.print("Жаңа жасы: ");

                    int age = sc.nextInt(); sc.nextLine();

                    System.out.print("Жаңа email: ");

                    String email = sc.nextLine();

                    PreparedStatement ps = conn.prepareStatement(

                        "UPDATE students SET name=?,age=?,email=? WHERE id=?");

                    ps.setString(1, name);

                    ps.setInt(2, age);

                    ps.setString(3, email);

                    ps.setInt(4, id);

                    ps.executeUpdate();

                    System.out.println("Жаңартылды");

                } else if (c == 4) {

                    System.out.print("ID: ");

                    int id = sc.nextInt();

                    Prepared
