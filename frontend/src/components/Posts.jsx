
import React from "react";
import "../style/Post.css";
import LikeButton from "./LikeButton.jsx";
import CommentButton from "./CommentButton.jsx";

const Posts = ({ posts, isGuest }) => (
  <div className="posts-container">
    <ul className="posts-unordered-list">
      {posts.map(post => (
        <li key={post.post_id} className="post-subsection">
          <div className="post-user-profile-container">
            <div className="post-user-profile"></div>
            <p className="post-contents">{post.username}</p>
          </div>
          <div className="post-contents">
            <p>{post.content}</p>
            <small>
              <LikeButton postId={post.post_id} initialCount={post.like_count} isGuest={isGuest} />
              <CommentButton
                  postId={post.post_id}
                  count={post.comment_count}
                  isGuest={isGuest}
/>
            </small>
          </div>
        </li>
      ))}
    </ul>
  </div>
);

export default Posts;

