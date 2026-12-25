---
title: "Độ đo Haar"
source: content/G12-lie-groups/11-noncompact-groups/06-ncss-haar.md
source_hash: "6e7ac846"
translator: agent
reviewed_by: ""
---

Nhóm $G$ đơn modula (@prop:lhaa-unimodular), nên nó có một độ đo Haar, sai khác một thừa số dương, và độ đo này bất biến trái và phải. Ba nhóm $K$, $A$ và $N$ có các độ đo Haar của riêng chúng. Ta cần mật độ nối chúng với $\mu_G$.

Cho $dk$ là một độ đo Haar trái của $K$. Cho $da$ và $dH$ là độ đo Lebesgue của $\mathfrak{a}$, được chuyển sang $A$ bằng $\exp$. Cho $dn$ là một độ đo Haar của nhóm lũy linh $N$, nhóm này cũng đơn modula.

::: theorem thm:ncss-haar (Độ đo Haar theo các thừa số) {lean="none: chứng minh cần phân tích Iwasawa, mà thư viện này chưa phát biểu"}
1. Một độ đo Haar của $G$ được cho bởi
$$ \int_G f \, d\mu_G = \int_K \int_A \int_N f(kan) \, e^{2\rho(\log a)} \, dn \, da \, dk $$ {#eq:ncss-haar-kan}
với mọi hàm Borel $f \ge 0$ và với mọi $f$ khả tích.
2. Cho $Z(G)$ hữu hạn. Có một hằng số $c > 0$ với
$$ \int_G f \, d\mu_G = c\int_K \int_{\mathfrak{a}^+} \int_K f(k_1\exp(H)k_2) \prod_{\alpha \in \Phi^+} \sinh(\alpha(H))^{m_\alpha} \, dk_1 \, dH \, dk_2 . $$ {#eq:ncss-haar-kak}
:::

Với $SL(n, \mathbb{R})$, hàm $e^{2\rho(\log a)}$ là tích của các số $a_i/a_j$ với $i < j$. Đây là mật độ của @eq:mahl-kan, ở đó nó được gọi là $\rho(a)$.

::: proof
*Phần 1.* Cho $\omega$ là một dạng bất biến trái có bậc cao nhất trên $G$. Theo @eq:lhaa-velocities, mật độ của $|\omega|$ trong các tọa độ nào đó là định thức của các vận tốc trái. Theo @eq:ncss-moved, các vận tốc trái tại $kan$ là $\operatorname{Ad}(an)^{-1}(U + H + \operatorname{Ad}(a)X)$, trong đó $U$ và $H$ là các vận tốc trái trong $K$ và $A$, còn $X$ là một vận tốc phải trong $N$. Vì $G$ đơn modula, $|\det\operatorname{Ad}(an)^{-1}| = 1$ (@prop:lhaa-modular). Ánh xạ $(U, H, X) \mapsto U + H + \operatorname{Ad}(a)X$ có định thức bằng một hằng số nhân với định thức của $\operatorname{Ad}(a) = e^{\operatorname{ad}\log a}$ trên $\mathfrak{n}$. Định thức này là $e^{2\rho(\log a)}$. Ánh xạ $(k, a, n) \mapsto kan$ là một vi phôi, nên không mất tập nào.

*Phần 2, ánh xạ.* Bây giờ $K$ compact. Cho $M = Z_K(\mathfrak{a})$, một nhóm con đóng có đại số Lie $\mathfrak{m}$. Xét ánh xạ $F \colon K/M \times \mathfrak{a}^+ \times K \to G$ với $F(k_1M, H, k) = k_1\exp(H)k_1^{-1}k$. Cho $g = F(k_1M, H, k)$. Theo phân tích Cartan, $g$ xác định $\operatorname{Ad}(k_1)H$ và $k$, và theo @cor:ncss-kak nó xác định $H$. Nếu $\operatorname{Ad}(k_1')H = \operatorname{Ad}(k_1)H$ thì $l = k_1^{-1}k_1'$ cố định $H$. Vì $H$ chính quy, $\operatorname{Ad}(l)$ giữ tập $\mathfrak{a}$ gồm các phần tử của $\mathfrak{p}$ giao hoán với $H$. Vậy nó tác động trên $\mathfrak{a}$ bởi một phần tử của $W$ cố định một điểm của một buồng. Phần tử này là $1$, và $l \in M$. Do đó $F$ là đơn ánh.

*Vi phân.* Không gian $\mathfrak{k}$ là tổng của $\mathfrak{m}$ và của các vectơ $U = E + \theta E$ với $E \in \mathfrak{n}$. Vậy $K/M$ có số chiều của $\mathfrak{n}$, và $F$ đi giữa các đa tạp có cùng số chiều. Cho các thừa số chuyển động dọc theo $k_1\exp(sU)$, $H + sH'$ và $\exp(sV)k$ với $V \in \mathfrak{k}$. Như trong @eq:ncss-moved, đạo hàm của $F$, sai khác các phép tịnh tiến, là $\operatorname{Ad}(\exp(-H))U - U + H' + \operatorname{Ad}(k_1^{-1})V$. Với $E \in \mathfrak{g}_\alpha$ ta có $\operatorname{Ad}(\exp(-H))E = e^{-\alpha(H)}E$ và $\operatorname{Ad}(\exp(-H))\theta E = e^{\alpha(H)}\theta E$. Vậy
$$ \operatorname{Ad}(\exp(-H))(E + \theta E) = \cosh\alpha(H)\,(E + \theta E) - \sinh\alpha(H)\,(E - \theta E) . $$ {#eq:ncss-hyperbolic}
Phần trong $\mathfrak{p}$ là $-\sinh\alpha(H)(E - \theta E) + H'$, và $V$ chỉ cho một phần trong $\mathfrak{k}$. Vậy định thức là một hằng số nhân với $\prod_{\alpha \in \Phi^+}\sinh(\alpha(H))^{m_\alpha}$, sai khác dấu. Nó khác $0$ trên $\mathfrak{a}^+$, và $F$ là một vi phôi lên một tập mở.

*Phần còn lại có độ đo $0$.* Theo @cor:ncss-kak, một điểm nằm ngoài ảnh là $k_1\exp(H)k_1^{-1}k$ trong đó $\alpha(H) = 0$ với một $\alpha \in \Phi^+$ nào đó. Các điểm này nằm trong các ảnh của hữu hạn đa tạp $K/M \times \ker\alpha \times K$, có số chiều $\dim G - 1$. Chúng có độ đo $0$ (@prop:pou-mini-sard).

*Công thức.* Vậy $\int_G f \, d\mu_G$ là tích phân của $f \circ F$ với mật độ này trên $K/M \times \mathfrak{a}^+ \times K$. Hàm dưới dấu tích phân là một hàm của $k_1M$, và $M$ compact, nên theo @eq:lhaa-weil ta có thể lấy tích phân theo $k_1 \in K$, sai khác một thừa số. Với $k_1$ cố định, đặt $k = k_1k_2$. Điều này cho @eq:ncss-haar-kak.
:::

::: remark rem:ncss-other-orders (Các thứ tự khác)
Với $n' = ana^{-1}$ ta có $dn' = e^{2\rho(\log a)} \, dn$, nên với $g = kna$ mật độ là $1$. Nhóm $K$ đơn modula, vì $\operatorname{Ad}(K)$ compact. Vậy $g \mapsto g^{-1}$ bảo toàn $\mu_G$ và các độ đo $dk$, $da$ và $dn$. Nó đưa $kan$ đến $n^{-1}a^{-1}k^{-1}$, nên với $g = nak$ mật độ là $e^{-2\rho(\log a)}$.
:::

::: example ex:ncss-ball (Các quả cầu trong $SL(2, \mathbb{R})$)
Ở đây $\log a = \operatorname{diag}(t, -t)$, nghiệm dương duy nhất là $\alpha(\log a) = 2t$, và $2\rho = \alpha$. Vậy $d\mu_G = e^{2t} \, dk \, dt \, dx$, sai khác một thừa số. Ta lấy thừa số như trong @eq:mahl-hyperbolic: $K$ có khối lượng $1$, và $d\mu_G = dk\,\frac{dx\,dy}{y^2}$ với $y = e^{-2t}$.

Cho $\lVert g \rVert$ là giá trị lớn nhất của $|gv|$ với $|v| = 1$, và cho $B_r = \{g : \log\lVert g \rVert \le r\}$. Nếu $g = k_1\exp(H)k_2$ với $H = \operatorname{diag}(t, -t)$ và $t \ge 0$ thì $\lVert g \rVert = e^t$. Theo phần 2, thể tích của $B_r$ là một hằng số nhân với $\int_0^r\sinh(2t) \, dt = \sinh^2r$. Tập $B_r$ gồm các $g$ chuyển $i$ đi một khoảng cách không lớn hơn $2r$. Vì $g^{-1}(i) = -x + iy$, thể tích của nó là diện tích của đĩa hyperbolic có bán kính $2r$. Vậy
$$ \mu_G(B_r) = 2\pi(\cosh 2r - 1) = 4\pi\sinh^2r . $$ {#eq:ncss-ball}
Với $r = 1, 2, 3$, số này là $17.36$, $165.30$ và $1261.13$. Với $r$ lớn, nó tăng như $\pi e^{2r}$ (@fig:ncss-volume).
:::

::: figure fig:ncss-volume {fig=g12-ncss-volume width=0.72}
Thể tích của quả cầu $B_r$ trong $SL(2, \mathbb{R})$, với thang lôgarit. Đường nét đứt là $\pi e^{2r}$. Đường cong nét chấm là thể tích $\frac43\pi r^3$ của một quả cầu trong $\mathbb{R}^3$.
:::

Với một nhóm tổng quát có tâm hữu hạn, mật độ có dáng điệu như $e^{2\rho(H)}$ ở xa các tường của buồng. Vậy dạng $\rho$ cho tốc độ tăng trưởng.

::: check chk:ncss-haar
1. Tìm $2\rho$ và cả hai mật độ của $SL(2, \mathbb{C})$.
2. @eq:ncss-haar-kak nói gì với một nhóm compact $G$?
3. Vì sao phần 2 cần tâm hữu hạn?
:::
