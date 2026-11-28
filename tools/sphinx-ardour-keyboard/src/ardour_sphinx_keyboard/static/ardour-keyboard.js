(() => {
  const platform = navigator.userAgentData?.platform || navigator.platform || "";
  if (/mac|iphone|ipad|ipod/i.test(platform)) {
    document.documentElement.classList.add("mac");
  }
})();
