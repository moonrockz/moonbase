import unittest

from check import evidence, validate


IMAGE = '<img src="https://example.org/menu.png" alt="Menu with Sign out">'
SECTION = "<h2>Screenshots</h2>"


def inspect(body, file, labels=()):
    pr = {
        "body_html": body,
        "changed_files": 1,
        "labels": [{"name": name} for name in labels],
    }
    return evidence(pr, [file], ["web/*"], ["*_test.mbt"], "visible")


class PullRequestTests(unittest.TestCase):
    def test_ui_change_with_before_and_after_table(self):
        body = (
            "<h2>Screens</h2><h3>Menu</h3><table><tr>"
            f"<td>{IMAGE}</td><td>{IMAGE.replace('menu.png', 'after.png')}</td>"
            "</tr></table>"
        )
        self.assertEqual(inspect(body, {"filename": "web/user/menu.mbt"}), (True, 2))

    def test_only_distinct_visible_section_images_with_alt_text(self):
        body = (
            IMAGE + SECTION + IMAGE + IMAGE
            + '<img src="https://example.org/empty.png" alt=" ">'
            + '<img alt="No source">'
            + '<!-- <img src="https://example.org/hidden.png" alt="Comment"> -->'
            + '<pre><code>&lt;img src="https://example.org/sample.png"&gt;</code></pre>'
            + '<h2>Tests</h2><img src="https://example.org/badge.png" alt="CI">'
        )
        self.assertEqual(inspect(body, {"filename": "web/theme.css"}), (True, 1))

    def test_link_and_placeholder_alone_are_insufficient(self):
        body = SECTION + '<a href="https://example.org/menu.png">Screenshot</a>'
        self.assertEqual(inspect(body, {"filename": "web/menu.mbt"}), (True, 0))

    def test_rename_out_of_ui_still_matches(self):
        file = {"filename": "common/menu.mbt", "previous_filename": "web/menu.mbt"}
        self.assertEqual(inspect(None, file), (True, 0))

    def test_label_covers_shared_components_and_exclusions(self):
        for path in ("lib/menu.mbt", "web/menu_test.mbt"):
            self.assertEqual(inspect(None, {"filename": path}), (False, 0))
            self.assertEqual(inspect(None, {"filename": path}, ["visible"]), (True, 0))

    def test_rule_receives_the_rendered_evidence(self):
        file = {"filename": "web/menu.mbt"}
        missing = validate(*inspect(SECTION, file))
        self.assertEqual(missing.returncode, 1)
        self.assertIn("ui-pr-screenshots", missing.stdout + missing.stderr)
        shown = validate(*inspect(SECTION + IMAGE, file))
        self.assertEqual(shown.returncode, 0, shown.stdout + shown.stderr)

    def test_truncated_file_list_cannot_pass(self):
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            evidence({"changed_files": 1}, [], [], [], "visible")


if __name__ == "__main__":
    unittest.main()
