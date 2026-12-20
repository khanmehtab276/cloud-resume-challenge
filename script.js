// Mobile navigation
const menuButton = document.querySelector(".menu-toggle");
const navLinks = document.querySelector(".nav-links");

if (menuButton && navLinks) {
  menuButton.addEventListener("click", () => {
    const isOpen = navLinks.classList.toggle("open");
    menuButton.setAttribute("aria-expanded", String(isOpen));
  });

  // Close the menu after selecting a navigation link.
  navLinks.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      navLinks.classList.remove("open");
      menuButton.setAttribute("aria-expanded", "false");
    });
  });
}

// Keep the footer year up to date.
const yearElement = document.querySelector("#year");

if (yearElement) {
  yearElement.textContent = new Date().getFullYear();
}

// Visitor counter
const visitorCountElement = document.querySelector("#visitor-count");

// We'll add the API Gateway URL after creating the backend.
const API_URL = "https://9oar6dgkh1.execute-api.ap-south-1.amazonaws.com/visitors";

async function updateVisitorCount() {
  if (!visitorCountElement || !API_URL) return;

  try {
    const response = await fetch(API_URL);

    if (!response.ok) {
      throw new Error(`HTTP error: ${response.status}`);
    }

    const data = await response.json();
    const result = typeof data.body === "string" ? JSON.parse(data.body) : data;

    visitorCountElement.textContent = result.count.toLocaleString("en-IN");
  } catch (error) {
    console.error("Unable to fetch visitor count:", error);
    visitorCountElement.textContent = "—";
  }
}

updateVisitorCount();