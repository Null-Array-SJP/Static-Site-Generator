import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALICS)
        node3 = TextNode("Hey", TextType.BOLD)
        self.assertNotEqual(node, node2)
        self.assertNotEqual(node, node3)

    def test_url(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD, "wizard.biz")
        node3 = TextNode("This is a text node", TextType.BOLD, "wizard.biz")
        self.assertNotEqual(node, node2)
        self.assertEqual(node2, node3)


if __name__ == "__main__":
    unittest.main()