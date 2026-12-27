---
title: "Định nghĩa và sự tồn tại"
source: content/G16-symplectic-geometry/05-moment-maps/02-momt-definition.md
source_hash: "1687877c"
translator: agent
reviewed_by: ""
---

Trong mục này $G$ là một nhóm Lie với đại số Lie $\mathfrak{g}$, và $(M, \omega)$ là một đa tạp symplectic. Cho $G$ tác động trơn lên $M$ từ bên trái (@def:lgp-smooth-action), và viết $\theta_g(x) = g \cdot x$. Một phần tử $\xi \in \mathfrak{g}$ cho một trường trên $M$,
$$ \xi_M(x) = \frac{d}{dt}\Big|_{t = 0} \exp(t\xi) \cdot x . $$ {#eq:momt-field}
G4 viết $V_\xi$ (@eq:lgp-generator). Trường này tuyến tính theo $\xi$, và dòng của nó là $\theta_{\exp(t\xi)}$. Nhóm cũng tác động lên $\mathfrak{g}$. Cho $\operatorname{Ad}_g \colon \mathfrak{g} \to \mathfrak{g}$ là đạo hàm của $h \mapsto ghg^{-1}$ tại $e$. Với các ma trận, $\operatorname{Ad}_g\xi = g\xi g^{-1}$. Theo @thm:lgp-homomorphism, $\exp(t\operatorname{Ad}_g\xi) = g\exp(t\xi)g^{-1}$.

::: lemma lem:momt-fields (Các trường của một tác động) {lean="none: Mathlib has no exponential map of a Lie group"}
Với $g \in G$ và $\xi, \zeta \in \mathfrak{g}$:

1. $d\theta_g(\xi_M(x)) = (\operatorname{Ad}_g\xi)_M(g \cdot x)$ với mỗi $x \in M$;
2. $\frac{d}{dt}\big|_{t = 0}\operatorname{Ad}_{\exp(t\xi)}\zeta = [\xi, \zeta]$;
3. $[\xi_M, \zeta_M] = -[\xi, \zeta]_M$.
:::

::: proof
Với phần 1, lấy đạo hàm của $g\exp(t\xi) \cdot x = \exp(t\operatorname{Ad}_g\xi) \cdot (g \cdot x)$ tại $t = 0$.

Với phần 2, cho $E$ và $F$ là các trường bất biến trái trên $G$ có các giá trị $\xi$ và $\zeta$ tại $e$. Dòng của $E$ là $g \mapsto g\exp(t\xi)$. Theo @prop:vff-lie-derivative, $[E, F]_e$ là đạo hàm tại $t = 0$ của vectơ mà ta nhận được từ $F$ tại $\exp(t\xi)$ bởi phép tịnh tiến phải với $\exp(-t\xi)$. Đường cong $s \mapsto \exp(t\xi)\exp(s\zeta)\exp(-t\xi)$ cho thấy vectơ này là $\operatorname{Ad}_{\exp(t\xi)}\zeta$.

Với phần 3, dùng @prop:vff-lie-derivative trên $M$. Dòng của $\xi_M$ là $\theta_{\exp(t\xi)}$. Theo phần 1, vectơ trong công thức đó là $(\operatorname{Ad}_{\exp(-t\xi)}\zeta)_M(x)$. Theo phần 2, đạo hàm của nó tại $t = 0$ là $-[\xi, \zeta]_M(x)$.
:::

Dấu trừ trong phần 3 không phải là một sự lựa chọn. Nó đúng với mỗi tác động trái.

## Định nghĩa

::: definition def:momt-moment-map (Ánh xạ mômen) {lean="none: Mathlib has no symplectic manifolds"}
Một tác động của $G$ lên $(M, \omega)$ là một **tác động symplectic** nếu $\theta_g^*\omega = \omega$ với mỗi $g \in G$. Một **ánh xạ mômen** của một tác động symplectic là một ánh xạ trơn $\mu \colon M \to \mathfrak{g}^*$ với
$$ d\langle\mu, \xi\rangle = \omega(\xi_M, \cdot) \qquad \text{với mỗi } \xi \in \mathfrak{g} . $$ {#eq:momt-moment-map}
:::

Ta viết $\mu_\xi = \langle\mu, \xi\rangle$ cho hàm $x \mapsto \langle\mu(x), \xi\rangle$. Phương trình nói rằng $\xi_M$ là trường Hamilton của $\mu_\xi$. Một số sách đặt một dấu trừ trong định nghĩa hoặc trong trường của một hàm, nên hãy so sánh các dấu trước khi dùng một công thức từ một cuốn sách.

Nhóm tác động lên $\mathfrak{g}^*$ từ bên trái bởi $(g \cdot \eta)(\xi) = \eta(\operatorname{Ad}_{g^{-1}}\xi)$. Đây là *tác động đối phụ hợp*, như trong @prop:symn-equivariance.

::: definition def:momt-hamiltonian-action (Tác động Hamilton) {lean="none: Mathlib has no symplectic manifolds"}
Một ánh xạ mômen là *đẳng biến* nếu $\mu(g \cdot x) = g \cdot \mu(x)$ với mọi $g \in G$ và $x \in M$. Một **tác động Hamilton của một nhóm** là một tác động symplectic có một ánh xạ mômen đẳng biến.
:::

Với một nhóm giao hoán, tác động đối phụ hợp là tầm thường. Khi đó đẳng biến nghĩa là $\mu$ không đổi trên mỗi quỹ đạo.

## Sự tồn tại

Nhóm giữ nguyên $\omega$, nên mỗi $\xi_M$ là một trường symplectic, và dạng $\omega(\xi_M, \cdot)$ là đóng. Một ánh xạ mômen tồn tại khi và chỉ khi mọi dạng này là khớp. Thật vậy, chọn một hàm $\mu_{\xi_i}$ với $d\mu_{\xi_i} = \omega((\xi_i)_M, \cdot)$ với mỗi $\xi_i$ của một cơ sở của $\mathfrak{g}$, và mở rộng $\xi \mapsto \mu_\xi$ một cách tuyến tính.

::: proposition prop:momt-existence (Sự tồn tại và tính duy nhất) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Cho $G$ tác động symplectic lên $(M, \omega)$.

1. Nếu $H^1(M; \mathbb{R}) = 0$, thì tác động có một ánh xạ mômen.
2. Nếu $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$, thì tác động có một ánh xạ mômen.
3. Nếu $M$ liên thông và $\mu$ là một ánh xạ mômen, thì các ánh xạ mômen là các ánh xạ $\mu + \eta$ với một hằng $\eta \in \mathfrak{g}^*$.
:::

::: proof
Trong phần 1, mỗi $1$-dạng đóng là khớp. Với phần 2, viết một phần tử của một cơ sở của $\mathfrak{g}$ thành $\sum_k [\zeta_k, \chi_k]$. Theo @lem:momt-fields, trường của nó là $-\sum_k [(\zeta_k)_M, (\chi_k)_M]$. Theo @prop:hflw-commutator, đây là trường Hamilton của hàm $\sum_k \omega\bigl((\zeta_k)_M, (\chi_k)_M\bigr)$. Với phần 3, hiệu của hai ánh xạ mômen có vi phân $0$ trong mỗi thành phần, và $M$ liên thông.
:::

Điều kiện $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$ đúng với $SU(2)$, $SO(3)$ và $SL(2, \mathbb{R})$, như @eq:lgp-so3-brackets và @eq:lgp-sl2-brackets cho thấy. Nó không đúng với mỗi xuyến có số chiều dương, vì móc của xuyến là $0$.

::: theorem thm:momt-equivariant (Các nhóm compact) {lean="none: Mathlib has no symplectic manifolds"}
Cho $G$ compact, và cho $\mu$ là một ánh xạ mômen của một tác động symplectic của $G$ lên $(M, \omega)$. Khi đó tác động có một ánh xạ mômen đẳng biến $\bar\mu$. Nếu $M$ liên thông, thì các ánh xạ mômen đẳng biến là các ánh xạ $\bar\mu + \eta$ với $\eta \in \mathfrak{g}^*$ được tác động đối phụ hợp giữ cố định.
:::

::: proof
Với $g \in G$ cho $\mu^g(x) = g \cdot \mu(g^{-1} \cdot x)$. Ta khẳng định rằng $\mu^g$ là một ánh xạ mômen. Đặt $\xi' = \operatorname{Ad}_{g^{-1}}\xi$. Khi đó $\mu^g_\xi = \mu_{\xi'} \circ \theta_{g^{-1}}$, và với $v \in T_xM$
$$ d\mu^g_\xi(v) = \omega\bigl( \xi'_M(g^{-1} \cdot x), d\theta_{g^{-1}}v \bigr) = \omega\bigl( d\theta_g\,\xi'_M(g^{-1} \cdot x), v \bigr) = \omega(\xi_M(x), v) . $$
Bước thứ hai dùng $\theta_g^*\omega = \omega$, và bước thứ ba là phần 1 của @lem:momt-fields. Bây giờ lấy trung bình như trong @eq:darb-mean, với dạng thể tích bất biến trái $\nu$ có tổng khối lượng $1$:
$$ \bar\mu(x) = \int_G g \cdot \mu(g^{-1} \cdot x)\,\nu(g) . $$ {#eq:momt-mean}
Ánh xạ này trơn, vì hàm dưới dấu tích phân trơn theo $(g, x)$ và $G$ compact. Phương trình @eq:momt-moment-map tuyến tính theo $\mu$, nên nó đúng cho trung bình. Với $h \in G$
$$ h \cdot \bar\mu(h^{-1} \cdot x) = \int_G hg \cdot \mu\bigl( (hg)^{-1} \cdot x \bigr)\,\nu(g) = \bar\mu(x) , $$
vì $\nu$ bất biến trái. Vậy $\bar\mu$ đẳng biến. Phát biểu cuối suy ra từ phần 3 của @prop:momt-existence: $\bar\mu + \eta$ đẳng biến khi và chỉ khi $g \cdot \eta = \eta$ với mọi $g$.
:::

Nhóm không nhất thiết phải liên thông. Vậy với một nhóm compact, trở ngại duy nhất cho một tác động Hamilton là bước thứ nhất, tức là tính khớp của các dạng $\omega(\xi_M, \cdot)$.

## Các dạng khớp và các tác động được nâng

::: proposition prop:momt-exact (Các dạng symplectic khớp) {lean="none: Mathlib has no symplectic manifolds"}
Cho $\omega = -d\lambda$ trên $M$, và cho $\theta_g^*\lambda = \lambda$ với mỗi $g \in G$. Khi đó $\mu_\xi = \lambda(\xi_M)$ xác định một ánh xạ mômen đẳng biến.
:::

::: proof
Dòng của $\xi_M$ giữ nguyên $\lambda$. Vậy $0 = L_{\xi_M}\lambda = d(\lambda(\xi_M)) + i_{\xi_M}d\lambda$ theo @thm:dfm-cartan, và do đó $d\mu_\xi = i_{\xi_M}\omega$. Với $\xi' = \operatorname{Ad}_{g^{-1}}\xi$, tính bất biến của $\lambda$ và @lem:momt-fields cho
$$ \mu_\xi(g \cdot x) = \lambda\bigl( \xi_M(g \cdot x) \bigr) = \lambda\bigl( d\theta_g\,\xi'_M(x) \bigr) = \lambda(\xi'_M(x)) = \mu_{\xi'}(x) , $$
và đây là tính đẳng biến.
:::

Cho $G$ tác động lên một đa tạp $Q$. Tác động được nâng lên $T^*Q$ giữ nguyên 1-dạng chính tắc $\lambda$ (@prop:cano-cotangent-lift). Trường $\xi_{T^*Q}$ chiếu xuống $\xi_Q$, và do đó
$$ \mu_\xi(q, p) = p\bigl( \xi_Q(q) \bigr) . $$ {#eq:momt-lifted}
Đây là hàm $M_\xi$ của @prop:cano-momentum-map. C8 cũng định nghĩa một [[momentum-map|ánh xạ động lượng]] trên $TQ$ từ một hàm Lagrange (@def:symn-momentum-map). Ánh xạ Legendre $p = \partial L/\partial v$ biến công thức này thành công thức kia. Vậy ánh xạ động lượng của C8 là ánh xạ mômen của một tác động được nâng, còn ánh xạ mômen thì được định nghĩa cho mỗi đa tạp symplectic.

::: example ex:momt-two-body (Động lượng và mômen động lượng)
Hai vật trong không gian có $Q = \mathbb{R}^3 \times \mathbb{R}^3$. Một phép dời hình $x \mapsto Rx + b$ của không gian tác động lên cả hai vị trí. Với các phép tịnh tiến, $\xi_Q = (c, c)$ với $c \in \mathbb{R}^3$, và với các phép quay quanh $a$, nó là $(a \times q_1, a \times q_2)$. Theo @eq:momt-lifted, các giá trị của $\mu$ là các cặp $(L, P)$ với
$$ P = p_1 + p_2 , \qquad L = q_1 \times p_1 + q_2 \times p_2 , $$ {#eq:momt-two-body}
ghép cặp với $(a, c)$ bởi $a \cdot L + c \cdot P$. Nếu một phép dời hình $(R, b)$ tác động lên trạng thái, thì $P$ trở thành $RP$, và $L$ trở thành $RL + b \times RP$. Vậy mômen động lượng thay đổi dưới một phép tịnh tiến nếu $P \ne 0$. Đây không phải là một khiếm khuyết của $\mu$: công thức chính là tác động đối phụ hợp của nhóm các phép dời hình. Hai vật hút nhau với một thế năng $U(\lvert q_1 - q_2 \rvert)$, và $P$ và $L$ không đổi dọc theo chuyển động. Phát biểu cuối là một trường hợp của định lý Noether (@thm:momt-noether).
:::

::: check chk:momt-definition
1. Một xuyến tác động lên $\mathbb{R}^{2n}$ bởi các vi phôi symplectic. Vì sao có một ánh xạ mômen, và vì sao có một ánh xạ mômen đẳng biến?
2. Trong @prop:momt-exact, cộng vào $\lambda$ một $1$-dạng đóng $\beta$ mà $G$ giữ nguyên. $\mu$ thay đổi như thế nào nếu $M$ liên thông?
:::
