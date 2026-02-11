import { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import './ChatWindow.css';

const ChatWindow = () => {
    const [messages, setMessages] = useState([
        {
            role: 'assistant',
            content: 'Hello! I\'m your HealthClear AI assistant. I can help you with:\n\n• Understanding medical procedures\n• Finding healthcare providers\n• Estimating treatment costs\n• Verifying hospital bills\n• General healthcare guidance\n\nHow can I assist you today?',
            timestamp: new Date()
        }
    ]);
    const [inputMessage, setInputMessage] = useState('');
    const [isTyping, setIsTyping] = useState(false);
    const [suggestedActions, setSuggestedActions] = useState([]);
    const messagesEndRef = useRef(null);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages]);

    const quickQuestions = [
        "What is knee replacement surgery?",
        "How much does angioplasty cost in Pune?",
        "Find cardiology hospitals in Mumbai",
        "What should I check on my hospital bill?"
    ];

    const handleSendMessage = async () => {
        if (!inputMessage.trim()) return;

        const userMessage = {
            role: 'user',
            content: inputMessage,
            timestamp: new Date()
        };

        setMessages(prev => [...prev, userMessage]);
        setInputMessage('');
        setIsTyping(true);

        try {
            const response = await axios.post('http://localhost:8000/api/ai/chat', {
                messages: [
                    ...messages.map(m => ({ role: m.role, content: m.content })),
                    { role: 'user', content: inputMessage }
                ],
                context: {
                    user_location: 'Pune'
                }
            });

            const assistantMessage = {
                role: 'assistant',
                content: response.data.response,
                timestamp: new Date()
            };

            setMessages(prev => [...prev, assistantMessage]);
            setSuggestedActions(response.data.suggested_actions || []);
        } catch (error) {
            console.error('Error sending message:', error);
            const errorMessage = {
                role: 'assistant',
                content: 'Sorry, I encountered an error. Please make sure the Grok API key is configured correctly.',
                timestamp: new Date()
            };
            setMessages(prev => [...prev, errorMessage]);
        } finally {
            setIsTyping(false);
        }
    };

    const handleQuickQuestion = (question) => {
        setInputMessage(question);
    };

    const handleKeyPress = (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSendMessage();
        }
    };

    const handleActionClick = (action) => {
        const actionMessages = {
            'verify_bill': 'I need help verifying my hospital bill',
            'estimate_cost': 'I want to estimate the cost of a medical procedure',
            'search_providers': 'I need to find healthcare providers',
            'learn_more': 'Tell me more about healthcare costs in India'
        };

        setInputMessage(actionMessages[action] || '');
    };

    const formatTime = (date) => {
        return new Date(date).toLocaleTimeString('en-US', {
            hour: '2-digit',
            minute: '2-digit'
        });
    };

    return (
        <div className="chat-window-container">
            <div className="chat-header">
                <div className="chat-header-content">
                    <div className="chat-avatar">🤖</div>
                    <div className="chat-header-text">
                        <h3>HealthClear AI Assistant</h3>
                        <p className="chat-status">
                            <span className="status-dot"></span>
                            Online
                        </p>
                    </div>
                </div>
                <div className="chat-header-actions">
                    <button className="header-action-btn" title="Clear chat">
                        🗑️
                    </button>
                </div>
            </div>

            <div className="chat-messages">
                {messages.map((message, index) => (
                    <div
                        key={index}
                        className={`message ${message.role === 'user' ? 'message-user' : 'message-assistant'}`}
                    >
                        <div className="message-avatar">
                            {message.role === 'user' ? '👤' : '🤖'}
                        </div>
                        <div className="message-content">
                            <div className="message-text">{message.content}</div>
                            <div className="message-time">{formatTime(message.timestamp)}</div>
                        </div>
                    </div>
                ))}

                {isTyping && (
                    <div className="message message-assistant">
                        <div className="message-avatar">🤖</div>
                        <div className="message-content">
                            <div className="typing-indicator">
                                <span></span>
                                <span></span>
                                <span></span>
                            </div>
                        </div>
                    </div>
                )}

                <div ref={messagesEndRef} />
            </div>

            {suggestedActions.length > 0 && (
                <div className="suggested-actions">
                    <p className="suggested-label">Suggested actions:</p>
                    <div className="action-buttons">
                        {suggestedActions.map((action, index) => (
                            <button
                                key={index}
                                className="action-button"
                                onClick={() => handleActionClick(action)}
                            >
                                {action === 'verify_bill' && '📄 Verify Bill'}
                                {action === 'estimate_cost' && '💰 Estimate Cost'}
                                {action === 'search_providers' && '🏥 Find Providers'}
                                {action === 'learn_more' && '📚 Learn More'}
                            </button>
                        ))}
                    </div>
                </div>
            )}

            {messages.length === 1 && (
                <div className="quick-questions">
                    <p className="quick-label">Quick questions:</p>
                    <div className="quick-buttons">
                        {quickQuestions.map((question, index) => (
                            <button
                                key={index}
                                className="quick-button"
                                onClick={() => handleQuickQuestion(question)}
                            >
                                {question}
                            </button>
                        ))}
                    </div>
                </div>
            )}

            <div className="chat-input-container">
                <textarea
                    className="chat-input"
                    placeholder="Ask me anything about healthcare..."
                    value={inputMessage}
                    onChange={(e) => setInputMessage(e.target.value)}
                    onKeyPress={handleKeyPress}
                    rows="1"
                />
                <button
                    className="send-button"
                    onClick={handleSendMessage}
                    disabled={!inputMessage.trim() || isTyping}
                >
                    {isTyping ? '⏳' : '📤'}
                </button>
            </div>

            <div className="chat-disclaimer">
                ⚠️ For informational purposes only. Consult healthcare professionals for medical advice.
            </div>
        </div>
    );
};

export default ChatWindow;
