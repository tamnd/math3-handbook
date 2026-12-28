---
title: "Các không gian thuần nhất"
source: content/G16-symplectic-geometry/05-moment-maps/06-momt-homogeneous.md
source_hash: "c3f0c560"
translator: agent
reviewed_by: ""
---

Một quỹ đạo đối phụ hợp là một đa tạp symplectic mà trên đó một nhóm tác động bắc cầu, với một ánh xạ mômen đẳng biến. Mục này chứng tỏ rằng không có ví dụ nào khác, sai khác một phép toán. Phép toán đó là một phép phủ, và một ví dụ cho thấy rằng ta cần đến nó.

::: theorem thm:momt-homogeneous (Các không gian Hamilton thuần nhất) {lean="none: Mathlib has no moment maps"}
Cho $G$ tác động bắc cầu và symplectic lên một đa tạp symplectic khác rỗng $(M, \omega)$ với một ánh xạ mômen đẳng biến $\mu$.

1. Ảnh của $\mu$ là một quỹ đạo đối phụ hợp $\mathcal{O}$, ánh xạ $\mu \colon M \to \mathcal{O}$ là một ánh xạ phủ trơn, và $\mu^*\omega_{\mathcal{O}} = \omega$.
2. Nếu $M$ liên thông và $\mathcal{O}$ đơn liên, thì $\mu$ là một vi phôi symplectic từ $M$ đến $\mathcal{O}$.
:::

::: proof
Cho $x \in M$ và $\eta = \mu(x)$. Vì $\mu(g \cdot x) = g \cdot \eta$, ảnh là quỹ đạo $\mathcal{O}$ của $\eta$. Ánh xạ quỹ đạo $\pi_x \colon G \to M$ là một phép ngập (@thm:lgp-homogeneous, với phác thảo chứng minh trong G4), và $\mu \circ \pi_x$ là ánh xạ quỹ đạo $\pi_\eta \colon G \to \mathcal{O}$ của @lem:momt-orbit. Vậy $\mu \colon M \to \mathcal{O}$ trơn theo @cor:sie-characteristic. Nó đưa $\xi_M(x)$ đến $\xi \cdot \eta$, và theo @prop:momt-poisson-map và @eq:momt-kks
$$ \omega(\xi_M, \zeta_M) = \langle\mu, [\xi, \zeta]\rangle = \omega_{\mathcal{O}}(\xi \cdot \mu, \zeta \cdot \mu) . $$
Các trường $\xi_M$ sinh ra mỗi không gian tiếp xúc, vì $G$ tác động bắc cầu. Vậy $\mu^*\omega_{\mathcal{O}} = \omega$. Nếu $d\mu(\xi_M) = 0$ tại $x$, thì $\omega(\xi_M(x), \cdot) = 0$ và $\xi_M(x) = 0$. Vậy $d\mu_x$ là song ánh.

*Phép phủ.* Các nhóm con ổn định thỏa mãn $G_x \subseteq G_\eta$. Chúng có cùng đại số Lie, vì $\xi_M(x) = 0$ khi và chỉ khi $\xi \cdot \eta = 0$. Vậy $G_x$ mở trong $G_\eta$, và tập $F = G_\eta/G_x$ là rời rạc. Cho $\sigma \colon U \to G$ là một lát cắt địa phương trơn của $\pi_\eta$ trên một tập mở liên thông $U \subseteq \mathcal{O}$ (@thm:sie-submersion-sections). Ánh xạ
$$ U \times F \to \mu^{-1}(U) , \qquad (u, hG_x) \mapsto \sigma(u)h \cdot x , $$
trơn, và hợp của nó với $\mu$ là phép chiếu lên $U$. Nó là một song ánh: nếu $\mu(y) = u$, thì $\sigma(u)^{-1} \cdot y$ nằm trong $\mu^{-1}(\eta) = G_\eta \cdot x$. Đạo hàm của nó là song ánh, vì $d\mu$ là song ánh. Vậy nó là một vi phôi, và $U$ được phủ đều.

Với phần 2, cho $M$ liên thông. Một không gian phủ liên thông của một đa tạp đơn liên có một lá: theo @cor:covr-simply-connected-lift, ánh xạ đồng nhất của $\mathcal{O}$ có một phép nâng $s \colon \mathcal{O} \to M$ với $s(\eta) = x$. Khi đó $s \circ \mu = \mathrm{id}_M$, vì cả hai vế là phép nâng của $\mu$ và trùng nhau tại $x$ (@prop:covr-unique-lift).
:::

Ta đã không giả sử rằng $G$ liên thông. Nếu nó không liên thông, thì quỹ đạo $\mathcal{O}$ có thể có nhiều thành phần, và mỗi thành phần đều được phủ.

::: example ex:momt-so3-homogeneous (Các không gian thuần nhất của nhóm quay)
Cho $SO(3)$ tác động bắc cầu và symplectic lên một đa tạp symplectic liên thông $M$ có số chiều dương. Nhóm này compact và $\mathfrak{so}(3) = [\mathfrak{so}(3), \mathfrak{so}(3)]$. Vậy có một ánh xạ mômen đẳng biến, theo @prop:momt-existence và @thm:momt-equivariant. Các quỹ đạo trong $\mathfrak{so}(3)^*$ là một điểm và các mặt cầu, và tất cả đều đơn liên. Vậy $M$ là một mặt cầu có diện tích $4\pi r$ như trong @ex:momt-so3, và $r$ là tham số duy nhất.
:::

## Các phép dời hình của mặt phẳng

Cho $E$ là nhóm các phép dời hình $x \mapsto R_\alpha x + b$ của mặt phẳng giữ nguyên hướng, trong đó $R_\alpha$ là phép quay một góc $\alpha$. Ta viết $(\alpha, b)$ cho phép dời hình này, và $v \times w = v_1w_2 - v_2w_1$ cho các vectơ trong mặt phẳng. Một phần tử $(w, c)$ của đại số Lie là trường $x \mapsto w(-x_2, x_1) + c$. Một phần tử của không gian đối ngẫu là một cặp $(m, p) \in \mathbb{R} \times \mathbb{R}^2$ với phép ghép cặp $mw + p \cdot c$.

::: example ex:momt-plane-motions (Các quỹ đạo của các phép dời hình của mặt phẳng)
Tác động được nâng lên $T^*\mathbb{R}^2$ có ánh xạ mômen $(q, p) \mapsto (q \times p, p)$ theo @eq:momt-lifted. Nó đẳng biến, và $(\alpha, b)$ đưa $(q, p)$ đến $(R_\alpha q + b, R_\alpha p)$. Từ đó ta đọc ra tác động đối phụ hợp, trước hết với $p \ne 0$ rồi với mọi $p$ vì nó tuyến tính:
$$ (\alpha, b) \cdot (m, p) = (m + b \times R_\alpha p,\; R_\alpha p) . $$ {#eq:momt-plane-motions}
Mỗi điểm $(m, 0)$ là một quỹ đạo. Với $\rho > 0$, các điểm với $\lvert p\rvert = \rho$ lập thành một quỹ đạo $Z_\rho$, một mặt trụ. Trên đó cho $p = \rho(\cos\varphi, \sin\varphi)$. Các hàm $m$ và $c \cdot p$ là các hàm Hamilton của phép quay và của phép tịnh tiến theo $c$. Các trường của chúng là $\partial_\varphi$ và $(c \times p)\,\partial_m$. $2$-dạng duy nhất có các tính chất này là
$$ \omega = d\varphi \wedge dm . $$ {#eq:momt-cylinder}
Vậy $Z_\rho$ là phân thớ đối tiếp xúc $T^*S^1$ với vị trí $\varphi$ và động lượng $m$.
:::

Một điểm của $Z_\rho$ là một đường thẳng có hướng trong mặt phẳng. Hướng của nó là $\frac{p}{\rho}$, và nó gồm các điểm $q$ với $q \times p = m$. Với một cách chọn dấu, khoảng cách có dấu từ gốc tọa độ đến đường thẳng là $\delta = \frac{m}{\rho}$, và $\omega = \rho\,d\varphi \wedge d\delta$. Vậy bán kính $\rho$ xuất hiện như một hệ số khi ta đo độ dài.

::: example ex:momt-plane-cover (Mặt phẳng phủ mặt trụ)
Cho $\tilde{E}$ là nhóm các cặp $(\alpha, b)$ với $\alpha \in \mathbb{R}$ và cùng phép nhân như trong $E$, tức là không đồng nhất $\alpha$ với $\alpha + 2\pi$. Nó phủ $E$, và nó có cùng đại số Lie. Cho $u(\varphi) = (\cos\varphi, \sin\varphi)$. Nhóm $\tilde{E}$ tác động lên $\mathbb{R}^2$ với dạng $d\varphi \wedge dm$ bởi
$$ (\alpha, b) \cdot (\varphi, m) = \bigl( \varphi + \alpha,\; m + \rho\,b \times u(\varphi + \alpha) \bigr) . $$ {#eq:momt-plane-cover}
Tác động này là bắc cầu. Ánh xạ mômen $(\varphi, m) \mapsto (m, \rho u(\varphi))$ đẳng biến, và nó là phép phủ $\mathbb{R}^2 \to Z_\rho$. Nó không đơn ánh, vì $\varphi$ và $\varphi + 2\pi$ có cùng ảnh. Nếu ta đồng nhất $\varphi$ với $\varphi + 2\pi k$ với một số nguyên $k \ge 1$, thì ta được một phép phủ có $k$ lá.
:::

Vậy mặt phẳng với tác động này không phải là một quỹ đạo đối phụ hợp, nhưng nó phủ một quỹ đạo như thế. Phần 2 của @thm:momt-homogeneous không áp dụng được, vì mặt trụ không đơn liên.

::: check chk:momt-homogeneous
1. Trong @thm:momt-homogeneous cho $M$ compact. Vì sao số lá của $\mu$ là hữu hạn?
2. Chứng minh dùng tính đẳng biến của $\mu$ ở đâu?
:::
