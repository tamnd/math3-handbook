---
title: "Đếm các p-nhóm"
source: content/A15-finite-group-theory/02-p-groups/07-pgrp-counting.md
source_hash: "ee064750"
translator: agent
reviewed_by: ""
---

Vì sao có 49487367289 nhóm cấp 1024? Hầu hết chúng được dựng theo cùng một cách đơn giản, từ một không gian vectơ của các phần tử sinh và một không gian vectơ nằm trong tâm. Các hoán tử và các lũy thừa bậc $p$ được chọn gần như tự do. Mục này làm cho ý tưởng ấy chính xác và suy ra một cận dưới cho số nhóm cấp $p^n$.

## Một cận từ phía trên

Mỗi nhóm cấp $p^n$ được tạo nên từ $n$ tầng cấp $p$ nằm trong tâm. Cách dán các tầng được mô tả bởi hữu hạn số modulo $p$, nên không có quá nhiều nhóm.

::: proposition prop:pgrp-upper-bound (Một cận trên đầu tiên) {lean="none: không có trong Mathlib"}
Sai khác một phép đẳng cấu, có nhiều nhất $p^{(n^3 - n)/6}$ nhóm cấp $p^n$.
:::

::: proof
Cho $|P| = p^n$. Theo @lem:pgrp-basic, có các nhóm con chuẩn tắc $P = P_1 > P_2 > \dots > P_{n+1} = 1$ của $P$ với $|P_i : P_{i+1}| = p$ và $[P, P_i] \le P_{i+1}$. Chọn $g_i \in P_i$ nằm ngoài $P_{i+1}$. Khi đó mỗi phần tử của $P_i$ là một tích $g_i^{e_i} g_{i+1}^{e_{i+1}} \cdots g_n^{e_n}$ với $0 \le e_k < p$, theo đúng một cách. Ta có
$$
g_i^p \in P_{i+1}, \qquad g_jg_i = g_ig_jt_{ji} \ \text{ với } t_{ji} = [g_j^{-1}, g_i^{-1}] \in P_{j+1} \quad (i < j) .
$$
Vậy $g_i^p$ và đuôi $t_{ji}$ cũng là các tích như thế. Các đẳng thức này xác định $P$: nhờ chúng, mỗi từ theo các $g_i$ đưa được về dạng một tích với các chỉ số tăng dần, như @sec:pgrp-symmetric trình bày chi tiết. Vậy nhóm với các hệ thức này có nhiều nhất $p^n$ phần tử, và nó là $P$ theo @thm:pres-dyck.

Lũy thừa $g_i^p$ được cho bởi $n - i$ số mũ, và đuôi $t_{ji}$ được cho bởi $n - j$ số mũ. Với mỗi $j$, có $j - 1$ giá trị của $i < j$. Vậy số các số mũ là
$$
\sum_{i=1}^n (n - i) + \sum_{j=1}^n (j - 1)(n - j) = \binom n2 + \binom n3 = \frac{n^3 - n}{6} .
$$
Mỗi số mũ có $p$ giá trị có thể.
:::

## Nhóm lớn nhất có nhóm con Frattini nằm trong tâm

Để có một cận dưới, ta cần nhiều nhóm mà ta phân biệt được với nhau. Ta lấy chúng làm các thương của một nhóm lớn.

::: lemma lem:pgrp-free-frattini (Nhóm có r phần tử sinh tự do) {lean="none: không có trong Mathlib"}
Cho $F$ là nhóm tự do trên $x_1, \dots, x_r$, đặt $K = F'F^p$, và đặt $G_r = F/[F, K]K^p$. Khi đó $W = K/[F, K]K^p$ là một nhóm con abel sơ cấp nằm trong tâm của $G_r$, có cấp $p^m$ với $m = r(r+1)/2$. Nó là $\Phi(G_r)$, và $|G_r| = p^{r + m}$.
:::

::: proof
Nhóm $F/K$ là abel sơ cấp cấp $p^r$. Vì $[F, K]$ và $K^p$ là tầm thường trong $G_r$, nhóm $W$ nằm trong tâm và là abel sơ cấp. Vậy $G_r$ có lớp nhiều nhất là 2. Theo @prop:pgrp-class-two, mọi hoán tử trong $G_r$ là tích của các $[x_j, x_i]$ với $i < j$ và các nghịch đảo của chúng, và mọi lũy thừa bậc $p$ là tích của các $x_i^p$ và các hoán tử. Vậy $W$ được sinh bởi $m$ phần tử $x_i^p$ và $[x_j, x_i]$ với $i < j$. Nói riêng, $G_r$ là một $p$-nhóm hữu hạn, và $\Phi(G_r) = G_r'G_r^p = W$.

Còn phải chứng minh rằng $m$ phần tử này là một cơ sở của $W$. Giả sử
$$
w = \prod_i x_i^{pa_i} \prod_{i < j} [x_j, x_i]^{b_{ij}} = 1 \quad \text{trong } G_r .
$$
Cho $f : F \to Q$ là một đồng cấu tới một nhóm $Q$ sao cho $f(K)$ nằm trong tâm của $Q$ và có số mũ $p$. Khi đó $f$ tầm thường trên $[F, K]K^p$, nên nó được xác định trên $G_r$, và $f(w) = 1$. Cố định $i$. Cho $f$ gửi $x_i$ tới 1 trong $\mathbb{Z}/p^2$ và gửi các phần tử sinh khác tới 0. Điều này được phép, vì $f(K) = p\mathbb{Z}/p^2$. Ta được $pa_i = 0$, nên $p$ chia hết $a_i$. Bây giờ cố định $i < j$. Cho $Q$ là một nhóm không abel cấp $p^3$, và cho $f$ gửi $x_i$ và $x_j$ tới hai phần tử $u, v$ của $Q$ không giao hoán với nhau. Cho nó gửi các phần tử sinh khác tới 1. Ở đây $f(K) \le \Phi(Q) = Z(Q)$. Vì mọi $a_i$ là bội của $p$, ta được $[v, u]^{b_{ij}} = 1$. Vậy $p$ chia hết $b_{ij}$.
:::

## Cận dưới của Higman

::: theorem thm:pgrp-higman (Cận dưới của Higman) {lean="none: không có trong Mathlib"}
Với mỗi số nguyên tố $p$ và mỗi $n \ge 1$, có ít nhất
$$
p^{\frac{2}{27}n^3 - 2n^2}
$$
nhóm cấp $p^n$, sai khác một phép đẳng cấu.
:::

::: proof
Kế hoạch có ba bước. Ta tạo ra các thương của $G_r$ theo các nhóm con $U \le W$. Ta chặn số nhóm con $U$ cho cùng một nhóm. Sau đó, ta chọn $r$ sao cho tốt nhất có thể.

*Bước 1.* Cho $1 \le r \le n$, và đặt $s = n - r$. Giả sử $s \le m = r(r+1)/2$. Mỗi không gian con $U$ của $W$ có đối chiều $s$ là một nhóm con chuẩn tắc của $G_r$, vì $W$ nằm trong tâm. Thương $G_r/U$ có cấp $p^{r+s} = p^n$. Số các không gian con này ít nhất là $p^{s(m-s)}$. Để thấy điều đó, hãy chọn một cơ sở của không gian đối ngẫu của $W$. Với mỗi ma trận $B$ có $s$ hàng và $m - s$ cột, các hàng của $(I_s \mid B)$ là $s$ dạng tuyến tính độc lập trên $W$. Các ma trận $B$ khác nhau cho các không gian dạng khác nhau, nên các không gian không điểm chung $U$ của chúng cũng khác nhau.

*Bước 2.* Cho $\alpha : G_r/U_1 \to G_r/U_2$ là một đẳng cấu. Chọn $y_i \in G_r$ sao cho $\alpha(x_iU_1) = y_iU_2$. Theo @thm:pres-universal, có một đồng cấu $F \to G_r$ với $x_i \mapsto y_i$. Nó gửi $K$ vào $\Phi(G_r) = W$, nên nó tầm thường trên $[F, K]K^p$ và cho một đồng cấu $\hat\alpha : G_r \to G_r$. Các $y_i$ sinh ra $G_r$ modulo $U_2 \le \Phi(G_r)$, nên chúng sinh ra $G_r$ theo @thm:pgrp-nongenerators. Vậy $\hat\alpha$ là một tự đẳng cấu, và $\hat\alpha(U_1) = U_2$ vì $\hat\alpha(x)U_2 = \alpha(xU_1)$ với mọi $x$.

Vậy các không gian con $U$ cho cùng một nhóm nằm trong một quỹ đạo của $\operatorname{Aut}(G_r)$. Một tự đẳng cấu tác động lên $W$ thế nào? Không gian $W$ được sinh bởi các $x^p$ và các $[x, y]$, và các phần tử này chỉ phụ thuộc vào các lớp của $x$ và $y$ trong $G_r/W$. Vậy tác động lên $W$ được xác định bởi tác động lên $G_r/W = \mathbb{F}_p^r$. Do đó một quỹ đạo có nhiều nhất $|\mathrm{GL}_r(p)| \le p^{r^2}$ phần tử. Ta được ít nhất $p^{E}$ nhóm, trong đó
$$
E = s(m - s) - r^2 .
$$ {#eq:pgrp-higman-exponent}

*Bước 3.* Vì $sm = \frac12 sr^2 + \frac12 sr$ và $r^2 + s^2 \le (r + s)^2 = n^2$, ta có $E \ge \frac12sr^2 - n^2$. Ta phải làm cho $sr^2 = (n - r)r^2$ lớn. Với $r$ thực, giá trị lớn nhất đạt tại $r = \frac23n$. Vậy đặt $r = \lceil \frac23n \rceil = \frac23n + \delta$ với $0 \le \delta < 1$. Khi đó $s \le \frac13n \le \frac12r \le m$, đúng như cần có. Một phép tính trực tiếp cho
$$
(n - r)r^2 = \frac{4}{27}n^3 - n\delta^2 - \delta^3 .
$$
Vậy $E \ge \frac{2}{27}n^3 - \frac12(n + 1) - n^2 \ge \frac{2}{27}n^3 - 2n^2$.
:::

@fig:pgrp-counting cho thấy với $n = 30$ số mũ phụ thuộc vào $r$ thế nào.

::: figure fig:pgrp-counting {fig=a15-pgrp-counting width=0.85}
Số mũ $s(m - s)$ với $m = r(r+1)/2$ và $s = n - r$ cho $n = 30$, như một hàm của số $r$ các phần tử sinh. Các điểm bắt đầu tại $r = 7$, vì với $r \le 6$, không gian $W$ không có không gian con nào có đối chiều $s$. Với $r$ gần 30, đối chiều $s$ nhỏ, nên có ít không gian con. Giá trị lớn nhất 2000 đạt tại $r = 20 = \frac23 \cdot 30$. Nó bằng $\frac{2}{27} \cdot 30^3$.
:::

Số $2/27$ là số đúng. Higman chứng minh một cận dưới có dạng này vào năm 1960, cùng với một cận trên có hệ số $2/15$ trong số mũ [@higman1960]. Sims chứng minh vào năm 1965 rằng có nhiều nhất $p^{\frac{2}{27}n^3 + O(n^{8/3})}$ nhóm cấp $p^n$ [@sims1965]. Ta phát biểu hai cận trên này mà không chứng minh. Cùng với định lý trên, cận của Sims cho thấy $\frac{2}{27}n^3$ đúng là số hạng chính của số mũ.

Với $n$ nhỏ, cận trong định lý là vô dụng, vì $\frac{2}{27}n^3 - 2n^2 \le 0$ với $n \le 27$. Chứng minh cho nhiều hơn nếu ta đếm chính xác các không gian con. Lấy $p = 2$, $r = 6$ và $s = 4$. Không gian $W$ có số chiều $m = 21$, và nó có 959458073589354016755 không gian con đối chiều 4. Nhóm $\mathrm{GL}_6(2)$ có 20158709760 phần tử. Thương của hai số là $47595212442.3$. Vậy có ít nhất 47595212443 nhóm cấp 1024 có dạng $G_6/U$. Số này chiếm hơn 96 phần trăm tất cả các nhóm cấp 1024. Trong @exr:pgrp-higman-numbers, bạn tính các con số như thế với mọi $n \le 12$.

Vậy hầu hết các nhóm cấp 1024 là các thương của một nhóm cấp $2^{27}$ theo các nhóm con nằm trong tâm. Một câu hỏi cũ hỏi rằng hầu hết các nhóm hữu hạn có phải là 2-nhóm không. Hai bản thảo vào tháng 10 năm 2026 công bố một chứng minh của điều này, một bản của Su và Xia, một bản của Li và Qiao [@suxia2026; @liqiao2026]. Bản thứ nhất nói nhiều hơn: hầu hết các nhóm hữu hạn là các 2-nhóm có lớp hai. Tính đến ngày 27 tháng 12 năm 2026, cả hai đều là bản thảo trên arXiv, và chúng tôi chưa kiểm tra các chứng minh.

::: check chk:pgrp-counting
1. @prop:pgrp-upper-bound cho phép có bao nhiêu nhóm cấp $p^3$, và thực ra có bao nhiêu nhóm?
2. $G_1$ là nhóm nào? Cấp của $G_2$ với $p = 2$ là bao nhiêu?
3. Vì sao các nhóm $G_r/U$ và $G_{r'}/U'$ với $r \ne r'$ không bao giờ trùng nhau?
:::
