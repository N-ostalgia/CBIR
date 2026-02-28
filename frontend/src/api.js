const API_URL = "http://localhost:5000";

export async function searchByImage(file, topK = 10) {
  const formData = new FormData();
  formData.append("image", file);
  formData.append("top_k", topK);

  const response = await fetch(`${API_URL}/api/search`, {
    method: "POST",
    body: formData
  });

  return response.json();
}

export { API_URL };
