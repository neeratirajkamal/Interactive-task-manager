from fpdf import FPDF
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side
import os

def generate_excel():
    """Generates a styled Excel (.xlsx) file."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Project Documentation"

    # Define styles
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="4F81BD", end_color="4F81BD", fill_type="solid")
    border_style = Side(border_style="thin", color="000000")
    border = Border(left=border_style, right=border_style, top=border_style, bottom=border_style)

    # Data
    data = [
        ["Category", "Feature / Item", "Description", "Status", "Steps to Verify"],
        ["Feature", "Task Management", "Add, Edit, Delete tasks", "Active", "1. Type task. 2. Click Add. 3. Click Edit/Delete icons."],
        ["Feature", "Filtering", "Filter by All, Active, Completed", "Active", "Click filter buttons above the list."],
        ["Feature", "Persistence", "Data saves to LocalStorage", "Active", "Refresh page and check if tasks remain."],
        ["Feature", "Theming", "Dark/Light Mode Toggle", "Active", "Click the Moon/Sun icon in header."],
        ["Feature", "Drag & Drop", "Reorder tasks via drag", "Active", "Drag a task to a new position (All view only)."],
        ["Testing", "Task Creation", "Verify task appears at top", "Passed", "Add a task and check order."],
        ["Testing", "Task Completion", "Verify strikethrough style", "Passed", "Click checkbox and check style."],
        ["Technical", "Architecture", "MVC Pattern (Vanilla JS)", "Implemented", "Check app.js (Controller), ui.js (View)."],
        ["Technical", "Data Structure", "Array of Objects", "Implemented", "Check console for 'tasks' variable."]
    ]

    # Write data
    for row_idx, row_data in enumerate(data, 1):
        for col_idx, value in enumerate(row_data, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=value)
            cell.border = border
            if row_idx == 1:
                cell.font = header_font
                cell.fill = header_fill

    # Auto-adjust column widths
    for col in ws.columns:
        max_length = 0
        column = col[0].column_letter
        for cell in col:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = (max_length + 2)
        ws.column_dimensions[column].width = adjusted_width

    wb.save('Project_Documentation.xlsx')
    print("Generated Project_Documentation.xlsx")

def generate_pdf():
    """Generates a PDF documentation file with screenshots."""
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    # Title
    pdf.set_font("Arial", 'B', 24)
    pdf.cell(0, 20, "Interactive Task Manager", ln=True, align='C')
    pdf.set_font("Arial", 'I', 12)
    pdf.cell(0, 10, "Documentation & Functional Analysis", ln=True, align='C')
    pdf.ln(10)

    # 1. Overview
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "1. Project Overview", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 8, "A feature-rich task management application built with vanilla JavaScript. It allows users to manage their daily tasks with priorities, due dates, and persistent storage.")
    pdf.ln(5)

    # 2. Features
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "2. Key Features", ln=True)
    pdf.set_font("Arial", '', 12)
    features = [
        "Task Creation with Priorities and Due Dates",
        "Edit and Delete capabilities",
        "Filtering (All/Active/Completed)",
        "Dark/Light Mode Theming",
        "Local Storage Persistence"
    ]
    for feat in features:
        pdf.cell(10) # Indent
        pdf.cell(0, 8, f"- {feat}", ln=True)
    pdf.ln(5)

    # 3. User Journey
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "3. User Journey & Client Workflow", ln=True)
    
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "3.1 Initial Visit & Onboarding", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 7, "When a client visits the website, they are immediately greeted by a clean, focused dashboard. There are no login barriers; the application loads instantly and is ready for use. The interface is intuitive, with a clear 'What needs to be done?' prompt encouraging immediate engagement.")
    pdf.ln(3)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "3.2 Data Entry & Organization", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 7, "Users begin by typing their tasks. They can categorize the urgency of each item using the priority dropdown and set deadlines. This feature is particularly useful for professional clients managing multiple deliverables. As tasks are added, they stack logically, creating an organized roadmap of the day's work.")
    pdf.ln(3)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "3.3 Execution & Tracking", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 7, "As the user progresses through their day, they interact with the list by checking off completed items. This provides immediate visual satisfaction (strikethrough effect) and updates the 'Active vs. Completed' counters. Clients can filter the view to focus solely on what remains, reducing clutter and cognitive load.")
    pdf.ln(3)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "3.4 Return Visits", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 7, "Thanks to the built-in local persistence, when a client closes the browser and returns later (even days later), their data is exactly as they left it. This reliability makes the tool a dependable daily companion for productivity without requiring account creation.")
    pdf.ln(10)

    # 4. Component Analysis
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "4. Component Analysis", ln=True)
    
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "4.1 Task Input Section", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 7, "The Task Input Section is the primary entry point for the application. It features a text input field where users define the task description. Adjacent controls allow for assigning a priority (Low, Medium, High) and selecting a due date. The 'Add Task' button validates the input and commits the new task to the top of the list, ensuring immediate visibility.")
    pdf.ln(3)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "4.2 Task List & Metadata", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 7, "The Task List displays all items in a clear, vertical layout. Each task is accompanied by color-coded priority badges (e.g., Red for High, Green for Low) and a calendar icon indicating the due date. This visual hierarchy helps users quickly scan and identify urgent items.")
    pdf.ln(3)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "4.3 Interactive Actions", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 7, "Each task row is interactive. The checkbox on the left allows users to mark tasks as 'Complete', which strikes through the text and updates the visual state. On the right, the 'Pencil' icon triggers an edit prompt to modify the task text, while the 'Trash' icon permanently deletes the task from the system.")
    pdf.ln(3)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "4.4 Filters & Controls", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 7, "The Control Panel at the bottom allows for efficient list management. Users can toggle the view between 'All', 'Active', and 'Completed' tasks using the filter buttons. This section also displays real-time statistics showing the total count of tasks in each category.")
    pdf.ln(10)

    # 5. Interactive Mechanics (New Section)
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "5. Interactive Mechanics (How it Works)", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 7, "This section explains the underlying mechanics that make the application 'interactive' and 'user-friendly'.")
    pdf.ln(3)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "5.1 Real-Time DOM Manipulation", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 7, "The application relies on direct Document Object Model (DOM) manipulation. When a user creates a task, the JavaScript engine does not reload the page. Instead, it dynamically injects a new '<li>' element into the list container. This creates an experience of instant feedback, which is crucial for modern, friendly user interfaces.")
    pdf.ln(3)

    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "5.2 Event-Driven Architecture", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 7, "Every click (on checkboxes, delete buttons, or filters) triggers a specific Event Listener. These listeners are optimized using 'Event Delegation' on the parent list, ensuring that the application remains fast and responsive even with hundreds of tasks.")
    pdf.ln(10)

    # 6. Setup & Execution
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "6. Setup & Installation", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 8, "Getting the application running is straightforward as it has no external dependencies.")
    pdf.ln(2)
    
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "6.1 Running Locally", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 7, "Method 1 (Simplest): Navigate to the project folder and double-click the 'index.html' file. It will open in your default web browser.")
    pdf.multi_cell(0, 7, "Method 2 (Developer): Open the folder in VS Code and use the 'Live Server' extension, or run a python simple server command: 'python -m http.server 8000' and visit localhost:8000.")
    pdf.ln(10)

    # 7. Visual Walkthrough
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "7. Visual Functionality Walkthrough", ln=True)
    
    # Light Mode
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "7.1 Standard Workflow (Light Mode)", ln=True)
    if os.path.exists("assets/light-mode.png"):
        pdf.image("assets/light-mode.png", w=170)
    pdf.set_font("Arial", 'I', 11)
    pdf.multi_cell(0, 8, "Figure 1: This screenshot demonstrates the core functionality in action. 1) The 'Task Input' at the top allows data entry. 2) The 'Priority Dropdown' (set to High) assigns the red badge seen on the first task. 3) The 'Task List' immediately renders the new item without reloading. 4) The 'Checkbox' when clicked will instantly move the task to a completed state.")
    pdf.ln(5)

    # Dark Mode
    pdf.add_page()
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "7.2 Accessibility Theme (Dark Mode)", ln=True)
    if os.path.exists("assets/dark-mode.png"):
        pdf.image("assets/dark-mode.png", w=170)
    pdf.set_font("Arial", 'I', 11)
    pdf.multi_cell(0, 8, "Figure 2: This demonstrates the 'Theme Toggle' functionality. By clicking the moon icon, the application updates CSS variables to invert the color scheme. This functionality provides a user-friendly viewing experience in low-light conditions, ensuring accessibility.")
    
    pdf.ln(10)

    # 8. Testing Summary
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, "8. Testing Summary", ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 8, "The application has passed manual verification for core functionalities including task lifecycle events, filtering logic, and UI responsiveness.")

    pdf.output("Project_Documentation.pdf")
    print("Generated Project_Documentation.pdf")

if __name__ == "__main__":
    try:
        generate_excel()
        generate_pdf()
    except Exception as e:
        print(f"Error: {e}")
