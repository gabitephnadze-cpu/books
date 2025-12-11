import qrcode

def create_qr(text, filename, figure_color='black', backround_color='white', box_size=10, border=4):
    qr = qrcode.QRCode(
        version=1,
        box_size=box_size,
        border=border
    )
    
    qr.add_data(text)
    qr.make(fit=True)
    
    
    img = qr.make_image(fill_color=figure_color, back_color=backround_color)
    img.save(filename)
    
output_file = 'sample.png'
create_qr(
    text='www.google.com',
    filename=output_file,
    figure_color='red',
    backround_color='black',
    box_size=8,
    border=4
)