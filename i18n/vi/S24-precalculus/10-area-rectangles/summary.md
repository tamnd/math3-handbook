---
title: Tóm tắt
source: content/S24-precalculus/10-area-rectangles/summary.md
source_hash: "81def888"
translator: agent
reviewed_by: ""
---

1. Để tìm diện tích dưới $f \ge 0$ trên $[a, b]$, cắt đoạn thành $n$ dải có độ rộng $\Delta x = \frac{b - a}{n}$, với các điểm $x_k = a + k\,\Delta x$. Tổng trái $L_n = \Delta x \sum_{k=0}^{n-1} f(x_k)$ và tổng phải $R_n = \Delta x \sum_{k=1}^{n} f(x_k)$ cộng diện tích của các hình chữ nhật.
2. Với $f$ đồng biến, $L_n \le A \le R_n$, và với $f$ nghịch biến thì thứ tự đảo ngược. Khoảng cách là $|R_n - L_n| = \frac{|f(b) - f(a)|\,(b - a)}{n}$, nên sai số của mỗi tổng co lại như $\frac1n$.
3. Với tổng các bình phương, tổng các lập phương và định lý kẹp, diện tích dưới $x$, $x^2$ và $x^3$ từ 0 đến $b$ là $\frac{b^2}{2}$, $\frac{b^3}{3}$ và $\frac{b^4}{4}$.
4. Hình viên phân parabol được một dây cung từ $x = a$ đến $x = b$ cắt ra từ $y = x^2$ có diện tích $\frac{(b - a)^3}{6}$, bằng $\frac43$ tam giác nằm trong nó (Archimedes).
5. Diện tích dưới $\frac1x$ từ $c$ đến $ct$ bằng diện tích từ 1 đến $t$. Vậy diện tích từ 1 đến $t$ tuân theo quy tắc lôgarit của tích, và nó bằng $\ln t$. Chẳng hạn, diện tích từ 1 đến 2 là $\ln 2 = 0.693$.
6. Tổng điểm giữa $M_n$ lấy độ cao tại điểm giữa của các dải, và tổng hình thang $T_n = \frac{L_n + R_n}{2}$ dùng các dây cung. Cả hai chính xác với đường thẳng, và sai số của chúng co lại như $\frac{1}{n^2}$. Với một đồ thị uốn lên trên, $M_n \le A \le T_n$.
7. Quãng đường đi được với một tốc độ thay đổi là diện tích dưới đồ thị của tốc độ. Với vận tốc, có dấu, độ thay đổi vị trí là diện tích có dấu, còn quãng đường đi được là tổng diện tích.
8. Hàm diện tích $A(x)$ của $f$ từ $a$ là diện tích có dấu từ $a$ đến $x$. Với $f$ đồng biến, $f(x) \le \frac{A(x + h) - A(x)}{h} \le f(x + h)$, nên hệ số góc của hàm diện tích là độ cao của đường cong.
9. Để tìm một diện tích từ $a$ đến $b$, hãy đoán một hàm số $G$ có hệ số góc là $f$. Khi đó diện tích là $G(b) - G(a)$. Mối liên hệ này giữa hệ số góc và diện tích là cốt lõi của giải tích.

## Ký hiệu

$\Delta x = \frac{b - a}{n}$ là độ rộng của một dải, và $x_k = a + k\,\Delta x$ là các điểm cắt. $L_n$, $R_n$, $M_n$ và $T_n$ là tổng trái, tổng phải, tổng điểm giữa và tổng hình thang với $n$ dải, và $m_k$ là điểm giữa của dải thứ $k$. $A(x)$ là hàm diện tích, và $H_n = 1 + \frac12 + \dots + \frac1n$ trong @exr:are-harmonic.
