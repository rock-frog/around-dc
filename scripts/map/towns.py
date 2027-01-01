import json,sys
T="""Washington|38.9072|-77.0369|0
Baltimore|39.2904|-76.6122|0
Annapolis|38.9784|-76.4922|1
Alexandria|38.8048|-77.0469|1
Arlington|38.8816|-77.0910|1
Columbia|39.2037|-76.8610|1
Frederick|39.4143|-77.4105|1
Leesburg|39.1157|-77.5636|1
Manassas|38.7509|-77.4753|1
Waldorf|38.6246|-76.9391|1
Fredericksburg|38.3032|-77.4605|1
Towson|39.4015|-76.6019|1
Rockville|39.0840|-77.1528|1
Silver Spring|38.9907|-77.0261|1
Bowie|38.9426|-76.7302|1
Fairfax|38.8462|-77.3064|1
Reston|38.9586|-77.3570|1
Glen Burnie|39.1626|-76.6247|1
La Plata|38.5293|-76.9753|1
Prince Frederick|38.5404|-76.5844|1
Solomons|38.3187|-76.4541|1
Woodbridge|38.6582|-77.2497|1
Westminster|39.5754|-76.9958|1
Bel Air|39.5359|-76.3483|1
Warrenton|38.7135|-77.7953|1
Leonardtown|38.2912|-76.6358|1
Ellicott City|39.2673|-76.7983|1
Germantown|39.1732|-77.2717|1
Laurel|39.0993|-76.8483|1
Stevensville|38.9807|-76.3144|2
Chesapeake Beach|38.6859|-76.5336|2
Lexington Park|38.2668|-76.4538|2
Quantico|38.5220|-77.2930|2
Stafford|38.4220|-77.4080|2
Ashburn|39.0438|-77.4874|2
Sterling|39.0062|-77.4286|2
Herndon|38.9696|-77.3861|2
Tysons|38.9187|-77.2311|2
McLean|38.9339|-77.1773|2
Vienna|38.9012|-77.2653|2
Falls Church|38.8823|-77.1711|2
Springfield|38.7893|-77.1872|2
Burke|38.7935|-77.2717|2
Centreville|38.8404|-77.4289|2
Chantilly|38.8943|-77.4311|2
Gainesville|38.7957|-77.6139|2
Bethesda|38.9847|-77.0947|2
Gaithersburg|39.1434|-77.2014|2
Olney|39.1532|-77.0669|2
Wheaton|39.0398|-77.0553|2
College Park|38.9897|-76.9378|2
Hyattsville|38.9559|-76.9455|2
Greenbelt|39.0046|-76.8755|2
Upper Marlboro|38.8159|-76.7497|2
National Harbor|38.7826|-77.0174|2
Oxon Hill|38.8034|-76.9897|2
Clinton|38.7651|-76.8983|2
Crofton|39.0018|-76.6875|2
Odenton|39.0840|-76.7000|2
Severna Park|39.0704|-76.5452|2
Pasadena|39.1073|-76.5711|2
Dundalk|39.2507|-76.5205|2
Essex|39.3093|-76.4752|2
Parkville|39.3773|-76.5394|2
Pikesville|39.3743|-76.7225|2
Owings Mills|39.4195|-76.7803|2
Cockeysville|39.4812|-76.6439|2
Timonium|39.4370|-76.6197|2
Catonsville|39.2721|-76.7319|2
Dale City|38.6370|-77.3110|2
Purcellville|39.1368|-77.7147|2
Middleburg|38.9690|-77.7355|2
Mount Airy|39.3762|-77.1547|2
Damascus|39.2884|-77.2039|2
Kent Island|38.9300|-76.3000|2
BWI Airport|39.1774|-76.6684|3
Reagan National|38.8512|-77.0402|3
Dulles Airport|38.9531|-77.4565|3
Georgetown|38.9097|-77.0654|3
Capitol Hill|38.8899|-76.9905|3
Navy Yard|38.8764|-77.0035|3
Dupont Circle|38.9096|-77.0434|3
Adams Morgan|38.9215|-77.0422|3
Anacostia|38.8629|-76.9850|3
Shaw|38.9126|-77.0216|3
Brookland|38.9332|-76.9946|3
The Wharf|38.8790|-77.0240|3
Old Town|38.8048|-77.0469|4
Fells Point|39.2826|-76.5926|3
Canton|39.2804|-76.5739|3
Federal Hill|39.2787|-76.6125|3
Hampden|39.3315|-76.6355|3
Mount Vernon|39.2976|-76.6157|3
Inner Harbor|39.2856|-76.6100|3
Clarendon|38.8868|-77.0954|3
Crystal City|38.8579|-77.0510|3"""
d=json.load(open(sys.argv[1]))
d['towns']=[[n,float(a),float(b),int(r)] for n,a,b,r in (l.split('|') for l in T.strip().splitlines()) if r!='4']
json.dump(d,open(sys.argv[2],'w'),separators=(',',':'))
print(len(d['towns']))
