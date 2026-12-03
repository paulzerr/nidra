import unittest
from unittest.mock import Mock

import numpy as np

from NIDRA.forehead_scorer import ForeheadScorer


class ForeheadPredictionTests(unittest.TestCase):
    def test_scoring_preserves_epochs_without_sending_empty_or_padded_batches(self) -> None:
        cases = {
            1: [(1, 1)],
            50: [(1, 50)],
            91: [(1, 91)],
            99: [(1, 99)],
            100: [(1, 100)],
            101: [(1, 100), (1, 1)],
            150: [(1, 100), (1, 50)],
            199: [(1, 100), (1, 99)],
            200: [(2, 100)],
        }
        for epochs, expected_batches in cases.items():
            with self.subTest(epochs=epochs):
                scorer = ForeheadScorer.__new__(ForeheadScorer)
                scorer.num_full_seqs = epochs // 100
                scorer.input_name = "input"
                scorer.processed_data = np.full(
                    ((epochs + 99) // 100, 100, 1920, 2), np.nan, dtype=np.float32
                )
                data = scorer.processed_data.reshape(-1, 1920, 2)
                data[:epochs] = np.arange(epochs, dtype=np.float32)[:, None, None]

                def predict(outputs: object, inputs: dict[str, np.ndarray]) -> list[np.ndarray]:
                    batch = inputs["input"]
                    self.assertGreater(batch.shape[0], 0)
                    self.assertTrue(np.isfinite(batch).all())
                    self.assertEqual(batch.dtype, np.float32)
                    return [np.repeat(batch[:, :, 0, 0, None], 6, axis=-1)]

                scorer.session = Mock()
                scorer.session.run.side_effect = predict
                scorer._predict()

                batches = [
                    call.args[1]["input"].shape[:2]
                    for call in scorer.session.run.call_args_list
                ]
                self.assertEqual(batches, expected_batches)
                expected = np.repeat(np.arange(epochs)[:, None], 6, axis=1)
                np.testing.assert_array_equal(scorer.raw_predictions, expected)


if __name__ == "__main__":
    unittest.main()
