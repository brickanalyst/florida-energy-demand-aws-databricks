from pydantic import BaseModel, Field


class FloridaWeatherRecord(BaseModel):
    year: int = Field(..., ge=1996, le=2030)
    avg_high_f: float = Field(..., ge=50.0, le=120.0)
    avg_temp_f: float = Field(..., ge=40.0, le=110.0)
    avg_low_f: float = Field(..., ge=30.0, le=100.0)
    hottest_day_f: float = Field(..., ge=70.0, le=130.0)
    coldest_day_f: float = Field(..., ge=-10.0, le=60.0)
    rainfall_mm: float = Field(..., ge=0.0, le=5000.0)
    avg_humidity: float = Field(..., ge=0.0, le=1.0)
    avg_wind_ms: float = Field(..., ge=0.0, le=50.0)


class FloridaEnergyAnnualRecord(BaseModel):
    state: str = Field(default="FL", min_length=2, max_length=2)
    year: int = Field(..., ge=1997, le=2030)
    total_energy_billion_btu: float = Field(..., gt=0)
    real_gdp_million_2017_usd: float = Field(..., gt=0)
    energy_intensity_kbtu_per_usd: float = Field(..., gt=0)
    resident_population: float = Field(..., gt=0)