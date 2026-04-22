import java.io.*;
import java.net.*;
import java.sql.*;

public class ServidorJavaLAB3 {

    public static void main(String[] args) {
        int puerto = 5005;

        try (ServerSocket serverSocket = new ServerSocket(puerto)) {
            System.out.println("Servidor Java escuchando en el puerto " + puerto);

            while (true) {
                try (Socket clientSocket = serverSocket.accept();
                     BufferedReader in = new BufferedReader(
                             new InputStreamReader(clientSocket.getInputStream()));
                     PrintWriter out = new PrintWriter(
                             clientSocket.getOutputStream(), true)) {

                    String peticion = in.readLine();
                    System.out.println("Petición recibida: " + peticion);

                    String respuesta = procesarOperacion(peticion);
                    out.println(respuesta);
                }
            }

        } catch (IOException e) {
            e.printStackTrace();
        }
    }

    private static String procesarOperacion(String peticion) {

        String[] partes = peticion.split("\\|");
        String operacion = partes[0];

        String url = "jdbc:mysql://localhost:3306/neptuno";
        String user = "root";
        String pass = "admin";

        try (Connection conn = DriverManager.getConnection(url, user, pass)) {

            // -------- CONSULTA PEDIDOS --------
            if (operacion.equals("CONSULTA")) {

                if (partes.length < 2) {
                    return "Datos incompletos para consulta.";
                }

                CallableStatement cs =
                        conn.prepareCall("{call consultapedidos(?)}");

                cs.setString(1, partes[1]);
                ResultSet rs = cs.executeQuery();

                StringBuilder sb = new StringBuilder();

                while (rs.next()) {
                    sb.append("Pedido ID: ")
                      .append(rs.getInt(1))
                      .append(", Fecha: ")
                      .append(rs.getString(2))
                      .append(", Cargo: ")
                      .append(rs.getDouble(3))
                      .append("\n");
                }

                return sb.length() > 0
                        ? sb.toString()
                        : "No se encontraron pedidos.";
            }

            // -------- REGISTRAR PRODUCTO --------
            else if (operacion.equals("REGISTRO_PROD")) {

                if (partes.length < 3) {
                    return "Datos incompletos para registrar producto.";
                }

                CallableStatement cs =
                        conn.prepareCall("{call registraproductos(?, ?)}");

                cs.setString(1, partes[1]);                 // NombreProducto
                cs.setDouble(2, Double.parseDouble(partes[2])); // PrecioUnidad
                cs.execute();

                return "Producto registrado correctamente.";
            }

            // -------- REGISTRAR NUEVO PEDIDO --------
            else if (operacion.equals("NUEVO_PEDIDO")) {

                if (partes.length < 4) {
                    return "Datos incompletos para registrar pedido.";
                }

                CallableStatement cs =
                        conn.prepareCall("{call registro_nuevopedido(?, ?, ?)}");

                cs.setString(1, partes[1]);                 // IdCliente
                cs.setInt(2, Integer.parseInt(partes[2]));  // IdEmpleado
                cs.setString(3, partes[3]);                 // FechaPedido
                cs.execute();

                return "Pedido registrado correctamente.";
            }
            
else if (operacion.equals("REGISTRAR_PEDIDO")) {

    if (partes.length < 5) {
        return "Datos incompletos para registrar pedido.";
    }

    CallableStatement cs =
        conn.prepareCall("{call registrarPedidoConStock(?, ?, ?, ?)}");

    cs.setString(1, partes[1]);                 // IdCliente
    cs.setInt(2, Integer.parseInt(partes[2]));  // IdEmpleado
    cs.setInt(3, Integer.parseInt(partes[3]));  // IdProducto
    cs.setInt(4, Integer.parseInt(partes[4]));  // Cantidad

    cs.execute();
    return "Pedido registrado correctamente con actualización de stock.";
}


            

            else {
                return "Operación no reconocida.";
            }

        } catch (Exception e) {
            e.printStackTrace();
            return "Error en el servidor: " + e.getMessage();
        }
    }
}