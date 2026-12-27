---
title: "Liên kết: tích phân lôgarit"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/10-asxp-link-logarithmic-integral.md
source_hash: "f70051be"
translator: agent
reviewed_by: ""
---

Mục này viết tích phân lôgarit của T1 qua hàm $S$ của chương này, và giải thích độ lớn của khai triển phân kỳ của tích phân đó.

## Tích phân lôgarit {#sec:asxp-link-li link=T1}

Định lý số nguyên tố (@rem:cheb-pnt) nói rằng số $\pi(x)$ các số nguyên tố không vượt quá $x$ tương đương tiệm cận với $\frac{x}{\ln x}$. Số này cũng tương đương tiệm cận với $\operatorname{li}(x) = \int_2^x \frac{dt}{\ln t}$, vì thương của hai hàm tiến tới 1. Nhưng hai hàm không tốt như nhau, và một khai triển tiệm cận cho biết vì sao. Bằng tích phân từng phần, T3 chứng minh trong @prop:anpt-li-expansion rằng
$$ \operatorname{li}(x) \sim \frac{x}{\ln x} \sum_{n=0}^{\infty} \frac{n!}{(\ln x)^n} \qquad (x \to \infty) . $$ {#eq:asxp-li}

Đây lại là chuỗi Euler, bây giờ với các số hạng dương. Cho $x > 1$ và đặt $L = \ln x$. Ta lấy tích phân từ 0 thay vì từ 2, với giá trị chính tại $t = 1$: ta bỏ đi khoảng $(1 - \varepsilon, 1 + \varepsilon)$ và cho $\varepsilon \to 0$. Cách này cộng thêm hằng số $\int_0^2 \frac{dt}{\ln t} = 1.0451637801$. Với $t = x e^{-s}$, ta được
$$ \operatorname{li}(x) + 1.0451637801 = \int_0^\infty \frac{x e^{-s}}{L - s} \, ds = \frac xL \int_0^\infty \frac{e^{-s}}{1 - s/L} \, ds , $$
cũng với các giá trị chính. Đây là tích phân cho $S$ tại điểm $-\frac1L$ trên vết cắt. Giá trị chính là trung bình của các tích phân trên hai đường trong @fig:asxp-jump, vì hai nửa đường tròn nhỏ quanh cực điểm triệt tiêu lẫn nhau. Vậy
$$ \operatorname{li}(x) + 1.0451637801 = \frac xL \cdot \frac{S_+(-\frac1L) + S_-(-\frac1L)}{2} . $$ {#eq:asxp-li-integral}
Điểm $-\frac1L$ nằm trên đường Stokes. Mọi số hạng có cùng dấu, và hàm là trung bình của hai giới hạn. Áp dụng @prop:asxp-euler-jump với $\delta = \frac\pi2$ cho cả hai giới hạn, ta lại được @eq:asxp-li.

Ta dừng ở đâu? Số hạng bị bỏ đầu tiên $n! \, L^{-n}$ nhỏ nhất với $n = \lfloor L \rfloor$. Theo chứng minh của @prop:asxp-euler-error, khi đó số hạng này không vượt quá $e \sqrt L \, e^{-L}$. Nhân với thừa số $\frac xL = \frac{e^L}{L}$, ta được một số không vượt quá $\frac{e}{\sqrt L}$. Vậy các số hạng của tổng cho $\operatorname{li}(x)$ giảm đến một độ lớn dưới 1 khi $x$ lớn, rồi lại tăng.

Với $x = 10^6$, ta có $L = 13.8155$ và $\operatorname{li}(x) = 78626.504$.

| Số số hạng | Tổng | Tổng trừ $\operatorname{li}(10^6)$ |
| --- | --- | --- |
| $1$ | $72382.4$ | $-6244.1$ |
| $2$ | $77621.6$ | $-1004.9$ |
| $3$ | $78380.1$ | $-246.4$ |
| $6$ | $78609.7$ | $-16.8$ |
| $13$ | $78627.2$ | $0.7$ |
| $14$ | $78627.9$ | $1.4$ |

Số hạng nhỏ nhất là số hạng thứ 14. Giá trị ứng với chuỗi là $\operatorname{li}(x) + 1.045 = 78627.549$. Các tổng với 13 và với 14 số hạng nằm ở hai phía của giá trị này, và cả hai sai số đều nhỏ hơn $0.4$. Số các số nguyên tố thật sự là $\pi(10^6) = 78498$. Vậy ở đây $\frac{x}{\ln x}$ nhỏ hơn giá trị đúng 6116 đơn vị, còn $\operatorname{li}(x)$ chỉ lớn hơn giá trị đúng 129 đơn vị. Số hạng đầu tiên của khai triển bỏ mất toàn bộ tổng $\frac{1!}{L} + \frac{2!}{L^2} + \cdots$, và $\frac1L$ giảm chậm. Ngay cả tại $x = 10^{12}$, số hạng thứ hai vẫn bằng $3.6$ phần trăm của số hạng thứ nhất.

::: check chk:asxp-link-li
1. Giá trị $n$ nào cho số hạng nhỏ nhất của @eq:asxp-li tại $x = 10^{12}$, và từ $\frac{e}{\sqrt L}$ suy ra cận nào cho số hạng này?
2. Vì sao một tổng của chuỗi @eq:asxp-li không thể phân biệt $\int_0^x$ với $\int_2^x$?
:::
