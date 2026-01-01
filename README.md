# Interactive Task Manager

## Project Overview
**Goal**: To provide a robust, dependency-free task management solution that helps users organize their daily activities efficiently.
**Objectives**:
-   Create a responsive formatting user interface.
-   Implement full CRUD (Create, Read, Update, Delete) capabilities.
-   Ensure data persists between sessions using local storage.
-   Provide visual feedback through dynamic theming (Dark/Light capabilities).

## Setup Instructions
This project is built with vanilla JavaScript and requires no build tools or package managers.

1.  **Download the Source Code**:
    *   Clone the repository or download the ZIP file.
    *   Ensure the directory structure matches the "Code Structure" section below.

2.  **Run the Application**:
    *   **Option A (Direct)**: Double-click `index.html` to open it in your default browser.
    *   **Option B (Local Server)**: If using VS Code, use "Live Server" extension, or run `python -m http.server 8000` in the project root and navigate to `http://localhost:8000`.

3.  **Requirements**:
    *   Any modern web browser (Chrome, Firefox, Edge, Safari).
    *   No Node.js or NPM required.

## Code Structure
The project follows a modular ES6 structure for better maintainability.

```text
Interactive Task Manager/
├── css/
│   ├── style.css       # Main application styles, layout, and components
│   └── theme.css       # Theme-specific variables (colors, fonts)
├── js/
│   ├── app.js          # Entry point: Manages state, initialization, and events
│   ├── storage.js      # Wrapper for localStorage operations
│   ├── ui.js           # Handles DOM updates and rendering logic
│   └── utils.js        # Helper functions (formatting, sanitization)
├── assets/             # Images and static resources
├── index.html          # Main HTML structure
└── README.md           # Project documentation
```

**Key Components**:
*   `app.js`: acts as the Controller, bridging State and UI.
*   `ui.js`: acts as the View, handling all HTML generation.
*   `storage.js`: acts as the Model persistence layer.

## Visual Documentation

### Main Interface (Light Mode)
![Light Mode Interface](assets/light-mode.png)
*Displays the clean, organized task list with prioritization indicators.*

### Dark Mode Support
![Dark Mode Interface](assets/dark-mode.png)
*Fully responsive dark theme for low-light environments.*

## Technical Details

### Architecture
The application uses a **Model-View-Controller (MVC)** adapted pattern:
-   **State (Model)**: A centralized `tasks` array holds the truth.
-   **UI (View)**: `ui.js` purely renders data provided to it.
-   **Logic (Controller)**: `app.js` handles user input, updates state, and triggers re-renders.

### Data Structures
Tasks are stored as objects:
```json
{
  "id": "1735700000000",
  "text": "Complete Documentation",
  "priority": "high",
  "dueDate": "2026-01-01",
  "completed": false,
  "createdAt": "2026-01-01T10:00:00.000Z"
}
```

### Algorithms
-   **Filtering**: Uses `Array.prototype.filter()` to generate "Active" and "Completed" views dynamically without mutating the original state.
-   **Sorting**: Tasks are added to the beginning of the list (`unshift`) for immediate visibility.
-   **Reordering**: Custom implementation maps DOM element order back to the state array using `dataset.id`.

## Testing Evidence

To ensure quality, the following manual test cases were executed and validated:

| Test Case | Steps | Expected Result | Status |
| :--- | :--- | :--- | :--- |
| **Task Creation** | 1. Enter text<br>2. Select Priority<br>3. Click Add | Task appears at top of list with correct badge. | ✅ Pass |
| **Completion** | 1. Click checkbox on a task | Task text strikes through, moves to "Completed" filter view. | ✅ Pass |
| **Theme Toggle** | 1. Click Moon icon | Background turns dark, text turns light, high contrast maintained. | ✅ Pass |
| **Persistence** | 1. Add task<br>2. Reload page | Task remains visible and in correct state. | ✅ Pass |

*Screenshots in the "Visual Documentation" section allow validation of the 'Task Creation' and 'Theme Toggle' cases.*
