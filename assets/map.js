/* service area map, drawn here so it shows everywhere: shop pin, shaded 30-mile area, town dots */
(function(){function M(){
  var el=document.getElementById('smap'); if(!el) return;
  var shop=[29.9792,-95.2553],W=640,H=400,S=6.6; /* S = pixels per mile */
  function xy(la,lo){return [W/2+(lo-shop[1])*59.9*S, H/2-(la-shop[0])*69.0*S]}
  var towns=[['Humble',29.9988,-95.2622,'area-humble','l',-3],['Atascocita',29.9988,-95.1766,'area-atascocita','r',17],['Kingwood',30.0499,-95.1846,'area-kingwood','r',-4],['Spring',30.0799,-95.4172,'area-spring','l',5],['The Woodlands',30.1658,-95.4613,'area-the-woodlands','r',5],['Crosby',29.9119,-95.0621,'area-crosby','r',5],['Huffman',30.0283,-95.0849,'area-huffman','r',5],['Aldine',29.9225,-95.3802,'area-aldine','l',8],['Sheldon',29.8688,-95.1266,'area-sheldon','r',5],['Summerwood',29.9130,-95.2300,'area-summerwood','r',17],['Fall Creek',29.9680,-95.3350,'area-fall-creek','l',2],['Northeast Houston',29.8350,-95.2700,'area-northeast-houston','l',5]];
  var c=xy(shop[0],shop[1]),r=30*S,h='';
  h+='<svg viewBox="0 0 '+W+' '+H+'" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid slice" style="display:block;width:100%;height:100%" font-family="Barlow,Arial,sans-serif">';
  h+='<defs><linearGradient id="smg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#EAF1FB"/><stop offset="1" stop-color="#D5E3F7"/></linearGradient></defs>';
  h+='<rect width="'+W+'" height="'+H+'" fill="url(#smg)"/>';
  h+='<circle cx="'+c[0]+'" cy="'+c[1]+'" r="'+r+'" fill="#FFC72C" fill-opacity=".28" stroke="#0A3D91" stroke-width="2.5" stroke-dasharray="7 6"/>';
  h+='<text x="'+c[0]+'" y="'+(c[1]-150)+'" text-anchor="middle" font-size="15" font-weight="700" fill="#0A3D91">No trip fee inside 30 miles</text>';
  var hs=xy(29.7604,-95.3698);h+='<text x="'+hs[0]+'" y="'+hs[1]+'" text-anchor="middle" font-size="17" font-weight="800" fill="#5E6873" letter-spacing="2">HOUSTON</text>';
  towns.forEach(function(t){var p=xy(t[1],t[2]),L=t[4]=='l';
    h+='<a href="'+t[3]+'"><circle cx="'+p[0]+'" cy="'+p[1]+'" r="6" fill="#1668E3" stroke="#fff" stroke-width="2"/><text x="'+(p[0]+(L?-11:11))+'" y="'+(p[1]+t[5])+'" text-anchor="'+(L?'end':'start')+'" font-size="13.5" font-weight="700" fill="#13233A">'+t[0]+'</text></a>'});
  h+='<g transform="translate('+c[0]+','+c[1]+')"><path d="M0 0C-9 -13 -14 -19 -14 -27a14 14 0 0 1 28 0c0 8 -5 14 -14 27z" fill="#0A3D91" stroke="#fff" stroke-width="2"/><circle cx="0" cy="-27" r="5.5" fill="#FFC72C"/></g>';
  h+='<text x="'+c[0]+'" y="'+(c[1]-44)+'" text-anchor="middle" font-size="13" font-weight="800" fill="#0A3D91">Our shop</text>';
  h+='</svg>';
  el.innerHTML=h;
}
if(document.readyState!='loading')M();else document.addEventListener('DOMContentLoaded',M);})();
