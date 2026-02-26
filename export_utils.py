from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from PIL import Image, ImageDraw, ImageFont
import io
import os

def export_to_pdf(grid_data, filename=None):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    
    matrix = grid_data['matrix']
    rows = len(matrix)
    cols = len(matrix[0])
    
    # Calculate cell size
    available_width = width - 100
    available_height = height - 200
    cell_size = min(available_width / cols, available_height / rows, 40)
    
    start_x = (width - (cols * cell_size)) / 2
    start_y = height - 100
    
    # Draw title
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(width/2, height - 50, "PuzzleForge Crossword")
    
    # Draw Grid
    for r in range(rows):
        for col in range(cols):
            x = start_x + (col * cell_size)
            y = start_y - ((r + 1) * cell_size)
            
            if matrix[r][col]:
                c.rect(x, y, cell_size, cell_size)
                
                # Check if this cell is a start of a word
                for pw in grid_data['words']:
                    if pw['x'] == col and pw['y'] == r:
                        c.setFont("Helvetica", cell_size * 0.25)
                        c.drawString(x + 2, y + cell_size - 8, str(pw['number']))
                        break
            else:
                c.setFillColorRGB(0, 0, 0)
                c.rect(x, y, cell_size, cell_size, fill=1)
                c.setFillColorRGB(255, 255, 255)

    # Clues
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, 50, "Across:")
    across_clues = sorted([w for w in grid_data['words'] if w['dir'] == 'H'], key=lambda x: x['number'])
    y_pos = 35
    c.setFont("Helvetica", 10)
    for w in across_clues:
        c.drawString(60, y_pos, f"{w['number']}. (Clue for {w['word']})")
        y_pos -= 12
        
    c.setFont("Helvetica-Bold", 12)
    c.drawString(width/2 + 20, 50, "Down:")
    down_clues = sorted([w for w in grid_data['words'] if w['dir'] == 'V'], key=lambda x: x['number'])
    y_pos = 35
    c.setFont("Helvetica", 10)
    for w in down_clues:
        c.drawString(width/2 + 30, y_pos, f"{w['number']}. (Clue for {w['word']})")
        y_pos -= 12

    c.showPage()
    c.save()
    
    buffer.seek(0)
    if filename:
        with open(filename, 'wb') as f:
            f.write(buffer.read())
        return filename
    return buffer

def export_to_png(grid_data, filename=None):
    matrix = grid_data['matrix']
    rows = len(matrix)
    cols = len(matrix[0])
    cell_size = 50
    padding = 40
    
    img_width = cols * cell_size + (padding * 2)
    img_height = rows * cell_size + (padding * 2)
    
    image = Image.new('RGB', (img_width, img_height), color='white')
    draw = ImageDraw.Draw(image)
    
    try:
        font_num = ImageFont.truetype("arial.ttf", 12)
    except:
        font_num = ImageFont.load_default()

    for r in range(rows):
        for col in range(cols):
            x = padding + (col * cell_size)
            y = padding + (r * cell_size)
            
            if matrix[r][col]:
                draw.rectangle([x, y, x + cell_size, y + cell_size], outline='black', width=2)
                # Numbering
                for pw in grid_data['words']:
                    if pw['x'] == col and pw['y'] == r:
                        draw.text((x + 5, y + 5), str(pw['number']), fill='black', font=font_num)
                        break
            else:
                draw.rectangle([x, y, x + cell_size, y + cell_size], fill='black')

    buffer = io.BytesIO()
    image.save(buffer, format='PNG')
    buffer.seek(0)
    
    if filename:
        image.save(filename)
        return filename
    return buffer
