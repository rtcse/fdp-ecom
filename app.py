from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import socket

PRODUCTS = {
    "1": {"name": "DevOps Handbook", "price": 35},
    "2": {"name": "Docker T-Shirt", "price": 20},
    "3": {"name": "RT Mug ", "price": 15},
}
CART = []

class EcomHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        if parsed.path == "/add" and "id" in params:
            item_id = params["id"][0]
            if item_id in PRODUCTS:
                CART.append(PRODUCTS[item_id])
        elif parsed.path == "/clear":
            CART.clear()

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        rows = "".join(
            f"<tr><td>{p['name']}</td><td>${p['price']}</td>"
            f"<td><a href='/add?id={pid}'>Add to Cart</a></td></tr>"
            for pid, p in PRODUCTS.items()
        )
        total = sum(item["price"] for item in CART)
        cart_list = "".join(f"<li>{i['name']} - ${i['price']}</li>" for i in CART) or "<li>Cart is empty</li>"

        html = f"""
        <html>
        <body style="font-family: Arial; max-width: 600px; margin: 40px auto;">
          <h2>FDP Cloud Store (Pod: {socket.gethostname()})</h2>
          <table border="1" cellpadding="8" cellspacing="0" width="100%">
            <tr><th>Product</th><th>Price</th><th>Action</th></tr>
            {rows}
          </table>
          <h3>Shopping Cart ({len(CART)} items) — Total: ${total}</h3>
          <ul>{cart_list}</ul>
          <a href="/clear">Clear Cart</a>
          <hr>
          <buttton>Pay now</button>
        </body>
        </html>
        """
        self.wfile.write(html.encode("utf-8"))

if __name__ == "__main__":
    print("E-Commerce server starting on port 8000...")
    HTTPServer(("0.0.0.0", 8000), EcomHandler).serve_forever()
