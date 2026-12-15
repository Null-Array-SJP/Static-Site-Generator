from textnode import TextType, TextNode

def main():
    node1 = TextNode("sup", TextType.PLAIN)
    node2 = TextNode("double sup", TextType.ITALICS, "drpepper.wiz")

    print(node1, node2)

main()