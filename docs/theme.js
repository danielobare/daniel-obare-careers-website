(() => {
  const root = document.documentElement;
  const stored = localStorage.getItem("coddcore-theme");
  root.dataset.theme = stored || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");

  document.querySelector("[data-theme-toggle]")?.addEventListener("click", () => {
    const theme = root.dataset.theme === "dark" ? "light" : "dark";
    root.dataset.theme = theme;
    localStorage.setItem("coddcore-theme", theme);
  });
})();
