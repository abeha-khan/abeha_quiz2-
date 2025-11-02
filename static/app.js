async function pingApi() {
	const out = document.getElementById("output");
	out.textContent = "Loading...";
	try {

		const base = (location.protocol === 'file:') ? 'http://localhost:8000' : location.origin;
		const res = await fetch(`${base}/api/time`);
		if (!res.ok) throw new Error(`HTTP ${res.status}`);
		const data = await res.json();
		out.textContent = JSON.stringify(data, null, 2);
	} catch (err) {
		out.textContent = `Failed to fetch: ${err.message}`;
	}
}


document.getElementById("pingBtn").addEventListener("click", pingApi);