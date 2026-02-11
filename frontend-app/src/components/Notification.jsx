import { useEffect } from 'react';
import './Notification.css';

const Notification = ({ message, type = 'success', onClose }) => {
    useEffect(() => {
        const timer = setTimeout(onClose, 5000);
        return () => clearTimeout(timer);
    }, [onClose]);

    const icons = {
        success: '✅',
        error: '❌',
        warning: '⚠️',
        info: 'ℹ️',
    };

    return (
        <div className={`notification notification-${type} slide-in-right`}>
            <div className="notification-icon">{icons[type]}</div>
            <div className="notification-content">
                <p className="notification-message">{message}</p>
            </div>
            <button className="notification-close" onClick={onClose}>
                ✕
            </button>
            <div className="notification-progress"></div>
        </div>
    );
};

export default Notification;
