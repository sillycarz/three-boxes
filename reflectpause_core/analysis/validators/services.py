"""
Validator for external services and network dependencies.
"""

import time
from typing import Optional

try:
    import requests
    _REQUESTS_AVAILABLE = True
except ImportError:
    _REQUESTS_AVAILABLE = False
from ..models import ComponentInfo, ComponentType, ComponentStatus, ValidationDetails


class ServiceValidator:
    """Validates external service availability."""
    
    def __init__(self, timeout: float = 10.0):
        self.timeout = timeout
    
    def validate(self, service_name: str, endpoint_url: str = None) -> ComponentInfo:
        """Validate external service availability."""
        start_time = time.perf_counter()
        
        if not endpoint_url:
            # For known services, provide default endpoints
            endpoint_url = self._get_default_endpoint(service_name)
        
        if not endpoint_url:
            duration = time.perf_counter() - start_time
            return ComponentInfo(
                name=service_name,
                component_type=ComponentType.EXTERNAL_SERVICE,
                status=ComponentStatus.UNKNOWN,
                validation_details=ValidationDetails(
                    validation_method="service_check",
                    error_message="No endpoint provided for service validation",
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=[f"Provide endpoint URL for {service_name} validation"]
            )
        
        if not _REQUESTS_AVAILABLE:
            duration = time.perf_counter() - start_time
            return ComponentInfo(
                name=service_name,
                component_type=ComponentType.EXTERNAL_SERVICE,
                status=ComponentStatus.ERROR,
                validation_details=ValidationDetails(
                    validation_method="service_check",
                    error_message="requests library not available",
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=["Install requests: pip install requests"]
            )
        
        try:
            response = requests.get(endpoint_url, timeout=self.timeout)
            duration = time.perf_counter() - start_time
            
            if response.status_code == 200:
                return ComponentInfo(
                    name=service_name,
                    component_type=ComponentType.EXTERNAL_SERVICE,
                    status=ComponentStatus.AVAILABLE,
                    validation_details=ValidationDetails(
                        validation_method="http_request",
                        performance_metrics={"validation_time": duration, "response_time": response.elapsed.total_seconds()}
                    ),
                    remediation_steps=[]
                )
            else:
                return ComponentInfo(
                    name=service_name,
                    component_type=ComponentType.EXTERNAL_SERVICE,
                    status=ComponentStatus.ERROR,
                    validation_details=ValidationDetails(
                        validation_method="http_request",
                        error_message=f"HTTP {response.status_code}",
                        performance_metrics={"validation_time": duration}
                    ),
                    remediation_steps=[f"Check {service_name} service status and credentials"]
                )
                
        except requests.exceptions.Timeout:
            duration = time.perf_counter() - start_time
            return ComponentInfo(
                name=service_name,
                component_type=ComponentType.EXTERNAL_SERVICE,
                status=ComponentStatus.ERROR,
                validation_details=ValidationDetails(
                    validation_method="http_request",
                    error_message="Request timeout",
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=[f"Check network connectivity to {service_name}"]
            )
        
        except Exception as e:
            duration = time.perf_counter() - start_time
            return ComponentInfo(
                name=service_name,
                component_type=ComponentType.EXTERNAL_SERVICE,
                status=ComponentStatus.ERROR,
                validation_details=ValidationDetails(
                    validation_method="http_request",
                    error_message=str(e),
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=[f"Check {service_name} configuration and network access"]
            )
    
    def _get_default_endpoint(self, service_name: str) -> Optional[str]:
        """Get default endpoint for known services."""
        defaults = {
            "perspective-api": "https://commentanalyzer.googleapis.com",
            "google-perspective": "https://commentanalyzer.googleapis.com"
        }
        return defaults.get(service_name.lower())