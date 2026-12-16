---
title: Nghiệm của đa thức
source: content/C1-numerical-analysis/02-nonlinear-equations/06-nle-polynomials.md
source_hash: "31ce0a8f"
translator: agent
reviewed_by: ""
---

Một đa thức $p(x) = a_0 + a_1 x + \dots + a_n x^n$ bậc $n$ có $n$ nghiệm trong $\mathbb{C}$, tính cả bội. Phương pháp Newton tìm từng nghiệm một. Nó cần $p$ và $p'$ tại mỗi điểm, và các nghiệm đã tìm được phải được loại bỏ để lần chạy sau tìm ra một nghiệm mới. Mục này làm cả hai việc bằng lược đồ Horner của Chương 1.

## Phương pháp Newton với lược đồ Horner

Lấy đạo hàm theo $x$ của hệ thức truy hồi $q_n = a_n$, $q_i = x q_{i + 1} + a_i$ của @def:flp-horner. Với $d_i = q_i'$ ta được
$$ d_n = 0 , \qquad d_i = x \, d_{i + 1} + q_{i + 1} \quad (i = n - 1, \dots, 0) , $$ {#eq:nle-horner-deriv}
và $d_0 = p'(x)$. Một vòng lặp cho cả hai giá trị trong $4n$ phép toán:

```go file=examples/C1/roots/newton.go region=horner-deriv
n := len(a) - 1
p = a[n]
for i := n - 1; i >= 0; i-- {
    dp = float64(dp*x) + p // float64(): no fused multiply-add
    p = float64(p*x) + a[i]
}
return p, dp
```

Với $p(x) = x^4 - x^3 - 3x^2 + 5x - 2 = (x - 1)^3 (x + 2)$ tại $x = 2$, nó trả về $p(2) = 4$ và $p'(2) = 13$. Khi vòng lặp chạy tại một điểm $c$, các số $q_1, \dots, q_n$ là các hệ số của thương của $p$ chia cho $x - c$, như trong @ex:flp-horner-hand.

## Phép hạ bậc

Cho $r$ là một nghiệm đã tính. Phép hạ bậc chia $p$ cho $x - r$ và tiếp tục với thương $b_0 + b_1 x + \dots + b_{n - 1} x^{n - 1}$. Hai hệ thức truy hồi tính thương đó:
$$ \text{tiến: } b_{n - 1} = a_n , \; b_{i - 1} = a_i + r b_i ; \qquad \text{lùi: } b_0 = -\frac{a_0}{r} , \; b_i = \frac{b_{i - 1} - a_i}{r} . $$ {#eq:nle-deflate}
Cả hai đều đúng nếu $r$ là một nghiệm, và chúng khác nhau khi $r$ không phải nghiệm. Phép hạ bậc tiến bỏ đi phần dư $a_0 + r b_0$, còn phép hạ bậc lùi bỏ đi hệ số cao nhất. Với $p$ ở trên và $r = 1$, cả hai đều cho $x^3 - 3x + 2$.

Thứ tự là quan trọng. Lấy đa thức có 14 nghiệm $2^{-1}, \dots, 2^{-14}$, tìm từng nghiệm bằng phương pháp Newton trên đa thức đã hạ bậc, và hạ bậc tiến. Ví dụ Go in ra sai số tương đối của tám nghiệm đầu tiên tìm được, khi các nghiệm nhỏ đi trước và khi các nghiệm lớn đi trước:

```text
[3e-16 3e-16 9e-16 1e-15 2e-15 3e-15 4e-15 3e-15]
[0e+00 1e-16 1e-12 4e-09 4e-06 2e-03 2e-01 2e+00]
```

Khi các nghiệm lớn đi trước, mỗi nghiệm mất thêm khoảng ba chữ số so với nghiệm trước nó, như @fig:nle-deflation cho thấy. Một phép thử Go cũng kiểm tra rằng phép hạ bậc lùi với các nghiệm lớn đi trước là ổn định. Quy tắc của G. Peters và J. Wilkinson: hạ bậc tiến theo thứ tự độ lớn tăng dần, hoặc hạ bậc lùi theo thứ tự giảm dần [@peterswilkinson1971]. Với một đa thức có các nghiệm thực dương, phương pháp Newton từ $x_0 = 0$ hội tụ đến nghiệm nhỏ nhất, nên nó cho thứ tự ổn định của phép hạ bậc tiến.

::: figure fig:nle-deflation {fig=c1-nle-deflation width=0.85}
Sai số tương đối của các nghiệm $2^{-k}$ của một đa thức bậc 14, tìm từng nghiệm một với phép hạ bậc tiến. Các nghiệm nhỏ đi trước (nét liền): mọi sai số đều dưới $10^{-14}$. Các nghiệm lớn đi trước (nét đứt): $1.4 \cdot 10^{-12}$ tại $k = 3$, $2.5 \cdot 10^{-3}$ tại $k = 6$, và trên $0.1$ từ $k = 7$ trở đi.
:::

Mỗi nghiệm của một đa thức đã hạ bậc nên được làm mịn bằng vài bước Newton trên $p$ ban đầu, việc này loại bỏ phần lớn sai số mà phép hạ bậc thêm vào.

## Số điều kiện của một nghiệm

Theo @eq:flp-root-shift, một thay đổi $\Delta a_k$ dịch một nghiệm đơn $r$ đi khoảng $-\Delta a_k \, r^k / p'(r)$. Một nghiệm có $p'(r)$ nhỏ là điều kiện xấu, và nghiệm kép là trường hợp cực đoan: các nghiệm của $(x - 1)^2 - \varepsilon$ là $1 \pm \sqrt{\varepsilon}$, nên một thay đổi $10^{-16}$ trong $a_0$ dịch chúng đi $10^{-8}$. Không phương pháp nào làm tốt hơn mức mà điều kiện cho phép, và đó là lý do @fig:nle-multiple-root dừng gần $u^{1/3}$.

## Nghiệm như trị riêng

Các nghiệm của $p(x) = x^n + a_{n - 1} x^{n - 1} + \dots + a_0$ là các trị riêng của [[companion-matrix|ma trận đồng hành]] của nó, ma trận có các số một ngay dưới đường chéo, các phần tử $-a_0, \dots, -a_{n - 1}$ ở cột cuối và các số không ở những chỗ khác. Chương 9 tính mọi trị riêng của một ma trận cùng lúc bằng thuật toán QR, và nhiều thư viện tìm mọi nghiệm của một đa thức theo cách này. Nó tốn $O(n^3)$ phép toán, so với $O(n^2)$ của phương pháp Newton với phép hạ bậc, nhưng không cần điểm xuất phát và tìm được cả các nghiệm phức.

Một phản ví dụ: phương pháp Newton với một điểm xuất phát thực không thể tìm được một nghiệm phức. Với $x^2 + 1$, mọi điểm xuất phát thực cho các điểm thực, chúng lang thang và không bao giờ hội tụ.

::: pitfall pit:nle-polish
Đừng giữ nguyên các nghiệm của các đa thức đã hạ bậc. Hãy làm mịn mỗi nghiệm bằng phương pháp Newton trên đa thức ban đầu, nếu không sai số của các nghiệm đầu sẽ truyền sang các nghiệm sau.
:::

::: check chk:nle-polynomials
1. Tính $p(1)$ và $p'(1)$ của $p(x) = x^3 - 2x - 5$ theo @eq:nle-horner-deriv.
2. Hạ bậc $x^3 - 6x^2 + 11x - 6$ theo nghiệm $1$, theo cả cách tiến và cách lùi.
3. Viết ma trận đồng hành của $x^2 - 3x + 2$ và kiểm tra rằng các trị riêng của nó là 1 và 2.
:::
