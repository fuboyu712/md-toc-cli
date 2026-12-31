"""Unit tests for md_toc.core."""

import unittest

from md_toc.core import TOC_END, TOC_START, generate_toc, insert_toc, parse_headings, slugify


class SlugifyTests(unittest.TestCase):
    def test_chinese_and_english(self):
        self.assertEqual(slugify("Hello World 快速开始"), "hello-world-快速开始")

    def test_strips_markdown_formatting(self):
        self.assertEqual(slugify("**Bold** 与 `code`"), "bold-与-code")

    def test_empty_fallback(self):
        self.assertEqual(slugify("!!!"), "section")


class ParseHeadingsTests(unittest.TestCase):
    def test_ignores_code_fences(self):
        text = "# Title\n\n```md\n## Fake Heading\n```\n\n## Real Heading\n"
        headings = parse_headings(text)
        self.assertEqual([h.title for h in headings], ["Real Heading"])

    def test_duplicate_headings_get_unique_anchors(self):
        text = "## Intro\n\n## Intro\n\n## Intro\n"
        self.assertEqual([h.slug for h in parse_headings(text)], ["intro", "intro-1", "intro-2"])

    def test_level_range(self):
        text = "# H1\n## H2\n### H3\n#### H4\n##### H5\n"
        self.assertEqual([h.level for h in parse_headings(text, 2, 3)], [2, 3])

    def test_invalid_range(self):
        with self.assertRaises(ValueError):
            parse_headings("# H1", 4, 2)


class TocTests(unittest.TestCase):
    def test_generate_and_insert(self):
        text = "# Title\n\n## 安装\n\n### 从源码安装\n\n## 用法\n"
        toc = generate_toc(text)
        self.assertIn("- [安装](#安装)", toc)
        self.assertIn("  - [从源码安装](#从源码安装)", toc)
        updated = insert_toc(text, toc)
        self.assertTrue(updated.startswith(TOC_START))
        self.assertIn(TOC_END, updated)
        # Idempotent when updating an existing block.
        self.assertEqual(insert_toc(updated, generate_toc(updated)), updated)

    def test_preserves_yaml_front_matter(self):
        text = "---\ntitle: Demo\n---\n\n## Intro\n"
        updated = insert_toc(text, generate_toc(text))
        self.assertTrue(updated.startswith("---\ntitle: Demo\n---\n\n" + TOC_START))


if __name__ == "__main__":
    unittest.main()
