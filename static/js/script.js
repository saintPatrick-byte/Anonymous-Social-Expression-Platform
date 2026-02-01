function addLike(postId) {
    fetch(`/like/${postId}`, {
        method: "POST"
    })
        .then(response => response.json())
        .then(data => {
            document.getElementById(`likes-${postId}`).innerText = data.likes;
        });
}

function toggleCommentBox(postId) {
    const box = document.getElementById(`comment-box-${postId}`);
    box.style.display = box.style.display === "none" ? "block" : "none";
}

function submitComment(postId) {
    const input = document.getElementById(`comment-input-${postId}`);
    const commentText = input.value;

    const formData = new FormData();
    formData.append("comment", commentText);

    fetch(`/comment/${postId}`, {
        method: "POST",
        body: formData
    })
        .then(response => response.json())
        .then(data => {
            if (!data.error) {
                const commentsList = document.getElementById(`comments-list-${postId}`);

                // Rewrite comments
                commentsList.innerHTML = "";
                data.comments.forEach(c => {
                    commentsList.innerHTML += `<p>• ${c}</p>`;
                });

                input.value = "";
            }
        });
}