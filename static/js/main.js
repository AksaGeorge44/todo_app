document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('.toggle-btn').forEach(btn => {
    btn.addEventListener('click', function (e) {
      const id = this.dataset.id;
      // send POST to toggle endpoint using fetch and CSRF token
      const csrftoken = getCookie('csrftoken');
      fetch(`/todo/${id}/toggle/`, {
        method: 'POST',
        headers: {
          'X-CSRFToken': csrftoken,
          'Accept': 'text/html',
        }
      }).then(() => {
        // quick UI flip (or just reload)
        window.location.reload();
      });
    });
  });
});

// helper to get CSRF cookie
function getCookie(name) {
  let cookieValue = null;
  if (document.cookie && document.cookie !== '') {
    const cookies = document.cookie.split(';');
    for (let cookie of cookies) {
      cookie = cookie.trim();
      if (cookie.startsWith(name + '=')) {
        cookieValue = decodeURIComponent(cookie.slice(name.length + 1));
        break;
      }
    }
  }
  return cookieValue;
}
