const api = import.meta.env.VITE_API_URL || 'http://localhost:8000';
document.body.dataset.api = api;
fetch(`${api}/api/hello?name=Pakistan`)
  .then((r) => r.json())
  .then((j) => { document.getElementById('out').textContent = `${j.message} (backend ${j.version}, ${api})`; })
  .catch((e) => { document.getElementById('out').textContent = `Backend not reachable at ${api}: ${e}`; });
