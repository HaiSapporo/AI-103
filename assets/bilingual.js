(function(){
  var KEY = "ai103.vi";
  function getOn(){
    try { return localStorage.getItem(KEY) !== "0"; } catch(e) { return true; }
  }
  function apply(on){
    document.body.classList.toggle("hide-vi", !on);
    var btn = document.getElementById("viToggle");
    if(btn){
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      btn.textContent = on ? "VN: Bật" : "VN: Tắt";
    }
  }
  apply(getOn());
  var btn = document.getElementById("viToggle");
  if(btn){
    btn.addEventListener("click", function(){
      var next = document.body.classList.contains("hide-vi");
      try { localStorage.setItem(KEY, next ? "1" : "0"); } catch(e) {}
      apply(next);
    });
  }
})();
