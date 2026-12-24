import xml.etree.ElementTree as ET
tree = ET.parse("ile.xml")
root = tree.getroot()

for product in root.findall("product"):
    price = product.find("price")
    if int(price.text) > 1000 :
        price.set('class', 'expensive')
    else:
        price.text = str(int(price.text) + 0.1* int(price.text))

tree.write('output.xml')
