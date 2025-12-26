import os
import time
from sqlalchemy_schemadisplay import create_schema_graph
from models import Base

def generate_erd():
    """生成带有时间戳的 ER 图"""
    print(f"[INFO] Parsing SQLAlchemy models...")
    
    # Get metadata tables directly to avoid DB connection requirement
    tables = Base.metadata.tables.values()

    # Create graph object
    graph = create_schema_graph(
        engine=None, 
        metadata=Base.metadata,
        tables=tables,
        show_datatypes=True,
        show_indexes=False,
        rankdir='LR',
        concentrate=False
    )

    # ==========================
    #  Styling Configuration
    # ==========================
    
    # Layout settings
    graph.set_dpi(300)
    graph.set_splines("ortho")
    graph.set_nodesep(0.8)
    graph.set_ranksep(1.0)
    graph.set_bgcolor("#FFFFFF")

    # Fonts (Pure English Environment)
    # Using Segoe UI as primary font for modern look on Windows
    font_family = '"Segoe UI, Arial, Sans-Serif"'
    graph.set_fontname(font_family)
    graph.set_fontsize(14)
    
    # Node styling (Tables as Cards)
    for node in graph.get_nodes():
        node.set_fontname(font_family)
        node.set_fontsize(12)
        node.set_shape("plaintext")
        node.set_margin(0)
        
    # Edge styling (IE Notation / Crow's Foot)
    for edge in graph.get_edges():
        edge.set_fontname(font_family)
        edge.set_fontsize(10)
        edge.set_penwidth(1.5)
        edge.set_color("#666666")
        
        # Clear default labels
        edge.set_label('""')
        edge.set_headlabel('""')
        edge.set_taillabel('""')
        
        # Arrow settings:
        # Head (Parent/One) = || (teetee)
        # Tail (Child/Many) = 0< (odotcrow)
        edge.set_arrowhead("teetee")
        edge.set_arrowtail("odotcrow")
        edge.set_dir("both")

    # ==========================
    #  Output Handling
    # ==========================
    output_dir = "output_ER"
    os.makedirs(output_dir, exist_ok=True)
    
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(output_dir, f"erd_{timestamp}.png")

    print(f"[INFO] Rendering graph...")
    try:
        graph.write_png(output_file)
        print(f"[SUCCESS] Saved to: {output_file}")
    except FileNotFoundError:
        print("[ERROR] Graphviz not found. Please install it and add to PATH.")
    except Exception as e:
        print(f"[ERROR] Rendering failed: {e}")

if __name__ == "__main__":
    generate_erd()
