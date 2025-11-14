import unittest
import sea_level

class SeaLevelTestCase(unittest.TestCase):
    def setUp(self):
        self.fig = sea_level.draw_plot()
        self.ax = self.fig

    def test_plot_title(self):
        self.assertEqual(self.ax.get_title(), "Rise in Sea Level")

    def test_plot_xlabel(self):
        self.assertEqual(self.ax.get_xlabel(), "Year")

    def test_plot_ylabel(self):
        self.assertEqual(self.ax.get_ylabel(), "Sea Level (inches)")

    def test_plot_exists(self):
        scatter = self.ax.collections
        self.assertTrue(len(scatter) > 0)

    def test_lines_exist(self):
        lines = self.ax.get_lines()
        self.assertTrue(len(lines) >= 2)

if __name__ == "__main__":
    unittest.main()
