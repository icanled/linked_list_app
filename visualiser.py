import PySimpleGUI as GUI

def draw_linked_list(graph: GUI.Graph, elements):
    graph.erase()
    
    if not elements:
        graph.draw_text("Empty (None)", location=(300, 60), font=("Helvetica", 12))
        return
    
    start_x = 20
    box_width = 50
    box_height = 40
    gap = 40
    y_bottom = 40
    y_top = y_bottom + box_height
    
    for i, item in enumerate(elements):
        x1 = start_x + i * (box_width + gap)
        x2 = x1 + box_width
        
        graph.draw_rectangle((x1, y_top), (x2, y_bottom), line_color="black", line_width=2)
        
        center_x = x1 + (box_width / 2)
        center_y = y_bottom + (box_height / 2)
        graph.draw_text(str(item), location=(center_x, center_y), font=("Helvetica", 11, "bold"))
        
        pointer_start = (x2, center_y)
        pointer_end = (x2 + gap, center_y)
        graph.draw_line(pointer_start, pointer_end, color="black", width=2)
        graph.draw_text(">", location=(x2 + gap - 5, center_y), font=("Helvetica", 10, "bold"))
    
    last_x = start_x + len(elements) * (box_width + gap) + 15
    graph.draw_text("None", location=(last_x, y_bottom + (box_height / 2)), font=("Helvetica", 10, "italic"))