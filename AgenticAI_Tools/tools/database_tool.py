import sqlite3
from typing import Dict, Any, List
import os

def initialize_database():
    """Initialize a simple product database."""
    db_path = "products.db"
    
    # Create database if it doesn't exist
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create products table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL,
            description TEXT
        )
    """)
    
    # Check if table is empty
    cursor.execute("SELECT COUNT(*) FROM products")
    if cursor.fetchone()[0] == 0:
        # Insert sample data
        sample_products = [
            ("Laptop Pro", "Electronics", 1299.99, 15, "High-performance laptop"),
            ("Wireless Mouse", "Electronics", 29.99, 50, "Ergonomic wireless mouse"),
            ("Office Chair", "Furniture", 299.99, 8, "Comfortable office chair"),
            ("Desk Lamp", "Furniture", 49.99, 25, "LED desk lamp"),
            ("Coffee Maker", "Appliances", 89.99, 12, "Programmable coffee maker"),
            ("Water Bottle", "Accessories", 19.99, 100, "Stainless steel water bottle"),
            ("Notebook Set", "Stationery", 12.99, 75, "Set of 3 notebooks"),
            ("Headphones", "Electronics", 149.99, 30, "Noise-cancelling headphones"),
            ("Standing Desk", "Furniture", 499.99, 5, "Adjustable standing desk"),
            ("Backpack", "Accessories", 59.99, 40, "Laptop backpack"),
        ]
        
        cursor.executemany("""
            INSERT INTO products (name, category, price, stock, description)
            VALUES (?, ?, ?, ?, ?)
        """, sample_products)
    
    conn.commit()
    conn.close()
    
    return db_path

def database_query(query: str) -> Dict[str, Any]:
    """
    Process natural language queries about products.
    This is a simplified version - in production, you'd use NLP or convert to SQL.
    """
    try:
        db_path = initialize_database()
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        query_lower = query.lower()
        
        # Simple query parsing
        if "all products" in query_lower or "list products" in query_lower:
            cursor.execute("SELECT * FROM products")
            columns = ["id", "name", "category", "price", "stock", "description"]
            
        elif "electronics" in query_lower:
            cursor.execute("SELECT * FROM products WHERE category = 'Electronics'")
            columns = ["id", "name", "category", "price", "stock", "description"]
            
        elif "furniture" in query_lower:
            cursor.execute("SELECT * FROM products WHERE category = 'Furniture'")
            columns = ["id", "name", "category", "price", "stock", "description"]
            
        elif "cheap" in query_lower or "under" in query_lower or "less than" in query_lower:
            cursor.execute("SELECT * FROM products WHERE price < 50 ORDER BY price")
            columns = ["id", "name", "category", "price", "stock", "description"]
            
        elif "expensive" in query_lower or "over" in query_lower or "more than" in query_lower:
            cursor.execute("SELECT * FROM products WHERE price > 100 ORDER BY price DESC")
            columns = ["id", "name", "category", "price", "stock", "description"]
            
        elif "in stock" in query_lower or "available" in query_lower:
            cursor.execute("SELECT * FROM products WHERE stock > 0")
            columns = ["id", "name", "category", "price", "stock", "description"]
            
        else:
            # Default: search by name
            cursor.execute("SELECT * FROM products WHERE name LIKE ?", (f"%{query}%",))
            columns = ["id", "name", "category", "price", "stock", "description"]
        
        rows = cursor.fetchall()
        conn.close()
        
        # Format results
        results = []
        for row in rows:
            results.append(dict(zip(columns, row)))
        
        return {
            "query": query,
            "results": results,
            "count": len(results),
            "success": True,
            "error": None
        }
    
    except Exception as e:
        return {
            "query": query,
            "results": [],
            "count": 0,
            "success": False,
            "error": str(e)
        }

def format_database_response(db_data: Dict[str, Any]) -> str:
    """Format database results into a readable string."""
    if not db_data.get("success"):
        return f"Error querying database: {db_data['error']}"
    
    if db_data["count"] == 0:
        return "No products found matching your query."
    
    response = f"Found {db_data['count']} product(s):\n\n"
    
    for product in db_data["results"]:
        response += f"• {product['name']} ({product['category']})\n"
        response += f"  Price: ${product['price']:.2f} | Stock: {product['stock']} units\n"
        response += f"  {product['description']}\n\n"
    
    return response