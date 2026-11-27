from unittest.mock import MagicMock, patch

import numpy as np
import pytest

from constants import TRAINED_MODEL_PATH
from customErrors import PipelineError
from model.predict import PredictionPipeline


@pytest.fixture
def pipeline():
    with patch("model.predict.joblib.load") as mock_load:
        mock_model = MagicMock()
        mock_load.return_value = mock_model
        yield PredictionPipeline()


def test_init_loads_trained_model():
    with patch("model.predict.joblib.load") as mock_load:
        mock_model = MagicMock()
        mock_load.return_value = mock_model

        instance = PredictionPipeline()

        mock_load.assert_called_once_with(TRAINED_MODEL_PATH)
        assert instance.model is mock_model


def test_predict_returns_sorted_letter_probabilities(pipeline):
    probs = np.zeros(26)
    probs[0] = 0.15   # A
    probs[2] = 0.75   # C
    probs[25] = 0.10  # Z
    pipeline.model.predict_proba.return_value = np.array([probs])

    rgb_image = np.full((50, 50, 3), 255, dtype=np.uint8)
    result = pipeline.predict(rgb_image)

    assert len(result) == 26
    assert result[0] == ("C", 0.75)
    assert result[1] == ("A", 0.15)
    assert result[2] == ("Z", 0.10)
    assert pipeline.model.predict_proba.call_args[0][0].shape == (1, 900)


def test_predict_returns_empty_list_on_pipeline_error(pipeline):
    failing_step = MagicMock(side_effect=PipelineError("Corrupted matrix"))
    pipeline.pipe = [failing_step]

    rgb_image = np.zeros((50, 50, 3), dtype=np.uint8)
    result = pipeline.predict(rgb_image)

    assert result == []
    pipeline.model.predict_proba.assert_not_called()


def test_grayscale_conversion_applies_luminance_weights(pipeline):
    pipeline.model.predict_proba.return_value = np.zeros((1, 26))
    rgb_image = np.full((50, 50, 3), [100, 150, 200], dtype=np.uint8)

    pipeline.predict(rgb_image)

    flattened_input = pipeline.model.predict_proba.call_args[0][0]
    reshaped_input = flattened_input.reshape(30, 30)
    expected_normalized_gray = (100 * 0.299 + 150 * 0.587 + 200 * 0.114) / 255
    assert reshaped_input[15, 15] == pytest.approx(expected_normalized_gray)


def test_crop_matrix_removes_10px_border(pipeline):
    matrix = np.arange(50 * 40).reshape(50, 40)

    cropped = pipeline._PredictionPipeline__crop_matrix(matrix)

    assert cropped.shape == (30, 20)
    np.testing.assert_array_equal(cropped, matrix[10:40, 10:30])


def test_transpose_matrix_swaps_axes(pipeline):
    matrix = np.array([[1, 2, 3], [4, 5, 6]])

    transposed = pipeline._PredictionPipeline__transpose_matrix(matrix)

    assert transposed.shape == (3, 2)
    np.testing.assert_array_equal(transposed, np.array([[1, 4], [2, 5], [3, 6]]))


def test_normalize_matrix_scales_to_unit_interval(pipeline):
    matrix = np.array([[0, 127.5, 255]], dtype=float)

    normalized = pipeline._PredictionPipeline__normalize_matrix(matrix)

    np.testing.assert_allclose(normalized, np.array([[0.0, 0.5, 1.0]]))


def test_center_to_subject_centers_drawing_and_handles_blank_canvas(pipeline):
    # 1. Off-center 10x10 dark square in top-right of a 30x30 white canvas
    off_center = np.ones((30, 30), dtype=float)
    off_center[2:12, 18:28] = 0.0

    centered = pipeline._PredictionPipeline__center_to_subject(off_center)
    dark_rows, dark_cols = np.where(centered < 1.0)

    assert centered.shape == (30, 30)
    assert dark_rows.mean() == pytest.approx(14.5, abs=1.0)
    assert dark_cols.mean() == pytest.approx(14.5, abs=1.0)

    # 2. Completely blank (all-white) canvas should return unchanged
    blank = np.ones((30, 30), dtype=float)
    result_blank = pipeline._PredictionPipeline__center_to_subject(blank)
    np.testing.assert_array_equal(result_blank, blank)
