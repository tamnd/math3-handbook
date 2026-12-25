---
title: "Định lý Weyl về các đa thức"
source: content/N16-ergodic-theory/05-invariant-measures/06-uqe-weyl.md
source_hash: "dbf123e2"
translator: agent
reviewed_by: ""
---

Một dãy số thực $u_0, u_1, u_2, \dots$ là [[equidistributed-sequence|phân bố đều]] modulo $1$ nếu tỉ lệ các $n < N$ có $u_n \bmod 1$ nằm trong $[a, b)$ dần tới $b - a$ với mọi $0 \le a < b \le 1$ (@def:erg-equidistributed). Một đa thức như $\frac{n^2}{4}$ chỉ nhận hữu hạn giá trị modulo $1$. Một hệ số vô tỉ làm thay đổi điều này.

::: theorem thm:uqe-weyl-polynomial (Định lý Weyl về các đa thức)
Cho $p(t) = c_d t^d + \dots + c_1 t + c_0$ là một đa thức thực, và cho ít nhất một trong các hệ số $c_1, \dots, c_d$ là số vô tỉ. Khi đó dãy $p(0), p(1), p(2), \dots$ phân bố đều modulo $1$.
:::

::: proof
*Hệ số cao nhất là số vô tỉ.* Cho $c_d$ là số vô tỉ, $d \ge 1$. Đặt $p_d = p$ và lấy các hiệu $p_{i-1}(t) = p_i(t + 1) - p_i(t)$ với $i = d, \dots, 1$. Nếu $p_i$ có hạng tử cao nhất $c \, t^i$, thì $p_{i-1}$ có hạng tử cao nhất $i c \, t^{i-1}$. Vậy $p_0$ là hằng số $\alpha = d! \, c_d$, và đó là một số vô tỉ. Các điểm $q_n = (p_1(n), p_2(n), \dots, p_d(n)) \bmod 1$ của $\mathbb{T}^d$ thỏa mãn $q_{n+1} = F_d(q_n)$ với ánh xạ $F_d$ của @prop:uqe-tower. Theo mệnh đề này và @thm:erg-unique-uniform $A_N f(q_0) \to \int f \, dm$ với mỗi $f \in C(\mathbb{T}^d)$. Ta lấy $f(x) = e^{2\pi i l x_d}$ với một số nguyên $l \ne 0$ và được $\frac1N \sum_{n < N} e^{2\pi i l p(n)} \to 0$. Đây là tiêu chuẩn Weyl (@thm:erg-weyl), nên $p(n)$ phân bố đều modulo $1$.

*Trường hợp tổng quát.* Cho $j \ge 1$ là chỉ số lớn nhất mà $c_j$ là số vô tỉ, và cho $s \ge 1$ là một mẫu số chung của $c_{j+1}, \dots, c_d$, với $s = 1$ nếu $j = d$. Với $0 \le r < s$ hãy xét các số $n = si + r$ với $i \ge 0$. Với $h > j$ hiệu $(si + r)^{h} - r^{h}$ là một bội của $s$, và $c_{h} s$ là một số nguyên. Vậy modulo $1$ các hạng tử có bậc lớn hơn $j$ không phụ thuộc vào $i$. Các hạng tử còn lại tạo thành một đa thức theo $i$ có bậc $j$ với hệ số cao nhất $c_j s^j$, một số vô tỉ. Theo trường hợp thứ nhất, $p(si + r)$ với $i = 0, 1, 2, \dots$ phân bố đều modulo $1$, với mỗi $r$. Các số $n < N$ được chia vào $s$ cấp số cộng này, và tỉ lệ của mỗi cấp số cộng dần tới $\frac1s$. Vậy $p(n)$ phân bố đều modulo $1$.
:::

Thừa số $d!$ rất dễ bị quên. Với $p(n) = n^2 \sqrt2$ số quay là $2\sqrt2$, không phải $\sqrt2$.

::: corollary cor:uqe-leading-digits (Các chữ số đầu)
Cho $b \ge 2$ là một số nguyên không phải là một lũy thừa của $10$, và cho $k \ge 1$. Tỉ lệ các $n \le N$ mà $b^{n^k}$ có chữ số đầu $d$ dần tới $\log_{10}(1 + \frac1d)$.
:::

::: proof
Số $\log_{10} b$ là số vô tỉ. Thật vậy, nếu $b^s = 10^r$ với $r, s \ge 1$, thì $b = 2^u 5^v$ với $us = r = vs$, nên $u = v$ và $b = 10^u$. Theo @thm:uqe-weyl-polynomial $n^k \log_{10} b$ phân bố đều modulo $1$. Chữ số đầu là $d$ khi và chỉ khi số này modulo $1$ nằm trong $[\log_{10} d, \log_{10}(d + 1))$.
:::

Vậy trong các số $2^{n^2}$, chữ số $1$ có tỉ lệ giới hạn $\log_{10} 2 = 0.3010\ldots$

## Các số chính phương đều đến mức nào?

Độ lệch sao $D_N^*$ của $u_1, \dots, u_N$ là cận trên đúng, lấy theo mọi $t$, của giá trị tuyệt đối của hiệu giữa tỉ lệ các điểm nằm trong $[0, t)$ và độ dài $t$ (@eq:erg-discrepancy). Một dãy phân bố đều khi và chỉ khi $D_N^* \to 0$.

| $N$ | $100$ | $1000$ | $10^4$ | $10^5$ |
| --- | --- | --- | --- | --- |
| $D_N^*$ của $n^2 \sqrt2$ | $0.0748$ | $0.0195$ | $0.0064$ | $0.0029$ |
| $D_N^*$ của $n \sqrt2$ | $0.0147$ | $0.0017$ | $0.0003$ | $0.00003$ |
| $\frac{1}{\sqrt N}$ | $0.1$ | $0.0316$ | $0.01$ | $0.0032$ |

Trong bảng này độ lệch của các số chính phương giảm xấp xỉ như $\frac{1}{\sqrt N}$ (@fig:uqe-weyl). Ta không chứng minh điều này, và định lý Weyl không cho tốc độ nào. T19 xét tốc độ với các số như $\sqrt2$.

::: figure fig:uqe-weyl {fig=n16-uqe-weyl width=0.95}
Trái: các điểm $n^2\sqrt2 \bmod 1$ với $n \le 60$, nối theo thứ tự của chúng bằng các dây cung của đường tròn. Phải: độ lệch sao của $n^2\sqrt2$ và của $n\sqrt2$ với $N$ đến $10^4$, trên các thang lôgarit, cùng đường nét đứt $\frac{1}{\sqrt N}$.
:::

::: check chk:uqe-weyl
1. Số quay $\alpha$ nào ứng với $p(n) = \frac{\sqrt2}{6} n^3$?
2. Dãy $\frac{n^3}{3} + n\sqrt5$ có phân bố đều modulo $1$ không? Chứng minh lấy $s$ nào?
3. Các số $n! \, e$ không phân bố đều modulo $1$: khoảng cách từ chúng đến số nguyên gần nhất dần tới $0$. Vì sao điều này không mâu thuẫn với định lý?
:::
