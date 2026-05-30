from src.htmlnode import HTMLNode
class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        # The tag and children are required (no default None)
        # We pass None for 'value' because parents only contain other nodes
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("Invalid HTML: All ParentNodes must have a tag")
        if self.children is None:
            raise ValueError("Invalid HTML: ParentNodes must have children")
        
        # Recursively build the string for all nested children
        children_html = ""
        for child in self.children:
            children_html += child.to_html()
            
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"
