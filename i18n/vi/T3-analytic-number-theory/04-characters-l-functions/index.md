---
title: "Đặc trưng Dirichlet và hàm L"
source: content/T3-analytic-number-theory/04-characters-l-functions/index.md
source_hash: "0d65a139"
translator: agent
reviewed_by: ""
---

Mỗi số nguyên tố $p > 2$ có dạng $4k + 1$ hoặc $4k + 3$. Tới $10^6$ có 39 175 số nguyên tố dạng thứ nhất và 39 322 số nguyên tố dạng thứ hai (@fig:anch-opening). Hai lớp có số lượng gần bằng nhau. Để hiểu vì sao, ta cần một hàm vừa biết lớp của $n$, vừa biết $n$ là tích của các số nguyên tố như thế nào. Những hàm nào làm được cả hai việc, và $\zeta(s)$ trở thành gì khi ta đưa chúng vào chuỗi của nó?

::: figure fig:anch-opening {fig=t3-anch-opening width=0.95}
Bên trái: số các số nguyên tố dạng $4k + 1$ (nét liền) và dạng $4k + 3$ (nét đứt) không vượt quá $x$, với $x \le 200$. Bên phải: số thứ hai trừ số thứ nhất, với $x \le 10000$. Tới $10^4$, hiệu này không bao giờ nhỏ hơn $0$, và nó không vượt quá $19$.
:::

Những hàm như vậy là các đặc trưng modulo $q$. Chương 5 dùng chúng để chứng minh rằng mỗi lớp $a$ modulo $q$ với $\gcd(a, q) = 1$ chứa vô hạn số nguyên tố. Chương này chuẩn bị các hàm $L(s, \chi)$, như Chương 2 đã chuẩn bị $\zeta(s)$.

## Mục tiêu

Sau chương này bạn có thể:

- viết ra mọi đặc trưng modulo $q$, và viết một lớp thặng dư dưới dạng một trung bình theo chúng;
- tìm dẫn tử của một đặc trưng, và tìm đặc trưng nguyên thủy cảm sinh ra nó;
- liệt kê các đặc trưng thực nguyên thủy, và tính giá trị của chúng bằng ký hiệu Jacobi;
- tính tổng Gauss của một đặc trưng thực, và ước lượng một tổng của $\chi(n)$ trên một khoảng bất kỳ;
- thác triển $L(s, \chi)$ ra toàn mặt phẳng, và chứng minh phương trình hàm của nó;
- viết $\frac{L'}{L}(s, \chi)$ dưới dạng một tổng theo các không điểm, và tìm các không điểm đầu tiên bằng máy tính.

## Kiến thức cần có

Từ T1 bạn cần các phần tử khả nghịch modulo $q$: [[primitive-root|căn nguyên thủy]], chỉ số, các phần tử khả nghịch modulo $2^k$ (Chương 2), [[chinese-remainder-theorem|định lý số dư Trung Hoa]] (Chương 1), [[mobius-inversion|phép nghịch đảo Möbius]] (Chương 5) và luật thuận nghịch bậc hai với [[jacobi-symbol|ký hiệu Jacobi]] (Chương 4). Từ N5 bạn cần [[gamma-function|hàm gamma]] và [[hadamard-factorization-theorem|định lý Hadamard]]. Từ cuốn sách này bạn cần phép lấy tổng từng phần và [[euler-product|tích Euler]] của Chương 1. Từ Chương 2 bạn cần hàm theta với phép tịnh tiến, công thức Euler-Maclaurin, công thức Stirling và định lý Phragmén-Lindelöf.

Trong chương này, $q \ge 1$ là một số nguyên, $s = \sigma + it$, $\log$ là lôgarit tự nhiên và $e(x) = e^{2\pi i x}$. Một tổng theo $n$ modulo $q$ có một số hạng cho mỗi lớp. Các tổng theo $\chi$ mà không có điều kiện nào khác được lấy trên mọi đặc trưng modulo $q$. Một hằng số trong $O$ phụ thuộc vào một tham số thì mang tham số đó làm chỉ số dưới.
