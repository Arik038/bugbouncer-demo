package com.shop;

import java.util.Objects;

public final class Money {
    private final long cents;
    private final String currency;

    public Money(long cents, String currency) {
        this.cents = cents;
        this.currency = Objects.requireNonNull(currency, "currency");
    }

    public long getCents() {
        return cents;
    }

    public String getCurrency() {
        return currency;
    }
}
