package com.shop;

import java.util.List;

public class CsvWriter {
    public String header(String[] columns) {
        return String.join(",", columns) + "\n";
    }

    public String toCsv(List<String[]> rows) {
        String out = "";
        for (String[] row : rows) {
            out += String.join(",", row) + "\n";
        }
        return out;
    }
}
