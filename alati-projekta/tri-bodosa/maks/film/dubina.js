/* Tri bođoša: prava fotografija sa mapom dubine. Kamera prilazi, oštrina i svetlo prelaze preko jela.
   Bez biblioteka; ako grafika ne radi, strana ostaje na običnim fotografijama. */
window.TBDubina = (function () {
  var VS = '#version 300 es\nvoid main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0,1);}';
  var FS = `#version 300 es
precision highp float;
uniform sampler2D slika,dub;uniform vec2 ekran,tex;uniform vec4 okvir,ivice;uniform vec3 osnova;
uniform vec2 zize,pomak;uniform vec4 kam;/* prilaz, zum, ostrina, otvor */
uniform vec2 svetlo;/* ulaz, izlaz */uniform vec2 lampa;uniform float t,para,secer,dpr;
out vec4 iz;
float D(vec2 u){return texture(dub,u).r;}
float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float fb(vec2 p){return n(p)*.55+n(p*2.1+7.)*.28+n(p*4.3+3.)*.17;}
void main(){
  vec2 px=vec2(gl_FragCoord.x,ekran.y-gl_FragCoord.y);
  vec2 u=(px-okvir.xy)/okvir.zw,u0=u;
  u=zize+(u-zize)/kam.y;
  vec2 v=pomak+(u-zize)*kam.x;
  /* hod po dubini: bliži delovi zaklanjaju dalje */
  float z=1.,dz=1./14.;vec2 q=u;float d=0.,pz=1.,pd=0.;
  for(int i=0;i<15;i++){q=u-v*(z-.45);d=D(q);if(d>=z)break;pz=z;pd=d;z-=dz;}
  float a=pz-pd,b=d-z;z=mix(pz,z,clamp(a/max(a+b,1e-4),0.,1.));q=u-v*(z-.45);d=D(q);
  /* oštrina */
  float r=clamp(abs(d-kam.z)-.10,0.,1.)*kam.w*okvir.w*dpr/dpr;
  vec3 c;
  if(r<.8)c=texture(slika,q).rgb;
  else{float lod=max(0.,log2(r*tex.y/okvir.w/5.5)),j=h(gl_FragCoord.xy)*6.283;vec3 s=vec3(0);float w=0.;
    for(int i=0;i<26;i++){float f=float(i);float rr=sqrt((f+.5)/26.)*r,an=f*2.39996+j;vec3 k=textureLod(slika,q+vec2(cos(an),sin(an))*rr/okvir.zw,lod).rgb;float g=1.+dot(k,vec3(1.2));s+=k*g;w+=g;}c=s/w;}
  /* lampa: površina se izvodi iz dubine, u mirovanju ne menja ništa */
  vec2 e=vec2(2.5)/vec2(textureSize(dub,0));
  vec3 N=normalize(vec3((D(q-vec2(e.x,0))-D(q+vec2(e.x,0)))*7.,(D(q-vec2(0,e.y))-D(q+vec2(0,e.y)))*7.,1.));
  vec3 L=normalize(vec3(lampa,.9)),L0=normalize(vec3(-.25,-.35,.9));
  c*=max(.25,1.+1.1*(max(dot(N,L),0.)-max(dot(N,L0),0.)));
  /* svetlo prelazi kroz dubinu prizora */
  float da=1.-d;
  float ul=smoothstep(0.,.42,svetlo.x*1.45-da),iz1=1.-mix(smoothstep(0.,.95,svetlo.y),smoothstep(0.,.75,svetlo.y*1.75-da),.45);iz1*=iz1;
  float rub=ul*(1.-ul)*4.*step(.001,svetlo.x)*step(svetlo.x,.999)+iz1*(1.-iz1)*1.1;
  c=c*ul*iz1+c*rub*vec3(.95,.55,.20)*.55;
  /* para iznad čorbe */
  if(para>0.){vec2 s=(q-vec2(.43,.30))*vec2(okvir.z/okvir.w,1.);float vis=clamp(-s.y/.42,0.,1.);
    float sir=.13+vis*.10;float m=exp(-pow((s.x+sin(vis*5.-t*.5)*.03*vis)/sir,2.))*smoothstep(.10,-.06,s.y)*(1.-smoothstep(.12,.50,-s.y));
    float f=fb(vec2(s.x*7.+sin(s.y*6.+t*.35)*.5,s.y*4.2+t*.42));f=smoothstep(.42,.86,f);c+=vec3(.86,.82,.72)*f*m*para*.26*ul*iz1;}
  /* šećer u prahu koji još pada */
  if(secer>0.){for(int i=0;i<3;i++){float k=float(i);float g=70.+k*34.;vec2 s=q*vec2(g,g*.62);s.x+=sin(q.y*7.+k*2.)*.5;s.y-=t*(2.6+k*.9);vec2 id=floor(s),f=fract(s)-.5;float x=h(id+k*17.);
      float sr=exp(-pow((q.x-.43-(h(id.yx+k)-.5)*.10)/.10,2.));vec2 o=vec2(h(id+3.1)-.5,h(id+9.7)-.5)*.6;f-=o;
      c+=vec3(.95,.92,.86)*step(.72,x)*smoothstep(.10,.0,length(f*vec2(1.,.42)))*sr*smoothstep(.50,.40,q.y)*(.65-.15*k)*secer*ul*iz1;}}
  /* ivice fotografije tonu u mrak strane */
  vec2 g0=(px-okvir.xy)/ekran.y,g1=(okvir.xy+okvir.zw-px)/ekran.y;
  float m=mix(1.,smoothstep(0.,.38,g0.x),ivice.x)*mix(1.,smoothstep(0.,.26,g0.y),ivice.y)*mix(1.,smoothstep(0.,.38,g1.x),ivice.z)*mix(1.,smoothstep(0.,.26,g1.y),ivice.w);
  c=mix(vec3(0),c,m);
  c+=(h(gl_FragCoord.xy+fract(t))-.5)/255.;
  iz=vec4(max(c,osnova),1);
}`;
  function slika(u) { return new Promise(function (ok, ne) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = function () { ne(new Error('slika ' + u)); }; i.decoding = 'async'; i.src = u; }); }
  function napravi(platno, izvori) {
    var gl = platno.getContext('webgl2', { alpha: false, antialias: false, powerPreference: 'high-performance' }); if (!gl) throw new Error('nema WebGL2');
    var pr, U = {}, T = [], W = 1, V = 1, K = 1, slikeE;
    function sen(t, s) { var x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); return x; }
    function gradi() {
      pr = gl.createProgram(); gl.attachShader(pr, sen(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sen(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr);
      if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(pr) || 'program');
      gl.useProgram(pr); gl.bindVertexArray(gl.createVertexArray());
      for (var i = 0, n = gl.getProgramParameter(pr, gl.ACTIVE_UNIFORMS); i < n; i++) { var a = gl.getActiveUniform(pr, i).name; U[a] = gl.getUniformLocation(pr, a); }
      gl.uniform1i(U.slika, 0); gl.uniform1i(U.dub, 1); gl.enable(gl.BLEND); gl.blendEquation(gl.MAX); gl.blendFunc(gl.ONE, gl.ONE);
      T = slikeE.map(function (x) { return [tekst(x[0], true), tekst(x[1], false), x[0].naturalWidth, x[0].naturalHeight]; });
    }
    function tekst(im, mip) {
      var t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, mip ? gl.RGB8 : gl.R8, mip ? gl.RGB : gl.RED, gl.UNSIGNED_BYTE, im);
      [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T].forEach(function (k) { gl.texParameteri(gl.TEXTURE_2D, k, gl.CLAMP_TO_EDGE); }); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mip ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR); if (mip) gl.generateMipmap(gl.TEXTURE_2D); return t;
    }
    return Promise.all(izvori.map(function (z) { return Promise.all(z.map(slika)); })).then(function (s) {
      slikeE = s; gradi();
      return {
        gl: gl, obnovi: gradi,
        velicina: function (w, h, k) { W = w; V = h; K = k; platno.width = Math.round(w * k); platno.height = Math.round(h * k); gl.viewport(0, 0, platno.width, platno.height); },
        /* prizori: [{ i, okvir:[x,y,w,h], zize, pomak, prilaz, zum, ostrina, otvor, ulaz, izlaz, para, secer }] */
        crtaj: function (prizori, lampa, ms) {
          var o = [.024, .066, .048]; gl.clearColor(o[0], o[1], o[2], 1); gl.clear(gl.COLOR_BUFFER_BIT);
          gl.uniform2f(U.ekran, W * K, V * K); gl.uniform3fv(U.osnova, o); gl.uniform2f(U.lampa, lampa[0], lampa[1]); gl.uniform1f(U.t, (ms / 1000) % 600); gl.uniform1f(U.dpr, K);
          prizori.forEach(function (z) {
            var t = T[z.i], r = z.okvir; gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, t[0]); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, t[1]);
            gl.uniform4f(U.okvir, r[0] * K, r[1] * K, r[2] * K, r[3] * K); gl.uniform4f(U.ivice, r[0] > 2 ? 1 : 0, r[1] > 2 ? 1 : 0, r[0] + r[2] < W - 2 ? 1 : 0, r[1] + r[3] < V - 2 ? 1 : 0);
            gl.uniform2f(U.tex, t[2], t[3]); gl.uniform2f(U.zize, z.zize[0], z.zize[1]); gl.uniform2f(U.pomak, z.pomak[0], z.pomak[1]);
            gl.uniform4f(U.kam, z.prilaz, z.zum, z.ostrina, z.otvor); gl.uniform2f(U.svetlo, z.ulaz, z.izlaz); gl.uniform1f(U.para, z.para || 0); gl.uniform1f(U.secer, z.secer || 0);
            gl.drawArrays(gl.TRIANGLES, 0, 3);
          });
        },
        ugasi: function () { var x = gl.getExtension('WEBGL_lose_context'); if (x) x.loseContext(); }
      };
    });
  }

  /* Sala: ista fotografija od jutra do večeri. Maska: R prozori, G lampe nad stolovima, B sijalice u krošnjama. */
  var FS2 = `#version 300 es
precision highp float;
uniform sampler2D slika,dub,mas;uniform vec2 ekran,pomak;uniform vec4 okvir;uniform vec3 A,N;uniform float G,S,zlat,t;
out vec4 iz;
float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
void main(){
  vec2 u=(vec2(gl_FragCoord.x,ekran.y-gl_FragCoord.y)-okvir.xy)/okvir.zw;
  /* bliža krošnja i stolovi klize preko daljih */
  float z=1.,dz=1./12.;vec2 q=u;float d=0.,pz=1.,pd=0.;
  for(int i=0;i<13;i++){q=u-pomak*(z-.12);d=texture(dub,q).r;if(d>=z)break;pz=z;pd=d;z-=dz;}
  float a=pz-pd,b=d-z;z=mix(pz,z,clamp(a/max(a+b,1e-4),0.,1.));q=u-pomak*(z-.12);
  vec3 x=texture(slika,q).rgb,M=texture(mas,q).rgb;
  vec3 c=x*A+x*M.g*G*vec3(1.25,.80,.42);
  float vis=clamp((.545-q.y)/.33,0.,1.);vec3 nebo=mix(vec3(1.75,1.05,.62),vec3(.72,.86,1.18),smoothstep(.0,.85,vis));c=c*(1.-M.r)+x*N*mix(vec3(1.),nebo,zlat)*M.r;
  /* sijalice se pale jedna za drugom, pa tiho trepere */
  float k=(q.x>.477&&q.x<.662&&q.y>.334&&q.y<.469)?.12:n(q*vec2(46.,31.)),pali=smoothstep(k*.8,k*.8+.16,S)*(.90+.10*sin(t*1.3+k*50.))*min(S*1.6,1.);
  c+=x*pow(M.b,1.5)*pali*vec3(1.5,1.,.45)+max(M.b-.30,0.)*pali*1.25*vec3(1.05,.74,.36);
  c+=textureLod(mas,q,5.5).b*S*vec3(1.,.62,.24)*.42;
  /* zalazak se preliva preko okvira prozora */
  c+=textureLod(mas,q,6.).r*zlat*vec3(1.,.50,.17)*.34;
  c+=(h(gl_FragCoord.xy+fract(t))-.5)/255.;
  iz=vec4(c,1);
}`;
  function sala(platno, izvori) {
    var gl = platno.getContext('webgl2', { alpha: false, antialias: false }); if (!gl) throw new Error('nema WebGL2');
    var U = {}, W = 1, V = 1, K = 1, S;
    function gradi() {
      var pr = gl.createProgram(); [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS2]].forEach(function (x) { var s = gl.createShader(x[0]); gl.shaderSource(s, x[1]); gl.compileShader(s); gl.attachShader(pr, s); }); gl.linkProgram(pr);
      if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(pr) || 'program');
      gl.useProgram(pr); gl.bindVertexArray(gl.createVertexArray());
      ['slika', 'dub', 'mas', 'ekran', 'pomak', 'okvir', 'A', 'N', 'G', 'S', 'zlat', 't'].forEach(function (n) { U[n] = gl.getUniformLocation(pr, n); });
      S.forEach(function (im, i) {
        gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture()); gl.texImage2D(gl.TEXTURE_2D, 0, i === 1 ? gl.R8 : gl.RGB8, i === 1 ? gl.RED : gl.RGB, gl.UNSIGNED_BYTE, im); gl.generateMipmap(gl.TEXTURE_2D);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
        gl.uniform1i(U[['slika', 'dub', 'mas'][i]], i);
      });
    }
    return Promise.all(izvori.map(slika)).then(function (s) {
      S = s; gradi();
      return {
        obnovi: gradi,
        velicina: function (w, h, k) { W = w; V = h; K = k; platno.width = Math.round(w * k); platno.height = Math.round(h * k); gl.viewport(0, 0, platno.width, platno.height); },
        crtaj: function (r, pomak, sv, ms) {
          gl.uniform2f(U.ekran, W * K, V * K); gl.uniform4f(U.okvir, r[0] * K, r[1] * K, r[2] * K, r[3] * K); gl.uniform2f(U.pomak, pomak[0], pomak[1]);
          gl.uniform3fv(U.A, sv.A); gl.uniform3fv(U.N, sv.N); gl.uniform1f(U.G, sv.G); gl.uniform1f(U.S, sv.S); gl.uniform1f(U.zlat, sv.zlat); gl.uniform1f(U.t, (ms / 1000) % 600); gl.drawArrays(gl.TRIANGLES, 0, 3);
        },
        ugasi: function () { var x = gl.getExtension('WEBGL_lose_context'); if (x) x.loseContext(); }
      };
    });
  }
  return { napravi: napravi, sala: sala };
})();
