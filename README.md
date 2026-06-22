# 🗺️ Smart Route Finder - Using Dijkstra's Algorithm

**A beginner-friendly semester DAA (Design & Analysis of Algorithms) project**

---

## 📋 Project Overview

Smart Route Finder is a web application that finds the **shortest route between cities** using **Dijkstra's Algorithm**. This project demonstrates key DAA concepts including graph data structures, greedy algorithms, and priority queues.

### Key Features
- ✅ Find shortest path between any two cities
- ✅ Display complete route with total distance
- ✅ Modern dark-themed UI
- ✅ Route history tracking (localStorage)
- ✅ Random city selection for quick demos
- ✅ Educational algorithm implementation with detailed comments

---

## 🎯 Project Objectives

This project teaches:

1. **Graph Data Structure** - Adjacency list representation
2. **Greedy Algorithms** - Always choose locally optimal solution
3. **Priority Queues** - Efficient node selection using heaps
4. **Shortest Path Problem** - Finding optimal routes
5. **Algorithm Complexity Analysis** - Time and space complexity

---

## 📦 Tech Stack

- **Frontend**: HTML, CSS, JavaScript (Dark Theme)
- **Backend**: Python Flask
- **Algorithm**: Dijkstra's Algorithm
- **Data Structure**: Min-Heap Priority Queue (heapq)

---

## 🏗️ Project Structure

```
project/
├── app.py                     # Flask application (backend)
├── algorithms/
│   └── dijkstra.py           # Dijkstra algorithm implementation
├── templates/
│   ├── index.html            # Home page (city selection)
│   └── result.html           # Results page (route display)
├── static/
│   ├── style.css             # Dark theme styling
│   └── script.js             # Frontend logic & history
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── .gitignore                # Python ignores
```

---

## 🔧 Setup Instructions

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Any modern web browser

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Flask Application

```bash
python app.py
```

### Step 3: Open in Browser

Visit: **http://localhost:5000**

You should see the Smart Route Finder home page!

---

## 📱 How to Use

### 1. **Home Page (index.html)**
   - Select **Source City** from dropdown
   - Select **Destination City** from dropdown
   - Click **"Find Route"** button
   - Or click **"Random Cities"** for quick demo

### 2. **Results Page (result.html)**
   - View **complete route path** (City1 → City2 → ...)
   - See **total distance** in kilometers
   - See **number of cities visited**
   - Click **"New Search"** to try another route
   - Previous searches appear in history

---

## 🌍 Cities Included (10 Indian Cities)

1. **Delhi** - Starting city (well-connected)
2. **Noida** - NCR region
3. **Gurgaon** - NCR region
4. **Jaipur** - Pink City
5. **Agra** - Taj Mahal city
6. **Mathura** - Religious city
7. **Lucknow** - State capital
8. **Bijnor** - Northern city
9. **Meerut** - Cantonment city
10. **Panipat** - Historic city

**Graph:** Sparse but fully connected (not every city connects to every other)

---

## 🧮 Dijkstra's Algorithm Explanation

### **How It Works (Step-by-Step)**

1. **Initialize**
   - Set start city distance = 0
   - All other cities distance = ∞
   - Mark all cities as unvisited

2. **Main Loop** (repeat until destination reached)
   - Pick **unvisited city with minimum distance** (using priority queue)
   - Mark it as visited
   - For each unvisited neighbor:
     - Calculate distance through current city
     - If shorter than known distance, update it
     - Add neighbor to priority queue

3. **Path Reconstruction**
   - Backtrack from destination using "parent" pointers
   - Reverse to get start → destination order

### **Why Dijkstra is Greedy**

- Always selects the **closest unvisited node**
- This is a greedy choice (local optimum)
- Works because **non-negative weights guarantee** that once a city is visited, its shortest path is finalized
- Never needs to revisit a city

### **Time Complexity**

```
O((V + E) log V)

Where:
- V = number of cities (vertices)
- E = number of roads (edges)
- log V = heap operations (push/pop)

For our graph:
- V = 10 cities
- E ≈ 20 roads
- Complexity = O(30 × 3.3) ≈ O(100) - very fast!
```

### **Space Complexity**

```
O(V)

Uses:
- Distance array: O(V)
- Visited set: O(V)
- Priority queue: O(V)
- Previous pointers: O(V)

Total = O(V) = O(10) = constant
```

---

## 📂 File Descriptions

### **Backend Files**

#### `app.py`
- Flask application
- Defines graph of 10 cities with distances
- Endpoints: `GET /` (home), `POST /find-route` (algorithm)
- Returns JSON with path, distance, cities visited

#### `algorithms/dijkstra.py`
- Pure Dijkstra implementation
- Uses `heapq` priority queue
- Handles edge cases (same city, unreachable)
- Detailed comments for learning

### **Frontend Files**

#### `templates/index.html`
- Home page with city selection dropdowns
- Random cities button
- Recent search history display
- Responsive design

#### `templates/result.html`
- Results display page
- Shows path, distance, cities visited
- Algorithm info box
- New search button

#### `static/style.css`
- Dark theme (black background, cyan accents)
- Minimal, modern design
- Responsive for mobile
- Smooth animations and transitions

#### `static/script.js`
- Form validation
- AJAX request to backend
- History management (localStorage)
- Random city selection

---

## 🧪 Test Cases

### Test Case 1: Basic Route
- **From:** Delhi
- **To:** Agra
- **Expected Path:** Delhi → Gurgaon → Jaipur → Agra
- **Expected Distance:** 550 km

### Test Case 2: Same City
- **From:** Delhi
- **To:** Delhi
- **Expected Result:** Error (same city)

### Test Case 3: Random Cities
- Click "Random Cities" button
- Should auto-select two different cities

### Test Case 4: Route History
- Make 3 searches
- Refresh page
- History should persist in localStorage

---

## 🎤 Viva Preparation Guide

### **Questions You Might Get Asked**

1. **What is Dijkstra's Algorithm?**
   - Answer: A greedy algorithm that finds the shortest path from a source to all other vertices in a weighted graph with non-negative weights.

2. **Why is it called a "Greedy" Algorithm?**
   - Answer: Because it always makes the locally optimal choice (selecting the nearest unvisited node) with the hope of finding a global optimum.

3. **What data structure did you use?**
   - Answer: Priority Queue (Min-Heap) implemented with Python's heapq module. This ensures we always get the minimum distance node in O(log V) time.

4. **What is the Time Complexity?**
   - Answer: O((V + E) log V) where V is vertices and E is edges. The log V comes from heap operations.

5. **Can Dijkstra handle negative weights?**
   - Answer: No. With negative weights, we need Bellman-Ford Algorithm instead.

6. **How does path reconstruction work?**
   - Answer: During the algorithm, we store the parent/previous city for each node. At the end, we backtrack from destination to source using these pointers and reverse the result.

7. **What if there's no path between two cities?**
   - Answer: The algorithm will never reach the destination. Our implementation returns an empty path and distance -1.

### **Code Walkthrough (Be Ready to Explain)**

```python
# Priority queue stores (distance, city)
priority_queue = [(0, start)]

# We pop from heap - automatically gives minimum
while priority_queue:
    current_distance, current_city = heapq.heappop(priority_queue)
    
    # Check neighbors and relax edges
    for neighbor, weight in graph[current_city]:
        new_distance = current_distance + weight
        if new_distance < distances[neighbor]:
            # Found shorter path, update it
            distances[neighbor] = new_distance
            heapq.heappush(priority_queue, (new_distance, neighbor))
```

### **Key Points to Emphasize**

- ✅ This is an **educational implementation** (clear, commented, easy to understand)
- ✅ Graph uses **adjacency list** (efficient for sparse graphs)
- ✅ Algorithm is **greedy** but produces **optimal solution** for non-negative weights
- ✅ **Time complexity is reasonable** for small graphs (O(V log V))
- ✅ **Real-world applications**: GPS navigation, network routing, social networks

---

## 🚀 Running the Project

### **Step 1: Terminal Setup**
```bash
cd path/to/project
python -m venv venv  # Create virtual environment (optional but recommended)
source venv/bin/activate  # Activate (Linux/Mac)
# or
venv\Scripts\activate  # Activate (Windows)
```

### **Step 2: Install Dependencies**
```bash
pip install -r requirements.txt
```

### **Step 3: Run Flask**
```bash
python app.py
```

### **Step 4: Open Browser**
```
http://localhost:5000
```

### **Step 5: Use Application**
- Select source and destination
- Click "Find Route"
- View results
- Check history

---

## 🎨 Customization Tips

### **Add More Cities**
1. Edit `app.py` - Add cities to `GRAPH` dictionary
2. Create edges between cities with distances
3. Ensure connectivity (test all paths)

### **Change Distances**
1. Edit weights in `GRAPH` in `app.py`
2. Test with known routes

### **Modify UI Colors**
1. Edit CSS variables in `static/style.css`
   - `--accent-color`: Cyan color
   - `--bg-primary`: Black background
   - `--text-primary`: Light text

---

## 📝 Assignment Submission Checklist

- ✅ All files created (app.py, dijkstra.py, HTML, CSS, JS)
- ✅ Dijkstra algorithm working correctly
- ✅ UI is responsive and dark-themed
- ✅ Error handling for invalid inputs
- ✅ Comments in all code files
- ✅ README.md with full documentation
- ✅ requirements.txt for dependencies
- ✅ Code runs without errors
- ✅ Tested with multiple routes
- ✅ Ready for viva presentation

---

## 🐛 Troubleshooting

### **Issue: "ModuleNotFoundError: No module named 'flask'"**
- **Solution**: `pip install -r requirements.txt`

### **Issue: Port 5000 already in use**
- **Solution**: Edit `app.py` last line: `app.run(debug=True, port=5001)`

### **Issue: Page not loading**
- **Solution**: Check browser console (F12 → Console tab) for JavaScript errors

### **Issue: No routes found between cities**
- **Solution**: Check graph connectivity in `app.py` - add more edges between cities

---

## 📚 References

- **Dijkstra's Algorithm**: https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm
- **Python heapq**: https://docs.python.org/3/library/heapq.html
- **Flask Documentation**: https://flask.palletsprojects.com/

---

## 📄 License

This is a semester project for educational purposes.

---

## ✨ Project Highlights

- 🎓 **Educational**: Easy to understand, well-commented code
- 🎨 **Modern UI**: Dark theme with smooth animations
- 🚀 **Complete**: Ready to run, no setup issues
- 📱 **Responsive**: Works on desktop and mobile
- 🧠 **Algorithm Focus**: DAA concepts clearly demonstrated
- 💾 **History Tracking**: Built-in route history

---

**Good luck with your project! 🚀**

*Created for BTECH 4th Semester DAA Course*
