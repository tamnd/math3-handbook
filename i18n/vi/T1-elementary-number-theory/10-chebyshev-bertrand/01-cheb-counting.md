---
title: Đếm số nguyên tố
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/01-cheb-counting.md
source_hash: "c9e5ec00"
translator: agent
reviewed_by: ""
---

::: definition def:cheb-prime-counting (Hàm đếm số nguyên tố)
Với $x$ thực, **hàm đếm số nguyên tố** $\pi(x)$ là số các số nguyên tố $p \leq x$.
:::

::: lean def:cheb-prime-counting
:::

Vậy $\pi(10) = 4$ và $\pi(100) = 25$. Ở đây $\pi$ không phải là số $3.14159\ldots$; ngữ cảnh luôn phân biệt được hai thứ này. Một cái sàng tính $\pi(x)$ với $x$ đến khoảng $10^{10}$ trên một máy tính xách tay. Các giá trị lớn hơn cần những phương pháp khéo hơn, đếm các số nguyên tố mà không liệt kê chúng.

| $x$ | 10 | $10^2$ | $10^3$ | $10^4$ | $10^6$ | $10^9$ | $10^{12}$ |
| ---- | --- | --- | ---- | ---- | ----- | -------- | ----------- |
| $\pi(x)$ | 4 | 25 | 168 | 1229 | 78498 | 50847534 | 37607912018 |
| $x/\pi(x)$ | 2.5 | 4.0 | 6.0 | 8.1 | 12.7 | 19.7 | 26.6 |

Hàng cuối tăng khoảng $6.9$ mỗi khi $x$ được nhân thêm 1000, và khoảng $6.9/3 \approx 2.3$ cho mỗi lần nhân với 10. Vì $\log 10 = 2.30\ldots$, điều này nói rằng $x/\pi(x)$ gần với $\log x$, nên $\pi(x)$ gần với $x/\log x$.

## Các phỏng đoán của Gauss và Legendre

Gauss đếm các số nguyên tố trong từng khối 1000 số, từ những bảng lên đến ba triệu. Trong một lá thư năm 1849, ông nhớ lại rằng khoảng năm 1792, khi mười lăm tuổi, ông đã thấy mật độ của chúng gần $x$ vào khoảng $1/\log x$. @fig:cheb-gauss-table lặp lại phép đếm của ông đến $100000$.

::: figure fig:cheb-gauss-table {fig=t1-cheb-gauss-table width=0.85}
Số các số nguyên tố trong mỗi khối 1000 số đến 100000 (các chấm), và mật độ $1000/\log x$ (đường cong). Khối đầu tiên có 168 số nguyên tố, khối thứ một trăm có 87.
:::

Legendre công bố phỏng đoán $\pi(x) \approx x/(A \log x + B)$ năm 1798, và năm 1808 ông đưa ra $A = 1$ và $B = -1.08366$ [@legendre1798; @legendre1808]. Không ai trong hai ông chứng minh được rằng $\pi(x) \log x / x$ thậm chí bị chặn. Chebyshev chứng minh điều này năm 1852, bằng phương pháp sơ cấp của chương này [@chebyshev1852].

## Các hàm Chebyshev

Đếm mỗi số nguyên tố với trọng số $\log p$ làm cho các tổng dễ xử lý hơn.

::: definition def:cheb-theta-psi (Các hàm Chebyshev)
Với $x > 0$ thực, **các hàm Chebyshev** là
$$
\theta(x) = \sum_{p \leq x} \log p, \qquad \psi(x) = \sum_{n \leq x} \Lambda(n) = \sum_{p^k \leq x} \log p ,
$$
trong đó $p$ chạy qua các số nguyên tố và $\Lambda$ là hàm von Mangoldt của Chương 5.
:::

::: lean def:cheb-theta-psi
:::

Vậy $\theta(x)$ là lôgarit của tích các số nguyên tố đến $x$, và $\psi(x)$ là lôgarit của bội chung nhỏ nhất của $1, 2, \dots, \lfloor x \rfloor$ (@exr:cheb-lcm). Chẳng hạn $\theta(10) = \log 210$ và $\psi(10) = \log 2520$. Các lũy thừa nguyên tố $p^k$ với $k \geq 2$ đóng góp ít: vì $p^k \leq x$ buộc $p \leq \sqrt x$,
$$
\psi(x) = \theta(x) + \theta(x^{1/2}) + \theta(x^{1/3}) + \cdots ,
$$
một tổng hữu hạn, vì $\theta(y) = 0$ với $y < 2$. Các hàm $\pi$ và $\theta$ kiểm soát lẫn nhau. Mỗi số nguyên tố $p \leq x$ có $\log p \leq \log x$, nên $\theta(x) \leq \pi(x) \log x$. Chiều còn lại có trong @sec:cheb-bounds.

## Khoảng cách giữa các số nguyên tố

Trung bình, các số nguyên tố gần $x$ cách nhau $\log x$. Một số khoảng cách dài hơn nhiều. Theo @prop:pc-prime-gaps của F1, các số $n! + 2, \dots, n! + n$ đều là hợp số, nên có những khoảng cách với mọi độ dài. Cách dựng đó đặt các dãy hợp số ở rất xa. Dãy đầu tiên gồm 13 hợp số liên tiếp bắt đầu từ 114, không ở gần $14!$, và khoảng cách đầu tiên có độ dài ít nhất 100 nằm sau số nguyên tố 370261. Theo chiều ngược lại, @sec:cheb-bertrand chứng tỏ rằng khoảng cách sau một số nguyên tố $p$ luôn nhỏ hơn $p$.

::: check chk:cheb-counting
1. Tính $\pi(50)$, $\theta(12)$ và $\psi(12)$.
2. Dùng @prop:pc-prime-gaps để tìm năm hợp số liên tiếp, rồi tìm dãy năm hợp số liên tiếp nhỏ nhất.
3. Vì sao $\psi(x) - \theta(x) \leq \sqrt x \log x$ với $x \geq 1$?
:::
