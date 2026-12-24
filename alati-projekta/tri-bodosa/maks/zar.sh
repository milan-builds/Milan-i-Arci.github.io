cd /tmp/w/k; G="eq=contrast=1.08:saturation=1.10,colorbalance=rm=.05:bm=-.05:rh=.03:bh=-.05,unsharp=5:5:.6:5:5:0,vignette=PI/6"
ffmpeg -v error -y -ss 7.0 -t 3.0 -i 6577407.mp4 -ss 3.5 -t 1.8 -i /home/user/foto/v/6577410.mp4 -ss 3 -t 2.8 -i 6577406.mp4 -filter_complex "[0]hflip,eq=contrast=1.12:saturation=1.12:gamma=1.02,setpts=PTS-STARTPTS[a];[1]hflip,crop=1420:799:500:0,scale=1920:1080:flags=lanczos,setpts=PTS-STARTPTS[b];[2]hflip,setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3,$G,fps=25[v]" -map "[v]" -an -c:v libx264 -preset slow -crf 25.5 -pix_fmt yuv420p -movflags +faststart -g 50 zar.mp4
ffmpeg -v error -y -i zar.mp4 -vf "crop=1300:1080:560:0,scale=1000:-2:flags=lanczos" -an -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p -movflags +faststart -g 50 zar-m.mp4
for x in zar zar-m; do ffmpeg -v error -y -i $x.mp4 -frames:v 1 $x.png; done
python3 -c "
from PIL import Image
for x,q in(('zar',70),('zar-m',70)):Image.open(x+'.png').convert('RGB').save('/home/user/maks/sajt/assets/img/'+x+'.webp',quality=q,method=6)"
cp zar.mp4 zar-m.mp4 /home/user/maks/sajt/assets/video/; ls -la zar*.mp4
