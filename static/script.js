
async function analyzeStock() {

    const ticker = document.getElementById("ticker").value.trim();

    if (ticker === "") {
        alert("Please enter a stock symbol.");
        return;
    }

    try {

        const response = await fetch("/analyze", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                ticker: ticker
            })

        });

        const data = await response.json();

        if (data.error) {
            alert(data.error);
            return;
        }

        // Dashboard Cards
        document.getElementById("price").innerHTML =
            "₹ " + data.price;

        let changeText =
            data.change + " (" + data.change_percent + "%)";

        document.getElementById("change").innerHTML =
            changeText;

        document.getElementById("prediction").innerHTML =
            data.prediction;

        document.getElementById("recommendation").innerHTML =
            data.recommendation;

        // Recommendation Color
        let rec = document.getElementById("recommendation");

        rec.className = "";

        if (data.recommendation.includes("BUY")) {

            rec.classList.add("buy");

        } else if (data.recommendation.includes("SELL")) {

            rec.classList.add("sell");

        } else {

            rec.classList.add("hold");

        }

        // Technical Indicators
        document.getElementById("rsi").innerHTML =
            data.rsi;

        document.getElementById("macd").innerHTML =
            data.macd;

        document.getElementById("ema20").innerHTML =
            data.ema20;

        document.getElementById("ema50").innerHTML =
            data.ema50;

        document.getElementById("upper").innerHTML =
            data.upper_band;

        document.getElementById("lower").innerHTML =
            data.lower_band;

        document.getElementById("support").innerHTML =
            data.support;

        document.getElementById("resistance").innerHTML =
            data.resistance;

        // AI Summary
        document.getElementById("summary").innerHTML =
            data.summary;

        // Sentiment
        document.getElementById("sentiment").innerHTML =
            data.sentiment;

        document.getElementById("sentiment_score").innerHTML =
            data.sentiment_score;

        let sentiment =
            document.getElementById("sentiment");

        sentiment.className = "";

        if (data.sentiment === "Positive") {

            sentiment.classList.add("positive");

        } else if (data.sentiment === "Negative") {

            sentiment.classList.add("negative");

        } else {

            sentiment.classList.add("neutral");

        }

        // Headlines
        let list =
            document.getElementById("headlines");

        list.innerHTML = "";

        data.headlines.forEach(function (headline) {

            let li = document.createElement("li");

            li.innerHTML = headline;

            list.appendChild(li);

        });

        // Plotly Chart
        Plotly.newPlot(

            "chart",

            [

                {

                    x: data.chart.dates,

                    y: data.chart.prices,

                    type: "scatter",

                    mode: "lines",

                    line: {

                        color: "#00ff88",

                        width: 3

                    }

                }

            ],

            {

                title: ticker + " Price Chart",

                paper_bgcolor: "#161b22",

                plot_bgcolor: "#161b22",

                font: {

                    color: "white"

                },

                xaxis: {

                    gridcolor: "#30363d"

                },

                yaxis: {

                    gridcolor: "#30363d"

                }

            }

        );

    }

    catch (error) {

        console.error(error);

        alert("Unable to fetch stock data.");

    }

}

// Load a default stock on page load
window.onload = function () {

    document.getElementById("ticker").value = "INFY.NS";

    analyzeStock();

};
