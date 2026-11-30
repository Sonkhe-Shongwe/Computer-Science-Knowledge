"""Y2-09 Networking and Web Fundamentals; approved RC2."""
import sys,socket,threading,json,ipaddress,http.client
from http.server import BaseHTTPRequestHandler,HTTPServer
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *
D=Deck("Y2-09 / NETWORK & WEB","CS KNOWLEDGE / YEAR 02")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body):banner(s,"Principle",body)
def box(s,x,y,w,h,label,ac="blue",size=18):
    rect(s,x,y,w,h,{"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[ac],ac if ac!="ink" else None,1)
    t=txt(s,x+.10,y+.05,w-.20,h-.10,label,size,"white" if ac=="ink" else ac,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def side(s,notes):
    for i,(a,b) in enumerate(notes):
        y=2.30+i*1.22
        txt(s,7.30,y,5.37,.25,a.upper(),13,"amber" if i==2 else "blue",True)
        txt(s,7.30,y+.33,5.37,.83,b,18)
def table(title,subtitle,headers,rows,principle,step=.80,size=17):
    s=page("Technical comparison",title,subtitle)
    for x,w,h in zip((M,3.65,8.30),(2.85,4.50,4.37),headers):txt(s,x,2.24,w-.12,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=2.86+i*step
        line(s,M,y-.15,W-M,y-.15)
        for j,(x,w,v) in enumerate(zip((M,3.65,8.30),(2.85,4.50,4.37),row)):
            txt(s,x,y,w-.12,step-.16,v,size,"ink" if j<2 else "teal",j==0)
    cue(s,principle)
def code(s,body,label,size=16):
    rect(s,M,2.25,6.24,3.70,"ink",None,1)
    txt(s,M+.23,2.44,5.78,.28,label,13,"93C5FD",True)
    txt(s,M+.23,2.90,5.78,2.85,body,size,"white",font=F["code"])
s=page("Concept anatomy","Network layers and encapsulation","Each layer provides services to the layer above it.")
for i,(label,detail) in enumerate([("Application","HTTP / DNS"),("Transport","TCP / UDP"),("Internet","IP packets"),("Link","Ethernet / Wi-Fi")]):
    y=2.36+i*.83
    box(s,M,y,2.75,.61,label,"teal" if i==0 else "blue",18)
    txt(s,3.70,y+.12,3.14,.35,detail,18,"ink")
side(s,[("Encapsulation","Each layer adds protocol information as needed."),("Peer protocols","Endpoints interpret the corresponding layer's data."),("Scope","IP routes across networks; link delivery is local to a hop.")])
cue(s,"Separate application semantics from transport and packet forwarding.")
s=page("Architecture map","IP addressing and routing","Routers forward packets using destination prefixes and next-hop information.")
for i,(a,b) in enumerate([("Host A","192.0.2.10"),("Router","Next hop"),("Host B","198.51.100.20")]):
    x=M+i*2.10
    box(s,x,3.06,1.95,.72,a,"teal" if i==1 else "blue",18)
    txt(s,x,4.00,1.95,.45,b,15,"muted",False,"center")
    if i<2:line(s,x+1.95,3.42,x+2.10,3.42,"muted",True)
txt(s,M,5.20,6.20,.40,"Illustrative documentation addresses",16,"muted")
side(s,[("Prefix","A /24 IPv4 prefix identifies the first 24 address bits."),("Forwarding","Choose the longest matching route; use a next hop."),("Limitation","IP is best effort; delivery and order are not guaranteed.")])
cue(s,"An IP address identifies an interface or endpoint, not a person.")
table("TCP and UDP transport","Choose transport according to delivery semantics and application requirements.",
["PROPERTY","TCP","UDP"],[
("Data model","Ordered byte stream","Datagrams with boundaries"),
("Delivery","Reliable while connection succeeds","No built-in reliable delivery"),
("Control","Flow and congestion control","Application handles needed control"),
("Typical use","HTTP/1.1, HTTP/2","DNS queries, QUIC transport")],
"TCP has no message boundaries; UDP does not guarantee order or delivery.")
s=page("Process and lifecycle","TCP: reliable byte delivery","TCP uses sequence numbers, acknowledgements and retransmission.")
box(s,M,2.42,2.15,.59,"Sender","blue",18);box(s,4.70,2.42,2.15,.59,"Receiver","teal",18)
for y,a,b,label in [(3.35,1.725,5.775,"Bytes 0–99"),(4.05,5.775,1.725,"ACK 100"),(4.78,1.725,5.775,"Bytes 100–199")]:
    line(s,a,y,b,y,"muted",True)
    txt(s,2.10,y-.32,3.28,.28,label,16,"ink",False,"center")
txt(s,M,5.48,6.20,.36,"Illustrative relative sequence numbers",15,"muted")
side(s,[("Sequence","Locate bytes within the stream."),("ACK","Indicate the next expected byte in this example."),("Failure","Retransmission cannot guarantee success indefinitely.")])
cue(s,"Reliable transport is not proof that an application processed a request.")
s=page("Architecture map","Ports and sockets","A port identifies a transport endpoint within an IP host.")
box(s,M,2.65,2.72,.71,"Client socket","blue",18)
box(s,4.30,2.65,2.55,.71,"Server socket","teal",18)
line(s,3.37,3.005,4.30,3.005,"muted",True)
txt(s,M,3.65,2.72,.72,"192.0.2.10\n:53000",17,"ink",False,"center")
txt(s,4.30,3.65,2.55,.72,"198.51.100.20\n:443",17,"ink",False,"center")
txt(s,M,5.15,6.20,.38,"TCP connection / example endpoints",16,"muted")
side(s,[("Port","16-bit number in TCP or UDP; conventions are not guarantees."),("Socket","OS interface to a communication endpoint."),("Connection","TCP endpoints are identified by addresses and ports.")])
cue(s,"A listening socket accepts connections; each accepted socket carries a stream.")
s=page("Process and lifecycle","DNS resolves names","A resolver obtains records from caches or the DNS hierarchy.")
for i,(a,b) in enumerate([("Client","Query name"),("Resolver","Cache / recurse"),("DNS servers","Authoritative data")]):
    x=M+i*2.10
    box(s,x,2.75,1.95,.70,a,"teal" if i==1 else "blue",16)
    txt(s,x,3.72,1.95,.68,b,17,"ink",False,"center")
    if i<2:line(s,x+1.95,3.10,x+2.10,3.10,"muted",True)
txt(s,M,5.15,6.20,.42,"A / AAAA records: IPv4 / IPv6 addresses",17,"teal",True)
side(s,[("Resolution","Recursive resolvers may query root, TLD and authoritative servers."),("Cache","TTL limits how long records may be reused."),("Scope","DNS returns many record types, not only addresses.")])
cue(s,"DNS resolution and opening a network connection are separate operations.")
s=page("Concept anatomy","TLS protects data in transit","TLS authenticates endpoints as configured and protects application traffic.")
box(s,M,2.70,2.40,.71,"Client","blue",19);box(s,4.47,2.70,2.40,.71,"Server","teal",19)
for y,a,b,label in [(3.76,1.85,5.67,"Handshake"),(4.42,5.67,1.85,"Certificate / proof"),(5.08,1.85,5.67,"Protected traffic")]:
    line(s,a,y,b,y,"muted",True)
    txt(s,2.05,y-.30,3.42,.27,label,15,"ink",False,"center")
side(s,[("Confidentiality","Encrypt traffic using negotiated keys."),("Integrity","Detect unauthorised modification."),("Identity","HTTPS clients verify certificate trust and hostname.")])
cue(s,"TLS does not make unsafe application code safe or hide all metadata.")
s=page("Code and implementation","HTTP requests and responses","HTTP defines methods, headers, status codes and representations.")
code(s,'GET /rooms/7 HTTP/1.1\nHost: example.com\n\nHTTP/1.1 200 OK\nContent-Type: application/json\nContent-Length: 8\n\n{"id":7}',"HTTP/1.1 / ILLUSTRATIVE",15)
side(s,[("Request","Method, target, headers and optional content."),("Response","Status, headers and optional content."),("Versions","HTTP/2 and HTTP/3 encode messages differently.")])
cue(s,"HTTP semantics are distinct from the underlying wire format.")
table("HTTP methods and status codes","Methods express request intent; status codes report the outcome.",
["METHOD","SEMANTICS","COMMON SUCCESS"],[
("GET","Retrieve a representation; safe","200 OK"),
("POST","Resource-specific processing","201 Created / 200 OK"),
("PUT","Create or replace target state","200 OK / 204 No Content"),
("DELETE","Remove target resource association","204 No Content")],
"GET, PUT and DELETE are idempotent by semantics; responses may differ.")
s=page("Concept anatomy","REST and JSON interfaces","REST is an architectural style; JSON is a representation format.")
code(s,'GET /rooms/7\n\n{\n  "id": 7,\n  "available": true\n}',"RESOURCE / JSON",18)
side(s,[("Resource","Use a stable identifier and meaningful representations."),("Stateless","Each REST request carries the information needed to interpret it."),("Contract","Define fields, errors, status codes and compatibility rules.")])
cue(s,"JSON over HTTP alone does not establish that an API is RESTful.")
s=page("Architecture map","Cookies and sessions","HTTP is stateless; application state can be linked across requests.")
box(s,M,2.64,2.45,.70,"Browser","blue",18);box(s,4.40,2.64,2.45,.70,"Server","teal",18)
for y,a,b,label in [(3.78,5.625,1.875,"Set-Cookie: sid=..."),(4.57,1.875,5.625,"Cookie: sid=...")]:
    line(s,a,y,b,y,"muted",True)
    txt(s,2.08,y-.33,3.32,.28,label,15,"ink",False,"center")
txt(s,M,5.36,6.20,.38,"Server looks up session by identifier",17,"teal",True)
side(s,[("Cookie","Browser stores and sends scoped cookie data."),("Session","Server may associate an opaque ID with session state."),("Controls","Secure, HttpOnly and SameSite reduce specific risks.")])
cue(s,"Session identifiers are credentials; expire and rotate them appropriately.")
s=page("Architecture map","Frontend, backend and proxies","Client interfaces, intermediaries and services divide responsibilities.")
for i,(a,b) in enumerate([("Browser","UI / fetch"),("Reverse proxy","Route / cache"),("Backend","Rules / data")]):
    x=M+i*2.10
    box(s,x,2.74,1.95,.70,a,"teal" if i==2 else "blue",16)
    txt(s,x,3.72,1.95,.68,b,17,"ink",False,"center")
    if i<2:line(s,x+1.95,3.09,x+2.10,3.09,"muted",True)
txt(s,M,5.13,6.20,.42,"Request path / simplified deployment",17,"muted")
side(s,[("Frontend","Presentation, interaction and client-side state."),("Backend","Authorisation, business rules and persistence."),("Proxy","Reverse proxies act for servers; forward proxies act for clients.")])
cue(s,"Never rely on frontend validation as the only security boundary.")
table("Platform constraints shape design","Web, mobile and desktop applications have different operating environments.",
["PLATFORM","CONSTRAINTS","DESIGN RESPONSE"],[
("Web","Browser sandbox and varied devices","Responsive, accessible interfaces"),
("Mobile","Battery, intermittent links, permissions","Offline handling and small payloads"),
("Desktop","OS integration and distribution","Platform APIs and safe updates"),
("Shared","Untrusted networks and changing state","Timeouts, recovery and validation")],
"Select platform capabilities from actual user needs, not assumptions.")
table("Diagnose a failed web request","Test each layer independently before changing application code.",
["SYMPTOM","CHECK","POSSIBLE CAUSE"],[
("Name fails","DNS resolution","Record or resolver issue"),
("Connect fails","Address, port, route","Listener or network policy"),
("TLS fails","Trust, hostname, clock","Certificate or configuration"),
("HTTP error","Status, headers, logs","Request or service failure")],
"Use timeouts and observe evidence; never disable certificate checks to fix TLS.")
def self_test():
    net=ipaddress.ip_network("192.0.2.0/24")
    assert ipaddress.ip_address("192.0.2.10") in net
    assert ipaddress.ip_address("198.51.100.20") not in net
    # Actual local TCP stream; do not assume a single recv returns all bytes.
    with socket.socket() as listener:
        listener.bind(("127.0.0.1",0));listener.listen(1);listener.settimeout(3)
        with socket.create_connection(listener.getsockname(),timeout=3) as client:
            with listener.accept()[0] as conn:
                conn.settimeout(3);client.sendall(b"hello");client.shutdown(socket.SHUT_WR)
                chunks=[]
                while True:
                    data=conn.recv(2)
                    if not data:break
                    chunks.append(data)
                assert b"".join(chunks)==b"hello"
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path!="/rooms/7":
                self.send_error(404);return
            data=json.dumps({"id":7,"available":True}).encode()
            self.send_response(200);self.send_header("Content-Type","application/json")
            self.send_header("Content-Length",str(len(data)));self.end_headers();self.wfile.write(data)
        def log_message(self,*args):pass
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        server.timeout=3
        t=threading.Thread(target=server.serve_forever,daemon=True);t.start()
        try:
            c=http.client.HTTPConnection(*server.server_address,timeout=3)
            try:
                c.request("GET","/rooms/7");res=c.getresponse()
                assert res.status==200 and res.getheader("Content-Type")=="application/json"
                assert json.loads(res.read())=={"id":7,"available":True}
                c.request("GET","/missing");res=c.getresponse();assert res.status==404;res.read()
            finally:c.close()
        finally:server.shutdown();t.join(timeout=3)
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Networking-and-Web-Fundamentals.pptx"))
    print("IPv4 prefix, loopback TCP stream, HTTP status and JSON response assertions passed;",len(D.p.slides),"slides")
