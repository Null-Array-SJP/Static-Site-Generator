import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node1 = HTMLNode("p", "Hello, world!")
        node2 = HTMLNode(
            "a",
            "Click here",
            None,
            {"href": "https://www.google.com", "target": "_blank"},
        )
        self.assertEqual(node1.props_to_html(), "")
        self.assertEqual(
            node2.props_to_html(),
            ' href="https://www.google.com" target="_blank"',
        )

    def test_repr(self):
        node1 = HTMLNode("p", "Hello, world!")
        node2 = HTMLNode(
            "a",
            "Click here",
            None,
            {"href": "https://www.google.com", "target": "_blank"},
        )
        self.assertEqual(node1.__repr__(), "HTMLNode(p, Hello, world!, children: None, None)")
        self.assertEqual(
            node2.__repr__(), 
            "HTMLNode(a, Click here, children: None, {'href': 'https://www.google.com', 'target': '_blank'})")

    def test_node(self):
        node1 = HTMLNode(
                    "a",
                    "Click here",
                    None,
                    {"href": "https://www.google.com", "target": "_blank"},
                )
        self.assertEqual(node1.tag, "a")
        self.assertEqual(node1.value, "Click here")



if __name__ == "__main__":
    unittest.main()