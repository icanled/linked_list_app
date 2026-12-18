import PySimpleGUI as GUI

def draw_linked_list(graph: GUI.Graph, elements: list):
    graph.erase()
    
    margin = 40
    box_w, box_h = 50, 40
    gap = 40
    y_bottom, y_top = 30, 70
    center_y = 50
    
    canvas_w = max(600, margin + len(elements) * (box_w + gap) + 80)
    graph.change_coordinates((0,0), (canvas_w, 180))
    
    if not elements:
        graph.draw_text("Empty (None)", location=(canvas_w / 2, 90), font=("Ubuntu Sans Mono", 12))
        return
    
    for i, item in enumerate(elements):
        x1 = margin + i*(box_w + gap)
        x2 = x1 + box_w
        
        graph.draw_rectangle((x1, y_top), (x2, y_bottom), line_color="black", line_width=2)
        graph.draw_text(str(item), location=(x1 + box_w/2, center_y), font=("Helvetica", 11, "bold"))
    
        graph.draw_line((x2, center_y), (x2 + gap, center_y), color="black", width=2)
        graph.draw_text(">", location=(x2 + gap - 5, center_y), font=("Helvetica", 10, "bold"))
        
    last_x = margin + len(elements)*(box_w + gap) + 20
    graph.draw_text("None", location=(last_x, center_y), font=("Ubuntu Sans Mono", 10, "italic"))
    

def draw_inertion_step(graph: GUI.Graph, elements: list, new_val: str, target_index: int, step: int):

    graph.erase()
    
    margin = 40
    box_w, box_h = 50, 40
    gap = 40

    y_main_bottom, y_main_top = 30, 70
    y_main_center = 50
    
    y_hover_bottom, y_hover_top = 110, 150
    y_hover_center = 130
    
    target_index = max(0, min(target_index, len(elements)))
    
    total_slots = len(elements) + 1
    canvas_w = max(600, margin + total_slots*(box_w + gap) + 80)
    graph.change_coordinates((0,0), (canvas_w, 180))
    
    # --- 1. DRAW EXISTING NODES ON MAIN ROW (WITH A GAP AT target_index) ---
    node_coords = {}
    for i, item in enumerate(elements):
        slot = i if i < target_index else i + 1
        x1 = margin + slot*(box_w + gap)
        x2 = x1 + box_w
        node_coords[i] = (x1, x2, x1 + box_w/2)
        
        graph.draw_rectangle((x1, y_main_top), (x2, y_main_bottom), line_color="black", line_width=2)
        graph.draw_text(str(item), location=(x1 + box_w/2, y_main_center), font=("Helvetica", 11, "bold"))
        
    # --- 2. DRAW EXISTING ARROWS BETWEEN MAIN NODES ---
    for i in range(len(elements) - 1):
        if step == 3 and i == target_index - 1:
            continue 
        
        x2_curr = node_coords[i][1]
        x1_next = node_coords[i + 1][0]
        graph.draw_line((x2_curr, y_main_center), (x1_next, y_main_center), color="gray", width=1)
        graph.draw_text(">", location=(x1_next - 5, y_main_center), font=("Helvetica", 9), color="gray")
        
    # --- 3. DRAW 'None' TERMINATOR ---
    last_slot = len(elements) if target_index == len(elements) else len(elements)+1
    none_x = margin + last_slot * (box_w + gap) + 20
    graph.draw_text("None", location=(none_x, y_main_center), font=("Ubuntu Sans Mono", 12, "italic"))
    
    # Draw arrow to None for last existing node if step != 2/3 at append
    if elements and target_index != len(elements):
        last_x2 = node_coords[len(elements)-1][1]
        graph.draw_line((last_x2, y_main_center), (none_x - 15, y_main_center), color="gray", width=1)
        graph.draw_text(">", location=(none_x - 20, y_main_center), font=("Helvetica", 9), color="gray")
    
    # --- 4. DRAW HOVERING NEW NODE ---    
    hx1 = margin + target_index*(box_w + gap)
    hx2 = hx1 + box_w
    h_center_x = hx1 + box_w / 2
    
    # Draw top node box in blue/black outline
    graph.draw_rectangle((hx1, y_hover_top), (hx2, y_hover_bottom), line_color="blue", line_width=2)
    graph.draw_text(str(new_val), location=(h_center_x, y_hover_center), font=("Helvetica", 11, "bold"), color="blue")

    # --- 5. DRAW STEP ARROWS --- 
    # STEP 2: New node points to node after it
    if step in (2, 3):
        if target_index < len(elements):
            target_x1 = node_coords[target_index][0]
            graph.draw_line((hx2, y_hover_center), (target_x1, y_main_top), color="blue", width=1)
            graph.draw_text("v", location=(target_x1 - 3, y_main_top + 5), font=("Helvetica", 9, "bold"), color="blue")
        else:
            graph.draw_line((hx2, y_hover_center), (none_x - 10, y_main_center + 10), color="blue", width=1)
            
    # STEP 3: Previous node points up to new node
    if step == 3:
        if target_index > 0:
            prev_x2 = node_coords[target_index - 1][1]
            graph.draw_line((prev_x2, y_main_center), (hx1, y_hover_bottom), color="red", width=2)
            graph.draw_text(">", location=(hx1 - 5, y_hover_bottom), font=("Helvetica", 9, "bold"), color="red")

    
def draw_deletion_step(graph: GUI.Graph, elements: list, target_index: int, step: int):

    graph.erase()
    
    margin = 40
    box_w, box_h = 50, 40
    gap = 40

    y_main_bottom, y_main_top = 30, 70
    y_main_center = 50
    
    y_hover_bottom, y_hover_top = 110, 150
    y_hover_center = 130
    
    canvas_w = max(600, margin + len(elements)*(box_w + gap) + 80)
    graph.change_coordinates((0,0), (canvas_w, 180))

    node_coords = {}
    for i, item in enumerate(elements):
        x1 = margin + i*(box_w + gap)
        x2 = x1 + box_w
        node_coords[i] = (x1, x2, x1 + box_w/2)    
    
    for i, item in enumerate(elements):
        x1, x2, center_x = node_coords[i]
        
        if i == target_index:
            if step in (1, 2):
                graph.draw_rectangle((x1, y_main_top), (x2, y_main_bottom), line_color="red", line_width=2)
                graph.draw_text(str(item), location=(center_x, y_main_center), font=("Helvetica", 11, "bold"), color="red")
            elif step == 3:
                graph.draw_rectangle((x1, y_hover_top), (x2, y_hover_bottom), line_color="red", line_width=2)
                graph.draw_text(str(item), location=(center_x, y_hover_center), font=("Helvetica", 11, "bold"), color="red")
                
        else:
            graph.draw_rectangle((x1, y_main_top), (x2, y_main_bottom), line_color="black", line_width=2)
            graph.draw_text(str(item), location=(center_x, y_main_center), font=("Helvetica", 11, "bold"))

    for i in range(len(elements) - 1):
        x2_curr = node_coords[i][1]
        x1_next = node_coords[i+1][0]
        
        if step == 1:
            color = "red" if i == target_index else "black"
            graph.draw_line((x2_curr, y_main_center), (x1_next, y_main_center), color=color, width=2 if color=="red" else 1)
            graph.draw_text(">", location=(x1_next - 5, y_main_center), font=("Helvetica", 9, "bold" if color=="red" else "normal"), color=color)

        elif step in (2, 3):
            if i == target_index or i == target_index-1:
                continue
            graph.draw_line((x2_curr, y_main_center), (x1_next, y_main_center), color="black", width=1)
            graph.draw_text(">", location=(x1_next - 5, y_main_center), font=("Helvetica", 9), color="black")
    
    if target_index > 0:
        start_x = node_coords[target_index-1][1]
        start_y = y_main_center
    else:
        start_x = margin-20
        start_y = y_main_center
    
    if target_index < len(elements)-1:
        end_x = node_coords[target_index+1][0]
        end_y = y_main_center
    else:
        end_x = margin + len(elements)*(box_w + gap) + 10
        end_y = y_main_center
    
    arch_y = 10
    graph.draw_line((start_x, start_y), (start_x, arch_y), color="red", width=2)
    graph.draw_line((start_x, arch_y), (end_x, arch_y), color="red", width=2)
    graph.draw_line((end_x, arch_y), (end_x, end_y), color="red", width=2)
    graph.draw_text("^", location=(end_x - 3, end_y - 8), font=("Helvetica", 9, "bold"), color="red")
    
    none_x = margin + len(elements)*(box_w + gap) + 20
    graph.draw_text("None", location=(none_x, y_main_center), font=("Helvetica", 10, "italic"))
    
    