---
title: "Các nghiệm, dạng bất biến và mức"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/05-afla-roots.md
source_hash: "15c7551d"
translator: agent
reviewed_by: ""
---

Sự thể hiện cho ta đọc ra mọi nghiệm của $X^{(1)}$ cùng với bội của chúng. Dạng trên các vòng trở thành dạng chuẩn hóa của Chương 3, và $K$ trở thành phần tử tâm chính tắc.

Giữ các ký hiệu của @sec:afla-realization. Theo @thm:afla-realization, ta đồng nhất $\mathfrak{g}(\hat A)$ với $\hat{\mathfrak{g}}$ và giữ cố định $\mathfrak{h}$. Khi đó các nghiệm của $\hat{\mathfrak{g}}$ là các nghiệm của $\hat A$.

::: proposition prop:afla-roots (Các nghiệm của $X^{(1)}$) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Cho $\hat\Delta$ là tập các nghiệm của $\hat{\mathfrak{g}}$. Khi đó:

1. $\hat\Delta = \{\alpha + n\delta : \alpha \in \dot\Delta,\ n \in \mathbb{Z}\} \cup \{n\delta : n \in \mathbb{Z},\ n \ne 0\}$, và $0 \notin \hat\Delta$;
2. $\hat{\mathfrak{g}}_{\alpha + n\delta} = t^n\dot{\mathfrak{g}}_\alpha$ có số chiều $1$, và với $n \ne 0$, $\hat{\mathfrak{g}}_{n\delta} = t^n\dot{\mathfrak{h}}$ có số chiều $\ell$;
3. $\alpha + n\delta$ dương khi và chỉ khi $n > 0$, hoặc $n = 0$ và $\alpha \in \dot\Delta_+$; và $n\delta$ dương khi và chỉ khi $n > 0$.
:::

::: proof
Các không gian trọng đã được tìm ra trong chứng minh của @thm:afla-realization. Trọng $0$ có không gian $\mathfrak{h}$, và một nghiệm là một trọng khác không, nên $0$ không phải là một nghiệm. Một trọng $\alpha + n\delta$ với $\alpha \in \dot\Delta$ có không gian $t^n\dot{\mathfrak{g}}_\alpha$, là một đường thẳng theo @thm:rtsp-dim-one. Một trọng $n\delta$ với $n \ne 0$ có không gian $t^n\dot{\mathfrak{h}}$, có số chiều $\ell$. Giá trị tại $d$ cho $n$, nên các trọng này khác nhau; và $\alpha + n\delta \ne m\delta$, vì $\alpha \ne 0$ trên $\dot{\mathfrak{h}}$. Điều này cho phần 1 và 2.

Với phần 3, viết $\delta = \alpha_0 + \theta$. Khi đó $\alpha + n\delta = n\alpha_0 + (\alpha + n\theta)$, và hệ số của $\alpha_0$ là $n$. Nếu $n \ge 1$, thì $\alpha + n\theta = (\theta - (-\alpha)) + (n - 1)\theta$. Ở đây $\theta - (-\alpha)$ là một tổng các nghiệm đơn với các hệ số $\ge 0$ (@prop:dynk-highest), nên mọi hệ số đều $\ge 0$ và nghiệm này dương. Nếu $n = 0$, nghiệm là $\alpha$. Nếu $n \le -1$, nghiệm là số đối của một nghiệm dương. Cuối cùng, $n\delta = \sum_i n a_i \alpha_i$ với mọi $a_i > 0$.
:::

Chương 4 đã tìm các nghiệm thực của $X^{(1)}$ bằng nhóm Weyl (@prop:rirt-affine-real). Ở đây ta có thêm cả các bội: mỗi $\alpha + n\delta$ có bội $1$, và mỗi nghiệm ảo $n\delta$ có bội $\ell$. Với $\mathfrak{sl}_2$, điều này cho $\operatorname{mult} n\delta = 1$ với mọi $n \ne 0$, là điều mà chương trình của Chương 2 đã tìm ra với $n \le 4$. @fig:afla-roots cho thấy các nghiệm của $A_2^{(1)}$ trong ba tầng.

::: figure fig:afla-roots {fig=a20-afla-roots width=0.9}
Các nghiệm của $A_2^{(1)}$ với $n = -1, 0, 1$: mỗi hình lục giác chứa các nghiệm $\alpha + n\delta$ với $\alpha \in \dot\Delta$, và đường thẳng đứng là phương của $\delta$. Các đường tròn tại $\pm\delta$ mang bội $2 = \ell$. Dấu chữ thập tại $0$ không phải là một nghiệm. Được tô nổi bật: $\alpha_1, \alpha_2$ ở tầng giữa và $\alpha_0 = \delta - \theta$ ở tầng trên cùng.
:::

## Dạng chuẩn hóa viết theo các vòng

Mở rộng dạng của $\dot{\mathfrak{g}}$ thành một dạng trên $\hat{\mathfrak{g}}$ bởi
$$ \begin{aligned} (t^m x \mid t^n y) &= \delta_{m, -n}(x \mid y), & (t^m x \mid K) &= (t^m x \mid d) = 0, \\ (K \mid d) &= 1, & (K \mid K) &= (d \mid d) = 0 . \end{aligned} $$ {#eq:afla-loop-form}
Dạng này đối xứng. Theo @eq:afla-finite-form, $\nu^{-1}(\alpha) = \tfrac12(\alpha \mid \alpha)\,h_\alpha$ với $\alpha \in \dot\Delta$.

::: proposition prop:afla-form (Dạng trên các vòng là dạng chuẩn hóa) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
1. Dạng @eq:afla-loop-form bất biến và không suy biến.
2. $K = \sum_{i=0}^{\ell} a_i^\vee \alpha_i^\vee$, nên $K$ là phần tử tâm chính tắc của @def:ivbf-normalized, và $\theta^\vee = \sum_{i \ge 1} a_i^\vee \alpha_i^\vee$.
3. $(\alpha_i \mid \alpha_i) = 2a_i^\vee / a_i$ với $i \ge 1$, và dạng @eq:afla-loop-form là dạng bất biến chuẩn hóa của $\mathfrak{g}(\hat A)$.
:::

::: proof
*Phần 1.* Ta kiểm tra $([a, b] \mid c) = (a \mid [b, c])$ trên các phần tử cơ sở; cả hai vế bằng $0$ khi $a$, $b$ hoặc $c$ là $K$, vì $[\hat{\mathfrak{g}}, \hat{\mathfrak{g}}]$ không có thành phần theo $d$. Với ba phần tử vòng, vế trái là $\delta_{m+n+p, 0}([x, y] \mid z)$, vì $K$ ghép cặp với $t^p z$ cho $0$. Vế phải là $\delta_{m+n+p, 0}(x \mid [y, z])$ cộng với $(t^m x \mid cK) = 0$. Hai vế bằng nhau, vì dạng của $\dot{\mathfrak{g}}$ bất biến. Nếu $a = d$, thì $([d, t^m x] \mid t^n y) = m\,\delta_{m, -n}(x \mid y)$ và $(d \mid [t^m x, t^n y]) = m\,\delta_{m, -n}(x \mid y)(d \mid K)$, hai giá trị này bằng nhau. Nếu $c = d$, thì $([t^m x, t^n y] \mid d) = m\,\delta_{m, -n}(x \mid y)$ và $(t^m x \mid [t^n y, d]) = -n\,\delta_{m, -n}(x \mid y)$; hai giá trị này bằng nhau vì $m = -n$ khi $\delta_{m, -n} \ne 0$. Trường hợp $b = d$ suy ra từ hai trường hợp kia nhờ tính đối xứng. Dạng ghép cặp $t^n\dot{\mathfrak{g}}$ với $t^{-n}\dot{\mathfrak{g}}$ bằng một dạng không suy biến, và ghép cặp $K$ với $d$, nên nó không suy biến.

*Phần 2.* Theo @prop:gcmx-highest-root, $\theta = \sum_{i \ge 1} a_i \alpha_i$. Khi đó $\theta^\vee = \nu^{-1}(\theta) = \sum_i a_i \nu^{-1}(\alpha_i)$, nên
$$ K = \alpha_0^\vee + \theta^\vee = \alpha_0^\vee + \sum_{i \ge 1} b_i \alpha_i^\vee, \qquad b_i = \tfrac12 a_i (\alpha_i \mid \alpha_i) . $$
Phần tử $K$ là phần tử tâm và khác $0$. Theo @prop:kmal-centre, tâm là đường thẳng $\mathbb{C}\sum_i a_i^\vee \alpha_i^\vee$, như @sec:ivbf-affine cho thấy. Vậy $(1, b_1, \dots, b_\ell)$ là một bội của $(a_0^\vee, \dots, a_\ell^\vee)$. Với một ma trận không xoắn, $a_0^\vee = 1$ (@sec:ivbf-affine), nên $b_i = a_i^\vee$.

*Phần 3.* Phần 2 cho $(\alpha_i \mid \alpha_i) = 2a_i^\vee / a_i$. Ta kiểm tra @eq:ivbf-cartan với $\varepsilon_i = a_i / a_i^\vee$ và $\mathfrak{h}'' = \mathbb{C}d$. Với $i \ge 1$ và $h \in \dot{\mathfrak{h}}$, $(\alpha_i^\vee \mid h) = 2\alpha_i(h)/(\alpha_i \mid \alpha_i) = \varepsilon_i \langle \alpha_i, h \rangle$; cả hai vế bằng $0$ khi $h = K$ và khi $h = d$. Với $i = 0$, $\varepsilon_0 = 1$. Với $h \in \dot{\mathfrak{h}}$, $(K - \theta^\vee \mid h) = -\theta(h) = \langle \alpha_0, h \rangle$. Ngoài ra $(\alpha_0^\vee \mid K) = 0 = \langle \alpha_0, K \rangle$ và $(\alpha_0^\vee \mid d) = 1 = \langle \alpha_0, d \rangle$. Cuối cùng $(d \mid d) = 0$. Vậy hạn chế lên $\mathfrak{h}$ là dạng chuẩn hóa, và @thm:ivbf-form chỉ ra rằng dạng bất biến có hạn chế này là duy nhất.
:::

Vậy tỉ lệ của đối chu trình là quan trọng. Nếu ta thay dạng của $\dot{\mathfrak{g}}$ bởi $r(\cdot \mid \cdot)$ với $r \ne 0$, thì phần tử tâm của móc mới là $K/r$, trong đó $K = \sum_i a_i^\vee \alpha_i^\vee$ (@exr:afla-scale). Với $\mathfrak{sl}_2$, các đối nhãn là $(1, 1)$, và thật vậy $\alpha_0^\vee + \alpha_1^\vee = (K - h) + h = K$.

Dạng này cho bình phương độ dài của các nghiệm: $(\alpha + n\delta \mid \alpha + n\delta) = (\alpha \mid \alpha) > 0$, và $(n\delta \mid n\delta) = 0$. Điều này khớp với @cor:rirt-imaginary-length: các nghiệm $\alpha + n\delta$ là các nghiệm thực, và các nghiệm $n\delta$ là các nghiệm ảo.

## Mức

Tâm của $\hat{\mathfrak{g}}$ là $\mathbb{C}K$ (@prop:kmal-centre). Khi $K$ tác động lên một môđun bằng một vô hướng, các trọng của môđun cho thấy vô hướng này.

::: definition def:afla-level (Mức) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
**Mức** của $\lambda \in \mathfrak{h}^*$ là số $\langle \lambda, K \rangle = \sum_i a_i^\vee \langle \lambda, \alpha_i^\vee \rangle$.
:::

Mỗi nghiệm có mức $0$, và $\delta$ có mức $0$. Trọng $\Lambda_0$ của @sec:ivbf-affine có mức $a_0^\vee = 1$. Nếu $K$ tác động lên một môđun $V$ bằng vô hướng $k$, thì $Kv = \langle \mu, K \rangle v$ với $v \in V_\mu$, nên mỗi trọng của $V$ có mức $k$.

::: check chk:afla-roots

1. Trong $A_2^{(1)}$, viết $-\alpha_1 + 2\delta$ theo cơ sở $\Pi$. Nó có phải là một nghiệm dương không?
2. Trong $A_1^{(1)}$, tính $(\alpha_0 + \alpha_1 \mid \alpha_0 + \alpha_1)$ đối với dạng chuẩn hóa. $\alpha_0 + \alpha_1$ có phải là một nghiệm không, và nếu có thì với bội nào?
:::
