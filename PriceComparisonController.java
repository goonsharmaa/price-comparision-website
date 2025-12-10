package com.example.pricecompare;

import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;

import java.io.IOException;

@Controller
public class PriceComparisonController {

    @GetMapping("/compare")
    public String comparePrices(@RequestParam String url1, @RequestParam String url2, Model model) {
        try {
            // Fetch prices from the URLs
            double price1 = getPrice(url1);
            double price2 = getPrice(url2);
            
            // Compare prices
            if (price1 < price2) {
                model.addAttribute("message", "Product from URL 1 is cheaper.");
            } else if (price1 > price2) {
                model.addAttribute("message", "Product from URL 2 is cheaper.");
            } else {
                model.addAttribute("message", "Prices are the same.");
            }
        } catch (IOException e) {
            model.addAttribute("message", "Error fetching prices: " + e.getMessage());
        }
        return "comparisonResult"; // Name of your HTML template
    }

    private double getPrice(String url) throws IOException {
        Document doc = Jsoup.connect(url).get();
        // Assuming the price is in a <span> with class "price"
        Element priceElement = doc.select("span.price").first();
        if (priceElement != null) {
            String priceText = priceElement.text().replace("Rs", "").replace(",", "").trim();
            return Double.parseDouble(priceText);
        } else {
            throw new IOException("Price element not found for URL: " + url);
        }
    }
}
