import React from 'react';
export default function Modal({open,onClose,title,children}){if(!open)return null;return <div className="modalbg" onClick={onClose}><div className="modal" onClick={e=>e.stopPropagation()}><div className="modalhead"><h2>{title}</h2><button onClick={onClose}>×</button></div>{children}</div></div>}
