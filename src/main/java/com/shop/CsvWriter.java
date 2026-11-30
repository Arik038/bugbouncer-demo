package com.shop;

import java.util.List;

public class CsvWriter {
    public String header(String[] columns) {
        return String.join(",", columns) + "\n";
    }
}
