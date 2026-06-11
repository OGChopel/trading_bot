import click
from bot.client import BinanceTestnetClient
from bot.logging_config import setup_logging

# Put your Binance Testnet keys inside these quotation marks
API_KEY = "urPpqwwgNuPgx1iXy7QaF6RNa927QKpAkxDe5ioxxWPdXD8848QTqpZqQRt8yMwt"
API_SECRET = "DVAwNyft3UdRYl8XXed4tEAQPxocIghTzaXAv5wV2CHO1ffGlkJx4wHMIrquFLsE"

@click.command()
@click.option('--symbol', required=True, help="Crypto pair, e.g., BTCUSDT")
@click.option('--side', type=click.Choice(['BUY', 'SELL'], case_sensitive=False), required=True, help="BUY or SELL")
@click.option('--type', 'order_type', type=click.Choice(['MARKET', 'LIMIT'], case_sensitive=False), required=True, help="MARKET or LIMIT")
@click.option('--quantity', type=float, required=True, help="Amount to trade")
@click.option('--price', type=float, help="Price (Required for LIMIT orders)")
def main(symbol, side, order_type, quantity, price):
    """Simplified Trading Bot for Binance Futures Testnet."""
    setup_logging()
    
    if order_type.upper() == 'LIMIT' and not price:
        click.echo("❌ Error: You must provide a --price when placing a LIMIT order.")
        return

    click.echo(f"⏳ Sending {side.upper()} {order_type.upper()} request for {quantity} {symbol.upper()}...")
    
    bot_client = BinanceTestnetClient(API_KEY, API_SECRET)
    result = bot_client.place_order(symbol, side, order_type, quantity, price)

    if result["success"]:
        data = result["data"]
        click.echo("✅ Order Placed Successfully!")
        click.echo(f"Order ID: {data.get('orderId')}")
        click.echo(f"Status: {data.get('status')}")
        click.echo(f"Executed Qty: {data.get('executedQty')}")
        click.echo(f"Avg Price: {data.get('avgPrice', 'N/A')}")
    else:
        click.echo(f"❌ Order Failed!")
        click.echo(result["error"])

if __name__ == '__main__':
    main()