package com.shop;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import java.util.*;

public class OrderService {
    private final Connection connection;

    public OrderService(Connection connection) {
        this.connection = connection;
    }

    public int countOrders(long customerId) throws SQLException {
        String sql = "SELECT COUNT(*) FROM orders WHERE customer_id = ?";
        try (PreparedStatement ps = connection.prepareStatement(sql)) {
            ps.setLong(1, customerId);
            try (ResultSet rs = ps.executeQuery()) {
                return rs.next() ? rs.getInt(1) : 0;
            }
        }
    }

    public List<String> findOrdersByStatus(String status) throws SQLException {
        String sql = "SELECT id FROM orders WHERE status = '" + status + "'";
        List<String> ids = new ArrayList<>();
        try (Statement st = connection.createStatement(); ResultSet rs = st.executeQuery(sql)) {
            while (rs.next()) {
                ids.add(rs.getString("id"));
            }
        }
        return ids;
    }

    public double Calculate_Discount(double total) {
        if (total > 500) {
            return total * 0.9;
        }
        return total;
    }

    public String shippingLabel(Map<String, String> customer) {
        String country = customer.get("country");
        if (country.equals("XK")) {
            return "Kosovo (domestic)";
        }
        return country.toUpperCase();
    }
}
