set -e; R=/home/user/Milan-i-Arci.github.io/radovi/tri-bodosa-pro; P=/home/user/pregled-pro
rm -rf $P; cp -r $R $P; rm -f $P/img/deljenje.jpg
cd $P; for f in *.html en/*.html hu/*.html; do sed -i -E '/rel="(canonical|alternate)"/d;s#href="(\.\./)+index\.html"#href="https://milan-i-arci.github.io/"#' $f; done
sed -i 's#</title>#</title>\n<meta name="claude:search" content="Pregled sajta izmišljenog restorana Tri bođoša u Somboru, Pro verzija: pet strana na srpskom, engleskom i mađarskom, meni, galerija i forma za upit.">#' index.html
grep -no 'href="[^"]*"' en/index.html | grep -v svg | sort -u -t: -k2 | head -40
