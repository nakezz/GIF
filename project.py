import imageio.v3 as iio
filenames = ['img_2.png', 'img_3.png', 'img_4.png']
images = [ ]
for filename in filenames:
  images.append(iio.imread(filename))
iio.imwrite('cat.gif', images, duration=500, loop=0)