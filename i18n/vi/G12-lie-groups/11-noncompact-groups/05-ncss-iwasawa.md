---
title: "Phân tích Iwasawa"
source: content/G12-lie-groups/11-noncompact-groups/05-ncss-iwasawa.md
source_hash: "cd0ebdd6"
translator: agent
reviewed_by: ""
---

Quá trình Gram-Schmidt viết một ma trận của $SL(n, \mathbb{R})$ thành $kan$ với $k$ trực giao, $a$ đường chéo và dương, và $n$ tam giác trên có các số $1$ trên đường chéo (@lem:mahl-kan). Ba nhóm này có ý nghĩa trong mỗi $G$. Ta giữ cách chọn $\theta$, $\mathfrak{a}$ và $\mathfrak{a}^+$ của Mục 11.4, và cho $A = \exp\mathfrak{a}$ và $N = \exp\mathfrak{n}$.

::: lemma lem:ncss-triangular (Một cơ sở thích hợp) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Có một cơ sở của $\mathfrak{g}$, trực chuẩn đối với $\kappa_\theta$, mà trong đó $\operatorname{ad} U$ phản đối xứng với $U \in \mathfrak{k}$, $\operatorname{ad} H$ là đường chéo với $H \in \mathfrak{a}$, và $\operatorname{ad} X$ là tam giác trên ngặt với $X \in \mathfrak{n}$.
:::

::: proof
Cố định $H_0 \in \mathfrak{a}^+$. Lấy các cơ sở trực chuẩn của các không gian $\mathfrak{g}_\beta$ với $\beta \in \Phi \cup \{0\}$, và xếp thứ tự mọi vectơ sao cho các số $\beta(H_0)$ không tăng. Nếu $X \in \mathfrak{g}_\alpha$ với $\alpha \in \Phi^+$ thì $\operatorname{ad} X$ đưa $\mathfrak{g}_\beta$ vào $\mathfrak{g}_{\alpha + \beta}$, và $(\alpha + \beta)(H_0) > \beta(H_0)$. Vậy $\operatorname{ad} X$ đưa mỗi vectơ của cơ sở đến một tổ hợp của các vectơ đứng trước. Phần còn lại là @lem:ncss-brackets.
:::

::: theorem thm:ncss-iwasawa (Phân tích Iwasawa) {lean="none: chứng minh cần ánh xạ mũ của một nhóm Lie, mà Mathlib không có"}
Cho $G$ là một nhóm Lie liên thông có đại số Lie nửa đơn $\mathfrak{g} \ne 0$.

1. $\mathfrak{g} = \mathfrak{k} \oplus \mathfrak{a} \oplus \mathfrak{n}$.
2. $A$, $N$ và $AN$ là các nhóm con đóng và đơn liên, và $aNa^{-1} = N$ với $a \in A$. Các ánh xạ $\exp \colon \mathfrak{a} \to A$ và $\exp \colon \mathfrak{n} \to N$ là các vi phôi.
3. Ánh xạ $K \times A \times N \to G$, $(k, a, n) \mapsto kan$, là một vi phôi.
:::

Phần 3 là **phân tích Iwasawa** của $G$. Với $g = kan$, ta viết $\log a$ cho phần tử $H \in \mathfrak{a}$ có $\exp H = a$.

::: proof
Ta dùng cơ sở của @lem:ncss-triangular.

*Phần 1.* Với $\alpha \in \Phi^+$ và $X \in \mathfrak{g}_{-\alpha}$ ta có $X = (X + \theta X) - \theta X \in \mathfrak{k} + \mathfrak{n}$. Vì $\mathfrak{g}_0 = \mathfrak{m} \oplus \mathfrak{a}$, ba không gian này sinh ra $\mathfrak{g}$. Cho $U + H + X = 0$ với $U \in \mathfrak{k}$, $H \in \mathfrak{a}$, $X \in \mathfrak{n}$. Khi đó $\operatorname{ad} U = -\operatorname{ad} H - \operatorname{ad} X$ vừa phản đối xứng vừa là tam giác trên, nên nó là $0$. Đường chéo của phần còn lại là $\operatorname{ad} H = 0$. Vậy $U = H = X = 0$, vì $\operatorname{ad}$ là đơn ánh.

*Phần 2, nhóm $N$.* Đại số Lie $\mathfrak{n}$ lũy linh, vì một tích của nhiều ma trận tam giác ngặt là $0$. Theo @prop:gexp-nilpotent, $\exp\mathfrak{n}$ là nhóm con Lie liên thông có đại số Lie $\mathfrak{n}$, và $\exp \colon \mathfrak{n} \to N$ là một vi phôi địa phương. Ma trận $\operatorname{Ad}(\exp X) = e^{\operatorname{ad} X}$ xác định $\operatorname{ad} X$, nhờ chuỗi hữu hạn của lôgarit, và do đó nó xác định $X$. Do đó $\exp$ là đơn ánh trên $\mathfrak{n}$. Cho $\exp X_i \to g$ trong $G$. Khi đó các ma trận $\operatorname{ad} X_i = \log\operatorname{Ad}(\exp X_i)$ hội tụ, nên $X_i \to X \in \mathfrak{n}$ và $g = \exp X$. Vậy $N$ đóng, và $\exp \colon \mathfrak{n} \to N$ là một vi phôi.

*Các nhóm $A$ và $AN$.* Cùng lập luận đó dùng được cho $A$, với lôgarit của các ma trận đường chéo dương. Một giới hạn khả nghịch của các ma trận như vậy cũng dương. Từ $\operatorname{Ad}(a)\mathfrak{n} = \mathfrak{n}$ ta được $aNa^{-1} = N$, nên $AN$ là một nhóm. Cho $a_in_i \to g$. Phần đường chéo của $\operatorname{Ad}(a_in_i)$ là $\operatorname{Ad}(a_i)$. Nó hội tụ đến đường chéo của $\operatorname{Ad}(g)$, ma trận này là tam giác trên và khả nghịch. Vậy $\log a_i$ hội tụ, $a_i \to a \in A$ và $n_i \to a^{-1}g \in N$. Do đó $AN$ đóng, và $A \times N \to AN$ là một phép đồng phôi. Vậy cả ba nhóm đều đồng phôi với các không gian vectơ.

*Phần 3, tính đơn ánh.* Cho $g \in K \cap AN$. Khi đó $\operatorname{Ad}(g)$ trực giao và là tam giác trên có đường chéo dương, nên nó là $1$. Với $g = an$, điều này cho $\operatorname{Ad}(a) = 1$, $a = e$, và khi đó $n = e$. Vậy $K \cap AN = \{e\}$. Nếu $kan = k'a'n'$ thì $k = k'$ và $an = a'n'$, và cả $a = a'$ và $n = n'$.

*Vi phân.* Lấy $U \in \mathfrak{k}$, $H \in \mathfrak{a}$, $X \in \mathfrak{n}$ và cho ba thừa số chuyển động dọc theo $k\exp(sU)$, $a\exp(sH)$ và $\exp(sX)n$. Tích là
$$ k \cdot \exp(sU)\exp(sH)\exp(s\operatorname{Ad}(a)X) \cdot an . $$ {#eq:ncss-moved}
Đạo hàm của nó tại $s = 0$ là ảnh của $U + H + \operatorname{Ad}(a)X$ dưới một phép tịnh tiến trái và một phép tịnh tiến phải. Theo phần 1, vectơ này bằng $0$ chỉ khi $U = H = X = 0$. Vậy ánh xạ là một vi phôi địa phương, và ảnh của nó mở.

*Tính toàn ánh.* Cho $k_ia_in_i \to g$. Nhóm $\operatorname{Ad}(K)$ compact, nên sau khi chọn một dãy con, $\operatorname{Ad}(k_i) \to \operatorname{Ad}(k)$ với $k \in K$. Khi đó $\operatorname{Ad}(a_in_i)$ hội tụ. Như trên, $a_i \to a \in A$ và $n_i \to n \in N$. Vậy $k_i = g_i(a_in_i)^{-1}$ với $g_i = k_ia_in_i$ cũng hội tụ, và giới hạn của nó nằm trong nhóm đóng $K$. Do đó $g \in KAN$. Ảnh vừa mở vừa đóng, và $G$ liên thông.
:::

Vậy $AN$ tác động trên $G/K$ một cách bắc cầu đơn: với mỗi điểm có đúng một phần tử đưa $eK$ đến điểm đó. Với $SL(2, \mathbb{R})$, không gian $G/K$ là nửa mặt phẳng, và
$$ \begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix} \operatorname{diag}(\sqrt y, 1/\sqrt y) \cdot i = x + iy . $$ {#eq:ncss-half-plane}
Các quỹ đạo của ba nhóm có trong @fig:ncss-iwasawa.

::: figure fig:ncss-iwasawa {fig=g12-ncss-iwasawa width=1.0}
Các quỹ đạo của $K$, $A$ và $N$ trong nửa mặt phẳng trên. $K$ xoay quanh $i$. $A$ chuyển động dọc theo các nửa đường thẳng từ $0$, và $N$ dọc theo các đường nằm ngang.
:::

::: pitfall pit:ncss-orders (Thứ tự của các thừa số)
Nghịch đảo của $kan$ là $n^{-1}a^{-1}k^{-1}$, nên cũng có $G = NAK$, với các thừa số khác. Với $g = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, thừa số đường chéo là $\operatorname{diag}(2.2361, 0.4472)$ trong $kan$ và $\operatorname{diag}(0.7071, 1.4142)$ trong $nak$. Thừa số thứ hai suy ra từ $g(i) = \frac{3 + i}{2}$ và @eq:ncss-half-plane. Chương này dùng $kan$. Các sách không giống nhau ở điểm này.
:::

::: corollary cor:ncss-kak (Phân tích $K\overline{A^+}K$) {lean="none: chứng minh cần phân tích Cartan của một nhóm, mà thư viện này chưa phát biểu"}
Mỗi $g \in G$ là $k_1\exp(H)k_2$ với $k_1, k_2 \in K$ và $H \in \overline{\mathfrak{a}^+}$. Phần tử $H$ là duy nhất.
:::

Ta viết $\overline{A^+} = \exp\overline{\mathfrak{a}^+}$. Với $SL(n, \mathbb{R})$, các phần tử của $\exp H$ là các giá trị kỳ dị của $g$ theo thứ tự giảm dần (@cor:spec-svd).

::: proof
Cho $g = k\exp X$ với $X \in \mathfrak{p}$. Theo @thm:ncss-a-conjugate, $X = \operatorname{Ad}(k')H$ với $H \in \mathfrak{a}$. Quỹ đạo $WH$ gặp $\overline{\mathfrak{a}^+}$ (@prop:wgrp-fundamental-domain). Vì $W$ là ảnh của $N_K(\mathfrak{a})$, ta có thể thay đổi $k'$ sao cho $H \in \overline{\mathfrak{a}^+}$. Khi đó $g = kk'\exp(H)k'^{-1}$.

Cho $g = k_1\exp(H)k_2$. Với $\Theta$ của @thm:ncss-cartan, ta được $\Theta(g)^{-1}g = k_2^{-1}\exp(2H)k_2 = \exp(2\operatorname{Ad}(k_2^{-1})H)$. Vậy $g$ xác định $\operatorname{Ad}(k_2^{-1})H \in \mathfrak{p}$. Nếu $H'$ là một cách chọn khác thì $H$ và $H'$ liên hợp với nhau dưới $\operatorname{Ad}(K)$, nên chúng nằm trong một quỹ đạo của $W$ (@cor:ncss-orbits). Quỹ đạo này chỉ có một điểm trong $\overline{\mathfrak{a}^+}$.
:::

Các thừa số bên ngoài không duy nhất. Nếu $m \in K$ giao hoán với $\exp H$ thì $k_1m$ và $m^{-1}k_2$ cũng dùng được. Trong đĩa hyperbolic, đây là các tọa độ cực: $k_1$ là hướng và $H$ là khoảng cách từ tâm (@fig:ncss-kak). Tại tâm không có hướng nào.

::: figure fig:ncss-kak {fig=g12-ncss-kak width=0.6}
Các tọa độ cực trong đĩa hyperbolic. Điểm $k\exp(H) \cdot 0$ với $H = \operatorname{diag}(t, -t)$ cách tâm một khoảng $2t$. Các đường tròn ứng với $t = 0.25, 0.5, 0.75, \dots$.
:::

::: check chk:ncss-iwasawa
1. Định lý cho ba nhóm nào với $SL(n, \mathbb{C})$, và ba nhóm nào với một nhóm compact?
2. Viết $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ thành $kan$.
:::
