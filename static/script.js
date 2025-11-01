const uploadArea = document.getElementById("uploadArea");
const fileInput = document.getElementById("fileInput");
const imagesContainer = document.getElementById("imagesContainer");
const originalImage = document.getElementById("originalImage");
const resultImage = document.getElementById("resultImage");
const loader = document.getElementById("loader");
const actions = document.getElementById("actions");
const downloadBtn = document.getElementById("downloadBtn");
const newImageBtn = document.getElementById("newImageBtn");
const errorMessage = document.getElementById("errorMessage");

let processedImageBlob = null;

// Click to upload
uploadArea.addEventListener("click", () => {
  fileInput.click();
});

// File input change
fileInput.addEventListener("change", (e) => {
  const file = e.target.files[0];
  if (file) {
    handleFile(file);
  }
});

// Drag and drop
uploadArea.addEventListener("dragover", (e) => {
  e.preventDefault();
  uploadArea.classList.add("dragover");
});

uploadArea.addEventListener("dragleave", () => {
  uploadArea.classList.remove("dragover");
});

uploadArea.addEventListener("drop", (e) => {
  e.preventDefault();
  uploadArea.classList.remove("dragover");

  const file = e.dataTransfer.files[0];
  if (file && file.type.startsWith("image/")) {
    handleFile(file);
  } else {
    showError("Por favor sube un archivo de imagen válido");
  }
});

function handleFile(file) {
  // Validate file size (16MB)
  if (file.size > 16 * 1024 * 1024) {
    showError("El archivo es demasiado grande. Máximo 16MB");
    return;
  }

  // Show original image
  const reader = new FileReader();
  reader.onload = (e) => {
    originalImage.src = e.target.result;
    imagesContainer.style.display = "flex";
    uploadArea.style.display = "none";
    errorMessage.style.display = "none";

    // Reset result
    resultImage.style.display = "none";
    loader.style.display = "flex";
    actions.style.display = "none";

    // Process image
    processImage(file);
  };
  reader.readAsDataURL(file);
}

async function processImage(file) {
  const formData = new FormData();
  formData.append("image", file);

  try {
    const response = await fetch("/remove-background", {
      method: "POST",
      body: formData,
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.error || "Error al procesar la imagen");
    }

    const blob = await response.blob();
    processedImageBlob = blob;

    const imageUrl = URL.createObjectURL(blob);
    resultImage.src = imageUrl;
    resultImage.style.display = "block";
    loader.style.display = "none";
    actions.style.display = "flex";
  } catch (error) {
    loader.style.display = "none";
    showError(error.message);
  }
}

function showError(message) {
  errorMessage.textContent = message;
  errorMessage.style.display = "block";
  setTimeout(() => {
    errorMessage.style.display = "none";
  }, 5000);
}

// Download button
downloadBtn.addEventListener("click", () => {
  if (processedImageBlob) {
    const url = URL.createObjectURL(processedImageBlob);
    const a = document.createElement("a");
    a.href = url;
    const date = new Date();
    const timestamp =
      date.getFullYear().toString() +
      (date.getMonth() + 1).toString().padStart(2, "0") +
      date.getDate().toString().padStart(2, "0") +
      "_" +
      date.getHours().toString().padStart(2, "0") +
      date.getMinutes().toString().padStart(2, "0") +
      date.getSeconds().toString().padStart(2, "0");
    a.download = `imagen_sin_fondo_${timestamp}.png`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  }
});

// New image button
newImageBtn.addEventListener("click", () => {
  fileInput.value = "";
  imagesContainer.style.display = "none";
  uploadArea.style.display = "block";
  actions.style.display = "none";
  processedImageBlob = null;
  errorMessage.style.display = "none";
});
