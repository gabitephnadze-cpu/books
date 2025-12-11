import qrcode

# def create_qr(text, filename, figure_color='black', backround_color='white', box_size=10, border=4):
#     qr = qrcode.QRCode(
#         version=1,
#         box_size=box_size,
#         border=border
#     )
    
#     qr.add_data(text)
#     qr.make(fit=True)
    
    
#     img = qr.make_image(fill_color=figure_color, back_color=backround_color)
#     img.save(filename)
    
# output_file = 'sample.png'
# create_qr(
#     text='www.google.com',
#     filename=output_file,
#     figure_color='red',
#     backround_color='black',
#     box_size=8,
#     border=4
# )






class QRGenerator:
    def __init__(self, text, filename, figure_color='black', backround_color='white', box_size=10, border=4):
        self.text = text
        self.filename = filename
        self.figure_color = figure_color
        self.backround_color = backround_color
        self.box_size = box_size
        self.border = border
        
        def create(self):
            qr = qrcode.QRCode(
                version=1,
                box_size=self.box_size,
                border=self.border
            )
            
            qr.add_data(self.text)
            qr.make(fit=True)
            
            img = qr.make_image(fill_color=self.figure_color, back_color=self.backround_color)
            img.save(self.filename)
            print(f'QR code save as {self.filename}')
            return self.filename
        
def main():
    qr = QRGenerator(
        text='www.google.com',
        filename='sample.png',
        figure_color='blue',
        backround_color='white',
        box_size=8,
        border=2
    )
    
    qr.create()
    
if __name__ == '__main__':
    main()