---
title: Chuỗi lũy thừa là hàm chỉnh hình
source: content/N5-complex-analysis/02-complex-power-series/03-cps-holomorphic.md
source_hash: "603f8898"
translator: agent
reviewed_by: ""
---

Một hàm $f$ trên một tập mở $U \subseteq \mathbb{C}$ là [[complex-differentiable|khả vi phức]] tại $z \in U$ khi tỉ sai phân $(f(z + h) - f(z))/h$ có giới hạn khi số phức $h \ne 0$ dần tới $0$ (@def:hol-complex-differentiable). Nó là một [[holomorphic-function|hàm chỉnh hình]] trên $U$ khi nó khả vi phức tại mỗi điểm của $U$ (@def:hol-holomorphic). Mục này chứng minh rằng tổng của một chuỗi lũy thừa là hàm chỉnh hình trong đĩa hội tụ của nó. Đạo hàm của nó là tổng của chuỗi được lấy đạo hàm từng số hạng, như với chuỗi lũy thừa thực trong N1 (@thm:power-series-differentiable).

## Chuỗi đạo hàm

Chuỗi $\sum_{n \ge 1} n a_n (z - c)^{n-1}$ là chuỗi đạo hàm của @eq:cps-power-series. Bán kính của nó bằng bán kính của chuỗi ban đầu.

::: lemma lem:cps-derived-radius (Chuỗi đạo hàm có cùng bán kính)
Các chuỗi $\sum a_n (z - c)^n$, $\sum_{n \ge 1} n a_n (z - c)^{n-1}$ và $\sum_{n \ge 2} n(n - 1) a_n (z - c)^{n-2}$ có cùng bán kính hội tụ.
:::

::: proof
Nhân một chuỗi với $z - c$ không làm thay đổi tập các điểm $z \ne c$ mà tại đó chuỗi hội tụ, nên chuỗi đạo hàm có bán kính của $\sum n a_n (z - c)^n$. Vì $n^{1/n} = e^{(\ln n)/n} \to 1$, ta được
$$ \limsup_{n \to \infty} |n a_n|^{1/n} = \limsup_{n \to \infty} n^{1/n} |a_n|^{1/n} = \limsup_{n \to \infty} |a_n|^{1/n} , $$
và @thm:cps-cauchy-hadamard cho cùng bán kính. Chuỗi đạo hàm cấp hai là chuỗi đạo hàm của chuỗi đạo hàm cấp một.
:::

::: lean lem:cps-derived-radius
:::

## Lấy đạo hàm từng số hạng

Chứng minh cho chuỗi thực trong N1 dùng định lý giá trị trung bình, định lý này không có dạng đẳng thức cho các hàm phức. Ta dùng công thức nhị thức thay cho nó.

::: theorem thm:cps-holomorphic (Chuỗi lũy thừa là hàm chỉnh hình)
Cho $f(z) = \sum_{n=0}^{\infty} a_n (z - c)^n$ có bán kính hội tụ $R > 0$. Khi đó $f$ chỉnh hình trên đĩa $D(c, R)$, và
$$ f'(z) = \sum_{n=1}^{\infty} n a_n (z - c)^{n-1} \qquad \text{với } |z - c| < R . $$ {#eq:cps-derived}
:::

::: proof
Lấy $c = 0$, và gọi $g(z)$ là tổng của chuỗi đạo hàm, chuỗi này hội tụ trên $D(0, R)$ theo @lem:cps-derived-radius. Cố định $z$ với $|z| < R$, chọn $r$ với $|z| < r < R$, và cho $0 < |h| \le r - |z|$. Theo công thức nhị thức,
$$ (z + h)^n - z^n - n z^{n-1} h = \sum_{k=2}^{n} \binom{n}{k} z^{n-k} h^k . $$
Với $k \ge 2$ ta có $\binom{n}{k} = \frac{n(n-1)}{k(k-1)} \binom{n-2}{k-2} \le \frac{n(n-1)}{2} \binom{n-2}{k-2}$. Vậy môđun của vế phải không quá
$$ \frac{n(n-1)}{2} |h|^2 \sum_{j=0}^{n-2} \binom{n-2}{j} |z|^{n-2-j} |h|^{j} = \frac{n(n-1)}{2} |h|^2 \big( |z| + |h| \big)^{n-2} \le \frac{n(n-1)}{2} |h|^2 r^{n-2} . $$
Nhân với $a_n$, cộng theo $n$ và chia cho $h$:
$$ \left| \frac{f(z + h) - f(z)}{h} - g(z) \right| \le \frac{|h|}{2} \sum_{n=2}^{\infty} n(n - 1) |a_n| r^{n-2} . $$
Tổng ở vế phải hữu hạn, vì chuỗi đạo hàm cấp hai hội tụ tuyệt đối tại $r < R$ (@lem:cps-derived-radius). Vậy vế trái dần tới $0$ khi $h \to 0$, và $f'(z) = g(z)$.
:::

::: lean thm:cps-holomorphic
:::

Chuỗi đạo hàm lại là một chuỗi lũy thừa với bán kính $R$. Vì vậy ta có thể áp dụng định lý một lần nữa, bao nhiêu lần tùy ý.

::: corollary cor:cps-smooth (Mọi đạo hàm)
Tổng $f$ của một chuỗi lũy thừa với bán kính $R > 0$ có đạo hàm phức mọi cấp trên $D(c, R)$, và
$$ f^{(k)}(z) = \sum_{n=k}^{\infty} n(n - 1) \cdots (n - k + 1) \, a_n (z - c)^{n-k} . $$
:::

::: lean cor:cps-smooth
:::

Các hệ số là giá trị của các đạo hàm này tại tâm, chia cho các giai thừa, nên tổng xác định các hệ số của nó.

::: proposition prop:cps-coefficients (Các hệ số)
Cho $f(z) = \sum a_n (z - c)^n$ có bán kính $R > 0$.

1. Với mỗi $n$, $a_n = f^{(n)}(c)/n!$.
2. Cho $g(z) = \sum b_n (z - c)^n$ có bán kính dương. Giả sử $f(z_k) = g(z_k)$ với một dãy điểm $z_k \ne c$ thỏa $z_k \to c$. Khi đó $a_n = b_n$ với mọi $n$.
:::

::: proof
Đặt $z = c$ trong @cor:cps-smooth. Mọi số hạng với $n > k$ triệt tiêu, và số hạng với $n = k$ là $k! \, a_k$. Điều này chứng minh phần 1.

Với phần 2, đặt $d_n = a_n - b_n$, và giả sử có một $d_n$ khác $0$. Gọi $m$ là $n$ nhỏ nhất như vậy. Gần $c$,
$$ f(z) - g(z) = (z - c)^m \, q(z) , \qquad q(z) = \sum_{n=m}^{\infty} d_n (z - c)^{n-m} . $$
Chuỗi lũy thừa $q$ có bán kính dương, nên nó liên tục tại $c$, và $q(c) = d_m \ne 0$. Vậy $q(z) \ne 0$ với $z$ gần $c$. Với $z \ne c$ gần $c$ ta được $f(z) \ne g(z)$, mâu thuẫn với $f(z_k) = g(z_k)$ khi $k$ lớn.
:::

::: lean prop:cps-coefficients
:::

Phần 2 mạnh hơn định lý duy nhất của N1 (@cor:ps-uniqueness). Chương 4 mở rộng nó cho các miền, dưới dạng định lý đồng nhất.

::: pitfall pit:cps-real-series
Một chuỗi lũy thừa thực với bán kính $R$ là thu hẹp của một chuỗi lũy thừa phức có cùng các hệ số, chuỗi này hội tụ trên đĩa $D(c, R)$. Vậy tổng thực mở rộng thành một hàm chỉnh hình trên đĩa. Tính trơn trên đường thẳng thực không đủ cho một sự mở rộng như vậy. Hàm thực $e^{-1/x^2}$, với giá trị $0$ tại $0$, là hàm trơn nhưng không có chuỗi lũy thừa nào tại $0$ bằng nó. Mở rộng $e^{-1/z^2}$ của nó không bị chặn gần $0$, vì nó bằng $e^{1/t^2}$ tại $z = it$.
:::

::: check chk:cps-holomorphic
1. Tìm tổng của $\sum_{n \ge 1} n z^{n-1}$ trên $|z| < 1$ bằng cách lấy đạo hàm chuỗi hình học.
2. Cho $f(z) = \sum_{n \ge 0} z^{2n}/(2n)!$. Tính $f''(z)$ dưới dạng chuỗi, và so sánh nó với $f$.
3. Chứng tỏ rằng $f(z) = \sum_{n \ge 0} z^n/2^n$ thỏa $f^{(5)}(0) = 120/32$ mà không cần tính tổng của chuỗi.
:::
