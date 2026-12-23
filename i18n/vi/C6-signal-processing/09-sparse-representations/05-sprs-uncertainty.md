---
title: "Tính bất định của hai cơ sở"
source: content/C6-signal-processing/09-sparse-representations/05-sprs-uncertainty.md
source_hash: "c5a1643b"
translator: agent
reviewed_by: ""
---

Các xung và các sóng sin là hai cơ sở trực chuẩn của $\mathbb{C}^m$. Bất đẳng thức Donoho-Stark (@thm:uncp-donoho-stark) nói rằng không vectơ khác không nào thưa trong cả hai. Chứng minh dùng một tính chất của hai cơ sở: mỗi tích vô hướng của một xung và một sóng sin đều nhỏ. Vậy nó áp dụng được cho hai cơ sở bất kỳ có độ kết hợp nhỏ.

Cho $u_1, \dots, u_m$ và $v_1, \dots, v_m$ là các cơ sở trực chuẩn của $\mathbb{K}^m$, và cho $(U \ V)$ là từ điển gồm tất cả $2m$ vectơ. Độ kết hợp của nó là $\mu = \max_{i,j} |\langle u_i, v_j \rangle|$. Vì $\sum_j |\langle u_i, v_j \rangle|^2 = \lVert u_i \rVert^2 = 1$, một trong $m$ số hạng ít nhất là $\frac1m$. Vậy
$$ \frac{1}{\sqrt m} \le \mu \le 1 . $$ {#eq:sprs-two-bases-mu}

::: theorem thm:sprs-uncertainty (Tính bất định của hai cơ sở) {lean="none: the uncertainty principle for two bases needs a Cauchy-Schwarz bound on the coefficients in both bases with the coherence, which has no short proof from Mathlib"}
Cho $y \in \mathbb{K}^m$, $y \ne 0$, có $p$ hệ số khác không trong cơ sở $(u_i)$ và $q$ hệ số khác không trong cơ sở $(v_j)$. Khi đó
$$ p \, q \ge \frac{1}{\mu^2} \quad \text{và} \quad p + q \ge \frac2\mu . $$ {#eq:sprs-uncertainty}
Do đó $\operatorname{spark}(U \ V) \ge \frac2\mu$, và một biểu diễn có ít hơn $\frac1\mu$ thành phần khác không là biểu diễn thưa nhất duy nhất.
:::

::: proof
Cho $\alpha_i = \langle u_i, y \rangle$ và $\beta_j = \langle v_j, y \rangle$, nên $y = \sum_j \beta_j v_j$. Với mỗi $i$, bất đẳng thức Cauchy-Schwarz cho $q$ số hạng khác không cho
$$ |\alpha_i| = \Big| \sum_j \beta_j \langle u_i, v_j \rangle \Big| \le \mu \sum_j |\beta_j| \le \mu \sqrt q \, \Big( \sum_j |\beta_j|^2 \Big)^{1/2} = \mu \sqrt q \, \lVert y \rVert . $$ {#eq:sprs-uncertainty-step}
Ta cộng các bình phương theo $p$ chỉ số có $\alpha_i \ne 0$. Kết quả là $\lVert y \rVert^2 \le p \, \mu^2 q \, \lVert y \rVert^2$, nên $pq \ge \mu^{-2}$. Cận cho $p + q$ suy ra từ đó (@exr:sprs-sum).

Bây giờ cho $(\alpha, \beta) \ne 0$ nằm trong không gian null của $(U \ V)$, nên $U\alpha = -V\beta$. Gọi vectơ này là $y$. Nếu $y = 0$ thì $\alpha = 0$ và $\beta = 0$, vì các cột của $U$ và của $V$ độc lập tuyến tính. Vậy $y \ne 0$, và $\lVert \alpha \rVert_0 + \lVert \beta \rVert_0 \ge \frac2\mu$ theo @eq:sprs-uncertainty. Đây là cận cho spark, và phần 1 của @thm:sprs-uniqueness cho khẳng định cuối.
:::

Với một từ điển tổng quát, @thm:sprs-uniqueness cho tính duy nhất khi số thành phần khác không nhỏ hơn $\frac12(1 + \frac1\mu)$. Với hai cơ sở, giới hạn lớn gấp khoảng hai lần: với các xung và các côsin trong $\mathbb{R}^{64}$, $\frac1\mu = 5.66$ cho phép $5$ thành phần khác không thay vì $3$.

::: example ex:sprs-comb (Một răng lược thưa hai lần)
Lấy các xung và các sóng sin $w_k(n) = \frac{1}{\sqrt m} e^{2\pi i kn/m}$ trong $\mathbb{C}^m$. Mọi tích vô hướng $\langle e_n, w_k \rangle$ có độ lớn $\frac{1}{\sqrt m}$, nên $\mu = \frac{1}{\sqrt m}$, giá trị nhỏ nhất mà @eq:sprs-two-bases-mu cho phép. Khi đó @eq:sprs-uncertainty nói rằng $pq \ge m$, và đây lại là bất đẳng thức Donoho-Stark.

Cho $m = 64$, và cho $y$ là răng lược với $y(n) = \frac{1}{\sqrt 8}$ tại $8$ bội của $8$ và $0$ tại các chỗ khác. Các hệ số của nó là
$$ \langle w_k, y \rangle = \frac{1}{8 \sqrt8} \sum_{l=0}^{7} e^{-2\pi i kl/8} , $$
bằng $\frac{1}{\sqrt8}$ nếu $8$ chia hết $k$, và bằng $0$ trong trường hợp còn lại. Vậy răng lược có cùng các hệ số trong cả hai cơ sở (@fig:sprs-comb). Ở đây $p = q = 8$, $pq = 64$ và $p + q = 16 = \frac2\mu$. Cả hai cận đều đạt được.

Răng lược cũng có hai biểu diễn khác nhau với $8 = \frac1\mu$ thành phần khác không, một biểu diễn bằng các xung và một biểu diễn bằng các sóng sin. Vậy không thể nới điều kiện "ít hơn $\frac1\mu$" thành "nhiều nhất $\frac1\mu$".
:::

::: figure fig:sprs-comb {fig=c6-sprs-comb width=0.95}
Răng lược có $8$ răng trong $\mathbb{C}^{64}$ (bên trái) và các hệ số của nó trong cơ sở các sóng sin (bên phải).
:::

Các răng lược đến từ các nhóm con của $\mathbb{Z}/m\mathbb{Z}$, và với $m$ nguyên tố thì không có răng lược nào ngoài các trường hợp tầm thường (@prop:uncp-subgroups).

::: check chk:sprs-uncertainty
1. @thm:sprs-uncertainty nói gì khi hai cơ sở có chung một vectơ?
2. Một vectơ của $\mathbb{C}^{100}$ là tổng của $4$ sóng sin. Ít nhất bao nhiêu mẫu của nó khác không?
3. Bước nào của chứng minh dùng tính trực chuẩn của $(v_j)$?
:::
