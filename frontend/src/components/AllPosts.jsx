import React, { useEffect, useState } from "react";
import Sidebar from "./Sidebar";
import api from "../api/axios"; 
import "../style/Guest.css"; 
import logo from "../assets/logo-removebg-sides-cropped.png";
import Posts from "./Posts"; 

const AllPosts = () => {
  const [posts, setPosts] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchPosts = async () => {
      try {
        const res = await api.get("/user/post/all-posts");
        console.log(res.data)
        setPosts(res.data);
      } 
      catch (err) {
        setError("Could not load posts");
      }
    };
    fetchPosts();
  }, []);

  return (
    <div className="home-page">
      {/* <Sidebar />  */}
      
      <div className="home-main">
        <header className="home-header"> 
          <img src={logo} alt="App Logo" className="home-logo" />
          {/* <div className="nav-bar">
            <a href="/login">
              <button className="home-btn">Login</button>
            </a>
            <a href="/register">
              <button className="home-btn">Register</button>
          </div> */}
        </header>

        <h1 className="home-title">Welcome Back </h1>

        {error && <p className="home-error">{error}</p>}
        
        <Posts posts={posts} isGuest={false} /> 
      </div>
    </div>
  );
};

export default AllPosts;
