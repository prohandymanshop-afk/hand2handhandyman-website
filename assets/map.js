/* service area map: shop pin + shaded 30-mile coverage */
window.addEventListener('load',function(){
  var el=document.getElementById('smap'); if(!el||!window.L) return;
  var shop=[29.9792,-95.2553];
  var m=L.map(el,{scrollWheelZoom:false,attributionControl:true}).setView([29.99,-95.25],9);
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:18,attribution:'&copy; OpenStreetMap'}).addTo(m);
  var c=L.circle(shop,{radius:48280,color:'#5E6873',weight:2,fillColor:'#8A949F',fillOpacity:.35}).addTo(m).bindTooltip('No trip fee within 30 miles');m.fitBounds(c.getBounds(),{padding:[6,6]});
  var towns=[['Humble',29.9988,-95.2622],['Atascocita',29.9988,-95.1766],['Kingwood',30.0499,-95.1846],['Spring',30.0799,-95.4172],['The Woodlands',30.1658,-95.4613],['Crosby',29.9119,-95.0621],['Huffman',30.0283,-95.0849],['Aldine',29.9325,-95.3802],['Sheldon',29.8688,-95.1266],['Lake Houston',29.9900,-95.1300],['Summerwood',29.9230,-95.2360],['Fall Creek',29.9780,-95.2960]];
  towns.forEach(function(t){L.circleMarker([t[1],t[2]],{radius:5,color:'#0A3D91',weight:2,fillColor:'#1668E3',fillOpacity:1}).addTo(m).bindTooltip(t[0])});
  L.marker(shop).addTo(m).bindPopup('<b>Hand 2 Hand Handyman</b><br>8455 Will Clayton Pkwy, Humble, TX 77338<br><a href="tel:+12818278048">281-827-8048</a>');
});
