import React from "react";
import "../style/Sidebar.css"; 

const Sidebar = () => {
  return (
    <div className="sidebar">
      <ul>
        <li className="User-Initial">
          <a href="#">
            <span className="icon">
              <i className="fi fi-sr-square-a"></i>
            </span>
            <span className="text">User</span>
          </a>
        </li>
        <li className="Home">
          <a href="#">
            <span className="icon">
              <i className="fi fi-sr-home"></i>
            </span>
            <span className="text">Home</span>
          </a>
        </li>
        <li>
          <a href="#">
            <span className="icon">
              <i className="fi fi-sr-wallet"></i>
            </span>
            <span className="text">Wallet</span>
          </a>
        </li>
        <li>
          <a href="#">
            <span className="icon">
              <i className="fi fi-sr-stats"></i>
            </span>
            <span className="text">Statistics</span>
          </a>
        </li>
        <li>
          <a href="#">
            <span className="icon">
              <i className="fi fi-sr-circle-user"></i>
            </span>
            <span className="text">Profile</span>
          </a>
        </li>
        <li>
          <a href="#">
            <span className="icon">
              <i className="fi fi-sr-copy-alt"></i>
            </span>
            <span className="text">Document</span>
          </a>
        </li>
      </ul>
    </div>
  );
};

export default Sidebar;
