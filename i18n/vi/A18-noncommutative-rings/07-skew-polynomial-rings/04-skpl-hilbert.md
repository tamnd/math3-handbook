---
title: "Định lý cơ sở Hilbert"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/04-skpl-hilbert.md
source_hash: "7ca7830e"
translator: agent
reviewed_by: ""
---

Nếu $R$ là Noether trái hoặc Noether phải và $\sigma$ là một tự đẳng cấu, thì $R[x; \sigma, \delta]$ cũng vậy. Khi $\sigma$ không là toàn ánh, kết luận có thể sai ngay cả với $R = k[y]$.

## Định lý

::: theorem thm:skpl-hilbert (Định lý cơ sở Hilbert cho đa thức xoắn) {lean="none: Mathlib proves the basis theorem for ordinary polynomials only"}
Cho $R$ là một vành, $\sigma$ là một tự đẳng cấu vành của $R$, $\delta$ là một $\sigma$-đạo hàm và $S = R[x; \sigma, \delta]$.

1. Nếu $R$ là Noether trái, thì $S$ là Noether trái.
2. Nếu $R$ là Noether phải, thì $S$ là Noether phải.
:::

Các hệ số đứng ở bên trái, nên hai phần cần hai chứng minh khác nhau. Một bội trái $r f$ có hệ số cao nhất $r a$, còn một bội phải $f r$ có hệ số cao nhất $a \sigma^n(r)$ theo @prop:skpl-domain.

::: proof
*Phần 1.* Cho $I$ là một iđêan trái của $S$. Với $n \geq 0$, cho $L_n \subseteq R$ là tập các hệ số cao nhất của các phần tử bậc $n$ của $I$, cùng với $0$. Một cách tương đương, $L_n$ là tập các hệ số của $x^n$ trong các phần tử bậc $\leq n$ của $I$ và trong $0$.

*$L_n$ là một iđêan trái của $R$.* Cho $a, b \in L_n$ là các hệ số của $x^n$ trong $f, g \in I$, với $f, g$ có bậc $\leq n$. Khi đó $f + g \in I$ có bậc $\leq n$ hoặc bằng $0$, và hệ số của $x^n$ trong nó là $a + b$. Với $r \in R$, phần tử $r f \in I$ có hệ số $r a$. Vậy $a + b$ và $r a$ thuộc $L_n$.

*$\sigma(L_n) \subseteq L_{n+1}$.* Cho $f = \sum_{i \leq n} r_i x^i \in I$ với $r_n = a$. Khi đó
$$ x f = \sum_{i \leq n} \bigl( \sigma(r_i) x^{i+1} + \delta(r_i) x^i \bigr) \in I $$
có bậc $\leq n + 1$, và hệ số của $x^{n+1}$ trong nó là $\sigma(a)$. Vậy $\sigma(a) \in L_{n+1}$.

*Một dây chuyền tăng.* Cho $J_n = \sigma^{-n}(L_n)$, ảnh của $L_n$ qua tự đẳng cấu $\sigma^{-n}$. Đây là một iđêan trái, vì $r \, \sigma^{-n}(a) = \sigma^{-n}\bigl( \sigma^n(r) a \bigr)$. Từ $\sigma(L_n) \subseteq L_{n+1}$, ta được $J_n = \sigma^{-(n+1)} \bigl( \sigma(L_n) \bigr) \subseteq \sigma^{-(n+1)} (L_{n+1}) = J_{n+1}$. Vì $R$ là Noether trái, có $N$ sao cho $J_n = J_N$ với mọi $n \geq N$, tức là $L_n = \sigma^{n-N}(L_N)$.

*Một tập sinh hữu hạn.* Với mỗi $n \leq N$, iđêan trái $L_n$ hữu hạn sinh. Ta chọn các phần tử sinh $a_{n,1}, \dots, a_{n,k_n}$ khác không của $L_n$. Với mỗi phần tử sinh $a_{n,j}$, ta chọn một phần tử $f_{n,j} \in I$ bậc $n$ có hệ số cao nhất $a_{n,j}$. Cho $I'$ là iđêan trái sinh bởi tất cả các $f_{n,j}$ với $n \leq N$. Khi đó $I' \subseteq I$.

*Hạ bậc.* Ta chỉ ra rằng mọi $f \in I$ đều thuộc $I'$, bằng quy nạp theo bậc. Với $f = 0$, không có gì phải chứng minh. Cho $f \in I$ có bậc $m$ và hệ số cao nhất $a \in L_m$.

Nếu $m \leq N$, ta viết $a = \sum_j r_j a_{m,j}$ với $r_j \in R$. Khi đó $g = \sum_j r_j f_{m,j} \in I'$ có bậc $\leq m$, và hệ số của $x^m$ trong $g$ là $a$.

Nếu $m > N$, thì $a \in L_m = \sigma^{m-N}(L_N)$. Vậy $a = \sigma^{m-N}(b)$ với $b = \sum_j r_j a_{N,j}$, và $a = \sum_j \sigma^{m-N}(r_j) \, \sigma^{m-N}(a_{N,j})$. Theo @prop:skpl-domain, $x^{m-N} f_{N,j}$ có bậc $\leq m$, và hệ số của $x^m$ trong nó là $\sigma^{m-N}(a_{N,j})$. Vậy $g = \sum_j \sigma^{m-N}(r_j) \, x^{m-N} f_{N,j} \in I'$ có bậc $\leq m$, và hệ số của $x^m$ trong $g$ là $a$.

Trong cả hai trường hợp, $f - g \in I$ bằng $0$ hoặc có bậc $< m$. Vậy $f - g \in I'$ theo giả thiết quy nạp, và $f \in I'$. Do đó $I = I'$ hữu hạn sinh, và $S$ là Noether trái (A4, @thm:noeth-equivalent).

*Phần 2.* Cho $I$ là một iđêan phải của $S$, và cho $L_n$ như trong phần 1.

*$L_n$ là một iđêan phải của $R$.* Với các tổng, lập luận như trước. Cho $a \in L_n$ là hệ số của $x^n$ trong một phần tử $f \in I$ bậc $\leq n$, và cho $u \in R$. Vì $\sigma$ là toàn ánh, $u = \sigma^n(r)$ với một $r \in R$ nào đó. Theo @eq:skpl-xn-r, $f r \in I$ có bậc $\leq n$, và hệ số của $x^n$ trong nó là $a \sigma^n(r) = a u$. Vậy $a u \in L_n$.

*$L_n \subseteq L_{n+1}$.* Với $f = \sum_{i \leq n} r_i x^i$, ta có $f x = \sum_{i \leq n} r_i x^{i+1} \in I$, với cùng hệ số cao nhất.

Vậy các $L_n$ tạo thành một dây chuyền tăng các iđêan phải, và có $N$ sao cho $L_n = L_N$ với $n \geq N$. Với $n \leq N$, ta chọn các phần tử sinh $a_{n,j}$ khác không của $L_n$ như một iđêan phải, và các phần tử $f_{n,j} \in I$ bậc $n$ có hệ số cao nhất $a_{n,j}$. Cho $I'$ là iđêan phải sinh bởi các phần tử này.

Cho $f \in I$ có bậc $m$ và hệ số cao nhất $a$, và cho $n = \min(m, N)$. Khi đó $a \in L_m = L_n$, nên $a = \sum_j a_{n,j} u_j$ với $u_j \in R$. Ta chọn $r_j$ với $\sigma^n(r_j) = u_j$. Theo @eq:skpl-xn-r, $f_{n,j} r_j$ có bậc $\leq n$, và hệ số của $x^n$ trong nó là $a_{n,j} u_j$. Phép nhân bên phải với $x^{m-n}$ tăng mỗi số mũ thêm $m - n$. Vậy $g = \sum_j f_{n,j} \, r_j \, x^{m-n} \in I'$ có bậc $\leq m$, và hệ số của $x^m$ trong $g$ là $a$. Như trong phần 1, $f - g \in I'$ theo giả thiết quy nạp, nên $I = I'$.
:::

Chứng minh của phần 2 chỉ dùng điều kiện $\sigma$ là toàn ánh. Phần 1 dùng $\sigma^{-1}$ để biến các tập $L_n$ thành một dây chuyền. Với một vành giao hoán $R$, với $\sigma = 1$ và $\delta = 0$, định lý này là định lý cơ sở Hilbert (A4, @thm:noeth-hilbert-basis). @fig:skpl-leading vẽ các tập $L_n$ của một iđêan trái.

::: figure fig:skpl-leading {fig=a18-skpl-leading width=0.85}
Các đơn thức $y^e x^n$ trong iđêan trái của $k[y][x; \sigma]$, với $\sigma(y) = q y$, sinh bởi $y^2$, $y x$ và $x^3$ (được khoanh tròn). Cột $n$ cho $L_n$, và dây chuyền dừng lại ở $N = 3$.
:::

## Khi $\sigma$ không là toàn ánh

::: example ex:skpl-not-onto (Hai vành không Noether ở một phía)

1. Cho $K = k(s)$ và $\sigma(s) = s^2$, như trong Chương 2. Theo @prop:oreq-one-sided, $K[t; \sigma]$ là Noether trái và không là miền Ore phải. Một miền Noether phải là một miền Ore phải, theo @prop:oreq-noetherian-domain áp dụng cho vành đối. Vậy $K[t; \sigma]$ không là Noether phải. @exr:skpl-right-chain cho một dây chuyền tăng chặt các iđêan phải.
2. Cho $k$ là một trường, $R = k[y]$, và cho $\sigma$ là tự đồng cấu với $\sigma(y) = y^2$. Trong $S = k[y][x; \sigma]$, ta có $x y = y^2 x$ và $x^j y = y^{2^j} x^j$. Cho $I_n = \sum_{i < n} S \, y x^i$, một iđêan trái. Với $g = \sum_j g_j(y) x^j \in S$, ta có $g \, y x^i = \sum_j g_j(y) \, y^{2^j} x^{i+j}$. Với $i < n$, hệ số của $x^n$ đến từ $j = n - i \geq 1$, nên nó thuộc iđêan $(y^2)$ của $k[y]$. Do đó với mọi phần tử của $I_n$, hệ số của $x^n$ thuộc $(y^2)$. Phần tử $y x^n$ có hệ số $y \notin (y^2)$, nên $y x^n \notin I_n$, và $I_1 \subsetneq I_2 \subsetneq \cdots$. Vậy $S$ không là Noether trái, mặc dù $R$ là Noether và $S$ là một miền theo @prop:skpl-domain.
:::

::: check chk:skpl-hilbert

1. Trong phần 1 của chứng minh, vì sao tập các hệ số cao nhất bậc $n$, không có $0$, là không đủ?
2. Với $R = \mathbb{Z}$, $\sigma = 1$ và $\delta = 0$, tìm $L_n$ cho iđêan trái của $\mathbb{Z}[x]$ sinh bởi $2$ và $x^2$.
:::
