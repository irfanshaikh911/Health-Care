import { useState } from 'react';
import axios from 'axios';
import './ProviderSearch.css';

const ProviderSearch = ({ showNotification }) => {
    const [filters, setFilters] = useState({
        city: 'Pune',
        specialty: '',
        minRating: 0,
        insurance: '',
        sortBy: 'rating'
    });

    const [results, setResults] = useState([]);
    const [loading, setLoading] = useState(false);
    const [selectedProvider, setSelectedProvider] = useState(null);

    const specialties = [
        'Cardiology', 'Orthopedics', 'Neurology', 'Pediatrics',
        'Oncology', 'Dermatology', 'Ophthalmology', 'ENT'
    ];

    const insuranceProviders = [
        'Star Health', 'HDFC ERGO', 'ICICI Lombard', 'Max Bupa', 'Care Health'
    ];

    const handleSearch = async () => {
        setLoading(true);
        try {
            const response = await axios.post('http://localhost:8000/api/providers/search', filters);
            setResults(response.data.providers || []);
            showNotification(`Found ${response.data.providers?.length || 0} providers`, 'success');
        } catch (error) {
            console.error('Search error:', error);
            showNotification('Error searching providers', 'error');
            // Fallback mock data
            setResults(getMockProviders());
        } finally {
            setLoading(false);
        }
    };

    const getMockProviders = () => [
        {
            id: '1',
            name: 'Ruby Hall Clinic',
            specialty: 'Multi-Specialty',
            city: 'Pune',
            rating: 4.8,
            reviews: 1250,
            distance: '2.5 km',
            acceptsInsurance: true,
            image: '🏥'
        },
        {
            id: '2',
            name: 'Sahyadri Hospital',
            specialty: 'Multi-Specialty',
            city: 'Pune',
            rating: 4.7,
            reviews: 980,
            distance: '3.2 km',
            acceptsInsurance: true,
            image: '🏥'
        },
        {
            id: '3',
            name: 'Deenanath Mangeshkar Hospital',
            specialty: 'Multi-Specialty',
            city: 'Pune',
            rating: 4.6,
            reviews: 850,
            distance: '4.1 km',
            acceptsInsurance: true,
            image: '🏥'
        }
    ];

    return (
        <div className="provider-search-screen">
            <div className="search-header">
                <h1 className="page-title gradient-text">Find Healthcare Providers</h1>
                <p className="page-description">Search and compare providers based on your needs</p>
            </div>

            {/* Search Filters */}
            <div className="search-filters glass">
                <div className="filter-grid">
                    <div className="filter-group">
                        <label className="filter-label">City</label>
                        <select
                            className="filter-input"
                            value={filters.city}
                            onChange={(e) => setFilters({ ...filters, city: e.target.value })}
                        >
                            <option value="Pune">Pune</option>
                            <option value="Mumbai">Mumbai</option>
                        </select>
                    </div>

                    <div className="filter-group">
                        <label className="filter-label">Specialty</label>
                        <select
                            className="filter-input"
                            value={filters.specialty}
                            onChange={(e) => setFilters({ ...filters, specialty: e.target.value })}
                        >
                            <option value="">All Specialties</option>
                            {specialties.map(spec => (
                                <option key={spec} value={spec}>{spec}</option>
                            ))}
                        </select>
                    </div>

                    <div className="filter-group">
                        <label className="filter-label">Minimum Rating</label>
                        <div className="rating-filter">
                            {[0, 3, 4, 4.5].map(rating => (
                                <button
                                    key={rating}
                                    className={`rating-btn ${filters.minRating === rating ? 'active' : ''}`}
                                    onClick={() => setFilters({ ...filters, minRating: rating })}
                                >
                                    {rating === 0 ? 'Any' : `${rating}+ ⭐`}
                                </button>
                            ))}
                        </div>
                    </div>

                    <div className="filter-group">
                        <label className="filter-label">Insurance</label>
                        <select
                            className="filter-input"
                            value={filters.insurance}
                            onChange={(e) => setFilters({ ...filters, insurance: e.target.value })}
                        >
                            <option value="">Any Insurance</option>
                            {insuranceProviders.map(ins => (
                                <option key={ins} value={ins}>{ins}</option>
                            ))}
                        </select>
                    </div>
                </div>

                <button
                    className="btn btn-primary btn-large search-btn"
                    onClick={handleSearch}
                    disabled={loading}
                >
                    {loading ? (
                        <>
                            <div className="spinner"></div>
                            <span>Searching...</span>
                        </>
                    ) : (
                        <>
                            <span>🔍</span>
                            <span>Search Providers</span>
                        </>
                    )}
                </button>
            </div>

            {/* Results */}
            {loading ? (
                <div className="loading-results">
                    <div className="spinner-large"></div>
                    <p>Finding the best providers for you...</p>
                </div>
            ) : results.length > 0 ? (
                <div className="results-section">
                    <div className="results-header">
                        <h2>Found {results.length} Providers</h2>
                        <select
                            className="sort-select"
                            value={filters.sortBy}
                            onChange={(e) => setFilters({ ...filters, sortBy: e.target.value })}
                        >
                            <option value="rating">Highest Rated</option>
                            <option value="reviews">Most Reviews</option>
                            <option value="distance">Nearest</option>
                        </select>
                    </div>

                    <div className="provider-grid">
                        {results.map((provider, index) => (
                            <div
                                key={provider.id}
                                className="provider-card glass scale-in"
                                style={{ animationDelay: `${index * 0.1}s` }}
                                onClick={() => setSelectedProvider(provider)}
                            >
                                <div className="provider-image">{provider.image}</div>

                                <div className="provider-info">
                                    <h3 className="provider-name">{provider.name}</h3>
                                    <p className="provider-specialty">{provider.specialty}</p>

                                    <div className="provider-meta">
                                        <span className="meta-item">
                                            <span className="meta-icon">⭐</span>
                                            <span>{provider.rating}</span>
                                            <span className="meta-secondary">({provider.reviews} reviews)</span>
                                        </span>
                                        <span className="meta-item">
                                            <span className="meta-icon">📍</span>
                                            <span>{provider.distance}</span>
                                        </span>
                                    </div>

                                    {provider.acceptsInsurance && (
                                        <div className="insurance-badge">
                                            <span>✓</span>
                                            <span>Accepts Insurance</span>
                                        </div>
                                    )}
                                </div>

                                <div className="provider-actions">
                                    <button className="btn btn-secondary btn-sm">View Details</button>
                                    <button className="btn btn-primary btn-sm">Book Appointment</button>
                                </div>

                                <div className="card-glow"></div>
                            </div>
                        ))}
                    </div>
                </div>
            ) : (
                <div className="empty-state">
                    <div className="empty-icon">🔍</div>
                    <h3>No providers found</h3>
                    <p>Try adjusting your filters or search criteria</p>
                </div>
            )}
        </div>
    );
};

export default ProviderSearch;
