from pydantic import BaseModel, Field, ConfigDict


class PatientData(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        allow_inf_nan=False
    )

    age: int = Field(ge=0, le=120)
    sex: int = Field(ge=0, le=1)
    bmi: float = Field(gt=0)
    systolic_bp: int = Field(gt=0)
    diastolic_bp: int = Field(gt=0)
    fasting_glucose: int = Field(gt=0)
    hba1c: float = Field(gt=0)
    fasting_insulin: float = Field(ge=0)
    total_cholesterol: int = Field(ge=0)
    hdl: int = Field(ge=0)
    ldl: int = Field(ge=0)
    triglycerides: int = Field(ge=0)
    smoker: int = Field(ge=0, le=1)
    physically_active: int = Field(ge=0, le=1)
    family_history_diabetes: int = Field(ge=0, le=1)


class PredictionResponse(BaseModel):

    model_name: str
    predicted_class: int
    prediction: str