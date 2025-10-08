import React, { useState } from "react";
import api from "../api/axios";
import "../style/CommentButton.css"

const CommentButton = ({ postId, count, isGuest }) => {
  const [showInput, setShowInput] = useState(false);
  const [comment, setComment] = useState("");
  const [commentsCount, setCommentsCount] = useState(count);

  const handleClick = () => {
    if (isGuest) {
      alert("Create an account to comment!");
    } else {
      setShowInput((prev) => !prev);
    }
  };

  const handleSubmit = async () => {
    if (!comment.trim()) return;
    try {
      const res = await api.post(`/user/comment/create/${postId}`, {
        content: comment,
      });
      setComment("");
      setCommentsCount((prev) => prev + 1);
      setShowInput(false);
    } catch (err) {
      console.error("Error creating comment:", err);
      alert("Could not post comment. Try again.");
    }
  };

  return (
    <div className="comment-section">
      <button className="comment-button" onClick={handleClick}>
        <i className="fi fi-rs-comment-dots"></i> {commentsCount}
      </button>

      {!isGuest && showInput && (
        <div className="comment-input">
          <input
            type="text"
            value={comment}
            onChange={(e) => setComment(e.target.value)}
            placeholder="Type your comment..."
          />
          <button onClick={handleSubmit}>Submit</button>
        </div>
      )}
    </div>
  );
};

export default CommentButton;
