const dropzone = document.getElementById("dropzone");
const imageInput = document.getElementById("imageInput");
const previewImg = document.getElementById("previewImg");
const dropzoneText = document.getElementById("dropzoneText");
const form = document.getElementById("visionForm");
const runBtn = document.getElementById("runBtn");
const errorMsg = document.getElementById("errorMsg");
const resultImg = document.getElementById("resultImg");
const resultPlaceholder = document.getElementById("resultPlaceholder");
const metaOut = document.getElementById("metaOut");
const downloadLink = document.getElementById("downloadLink");

let selectedFile = null;

function setPreview(file) {
  selectedFile = file;
  const reader = new FileReader();
  reader.onload = (e) => {
    previewImg.src = e.target.result;
    previewImg.hidden = false;
    dropzoneText.hidden = true;
  };
  reader.readAsDataURL(file);
}

dropzone.addEventListener("click", () => imageInput.click());

imageInput.addEventListener("change", () => {
  if (imageInput.files.length > 0) setPreview(imageInput.files[0]);
});

["dragover", "dragleave", "drop"].forEach((evt) => {
  dropzone.addEventListener(evt, (e) => e.preventDefault());
});

dropzone.addEventListener("dragover", () => dropzone.classList.add("dragover"));
dropzone.addEventListener("dragleave", () => dropzone.classList.remove("dragover"));
dropzone.addEventListener("drop", (e) => {
  dropzone.classList.remove("dragover");
  const file = e.dataTransfer.files[0];
  if (file) {
    imageInput.files = e.dataTransfer.files;
    setPreview(file);
  }
});

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  errorMsg.hidden = true;

  if (!selectedFile) {
    errorMsg.textContent = "Please select an image first.";
    errorMsg.hidden = false;
    return;
  }

  const mode = form.querySelector('input[name="mode"]:checked').value;
  const formData = new FormData();
  formData.append("image", selectedFile);
  formData.append("mode", mode);

  runBtn.disabled = true;
  runBtn.textContent = "Processing...";

  try {
    const res = await fetch("/process", { method: "POST", body: formData });
    const data = await res.json();

    if (!res.ok) {
      throw new Error(data.error || "Processing failed");
    }

    resultImg.src = data.result_url + "?t=" + Date.now();
    resultImg.hidden = false;
    resultPlaceholder.hidden = true;

    metaOut.textContent = JSON.stringify(data.meta, null, 2);
    metaOut.hidden = false;

    downloadLink.href = data.result_url;
    downloadLink.hidden = false;
  } catch (err) {
    errorMsg.textContent = err.message;
    errorMsg.hidden = false;
  } finally {
    runBtn.disabled = false;
    runBtn.textContent = "Run";
  }
});
