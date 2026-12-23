---
title: Các dãy bị chặn không có dãy con hội tụ
source: content/N7-functional-analysis/07-weak-topologies/01-wtop-examples.md
source_hash: "a022c97d"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{R}^m$, mỗi dãy bị chặn có một dãy con hội tụ (@prop:cpt-rm-sequential). Phần lớn giải tích dựa trên sự kiện này: một hàm liên tục trên một tập đóng và bị chặn có giá trị nhỏ nhất, và một nghiệm xấp xỉ của một phương trình cho một nghiệm đúng khi qua giới hạn. Trong một không gian định chuẩn vô hạn chiều, hình cầu đơn vị đóng không compact (@cor:nsp-compact-ball), và mục này chỉ ra những gì còn lại.

## Các dãy trực chuẩn

::: proposition prop:wtop-orthonormal (Các dãy trực chuẩn)
Cho $(e_n)$ là một dãy trực chuẩn trong một không gian Hilbert $H$.

1. $\lVert e_n - e_m \rVert = \sqrt2$ với $n \ne m$, nên không có dãy con nào của $(e_n)$ hội tụ theo chuẩn.
2. $\langle e_n, y \rangle \to 0$ với mỗi $y \in H$. Vậy $f(e_n) \to 0$ với mỗi $f \in H^*$.
:::

::: proof
Với $n \ne m$, $\lVert e_n - e_m \rVert^2 = \lVert e_n \rVert^2 + \lVert e_m \rVert^2 = 2$ theo định lý Pythagoras. Một dãy con hội tụ sẽ là một dãy Cauchy, nhưng các số hạng của nó cách nhau một khoảng $\sqrt2$. Theo bất đẳng thức Bessel (@prop:hilb-bessel), $\sum_n |\langle e_n, y \rangle|^2 \le \lVert y \rVert^2$. Các số hạng của một chuỗi hội tụ dần tới $0$, nên $\langle e_n, y \rangle \to 0$. Mỗi $f \in H^*$ có dạng $f(x) = \langle y, x \rangle$ với một $y \in H$ nào đó (@thm:hilb-riesz-frechet).
:::

::: lean prop:wtop-orthonormal
:::

Các số $\langle e_n, y \rangle$ là các hệ số của $y$ theo hệ trực chuẩn. Phần 2 nói rằng các hệ số của một vectơ của $H$ dần tới $0$, và tốc độ phụ thuộc vào $y$. Với $y_k = 1/k$ trong $\ell^2$, $\langle e_n, y \rangle = 1/n$, như trong @fig:wtop-opening. Với $y_k = 1/(\sqrt{k} \log(k + 1))$, sự suy giảm chậm hơn, và không có một tốc độ duy nhất nào đúng với mọi $y$.

Một máy tính chỉ thấy hữu hạn tọa độ. Thuật toán sau tính các giá trị ghép cặp trong $\ell^2$ bằng $N$ tọa độ đầu tiên của mỗi vectơ.

::: algorithm alg:wtop-pairings (Ghép cặp với một vectơ cố định)
1. cho số $m$ các vectơ, số $N$ các tọa độ, các tọa độ $x_n(k)$ của các vectơ $x_1, \dots, x_m$, và $y_1, \dots, y_N$
2. với $n = 1, \dots, m$, trả về $p_n = \sum_{k=1}^{N} x_n(k) \, y_k$
:::

```go file=examples/N7/weak/weak.go region=pairings
p := make([]float64, m)
for n := 1; n <= m; n++ {
    s := 0.0
    for k := 1; k <= len(y); k++ {
        s += x(n, k) * y[k-1]
    }
    p[n-1] = s
}
```

Với $x_n = e_n$ và $n \le N$, thuật toán trả về đúng $p_n = y_n$. Với các trung bình $\frac1n (e_1 + \dots + e_n)$ của Mục 7.3, nó trả về $\frac1n (y_1 + \dots + y_n)$, cũng dần tới $0$.

::: example ex:wtop-sin (Các dao động nhanh)
Trong $L^2[0, 2\pi]$, các hàm $\sin(n x)/\sqrt{\pi}$ tạo thành một dãy trực chuẩn. Theo @prop:wtop-orthonormal, $\int_0^{2\pi} g(x) \sin(n x) \, dx \to 0$ với mỗi $g \in L^2[0, 2\pi]$. Với $g(x) = x$, tích phân từng phần cho
$$ \int_0^{2\pi} x \sin(n x) \, dx = \Big[ -\frac{x \cos(n x)}{n} \Big]_0^{2\pi} + \frac1n \int_0^{2\pi} \cos(n x) \, dx = -\frac{2\pi}{n} . $$
@fig:wtop-sin minh họa ba trong các hàm này và các tích phân đó. Mỗi $\sin(n x)$ có chuẩn $\sqrt{\pi}$. Với $n$ lớn, phần dương và phần âm của nó gần như triệt tiêu lẫn nhau khi nhân với một $g$ cố định, vì $g$ thay đổi ít trên một chu kỳ.
:::

::: figure fig:wtop-sin {fig=n7-wtop-sin width=0.95}
Trái: $\sin(n x)$ trên $[0, 2\pi]$ với $n = 1$, $4$ và $16$. Phải: các tích phân $\int_0^{2\pi} x \sin(n x) \, dx$ với $n = 1, \dots, 20$, dần tới $0$ như $1/n$.
:::

## Các tổng của các vectơ đơn vị trong $c_0$

Trong $c_0$, đặt $s_n = e_1 + \dots + e_n = (1, \dots, 1, 0, 0, \ldots)$. Mỗi $f \in c_0^*$ có dạng $f(x) = \sum_k a_k x_k$ với một $a \in \ell^1$ nào đó (@sec:bop-dual). Vậy
$$ f(s_n) = a_1 + \dots + a_n \to \sum_{k = 1}^\infty a_k , $$ {#eq:wtop-sums-c0}
và các số $f(s_n)$ hội tụ với mỗi $f$. Nhưng không có $s \in c_0$ nào có $f(s) = \sum_k a_k$ với mọi $a \in \ell^1$. Với $a = e_k$, điều này sẽ cho $s_k = 1$ với mỗi $k$, mà $(1, 1, \ldots) \notin c_0$. Giới hạn tồn tại như một phiếm hàm trên $c_0^* = \ell^1$, cụ thể là dãy $\mathbf{1} = (1, 1, \ldots)$ của $\ell^\infty$, nằm trong song đối ngẫu chứ không nằm trong $c_0$. Mục 7.6 quay lại ví dụ này.

## Kế hoạch

Các ví dụ này gợi ý một kiểu hội tụ yếu hơn: $x_n$ dần tới $x$ nếu $f(x_n) \to f(x)$ với mỗi $f \in X^*$. Mục 7.2 định nghĩa tôpô yếu của $X$, tôpô của kiểu hội tụ này. Nó có ít tập mở, nên một dãy có nhiều cơ hội hội tụ hơn, và một tập có nhiều cơ hội compact hơn. Mục 7.3 chỉ ra rằng các tập lồi đóng vẫn giữ được tính đóng. Mục 7.4 định nghĩa tôpô yếu-sao của $X^*$, còn thô hơn nữa, và Mục 7.5 chứng minh định lý Banach-Alaoglu: hình cầu đơn vị đóng của $X^*$ compact đối với tôpô này. Mục 7.6 tìm khi nào chính hình cầu đơn vị đóng của $X$ là compact yếu, và Mục 7.7 nghiên cứu các điểm cực biên của các tập lồi compact.

::: check chk:wtop-examples
1. Cho $(e_n)$ là các vectơ đơn vị của $\ell^2$. Tìm $\langle e_n, y \rangle$ với $y = (1, -\frac12, \frac14, -\frac18, \ldots)$.
2. Trong @ex:wtop-sin, tìm $\int_0^{2\pi} \sin(n x) \, dx$ và $\int_0^{2\pi} \sin(n x)^2 \, dx$ với $n \ge 1$. Dãy $\sin(n x)$ có dần tới $0$ theo chuẩn của $L^2[0, 2\pi]$ không?
3. Cho $a_k = (-1)^{k+1}/k$. Tìm giới hạn của $f(s_n)$ trong @eq:wtop-sums-c0.
:::
