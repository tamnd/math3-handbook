---
title: "Nghiệm thực"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/05-rirt-real.md
source_hash: "2d2ed181"
translator: agent
reviewed_by: ""
---

Một nghiệm thực là một nghiệm đơn được $W$ di chuyển, nên nó giữ mọi tính chất của nghiệm đơn mà $W$ bảo toàn. Với một ma trận đối xứng hóa được, điều này cho một tiêu chuẩn nhận ra nghiệm thực bằng bình phương độ dài.

::: proposition prop:rirt-real (Nghiệm thực) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Cho $\alpha = w(\alpha_i)$ là một nghiệm thực, với $w \in W$.

1. $\operatorname{mult}\alpha = 1$.
2. Với một số $c$, $c\alpha$ là nghiệm chỉ khi $c = \pm 1$.
3. Đối nghiệm $\alpha^\vee = w(\alpha_i^\vee)$ chỉ phụ thuộc vào $\alpha$, $\langle \alpha, \alpha^\vee \rangle = 2$, và $r_\alpha = wr_iw^{-1}$ là $\lambda \mapsto \lambda - \langle \lambda, \alpha^\vee \rangle \alpha$.
4. Có $E \in \mathfrak{g}_\alpha$ và $F \in \mathfrak{g}_{-\alpha}$ sao cho $E, F, \alpha^\vee$ thỏa các hệ thức của cơ sở chuẩn của $\mathfrak{sl}_2$.
5. Cho $A$ đối xứng hóa được, với một dạng bất biến chuẩn (@def:ivbf-standard). Khi đó dạng trên $\mathfrak{h}^*$ bất biến dưới $W$, $\nu(wh) = w\nu(h)$, $(\alpha \mid \alpha) = (\alpha_i \mid \alpha_i) > 0$, và $\alpha^\vee = 2\nu^{-1}(\alpha)/(\alpha \mid \alpha)$.
:::

::: proof
Phần 1 và phần 2 suy ra từ @thm:rirt-weyl-roots: $w^{-1}$ giữ nguyên các bội và gửi $c\alpha$ đến $c\alpha_i$, và $\operatorname{mult}\alpha_i = 1$, trong khi $c\alpha_i$ là nghiệm chỉ khi $c = \pm 1$ (@def:kmal-kac-moody). Phần 3 là Mục 4.3. Với phần 4, cho $\sigma$ là tự đẳng cấu của @thm:rirt-weyl-roots ứng với $w$, và đặt $E = \sigma(e_i)$, $F = \sigma(f_i)$. Khi đó $[E, F] = \sigma(\alpha_i^\vee) = w(\alpha_i^\vee) = \alpha^\vee$, và hai hệ thức còn lại suy ra từ các hệ thức của $e_i, f_i, \alpha_i^\vee$.

Với phần 5, @eq:ivbf-coroot cho $r_i(\lambda) = \lambda - 2(\lambda \mid \alpha_i)(\alpha_i \mid \alpha_i)^{-1}\alpha_i$, và $(\alpha_i \mid \alpha_i) = 2/\varepsilon_i > 0$ theo @eq:ivbf-roots. Vậy $r_i$ là một phép phản xạ trực giao, và dạng bất biến dưới $W$. Tiếp theo, $(\nu(h) \mid \lambda) = \langle \lambda, h \rangle$, nên
$$ r_i\nu(h) = \nu(h) - \frac{2\langle \alpha_i, h \rangle}{(\alpha_i \mid \alpha_i)}\alpha_i = \nu(h) - \langle \alpha_i, h \rangle \nu(\alpha_i^\vee) = \nu(r_ih) . $$
Do đó $\nu(wh) = w\nu(h)$ với mọi $w$. Áp dụng $w$ vào $\alpha_i^\vee = 2\nu^{-1}(\alpha_i)/(\alpha_i \mid \alpha_i)$, ta được công thức cuối.
:::

Vậy với một ma trận đối xứng hóa được, mỗi nghiệm thực có bình phương độ dài dương, và các bình phương độ dài ấy có nhiều nhất $n$ giá trị. Bổ đề tiếp theo biến điều này thành một tiêu chuẩn.

::: lemma lem:rirt-real-test (Một tiêu chuẩn cho các nghiệm thực) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Cho $A$ đối xứng hóa được, với một dạng bất biến chuẩn, và cho $S \subseteq Q$ thỏa các điều kiện sau:

1. $\Pi \subseteq S$, và $r_iS \subseteq S$ với mỗi $i$;
2. $S \subseteq Q_+ \cup (-Q_+)$;
3. $(\gamma \mid \gamma) > 0$ với mỗi $\gamma \in S$;
4. các bội duy nhất của $\alpha_i$ trong $S$ là $\pm\alpha_i$.

Khi đó $S = \Delta^{\mathrm{re}}$.
:::

::: proof
Điều kiện 1 cho $W\Pi \subseteq S$. Ngược lại, cho $\gamma \in S$; ta dùng quy nạp theo $|\operatorname{ht}\gamma|$. Theo điều kiện 2 và điều kiện 3, $\gamma \neq 0$; giả sử $\gamma \in Q_+$, vì trường hợp $\gamma \in -Q_+$ cũng như vậy với các dấu đổi ngược. Vì $0 < (\gamma \mid \gamma) = \sum_i \gamma_i(\gamma \mid \alpha_i)$, có $i$ thỏa $\gamma_i > 0$ và $(\gamma \mid \alpha_i) > 0$, nên $\langle \gamma, \alpha_i^\vee \rangle > 0$. Nếu $\gamma$ là một bội của $\alpha_i$, thì $\gamma = \alpha_i$ theo điều kiện 4. Trong trường hợp còn lại, $\gamma$ có một hệ số $\gamma_j > 0$ với $j \neq i$. Phần tử $r_i\gamma = \gamma - \langle \gamma, \alpha_i^\vee \rangle \alpha_i$ của $S$ giữ nguyên $\gamma_j$, nên nó nằm trong $Q_+$ theo điều kiện 2, và nó có chiều cao nhỏ hơn. Theo giả thiết quy nạp, $r_i\gamma \in W\Pi$, nên $\gamma \in W\Pi$.
:::

::: example ex:rirt-real-a11 (Các nghiệm thực của $A_1^{(1)}$)
Cho $S$ là tập các $\pm\alpha_1 + n\delta$ với $n \in \mathbb{Z}$, tức là các điểm $(x, y)$ của $Q$ có $y - x = \pm 1$. Dạng $2(x - y)^2$ của @ex:ivbf-cartan-affine nhận giá trị $2$ trên $S$. Theo @eq:rirt-a11-reflections, $r_0$ và $r_1$ đổi dấu của $y - x$, nên chúng đưa $S$ vào chính nó. Một điểm có $y - x = \pm 1$ thì có cả hai tọa độ $\ge 0$ hoặc cả hai tọa độ $\le 0$. Các bội duy nhất của $\alpha_0 = (1, 0)$ trong $S$ là $\pm\alpha_0$, và điều tương tự đúng với $\alpha_1$. Vậy $\Delta^{\mathrm{re}} = S$, như Mục 4.1 đã khẳng định. Mục 4.6 chỉ ra rằng các nghiệm còn lại là các $n\delta$ với $n \neq 0$.
:::

::: check chk:rirt-real
Với $A_2^{(2)}$ và dạng chuẩn hóa, $(\alpha_0 \mid \alpha_0) = 1$ và $(\alpha_1 \mid \alpha_1) = 4$. Viết đối nghiệm của nghiệm thực $r_1(\alpha_0) = \alpha_0 + \alpha_1$ dưới dạng một tổ hợp của $\alpha_0^\vee$ và $\alpha_1^\vee$.
:::
