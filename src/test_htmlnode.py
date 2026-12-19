import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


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

    def test_leaf_to_html_p(self):
        node1 = LeafNode("p", "Hello, world!")
        node2 = LeafNode(
                            "a",
                            "Click here",
                            {"href": "https://www.google.com"},)
        self.assertEqual(node1.to_html(), "<p>Hello, world!</p>")
        self.assertEqual(node2.to_html(), '<a href="https://www.google.com">Click here</a>')

    def test_leafnode(self):
        node1 = LeafNode(None, "Hello, world!")
        node2 = LeafNode("p", None)
        self.assertEqual(node1.to_html(), "Hello, world!")
        with self.assertRaises(ValueError):
            node2.to_html()

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )



if __name__ == "__main__":
    unittest.main()