document.addEventListener("DOMContentLoaded", () => {
    const fileInput = document.getElementById("id_avatar");
    const avatarPreview = document.getElementById("avatarPreview");
    const fileNameLabel = document.getElementById("fileNameLabel");

    if (fileInput) {
        fileInput.addEventListener("change", (event) => {
            const file = event.target.files[0];
            if (!file) return;

            fileNameLabel.textContent = file.name;

            const reader = new FileReader();
            reader.onload = (e) => {
                avatarPreview.src = e.target.result;
            };
            reader.readAsDataURL(file);
        });
    }
});