import unittest

from neon_district.sim import SimulationService


class SimulationServiceTests(unittest.TestCase):
    def test_seeded_runs_are_deterministic(self) -> None:
        first = SimulationService()
        second = SimulationService()

        first_world = first.start_run(seed=1337)
        second_world = second.start_run(seed=1337)

        for _ in range(3):
            first_world = first.advance_day(first_world["run_id"])
            second_world = second.advance_day(second_world["run_id"])

        self.assertEqual(first_world["day"], second_world["day"])
        self.assertEqual(first_world["resources"], second_world["resources"])
        self.assertEqual(first_world["zones"], second_world["zones"])
        self.assertEqual(first_world["factions"], second_world["factions"])
        self.assertEqual(first_world["daily_summaries"], second_world["daily_summaries"])

    def test_advance_day_updates_state_and_event_log(self) -> None:
        service = SimulationService()
        world = service.start_run(seed=7)

        advanced = service.advance_day(world["run_id"])

        self.assertEqual(advanced["day"], 1)
        self.assertGreaterEqual(len(advanced["event_log"]), 1)
        self.assertTrue(any(entry["category"] == "system" for entry in advanced["event_log"]))
        self.assertIn("Day 1:", advanced["daily_summaries"][-1])

    def test_daily_feed_filters_entries_by_day(self) -> None:
        service = SimulationService()
        world = service.start_run(seed=21)
        service.advance_day(world["run_id"])
        service.advance_day(world["run_id"])

        day_one_feed = service.get_daily_feed(world["run_id"], 1)

        self.assertTrue(day_one_feed["items"])
        self.assertTrue(all(item["day"] == 1 for item in day_one_feed["items"]))


if __name__ == "__main__":
    unittest.main()

