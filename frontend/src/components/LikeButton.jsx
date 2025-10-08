import React, { useState } from "react";
import api from "../api/axios";
import "../style/LikeButton.css";

const LikeButton = ({ postId, initialCount, initialLiked, isGuest }) => {
  const [liked, setLiked] = useState(initialLiked);
  const [likeCount, setLikeCount] = useState(initialCount);
  const [animating, setAnimating] = useState(false);

  const handleLike = async () => {
    if (isGuest) {
      alert("Create an account to like a post!");
      return;
    }

    try {
      const res = await api.post(`/user/like/${postId}`);

      if (res.data.message === "Post liked") {
        setLiked(true);
        setLikeCount((prev) => prev + 1);
      } else {
        setLiked(false);
        setLikeCount((prev) => prev - 1);
      }

    } 
    catch (err) {
      console.error("Error liking post:", err);
      alert("Could not like post. Try again.");
    }
  };

  return (
    <button
      className={`like-button ${liked ? "liked" : ""}`}
      onClick={handleLike}
    >
      <i className={liked ? "fi fi-ss-heart" : "fi fi-rs-heart"}></i> {likeCount}
    </button>
  );
};

export default LikeButton;
