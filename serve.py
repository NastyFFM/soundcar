# HTTPS dev server for testing on phones in the local Wi-Fi (mic needs HTTPS).
# ponytail: self-signed cert, phone shows a warning once -> tap "visit anyway".
import http.server, ssl, os, subprocess, socket

os.chdir(os.path.dirname(os.path.abspath(__file__)))
if not os.path.exists("cert.pem"):
    subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "365",
                    "-keyout", "key.pem", "-out", "cert.pem", "-subj", "/CN=soundcar"], check=True)

# en0 = Mac Wi-Fi (a VPN would otherwise win the default route)
ip = subprocess.run(["ipconfig", "getifaddr", "en0"], capture_output=True, text=True).stdout.strip() or socket.gethostbyname(socket.gethostname())
httpd = http.server.ThreadingHTTPServer(("0.0.0.0", 8443), http.server.SimpleHTTPRequestHandler)
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); ctx.load_cert_chain("cert.pem", "key.pem")
httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)
print(f"Auf dem Handy öffnen: https://{ip}:8443")
httpd.serve_forever()
