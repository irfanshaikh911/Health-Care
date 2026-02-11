"""
Pydantic Schemas for API Request/Response Validation
"""

from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime, date
from enum import Enum


# ============================================================================
# Enums
# ============================================================================

class RoomCategory(str, Enum):
    """Hospital room categories"""
    GW = "GW"  # General Ward
    SEMI_PVT = "SEMI-PVT"  # Semi-Private
    PVT = "PVT"  # Private
    DELX = "DELX"  # Deluxe
    ICU = "ICU"  # Intensive Care Unit


class InsuranceType(str, Enum):
    """Insurance types"""
    NONE = "none"
    AYUSHMAN_BHARAT = "ayushman_bharat"
    PRIVATE = "private"
    CORPORATE = "corporate"


class ProcedureCategory(str, Enum):
    """Procedure categories"""
    ORTHOPEDIC = "orthopedic"
    CARDIOLOGY = "cardiology"
    GENERAL_SURGERY = "general_surgery"
    MATERNITY = "maternity"
    DIAGNOSTICS = "diagnostics"


class ComplianceLevel(str, Enum):
    """BIS compliance levels"""
    FULLY_COMPLIANT = "Fully Compliant"
    PARTIALLY_COMPLIANT = "Partially Compliant"
    NON_COMPLIANT = "Non-Compliant"


# ============================================================================
# Cost Estimation Schemas
# ============================================================================

class LocationInput(BaseModel):
    """Location information for cost estimation"""
    city: str = Field(..., description="City name (Pune or Mumbai)")
    area: str = Field(..., description="Specific area/locality")
    hospital_id: Optional[str] = Field(None, description="Specific hospital ID")


class InsuranceInput(BaseModel):
    """Insurance information"""
    type: InsuranceType
    provider: Optional[str] = None
    coverage_percent: Optional[float] = Field(None, ge=0, le=100)
    deductible: Optional[float] = Field(None, ge=0)
    policy_limit: Optional[float] = Field(None, ge=0)


class PatientProfile(BaseModel):
    """Patient profile for complexity calculation"""
    age: int = Field(..., ge=0, le=120)
    comorbidities: List[str] = Field(default_factory=list)
    emergency: bool = False


class CostEstimationRequest(BaseModel):
    """Request for cost estimation"""
    procedure_type: str
    location: LocationInput
    room_category: RoomCategory
    duration_days: int = Field(..., ge=1)
    insurance: Optional[InsuranceInput] = None
    patient_profile: Optional[PatientProfile] = None


class CostBreakdown(BaseModel):
    """Detailed cost breakdown"""
    surgery_and_surgeon: float
    anesthesia: float
    ot_charges: float
    implant: Optional[float] = 0
    room_and_nursing: float
    diagnostics: float
    medications: float
    physiotherapy: Optional[float] = 0
    location_adjustment: float
    complexity_adjustment: float


class InsuranceCoverage(BaseModel):
    """Insurance coverage details"""
    covered_amount: float
    deductible_applied: float
    out_of_pocket: float


class CostRange(BaseModel):
    """Cost range estimate"""
    low: float
    average: float
    high: float


class CostEstimationResponse(BaseModel):
    """Response for cost estimation"""
    total_estimated_cost: float
    breakdown: CostBreakdown
    insurance_coverage: Optional[InsuranceCoverage] = None
    cost_range: CostRange
    confidence_level: str
    last_updated: str


# ============================================================================
# Provider/Hospital Schemas
# ============================================================================

class Location(BaseModel):
    """Location information"""
    city: str
    area: str
    address: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    tier: int = Field(..., ge=1, le=3, description="Location tier (1=premium, 2=mid, 3=budget)")


class Rating(BaseModel):
    """Rating information"""
    overall: float = Field(..., ge=0, le=5)
    cost_transparency: float = Field(..., ge=0, le=5)
    treatment_quality: float = Field(..., ge=0, le=5)
    patient_experience: float = Field(..., ge=0, le=5)
    infrastructure: float = Field(..., ge=0, le=5)
    total_reviews: int = Field(..., ge=0)


class Contact(BaseModel):
    """Contact information"""
    phone: str
    email: str
    website: Optional[str] = None


class Provider(BaseModel):
    """Complete provider/hospital information"""
    id: str
    name: str
    type: str  # multi_specialty, specialty, clinic
    location: Location
    specialties: List[str]
    rating: Rating
    facilities: List[str]
    insurance_accepted: List[str]
    room_categories: List[str]
    contact: Contact
    established_year: Optional[int] = None
    bed_count: Optional[int] = None
    verified: bool = False


class ProviderSearchRequest(BaseModel):
    """Provider search request"""
    city: Optional[str] = None
    specialty: Optional[str] = None
    min_rating: Optional[float] = Field(None, ge=0, le=5)
    insurance_provider: Optional[str] = None
    sort_by: str = Field("rating", description="Sort by: rating, reviews, distance")
    page: int = Field(1, ge=1)
    page_size: int = Field(10, ge=1, le=50)


class ProviderSearchResponse(BaseModel):
    """Provider search response"""
    providers: List[Provider]
    total: int
    page: int
    page_size: int
    total_pages: int


class Specialty(BaseModel):
    """Medical specialty"""
    name: str
    description: Optional[str] = None


class HospitalBase(BaseModel):
    """Base hospital information"""
    id: str
    name: str
    city: str
    area: str
    tier: int = Field(..., ge=1, le=3)
    specialties: List[str]
    room_categories: List[RoomCategory]
    insurance_accepted: List[str]


class ProviderBase(BaseModel):
    """Base provider information (for doctors)"""
    id: str
    name: str
    specialty: str
    sub_specialty: Optional[str] = None
    years_experience: int
    board_certified: bool
    hospital_affiliations: List[str]
    overall_rating: float = Field(..., ge=0, le=5)



# ============================================================================
# Rating Schemas
# ============================================================================

class ClinicalOutcomes(BaseModel):
    """Clinical outcomes metrics"""
    success_rate: float = Field(..., ge=0, le=100)
    complication_rate: float = Field(..., ge=0, le=100)
    readmission_rate: float = Field(..., ge=0, le=100)
    avg_recovery_days: int


class PatientExperience(BaseModel):
    """Patient experience metrics"""
    overall_satisfaction: float = Field(..., ge=0, le=5)
    communication: float = Field(..., ge=0, le=5)
    wait_time: float = Field(..., ge=0, le=5)
    staff_courtesy: float = Field(..., ge=0, le=5)
    facility_quality: float = Field(..., ge=0, le=5)


class CostEffectiveness(BaseModel):
    """Cost-effectiveness metrics"""
    cost_per_success: float
    value_score: float
    price_transparency: float = Field(..., ge=0, le=5)
    billing_accuracy: float = Field(..., ge=0, le=5)


class ProviderCredentials(BaseModel):
    """Provider credentials"""
    board_certified: bool
    years_experience: int
    procedure_volume: int
    publications: int
    hospital_quality: float = Field(..., ge=0, le=5)


class RatingBreakdown(BaseModel):
    """Rating breakdown by category"""
    clinical_outcomes: Dict[str, Any]
    patient_experience: Dict[str, Any]
    cost_effectiveness: Dict[str, Any]
    credentials: Dict[str, Any]


class TreatmentRatingResponse(BaseModel):
    """Treatment rating response"""
    overall_rating: float = Field(..., ge=0, le=5)
    rating_breakdown: RatingBreakdown
    confidence_level: str
    data_freshness: str


# ============================================================================
# Bill Verification Schemas
# ============================================================================

class BillUploadRequest(BaseModel):
    """Bill upload request"""
    file_type: str = Field(..., description="image/jpeg, image/png, or application/pdf")
    hospital_id: Optional[str] = None
    user_id: Optional[str] = None


class BillLineItem(BaseModel):
    """Individual line item from bill"""
    category: str
    description: str
    quantity: int
    unit_price: float
    total_price: float
    batch_number: Optional[str] = None
    expiry_date: Optional[date] = None


class ComplianceIssue(BaseModel):
    """BIS compliance issue"""
    severity: str  # high, medium, low
    category: str
    item: Optional[str] = None
    issue: str
    requirement: str


class ComplianceReport(BaseModel):
    """BIS compliance report"""
    compliance_score: int = Field(..., ge=0, le=100)
    max_score: int = 100
    compliance_level: ComplianceLevel
    badge_color: str
    issues: List[ComplianceIssue]
    breakdown: Dict[str, int]


class OverchargedItem(BaseModel):
    """Overcharged item details"""
    item: str
    category: str
    quantity: int
    hospital_charge: float
    standard_rate: float
    expected_cost: float
    overcharge_amount: float
    overcharge_percentage: float
    severity: str
    benchmark_source: str


class OverchargeAnalysis(BaseModel):
    """Overcharge analysis"""
    total_bill: float
    expected_amount: float
    potential_overcharge: float
    overcharge_percentage: float
    overcharged_items: List[OverchargedItem]
    num_overcharged: int
    summary: Dict[str, Any]


class BillVerificationResponse(BaseModel):
    """Bill verification response"""
    upload_id: str
    status: str
    bill_data: Optional[Dict[str, Any]] = None
    compliance_report: Optional[ComplianceReport] = None
    overcharge_analysis: Optional[OverchargeAnalysis] = None
    ocr_confidence: Optional[float] = None


# ============================================================================
# AI Service Schemas
# ============================================================================

class ChatMessage(BaseModel):
    """Chat message"""
    role: str  # user, assistant, system
    content: str


class ChatRequest(BaseModel):
    """AI chat request"""
    messages: List[ChatMessage]
    context: Optional[Dict[str, Any]] = None


class ChatResponse(BaseModel):
    """AI chat response"""
    response: str
    confidence: float = Field(..., ge=0, le=1)
    sources: List[str] = Field(default_factory=list)
    suggested_actions: List[str] = Field(default_factory=list)


class AIChatRequest(BaseModel):
    """AI chat request (legacy)"""
    message: str
    conversation_history: Optional[List[ChatMessage]] = Field(default_factory=list)
    context: Optional[Dict[str, Any]] = None


class AIChatResponse(BaseModel):
    """AI chat response (legacy)"""
    message: str
    suggestions: Optional[List[str]] = None
    disclaimer: str = "This is informational only. Please consult healthcare professionals."


# ============================================================================
# User Schemas
# ============================================================================

class UserBase(BaseModel):
    """Base user information"""
    email: str
    full_name: str


class UserCreate(UserBase):
    """User creation"""
    password: str


class UserResponse(UserBase):
    """User response"""
    id: str
    created_at: datetime


class Token(BaseModel):
    """JWT token"""
    access_token: str
    token_type: str = "bearer"
