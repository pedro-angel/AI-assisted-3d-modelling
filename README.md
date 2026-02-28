# Parametric 3D Modeling with Blender & MCP

This project provides a robust environment for developing parametric 3D models using Blender's Python API (`bpy`) and the Model Context Protocol (MCP). By connecting Blender to AI agents via MCP, you can fluidly create, manipulate, and generate 3D models using natural language through rerunable python scripts ensuring consistency and version control.

## 🌟 Features
- Code-driven 3D modeling using `bpy`.
- Integration with AI Assistants (Antigravity, Claude) via the Blender MCP Server.
- Configured for modern developer workflows using VS Code.

## 🛠️ Prerequisites
- [Blender](https://www.blender.org/download/) (3.0 or newer)
- [Python 3.10+](https://www.python.org/downloads/)
- `uv` or `pip` for Python package management
- [Git](https://git-scm.com/)

## 🚀 Step-by-Step Tutorial 

### Step 1: Clone the Repository
Clone this repository to your local machine to get started:
```bash
git clone <repository-url>
cd cthulhu
```
*(Note: Replace `<repository-url>` with the actual URL once the repo is published)*

### Step 2: Set Up the Python Environment
To enable proper code completion for Blender's Python API (`bpy`) in your IDE, set up a virtual Python environment and install the required packages (like `fake-bpy-module`).

```bash
# Create a virtual environment
python3 -m venv venv

# Activate it (macOS/Linux)
source venv/bin/activate
# Or on Windows: venv\Scripts\activate

# Install dependencies for autocomplete
pip install -r requirements.txt
```

### Step 3: Install and Configure Blender
1. Download and install [Blender](https://www.blender.org/download/).
2. Open Blender, navigate to **Edit > Preferences > Interface**, and enable **Developer Extras** and **Python Tooltips**.
3. Familiarize yourself with the **Scripting** workspace in Blender.

### Step 4: IDE Configuration (VS Code)
For the best developer experience, we recommend using Visual Studio Code.

1. **Open the project**:
   ```bash
   code .
   ```
2. **Install Extensions**:
   - The official [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python).
   - The **[Blender Development](https://marketplace.visualstudio.com/items?itemName=JacquesLucke.blender-development)** extension by Jacques Lucke.
3. **Configure Settings**:
   The `.vscode/settings.json` is already bound to the local `venv` directory. This naturally provisions autocomplete for `bpy` out of the box when you select the virtual environment Python interpreter.
4. **Running Scripts**:
   - Press `Cmd+Shift+P` (or `Ctrl+Shift+P` on Windows) and type `Blender: Start`.
   - Elect your target Blender executable.
   - Open any scripting file (e.g., `disc_blender.py`) and use `Cmd+Shift+P` -> `Blender: Run Script` to execute it directly inside Blender.

### Step 5: Configuring the Blender MCP Server
The Model Context Protocol (MCP) server allows AI agents seamlessly interact with your Blender socket instance.

#### 1. Setting up the MCP Addon in Blender
1. Download the Blender MCP Addon (e.g., from an official MCP integrations repository like [blender-mcp](https://github.com/ahujasid/blender-mcp)).
2. In Blender, go to **Edit > Preferences > Add-ons**.
3. Click **Install...**, navigate to the downloaded Python script, install, and enable the add-on.

#### 2. Configuring Antigravity
To configure Antigravity (or Claude Desktop) to invoke the Blender MCP Server, link the MCP server locally.

For **Antigravity**, append the following JSON setting to the MCP server's configuration file (usually found at `~/.gemini/antigravity/mcp.json` or within the application's configuration UI):

```json
{
  "mcpServers": {
    "blender": {
      "command": "uvx",
      "args": ["blender-mcp"]
    }
  }
}
```
*Tip: Make sure you have `uv` installed via `pip install uv` so that `uvx` can spontaneously spin up the MCP server environment.*

## 📁 Project Scripts
The repository includes several parametric model scripts that serve as examples of how to generate different 3D geometries.

- **`disc_blender.py`**: Generates a parametric disc with a **convex (fully rounded)** side wall profile. This results in a "pill-like" or "beveled" edge.
- **`neg_disc_blender.py`**: Generates a parametric disc with a **concave (inward rounded)** side wall profile. This creates a "grooved" or "hourglass" effect on its edge.
- **`var_neg_disc_blender.py`**: A more advanced version that generates a disc with vertical **rims** and a customizable **concave wall radius**. This allows for precise control over the depth and height of the edge cutout.

## 🎨 Creating New Models

To construct a new parametric model:
1. With **Antigravity** successfully hooked with MCP, you can prompt interactively: *"Extrude a cylinder parametric logic to form a 25mm thick base, and run it directly in Blender"* The agent will parse layout directives and remotely manifest them inside Blender!
2. You can iterate on the model by providing feedback to the agent, for example: *"Make the base thicker and add a fillet to the top edge"* and the agent will update the python model script and re-run it in Blender.

## 📚 Best Practices & References
- **Modularity**: Split convoluted calculations into separate helper methods.
- **Idempotency**: Always guarantee your script clears the environment or overwrites to precise collections preventing overlapping meshes on multiple script runs.
- **Parametrization**: Parameterize key dimensions, tolerances, and radii at the top configuration block of your `.py` scripts to allow easier rapid iterations.
- **References**:
  - [Blender Python API Documentation](https://docs.blender.org/api/current/info_quickstart.html)
  - [Model Context Protocol Introduction](https://modelcontextprotocol.io/)
  - [Blender Stack Exchange](https://blender.stackexchange.com/)

## **DISCLAIMER** 😉
Yes, this README was AI generated, so any corrections are welcome.