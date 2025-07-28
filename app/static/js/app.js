const form   = document.getElementById("form");
const input  = document.getElementById("inputBox");
let history  = [];
let currentPageHtml = "";

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const msg = input.value.trim();
  if (!msg) return;

  // Clear input and disable it during processing
  input.value = "";
  input.disabled = true;

  // Get current page HTML for context
  const currentHtml = document.documentElement.outerHTML;

  const fd = new FormData();
  
  // Enhanced message with context
  let contextualMessage = msg;
  if (currentPageHtml && currentPageHtml !== currentHtml) {
    contextualMessage = `Current page HTML:\n${currentHtml}\n\nUser request: ${msg}\n\nPlease modify the existing page to fulfill this request.`;
  } else {
    contextualMessage = `Create a new page: ${msg}`;
  }
  
  fd.append("message", contextualMessage);
  fd.append("history_json", JSON.stringify(history));

  try {
    const resp = await fetch("/api/generate", { method: "POST", body: fd });
    
    if (!resp.ok) {
      throw new Error(`HTTP error! status: ${resp.status}`);
    }

    const result = await resp.json();
    
    if (result.error) {
      throw new Error(result.error);
    }
    
    if (result.html) {
      // Update history
      history.push({ role: "user", content: msg });
      history.push({ role: "assistant", content: result.html });
      
      // Store current page HTML for next iteration
      currentPageHtml = result.html;
      
      // Replace whole DOM with generated HTML
      document.open();
      document.write(result.html);
      document.close();
    }
    
  } catch (error) {
    console.error("Error:", error);
    alert("Error: " + error.message);
    // Re-enable input on error
    input.disabled = false;
    input.focus();
  }
});