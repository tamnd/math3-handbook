---
title: "Các nghiệm hạn chế"
source: content/G12-lie-groups/11-noncompact-groups/04-ncss-restricted.md
source_hash: "6683d9a6"
translator: agent
reviewed_by: ""
---

Với $X \in \mathfrak{p}$, ánh xạ $\operatorname{ad} X$ đối xứng đối với $\kappa_\theta$, nên nó có các trị riêng thực. Nếu các phần tử của một không gian con của $\mathfrak{p}$ giao hoán với nhau thì các ánh xạ của chúng có một cơ sở chung gồm các vectơ riêng.

::: definition def:ncss-restricted-roots (Nghiệm hạn chế)
Cho $\mathfrak{a}$ là một không gian con abel tối đại của $\mathfrak{p}$. Với một dạng tuyến tính $\alpha$ trên $\mathfrak{a}$, cho $\mathfrak{g}_\alpha$ là không gian các $X \in \mathfrak{g}$ có $[H, X] = \alpha(H)X$ với mọi $H \in \mathfrak{a}$. Một dạng $\alpha \ne 0$ có $\mathfrak{g}_\alpha \ne 0$ là một **nghiệm hạn chế**, và $m_\alpha = \dim\mathfrak{g}_\alpha$ là *bội* của nó. Tập các nghiệm hạn chế là $\Phi$.
:::

::: lean def:ncss-restricted-roots
:::

::: example ex:ncss-roots-sln (Nhóm $SL(n, \mathbb{R})$)
Ở đây $\mathfrak{a}$ là không gian các ma trận đường chéo $H = \operatorname{diag}(t_1, \dots, t_n)$ có vết $0$. Vì $[H, E_{ij}] = (t_i - t_j)E_{ij}$, các nghiệm hạn chế là $t_i - t_j$ với $i \ne j$, tất cả đều có bội $1$. Chúng tạo thành hệ $A_{n - 1}$. Với $SL(n, \mathbb{C})$, không gian $\mathfrak{a}$ vẫn như vậy, nhưng $E_{ij}$ và $iE_{ij}$ sinh ra $\mathfrak{g}_\alpha$ trên $\mathbb{R}$, nên $m_\alpha = 2$.
:::

::: lemma lem:ncss-root-spaces (Phân tích thành các không gian nghiệm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
1. $\mathfrak{g} = \mathfrak{g}_0 \oplus \bigoplus_{\alpha \in \Phi} \mathfrak{g}_\alpha$, một tổng trực giao đối với $\kappa_\theta$, và $\Phi$ hữu hạn và sinh ra $\mathfrak{a}^*$.
2. $[\mathfrak{g}_\alpha, \mathfrak{g}_\beta] \subseteq \mathfrak{g}_{\alpha + \beta}$ và $\theta\mathfrak{g}_\alpha = \mathfrak{g}_{-\alpha}$.
3. $\mathfrak{g}_0 = \mathfrak{m} \oplus \mathfrak{a}$, trong đó $\mathfrak{m} = \{U \in \mathfrak{k} : [U, \mathfrak{a}] = 0\}$.
4. Nếu $H \in \mathfrak{a}$ *chính quy*, tức là $\alpha(H) \ne 0$ với mọi $\alpha \in \Phi$, thì các phần tử của $\mathfrak{p}$ giao hoán với $H$ đúng là các phần tử của $\mathfrak{a}$.
:::

::: proof
1\. Đây là định lý phổ cho các ánh xạ đối xứng giao hoán với nhau. Nếu mọi $\alpha(H)$ là $0$ thì $\operatorname{ad} H = 0$ và $H = 0$. Vậy $\Phi$ sinh ra $\mathfrak{a}^*$.

2\. Phần đầu là đồng nhất thức Jacobi. Phần thứ hai đúng vì $\theta H = -H$.

3\. Theo phần 2, $\theta\mathfrak{g}_0 = \mathfrak{g}_0$, nên $\mathfrak{g}_0$ là tổng của các phần của nó trong $\mathfrak{k}$ và trong $\mathfrak{p}$. Phần thứ nhất là $\mathfrak{m}$. Một phần tử của $\mathfrak{p}$ giao hoán với $\mathfrak{a}$ thì nằm trong $\mathfrak{a}$, vì $\mathfrak{a}$ tối đại.

4\. Với $H$ chính quy, hạt nhân của $\operatorname{ad} H$ là $\mathfrak{g}_0$, và $\mathfrak{g}_0 \cap \mathfrak{p} = \mathfrak{a}$.
:::

## Cách chọn $\mathfrak{a}$ {#sec:ncss-choice}

Một ma trận đối xứng có thể được chéo hóa bằng một phép quay. Ta tìm một phép quay như vậy bằng một giá trị cực đại. Phần tử cố định $Z$ trong bổ đề sẽ giúp ta về sau.

::: lemma lem:ncss-maximum (Đưa một không gian đến một không gian khác) {lean="none: chứng minh cần ánh xạ mũ của một nhóm Lie, mà Mathlib không có"}
Cho $\mathfrak{a}$ và $\mathfrak{b}$ là các không gian con abel tối đại của $\mathfrak{p}$, và cho $Z \in \mathfrak{a} \cap \mathfrak{b}$. Có một $k \in K$ với $\operatorname{Ad}(k)Z = Z$ và $\operatorname{Ad}(k)\mathfrak{b} = \mathfrak{a}$.
:::

::: proof
Cho $H \in \mathfrak{a}$ và $B \in \mathfrak{b}$ chính quy. Nhóm $L = \{l \in \operatorname{Ad}(K) : lZ = Z\}$ compact, vì $\operatorname{Ad}(K) = K_1$ compact. Cho $l$ là một điểm mà tại đó $l \mapsto \kappa(lB, H)$ đạt giá trị cực đại trên $L$, và $Y = lB \in \mathfrak{p}$. Với $U \in \mathfrak{k}$ có $[U, Z] = 0$, đạo hàm của $\kappa(e^{t\operatorname{ad} U}Y, H)$ tại $t = 0$ là $\kappa([U, Y], H) = \kappa(U, [Y, H]) = 0$. Bây giờ $[Y, H]$ nằm trong $\mathfrak{k}$. Nó giao hoán với $Z$, vì $Y$ và $H$ giao hoán với $Z$. Vậy ta có thể lấy $U = [Y, H]$, và $U = 0$ vì $\kappa$ xác định âm trên $\mathfrak{k}$. Theo @lem:ncss-root-spaces, $Y \in \mathfrak{a}$. Các phần tử của $\mathfrak{p}$ giao hoán với $Y$ là các phần tử của $l\mathfrak{b}$, nên $\mathfrak{a} \subseteq l\mathfrak{b}$. Vì $\mathfrak{a}$ tối đại, $\mathfrak{a} = l\mathfrak{b}$.
:::

::: theorem thm:ncss-a-conjugate (Các không gian con abel tối đại liên hợp với nhau) {lean="none: chứng minh cần biểu diễn phụ hợp của một nhóm Lie, mà Mathlib không có"}
1. Nếu $\mathfrak{a}$ và $\mathfrak{b}$ là các không gian con abel tối đại của $\mathfrak{p}$ thì $\mathfrak{a} = \operatorname{Ad}(k)\mathfrak{b}$ với một $k \in K$ nào đó.
2. Với mỗi $X \in \mathfrak{p}$ có một $k \in K$ với $\operatorname{Ad}(k)X \in \mathfrak{a}$.
:::

::: proof
Với phần 1, lấy $Z = 0$ trong @lem:ncss-maximum. Với phần 2, chọn một không gian con abel tối đại $\mathfrak{b}$ chứa $X$.
:::

::: definition def:ncss-real-rank (Hạng thực)
**Hạng thực** của $\mathfrak{g}$, và của $G$, là $\dim\mathfrak{a}$.
:::

::: lean def:ncss-real-rank
:::

Nó chỉ phụ thuộc vào $\mathfrak{g}$, theo @thm:ncss-a-conjugate và @thm:ncss-conjugate. Nó là $0$ đúng khi $\mathfrak{p} = 0$, tức là đúng khi $\mathfrak{g}$ compact.

## Một hệ nghiệm {#sec:ncss-root-system}

Dạng $\kappa$ là một tích vô hướng trên $\mathfrak{a}$. Với $\alpha \in \mathfrak{a}^*$, cho $H_\alpha \in \mathfrak{a}$ là vectơ có $\kappa(H, H_\alpha) = \alpha(H)$, và cho $(\alpha, \beta) = \kappa(H_\alpha, H_\beta)$. Phép phản xạ $s_\alpha$ là $s_\alpha(H) = H - \alpha(H)\frac{2H_\alpha}{(\alpha, \alpha)}$ trên $\mathfrak{a}$, và nó tác động trên $\mathfrak{a}^*$ theo cùng một cách. Cho $W$ là nhóm được sinh bởi các $s_\alpha$ với $\alpha \in \Phi$. Cho $N_K(\mathfrak{a})$ là nhóm các $k \in K$ mà $\operatorname{Ad}(k)$ giữ không gian $\mathfrak{a}$, và cho $Z_K(\mathfrak{a})$ là nhóm các $k \in K$ mà $\operatorname{Ad}(k)$ cố định mỗi điểm của $\mathfrak{a}$.

::: theorem thm:ncss-restricted-system (Hệ nghiệm hạn chế) {lean="none: Mathlib có hệ nghiệm, nhưng không có hệ nghiệm hạn chế của một đại số Lie thực nửa đơn"}
Cho $\mathfrak{a} \ne 0$.

1. Với $\alpha, \beta \in \Phi$, số $2(\beta, \alpha)/(\alpha, \alpha)$ là một số nguyên, $s_\alpha\Phi = \Phi$, và $m_{s_\alpha\beta} = m_\beta$. Nếu $c\alpha \in \Phi$ với một số $c$ thì $c \in \{\pm\frac12, \pm1, \pm2\}$.
2. Tập $\Phi_0 = \{\alpha \in \Phi : \frac12\alpha \notin \Phi\}$ là một hệ nghiệm theo nghĩa của @def:rsys-root-system, với cùng nhóm $W$.
3. Tác động trên $\mathfrak{a}$ cho một đẳng cấu $N_K(\mathfrak{a})/Z_K(\mathfrak{a}) \cong W$.
:::

*Kế hoạch:* mỗi nghiệm hạn chế cho một bản sao của $\mathfrak{sl}(2, \mathbb{R})$. Nó chứa một phép quay góc $90^\circ$ tác động trên $\mathfrak{a}$ như $s_\alpha$. Với phần 3, ta dùng một xuyến trong một nhóm compact.

::: proof
*Một bản sao của $\mathfrak{sl}(2, \mathbb{R})$.* Cho $E \in \mathfrak{g}_\alpha$ với $E \ne 0$. Phần tử $[E, \theta E]$ nằm trong $\mathfrak{g}_0$, và $\theta$ đưa nó đến phần tử đối của nó, nên nó nằm trong $\mathfrak{a}$. Với $H \in \mathfrak{a}$ ta có $[\theta E, H] = \alpha(H)\theta E$, nên $\kappa([E, \theta E], H) = \kappa(E, [\theta E, H]) = -\alpha(H)\kappa_\theta(E, E)$. Do đó $[E, \theta E] = -\kappa_\theta(E, E)H_\alpha$. Nhân $E$ với một số sao cho $\kappa_\theta(E, E) = 2/(\alpha, \alpha)$, và cho $F = -\theta E$ và $h = 2H_\alpha/(\alpha, \alpha)$. Khi đó $[E, F] = h$, $[h, E] = 2E$ và $[h, F] = -2F$. Đây là các móc của $\mathfrak{sl}(2, \mathbb{R})$.

*Phần 1.* Trên $\mathfrak{g}_\beta$, ánh xạ $\operatorname{ad} h$ là số $\beta(h) = 2(\beta, \alpha)/(\alpha, \alpha)$. Nó là một số nguyên theo @cor:ssla-integer-eigenvalues, áp dụng cho $\mathfrak{g}_{\mathbb{C}}$. Với $\beta = c\alpha$, các số $2c$ và $2/c$ là số nguyên, nên $|2c|$ là ước của $4$. Cho $k_\alpha = \exp(\frac\pi2(E - F)) = \exp(\frac\pi2(E + \theta E)) \in K$. Nếu $\alpha(H) = 0$ thì $E - F$ giao hoán với $H$, và $\operatorname{Ad}(k_\alpha)H = H$. Vectơ $\operatorname{Ad}(k_\alpha)h$ chỉ phụ thuộc vào các móc này, nên ta có thể tính nó bằng các ma trận. Ở đó $k_\alpha$ trở thành $J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ và $JhJ^{-1} = -h$ với $h = \operatorname{diag}(1, -1)$. Vậy $\operatorname{Ad}(k_\alpha) = s_\alpha$ trên $\mathfrak{a}$. Mỗi $k \in N_K(\mathfrak{a})$ đưa $\mathfrak{g}_\beta$ đến $\mathfrak{g}_{\beta'}$ với $\beta' = \beta \circ \operatorname{Ad}(k)^{-1}$. Với $k = k_\alpha$, điều này cho $s_\alpha\Phi = \Phi$ và các bội bằng nhau.

*Phần 2.* Nếu $\alpha \in \Phi$ không nằm trong $\Phi_0$ thì $\frac12\alpha \in \Phi$, và $\frac14\alpha \notin \Phi$ theo phần 1. Vậy $\frac12\alpha \in \Phi_0$, và nó có cùng phép phản xạ. Do đó $\Phi_0$ sinh ra $\mathfrak{a}^*$ và cho cùng nhóm $W$. Theo phần 1, nó hữu hạn, $s_\alpha$ giữ nó, và các số cần xét là số nguyên. Nếu $\alpha$ và $c\alpha$ nằm trong $\Phi_0$ thì $c = \pm1$.

*Phần 3, ảnh là $W$.* Hạt nhân của tác động của $N_K(\mathfrak{a})$ là $Z_K(\mathfrak{a})$, và ảnh chứa mọi $s_\alpha$. Ta phải chứng minh rằng ảnh $w$ của mỗi $k \in N_K(\mathfrak{a})$ nằm trong $W$. Nó hoán vị $\Phi$, nên nó hoán vị các buồng của $\Phi_0$ trong $\mathfrak{a}$. Nhóm $W$ tác động bắc cầu trên các buồng (@thm:wgrp-regular). Vậy ta có thể nhân $k$ với các phần tử $k_\alpha$ và giả sử rằng $w$ giữ một buồng $\mathfrak{a}^+$. Ta chứng minh rằng khi đó $w = 1$. Tập $\Phi$ hữu hạn và sinh ra $\mathfrak{a}^*$, nên $w$ có cấp hữu hạn $r$. Lấy một điểm $H$ của nón lồi $\mathfrak{a}^+$. Khi đó $H_0 = \sum_{j = 1}^r w^jH$ nằm trong $\mathfrak{a}^+$ và $\operatorname{Ad}(k)H_0 = H_0$.

*Xuyến.* Không gian $\mathfrak{u} = \mathfrak{k} \oplus i\mathfrak{p}$ là một đại số Lie thực trong $\mathfrak{g}_{\mathbb{C}}$, và $\kappa$ xác định âm trên nó. Cho $U$ là thành phần đơn vị của $\operatorname{Aut}(\mathfrak{u})$. Nó là một nhóm con đóng của một nhóm trực giao, nên nó compact, và đại số Lie của nó là $\operatorname{ad}\mathfrak{u}$. Nhóm liên thông $\operatorname{Ad}(K)$ tác động trên $\mathfrak{g}_{\mathbb{C}}$ và giữ $\mathfrak{u}$, nên nó tác động trên $\mathfrak{u}$ bởi các phần tử của $U$. Bao đóng $S$ của nhóm $\{e^{t\operatorname{ad} iH_0}\}$ trong $U$ là một xuyến, và $\operatorname{Ad}(k)$ giao hoán với nó. Theo @thm:mtor-centralizer, tâm hóa tử $Z_U(S)$ liên thông. Đại số Lie của nó là $\operatorname{ad}$ của không gian mọi $X \in \mathfrak{u}$ có $[H_0, X] = 0$. Vì $H_0$ chính quy, không gian này là $\mathfrak{m} \oplus i\mathfrak{a}$, và nó giao hoán với $\mathfrak{a}$. Vậy mỗi phần tử của $Z_U(S)$ cố định mỗi điểm của $i\mathfrak{a}$. Nói riêng, $w = 1$.
:::

::: corollary cor:ncss-orbits (Các quỹ đạo trong $\mathfrak{a}$) {lean="none: phát biểu dùng biểu diễn phụ hợp của một nhóm Lie, mà Mathlib không có"}
Nếu $H, H' \in \mathfrak{a}$ và $H' = \operatorname{Ad}(k)H$ với $k \in K$ thì $H' = wH$ với một $w \in W$ nào đó.
:::

::: proof
Dùng @lem:ncss-maximum với $\mathfrak{b} = \operatorname{Ad}(k)\mathfrak{a}$ và $Z = H'$. Nó cho một $l \in K$ với $\operatorname{Ad}(l)H' = H'$ và $\operatorname{Ad}(lk)\mathfrak{a} = \mathfrak{a}$. Vậy $lk \in N_K(\mathfrak{a})$, và nó đưa $H$ đến $H'$.
:::

::: example ex:ncss-su21 (Một hệ không thu gọn)
Cho $SU(2, 1)$ là nhóm các ma trận có định thức $1$ bảo toàn dạng $|z_1|^2 + |z_2|^2 - |z_3|^2$. Đại số Lie của nó có số chiều $8$, và $\theta X = -X^*$. Không gian $\mathfrak{a}$ được sinh bởi $H = E_{13} + E_{31}$. Các nghiệm hạn chế là $\pm\lambda$ và $\pm2\lambda$ với $\lambda(H) = 1$. Các bội là $m_\lambda = 2$ và $m_{2\lambda} = 1$, và $\mathfrak{m}$ là đường thẳng gồm các ma trận $i\operatorname{diag}(s, -2s, s)$. Phép đếm là $8 = 1 + 1 + 2(2 + 1)$. Các vectơ nghiệm có trong @exr:ncss-roots-su21. Hạng thực là $1$, và $W = \{1, -1\}$.
:::

::: example ex:ncss-lorentz (Các nhóm Lorentz)
Cho $SO(1, n)_0$ là thành phần đơn vị của nhóm của dạng $x_0^2 - x_1^2 - \dots - x_n^2$, với $n \ge 2$ (@ex:gsub-lorentz). Ở đây $\mathfrak{p}$ gồm các ma trận $\begin{pmatrix} 0 & v^T \\ v & 0 \end{pmatrix}$ với $v \in \mathbb{R}^n$. Hai ma trận như vậy chỉ giao hoán khi các vectơ của chúng song song, nên hạng thực là $1$. Các phép quay trong $K = SO(n)$ tác động bắc cầu trên các đường thẳng $\mathfrak{a}$. Có một nghiệm hạn chế dương, với bội $n - 1$. Với $SO(1, 3)_0$, phép đếm là $6 = 1 + 1 + 2 \cdot 2$, và $\mathfrak{m}$ ứng với các phép quay quanh hướng của phép tăng tốc.
:::

Từ đây trở đi, ta chọn một buồng $\mathfrak{a}^+$ trong $\mathfrak{a}$ (@fig:ncss-restricted). Cho $\Phi^+$ là tập các nghiệm dương trên buồng này, và cho $\{\alpha_1, \dots, \alpha_r\}$ là cơ sở của $\Phi_0$ ứng với buồng này. Khi đó $\overline{\mathfrak{a}^+} = \{H : \alpha_i(H) \ge 0 \text{ với mọi } i\}$. Cho $\mathfrak{n} = \bigoplus_{\alpha \in \Phi^+} \mathfrak{g}_\alpha$ và $\rho = \frac12\sum_{\alpha \in \Phi^+} m_\alpha\alpha$. Vậy $2\rho(H)$ là vết của $\operatorname{ad} H$ trên $\mathfrak{n}$. Nếu $\mathfrak{a} = 0$ thì $\Phi$ rỗng, $W = 1$, $\mathfrak{n} = 0$ và $\mathfrak{a}^+ = \{0\}$.

::: figure fig:ncss-restricted {fig=g12-ncss-restricted width=1.0}
Các nghiệm hạn chế của $SL(3, \mathbb{R})$, $SU(2, 1)$ và $SU(3, 2)$, mỗi nghiệm cùng với bội của nó. Một buồng $\mathfrak{a}^+$ được tô đậm. Ở hình giữa, nó là một nửa đường thẳng.
:::

::: check chk:ncss-restricted
1. Tìm $\mathfrak{a}$, $W$ và $\rho$ của $SL(2, \mathbb{R})$ và của $SL(3, \mathbb{R})$.
2. Có một đại số Lie nào có hạng thực $1$ với $m_\alpha = 5$ và $2\alpha \notin \Phi$ không?
:::
