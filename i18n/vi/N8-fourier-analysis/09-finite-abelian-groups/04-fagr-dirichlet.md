---
title: "Các đặc trưng Dirichlet"
source: content/N8-fourier-analysis/09-finite-abelian-groups/04-fagr-dirichlet.md
source_hash: "2d5b1686"
translator: agent
reviewed_by: ""
---

Có vô hạn số nguyên tố tận cùng bằng chữ số $7$ hay không? Dirichlet cần một cách để chọn ra các số nguyên tố trong một lớp đồng dư từ một tổng trên mọi số nguyên tố.

Cho $q \ge 1$. Các lớp $a$ modulo $q$ với $\gcd(a, q) = 1$ tạo thành nhóm $(\mathbb{Z}/q\mathbb{Z})^\times$ với phép nhân. Nó có $\varphi(q)$ phần tử (@def:euler-phi). Với $q = 1$, nó là nhóm có một phần tử.

::: definition def:fagr-dirichlet-character (Đặc trưng Dirichlet)
Cho $\chi$ là một đặc trưng của $(\mathbb{Z}/q\mathbb{Z})^\times$. Hàm trên $\mathbb{Z}$, cũng được viết là $\chi$, với
$$ \chi(n) = \begin{cases} \chi(n \bmod q) & \text{nếu } \gcd(n, q) = 1 , \\ 0 & \text{nếu không} \end{cases} $$ {#eq:fagr-dirichlet-character}
là một **đặc trưng Dirichlet** modulo $q$.
:::

::: lean def:fagr-dirichlet-character
:::

Một [[dirichlet-character|đặc trưng Dirichlet]] có chu kỳ $q$, và $\chi(mn) = \chi(m)\chi(n)$ với mọi số nguyên $m, n$: nếu một trong hai số có ước chung lớn hơn $1$ với $q$ thì $mn$ cũng vậy, và cả hai vế bằng $0$. Theo @eq:fagr-dual-size, có $\varphi(q)$ đặc trưng Dirichlet modulo $q$. Đặc trưng đến từ đặc trưng tầm thường là $\chi_0$. Nó có giá trị $1$ tại các $n$ với $\gcd(n, q) = 1$ và $0$ tại các số còn lại.

::: example ex:fagr-mod-five (Các đặc trưng modulo 5)
Các lũy thừa của $2$ modulo $5$ là $2^0 = 1$, $2^1 = 2$, $2^2 = 4$, $2^3 = 3$, rồi lại là $2^4 = 1$. Vậy $m \mapsto 2^m$ là một đẳng cấu từ $\mathbb{Z}/4\mathbb{Z}$ tới $(\mathbb{Z}/5\mathbb{Z})^\times$. Theo @prop:fagr-cyclic-characters, các đặc trưng được cho bởi $\chi_k(2^m) = i^{km}$ với $k = 0, 1, 2, 3$:

| $n \bmod 5$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| $\chi_0(n)$ | $0$ | $1$ | $1$ | $1$ | $1$ |
| $\chi_1(n)$ | $0$ | $1$ | $i$ | $-i$ | $-1$ |
| $\chi_2(n)$ | $0$ | $1$ | $-1$ | $-1$ | $1$ |
| $\chi_3(n)$ | $0$ | $1$ | $-i$ | $i$ | $-1$ |

Đặc trưng $\chi_2$ có giá trị $1$ tại các bình phương $1$ và $4$, và $-1$ tại $2$ và $3$. @fig:fagr-dirichlet cho thấy hai chu kỳ.
:::

::: figure fig:fagr-dirichlet {fig=n8-fagr-dirichlet width=0.9}
Bốn đặc trưng Dirichlet modulo $5$ tại $n = 0, \dots, 9$, được dựng từ phần tử sinh $2$ của $(\mathbb{Z}/5\mathbb{Z})^\times$, mà các lũy thừa của nó là mọi phần tử khả nghịch. Các giá trị bằng nhau có cùng màu, và các giá trị tại các bội của $5$ bằng $0$. Mẫu này lặp lại sau năm cột.
:::

::: proposition prop:fagr-progression (Một lớp đồng dư là một tổ hợp tuyến tính các đặc trưng)
Cho $\gcd(a, q) = 1$. Với mỗi số nguyên $n$
$$ \frac{1}{\varphi(q)} \sum_{\chi} \overline{\chi(a)} \, \chi(n) = \begin{cases} 1 & \text{nếu } n \equiv a \pmod q , \\ 0 & \text{nếu không,} \end{cases} $$ {#eq:fagr-progression}
trong đó $\chi$ chạy qua $\varphi(q)$ đặc trưng Dirichlet modulo $q$.
:::

::: proof
Nếu $\gcd(n, q) = 1$, đây là @eq:fagr-dual-orthogonality trên nhóm $G = (\mathbb{Z}/q\mathbb{Z})^\times$, cho các lớp của $a$ và $n$. Nếu $\gcd(n, q) > 1$, thì mọi $\chi(n) = 0$, và $n \equiv a$ không thể xảy ra vì $\gcd(a, q) = 1$.
:::

::: lean prop:fagr-progression
:::

Với $q = 5$ và $a = 2$, các giá trị $\overline{\chi_k(2)}$ là $1, -i, -1, i$. Tại $n = 2$ tổng là $\frac14(1 + 1 + 1 + 1) = 1$, và tại $n = 3$ tổng là $\frac14(1 - 1 + 1 - 1) = 0$.

## Số nguyên tố trong cấp số cộng

Định lý Dirichlet nói rằng khi $\gcd(a, q) = 1$, có vô hạn số nguyên tố $p \equiv a \pmod q$ [@dirichlet1837]. Ta mô tả các đặc trưng tham gia vào như thế nào, và để ngỏ bước khó. Với số thực $s > 1$, chuỗi $\sum_p p^{-s}$ trên các số nguyên tố hội tụ. Nhân @eq:fagr-progression tại $n = p$ với $p^{-s}$ và cộng trên mọi số nguyên tố. Mọi chuỗi đều hội tụ tuyệt đối, nên
$$ \sum_{p \equiv a \, (q)} \frac{1}{p^s} = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \sum_p \frac{\chi(p)}{p^s} . $$ {#eq:fagr-prime-sum}
Số hạng với $\chi_0$ là $\frac{1}{\varphi(q)} \sum_{p \nmid q} p^{-s}$. Nó dần tới vô cực khi $s \to 1$, vì $\sum_p \frac1p$ phân kỳ theo một định lý của Euler. Nếu mọi số hạng khác bị chặn, thì vế trái cũng dần tới vô cực, và khi đó nó không thể chỉ có hữu hạn số hạng.

Với $\chi \ne \chi_0$, Dirichlet so sánh tổng bên trong với lôgarit của
$$ L(s, \chi) = \sum_{n=1}^\infty \frac{\chi(n)}{n^s} . $$ {#eq:fagr-l-series}
Theo tính trực giao, các giá trị của $\chi$ trên một chu kỳ có tổng bằng $0$. Vậy các tổng riêng của $\chi(n)$ bị chặn, và theo phép lấy tổng từng phần, chuỗi hội tụ với mọi $s > 0$ tới một hàm liên tục. Tổng trên các số nguyên tố trong @eq:fagr-prime-sum khác một lôgarit của $L(s, \chi)$ một lượng bị chặn. Vậy nó bị chặn khi $s \to 1$, với điều kiện là
$$ L(1, \chi) \ne 0 \quad \text{với mỗi } \chi \ne \chi_0 . $$ {#eq:fagr-nonvanishing}
Đây là bước khó. Với đặc trưng $\chi_2$ modulo $5$, giá trị đó là $1 - \frac12 - \frac13 + \frac14 + \cdots = 0.4304\ldots$. Tập T1 về lý thuyết số sơ cấp chứng minh trường hợp $a = 1$ của định lý mà không dùng đặc trưng, và tập T3 về lý thuyết số giải tích là nơi dành cho chứng minh của @eq:fagr-nonvanishing.

Trong $168$ số nguyên tố không quá $1000$ có chính số $5$ và $40$, $47$, $42$, $38$ số nguyên tố trong các lớp $1, 2, 3, 4$ modulo $5$. Tới $10^6$, bốn số đó là $19617$, $19622$, $19665$ và $19593$, nên các lớp nhận những phần gần bằng nhau. Với chữ số tận cùng $7$, hãy dùng $q = 10$ và $a = 7$.

::: check chk:fagr-dirichlet
1. Có bao nhiêu đặc trưng Dirichlet modulo $12$?
2. Với những $n$ nào thì $\chi_1(n) = -1$, trong đó $\chi_1$ là đặc trưng modulo $5$ trong bảng?
3. Vì sao @eq:fagr-progression sai khi $\gcd(a, q) > 1$ và $n = a$?
:::
