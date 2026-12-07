# -*- coding: utf-8 -*-
"""Thêm Google Analytics 4 vào site anlabstudio.org.
Cách dùng: chép file này vào THƯ MỤC GỐC của repo anlabstudio (cùng chỗ với index.html), rồi chạy:
    python them-google-analytics.py GTM-XXXXXXX
(thay bằng ID thật: G-… hoặc GTM-…). Chạy lại nhiều lần vẫn an toàn; chạy lại với ID khác sẽ đổi ID.
Sau đó mở GitHub Desktop → Commit → Push."""
import glob, os, re, sys

TAG = b'<script defer src="anlab-analytics.js"></script>'
JS = "/* AnLAB — Google Analytics / Tag Manager, dùng chung cho mọi trang.\n   Chỉ cần sửa GA_ID bên dưới: ID dạng G-XXXXXXXXXX (gtag.js) hoặc GTM-XXXXXXX (Tag Manager).\n   Để nguyên G-XXXXXXXXXX thì file này không làm gì. Chỉ đếm khi truy cập từ anlabstudio.org. */\n(function () {\n  var GA_ID = 'G-XXXXXXXXXX';\n  if (!/^(G|GTM)-[A-Z0-9]{6,}$/.test(GA_ID) || GA_ID === 'G-XXXXXXXXXX') return;\n  if (!/(^|\\.)anlabstudio\\.org$/.test(location.hostname)) return;\n  window.dataLayer = window.dataLayer || [];\n  var s = document.createElement('script');\n  s.async = true;\n  if (GA_ID.indexOf('GTM-') === 0) {\n    window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });\n    s.src = 'https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(GA_ID);\n  } else {\n    window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };\n    window.gtag('js', new Date());\n    window.gtag('config', GA_ID);\n    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(GA_ID);\n  }\n  document.head.appendChild(s);\n})();\n"

def main():
    if len(sys.argv) != 2 or not re.fullmatch(r'(G|GTM)-[A-Z0-9]{6,}', sys.argv[1]):
        sys.exit('Cần Measurement ID dạng G-XXXXXXXXXX hoặc GTM-XXXXXXX. Ví dụ: python them-google-analytics.py GTM-ABC1234')
    ga = sys.argv[1]
    if not os.path.exists('index.html'):
        sys.exit('Hãy chạy file này trong thư mục gốc của repo anlabstudio (nơi có index.html).')
    open('anlab-analytics.js', 'w', encoding='utf-8', newline='').write(JS.replace('G-XXXXXXXXXX', ga, 1) if False else JS.replace("var GA_ID = 'G-XXXXXXXXXX';", "var GA_ID = '%s';" % ga))
    files = sorted(glob.glob('*.html')) + [os.path.join('.github', 'template-bai.html')]
    n = 0
    for f in files:
        if not os.path.exists(f):
            continue
        b = open(f, 'rb').read()
        if TAG in b:
            continue
        i = b.find(b'</head>')
        if i < 0:
            print('Bỏ qua (không thấy </head>):', f); continue
        open(f, 'wb').write(b[:i] + TAG + b'\n' + b[i:]); n += 1
    keep = os.path.join('.github', 'cleanup-keep.txt')
    if os.path.exists(keep):
        t = open(keep, encoding='utf-8').read()
        if 'anlab-analytics.js' not in t:
            open(keep, 'a', encoding='utf-8', newline='').write(('' if t.endswith('\n') else '\n') + 'anlab-analytics.js\n')
    f = 'chinh-sach-bao-mat.html'
    if os.path.exists(f):
        s = open(f, encoding='utf-8').read()
        if 'Google Analytics' not in s:
            pairs = [
              ('<h2>Quảng cáo</h2>', '<h2>Thống kê truy cập</h2><p>Website dùng Google Analytics để thống kê lượt truy cập ở mức tổng hợp (số lượt xem, trang được xem, quốc gia, loại thiết bị). Google Analytics dùng cookie và không cho chúng tôi biết danh tính cá nhân của bạn.</p><h2>Quảng cáo</h2>'),
              ('<h2>Advertising</h2>', '<h2>Traffic statistics</h2><p>The website uses Google Analytics to measure visits in aggregate (page views, pages viewed, country, device type). Google Analytics uses cookies and does not tell us who you are personally.</p><h2>Advertising</h2>'),
              ('không thu thập thông tin cá nhân của người truy cập.', 'không thu thập thông tin cá nhân của người truy cập (ngoài số liệu thống kê tổng hợp bên dưới).'),
              ("does not collect visitors' personal information.", "does not collect visitors' personal information (apart from the aggregate statistics below)."),
            ]
            for a, b2 in pairs:
                s = s.replace(a, b2, 1)
            open(f, 'w', encoding='utf-8', newline='').write(s)
    print('Xong: ID %s, đã chèn vào %d trang. Giờ Commit + Push bằng GitHub Desktop.' % (ga, n))

main()
