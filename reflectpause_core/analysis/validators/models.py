"""
Validator for ONNX models and data files.
"""

import os
import time
from pathlib import Path
from ..models import ComponentInfo, ComponentType, ComponentStatus, ValidationDetails


class ModelValidator:
    """Validates ONNX models and data files."""
    
    def validate(self, model_name: str, model_path: str = None) -> ComponentInfo:
        """Validate ONNX model availability and loading."""
        start_time = time.perf_counter()
        
        if not model_path:
            model_path = self._find_model_path(model_name)
        
        if not model_path or not os.path.exists(model_path):
            duration = time.perf_counter() - start_time
            return ComponentInfo(
                name=model_name,
                component_type=ComponentType.MODEL_FILE,
                status=ComponentStatus.MISSING,
                validation_details=ValidationDetails(
                    validation_method="file_existence",
                    error_message=f"Model file not found: {model_path}",
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=[f"Download or provide path to {model_name} model file"]
            )
        
        try:
            # Try to load with ONNX runtime
            import onnxruntime
            
            session = onnxruntime.InferenceSession(model_path)
            duration = time.perf_counter() - start_time
            
            return ComponentInfo(
                name=model_name,
                component_type=ComponentType.MODEL_FILE,
                status=ComponentStatus.AVAILABLE,
                validation_details=ValidationDetails(
                    validation_method="onnx_load_test",
                    performance_metrics={"validation_time": duration},
                    additional_info={
                        "model_path": model_path,
                        "input_count": len(session.get_inputs()),
                        "output_count": len(session.get_outputs())
                    }
                ),
                remediation_steps=[]
            )
            
        except ImportError:
            duration = time.perf_counter() - start_time
            return ComponentInfo(
                name=model_name,
                component_type=ComponentType.MODEL_FILE,
                status=ComponentStatus.ERROR,
                validation_details=ValidationDetails(
                    validation_method="onnx_load_test",
                    error_message="onnxruntime not available",
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=["Install onnxruntime: pip install onnxruntime"]
            )
            
        except Exception as e:
            duration = time.perf_counter() - start_time
            return ComponentInfo(
                name=model_name,
                component_type=ComponentType.MODEL_FILE,
                status=ComponentStatus.ERROR,
                validation_details=ValidationDetails(
                    validation_method="onnx_load_test",
                    error_message=str(e),
                    performance_metrics={"validation_time": duration}
                ),
                remediation_steps=[f"Check {model_name} model file integrity and format"]
            )
    
    def _find_model_path(self, model_name: str) -> str:
        """Find model file in common locations."""
        common_paths = [
            f"models/{model_name}.onnx",
            f"data/{model_name}.onnx",
            f"{model_name}.onnx"
        ]
        
        for path in common_paths:
            if os.path.exists(path):
                return path
        
        return None