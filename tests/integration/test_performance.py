"""
Integration tests for performance requirements.

Tests that analysis meets <50ms latency requirement.
"""

import time
import pytest
from statistics import mean, stdev
from reflectpause_core.analysis import ComponentAnalyzer


class TestPerformance:
    """Test performance requirements for component analysis."""

    def test_basic_analysis_latency(self):
        """Test that basic analysis completes within 50ms."""
        analyzer = ComponentAnalyzer()
        
        # Run multiple iterations for reliable measurement
        durations = []
        for _ in range(5):
            start_time = time.perf_counter()
            result = analyzer.analyze()
            duration = time.perf_counter() - start_time
            durations.append(duration)
            
            # Verify analysis completed successfully
            assert result.summary.total_components > 0
        
        # All runs should be under 50ms
        for duration in durations:
            assert duration < 0.05, f"Analysis took {duration*1000:.1f}ms, exceeds 50ms limit"
        
        # Average should be well under limit
        avg_duration = mean(durations)
        assert avg_duration < 0.03, f"Average analysis time {avg_duration*1000:.1f}ms too high"
    
    def test_single_component_validation_latency(self):
        """Test that single component validation is very fast."""
        analyzer = ComponentAnalyzer()
        
        components_to_test = ["numpy", "requests", "onnxruntime"]
        
        for component_name in components_to_test:
            start_time = time.perf_counter()
            result = analyzer.validate_component(component_name, "PYTHON_PACKAGE")
            duration = time.perf_counter() - start_time
            
            # Single component should be much faster than full analysis
            assert duration < 0.01, f"Single validation took {duration*1000:.1f}ms"
            assert result.name == component_name
    
    def test_parallel_validation_performance(self):
        """Test that parallel validation improves performance."""
        analyzer = ComponentAnalyzer()
        
        # Test sequential vs parallel (if implemented)
        start_time = time.perf_counter()
        result_parallel = analyzer.analyze(parallel=True)
        parallel_duration = time.perf_counter() - start_time
        
        start_time = time.perf_counter()
        result_sequential = analyzer.analyze(parallel=False)
        sequential_duration = time.perf_counter() - start_time
        
        # Results should be equivalent
        assert result_parallel.summary.total_components == result_sequential.summary.total_components
        
        # Parallel should be faster or at least not significantly slower
        # (May be similar for small component counts)
        assert parallel_duration <= sequential_duration * 1.5
    
    def test_large_component_set_scalability(self):
        """Test performance with larger component sets."""
        analyzer = ComponentAnalyzer()
        
        # Test with optional dependencies included
        start_time = time.perf_counter()
        result = analyzer.analyze(include_optional=True)
        duration = time.perf_counter() - start_time
        
        # Should still meet performance requirements even with more components
        assert duration < 0.1, f"Large analysis took {duration*1000:.1f}ms"
        assert result.summary.total_components >= 5  # Should find more components
    
    def test_repeated_analysis_consistency(self):
        """Test that repeated analysis has consistent performance."""
        analyzer = ComponentAnalyzer()
        
        durations = []
        results = []
        
        for _ in range(10):
            start_time = time.perf_counter()
            result = analyzer.analyze()
            duration = time.perf_counter() - start_time
            
            durations.append(duration)
            results.append(result)
        
        # All runs should meet requirements
        for duration in durations:
            assert duration < 0.05
        
        # Results should be consistent
        base_count = results[0].summary.total_components
        for result in results[1:]:
            assert result.summary.total_components == base_count
        
        # Performance should be relatively stable (low variance)
        if len(durations) > 1:
            performance_stdev = stdev(durations)
            assert performance_stdev < 0.01, f"Performance variance too high: {performance_stdev:.3f}s"
    
    def test_cold_vs_warm_performance(self):
        """Test performance difference between cold and warm runs."""
        analyzer = ComponentAnalyzer()
        
        # Cold run (first execution)
        start_time = time.perf_counter()
        result1 = analyzer.analyze()
        cold_duration = time.perf_counter() - start_time
        
        # Warm run (subsequent execution)
        start_time = time.perf_counter()
        result2 = analyzer.analyze()
        warm_duration = time.perf_counter() - start_time
        
        # Both should meet requirements
        assert cold_duration < 0.05
        assert warm_duration < 0.05
        
        # Warm run should be same or faster due to caching
        assert warm_duration <= cold_duration * 1.2
    
    def test_memory_usage_during_analysis(self):
        """Test that analysis doesn't use excessive memory."""
        import psutil
        import os
        
        analyzer = ComponentAnalyzer()
        
        # Measure memory before analysis
        process = psutil.Process(os.getpid())
        memory_before = process.memory_info().rss / 1024 / 1024  # MB
        
        # Run analysis
        result = analyzer.analyze()
        
        # Measure memory after analysis
        memory_after = process.memory_info().rss / 1024 / 1024  # MB
        memory_increase = memory_after - memory_before
        
        # Should not use excessive memory (< 10MB increase)
        assert memory_increase < 10, f"Analysis used {memory_increase:.1f}MB extra memory"
        assert result.summary.total_components > 0
    
    def test_performance_metadata_accuracy(self):
        """Test that performance metadata accurately reflects actual timing."""
        analyzer = ComponentAnalyzer()
        
        start_time = time.perf_counter()
        result = analyzer.analyze()
        actual_duration = time.perf_counter() - start_time
        
        # Metadata duration should be close to actual measurement
        reported_duration = result.analysis_metadata.analysis_duration
        
        # Should be within 10ms of actual (accounting for overhead)
        duration_diff = abs(actual_duration - reported_duration)
        assert duration_diff < 0.01, f"Duration reporting error: {duration_diff*1000:.1f}ms"