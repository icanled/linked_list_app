import time
import PySimpleGUI as GUI
from linked_list import LinkedList
from visualiser import draw_linked_list, draw_inertion_step, draw_deletion_step

def main():
    ll = LinkedList()
    
    layout = [
        [GUI.Text("Linked List Visualiser", font=("Helvetica", 16, "bold"))],
        
        # Inputs
        [
            GUI.Text("Value:"),
            GUI.Input(key="-VAL-", size=(10, 1)),
            GUI.Text("Index (Optional):"),
            GUI.Input(key="-INDEX-", size=(6, 1))
        ],
        
        # Action Buttons
        [
            GUI.Button("Insert", key="-INSERT-"),
            GUI.Button("Delete", key="-DELETE-"),
            GUI.Button("Clear List", key="-CLEAR-"),
            GUI.Button("Exit", key="-EXIT-")
        ],
        
        [GUI.HorizontalSeparator()],
        
        # Graph Visual Section
        [GUI.Text("Current Linked List:", font=("Helvetica", 11, "bold"))],
        [
            GUI.Column(
                [[
                    GUI.Graph(
                        canvas_size=(2000, 180),
                        graph_bottom_left=(0, 0),
                        graph_top_right=(600, 180),
                        key="-GRAPH-",
                        background_color="white"
                    )
                ]],
                scrollable=True,
                horizontal_scroll_only=True,
                size=(600, 200),
                expand_x=True,
                key="-GRAPH-COL-"    
            )
        ],
             
        # Visual Chain Display Section
        # [GUI.Text("Current Linked List:", font=("Helvetica", 11, "bold"))],
        # [GUI.Text("Empty (None)", key="-DISPLAY-", font=("Courier", 13))],
        
        # Status / Error Message Banner 
        [GUI.Text("", key="-STATUS-", size=(65, 1))]
    
    ]
    
    window = GUI.Window(
        "Linked List Visualiser", 
        layout, 
        finalize=True,
        resizable=True
    )
    
    draw_linked_list(window["-GRAPH-"], ll.to_list()) # Renders empty on app launch
    
    # Event Loop
    while True:
        event, values = window.read()
        
        if event in (GUI.WIN_CLOSED, "-EXIT-"):
            break
        
        if event == "-INSERT-":
            value = values["-VAL-"].strip()
            index_str = values["-INDEX-"].strip()
            
            if not value:
                window["-STATUS-"].update("❌ Value cannot be empty!")
                continue
            
            elements_before = ll.to_list()
            if index_str == "":
                target_index = len(elements_before)
            else:
                try:
                    target_index = int(index_str)
                    if target_index < 0 or target_index > len(elements_before):
                        window["-STATUS-"].update("❌ Insertion failed (index out of bounds).")
                        continue
                except ValueError:
                    window["-STATUS-"].update("❌ Index must be a valid integer!")
                    continue
            
            window["-STATUS-"].update(f"Step 1: Place node '{value}' above Index {target_index}")
            draw_inertion_step(window["-GRAPH-"], elements_before, value, target_index, step=1)
            window.refresh()
            time.sleep(1.0)
            
            window["-STATUS-"].update(f"Step 2: Set new_node.next -> node at Index {target_index}.")
            draw_inertion_step(window["-GRAPH-"], elements_before, value, target_index, step=2)
            window.refresh()
            time.sleep(1.0)

            window["-STATUS-"].update(f"Step 3: Set prev_node.next -> new_node ('{value}').")
            draw_inertion_step(window["-GRAPH-"], elements_before, value, target_index, step=3)
            window.refresh()
            time.sleep(1.0)

            if index_str == "":
                success = ll.insert(value)
            else:
                success = ll.insert(value, target_index)

            if success:
                window["-STATUS-"].update(f"✅ Inserted '{value}' into list.")
                window["-VAL-"].update("")
                window["-INDEX-"].update("")
            else:
                window["-STATUS-"].update("❌ Insertion failed (index out of bounds).")
        
            draw_linked_list(window["-GRAPH-"], ll.to_list())
            
            
        elif event == "-DELETE-":
            value = values["-VAL-"].strip()
            
            if not value:
                window["-STATUS-"].update("❌ Enter a value in the 'Value' field to delete!")
                continue
            
            elements = ll.to_list()
            
            try:
                target_index = elements.index(value)
            except ValueError:
                window["-STATUS-"].update(f"❌ Value '{value}' not found in list.")
                continue
            
            window["-STATUS-"].update(f"Step 1: Previous node points to subsequent node (bypassing '{value}').")
            draw_deletion_step(window["-GRAPH-"], elements, target_index, step=1)
            window.refresh()
            time.sleep(1.0)
            
            window["-STATUS-"].update(f"Step 2: Stop node '{value}' from pointing to subsequent node.")
            draw_deletion_step(window["-GRAPH-"], elements, target_index, step=2)
            window.refresh()
            time.sleep(1.0)

            window["-STATUS-"].update(f"Step 3: Detach node '{value}' from the chain before deleting.")
            draw_deletion_step(window["-GRAPH-"], elements, target_index, step=3)
            window.refresh()
            time.sleep(1.0)
            
            if ll.delete(value):
                window["-STATUS-"].update(f"✅ Deleted '{value}' from list.")
                window["-VAL-"].update("")
            else:
                window["-STATUS-"].update(f"❌ Value '{value}' not found in list.")
            
            draw_linked_list(window["-GRAPH-"], ll.to_list())
        
        elif event == "-CLEAR-":
            ll = LinkedList()
            window["-STATUS-"].update("List cleared.")
            draw_linked_list(window["-GRAPH-"], ll.to_list())
            
    window.close()



if __name__ == "__main__":
    main()