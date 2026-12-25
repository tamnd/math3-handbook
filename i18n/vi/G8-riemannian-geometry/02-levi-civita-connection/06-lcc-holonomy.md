---
title: "Các mặt phẳng ngang và holonomy"
source: content/G8-riemannian-geometry/02-levi-civita-connection/06-lcc-holonomy.md
source_hash: "5b87698a"
translator: agent
reviewed_by: ""
---

Một liên thông cũng là một trường các mặt phẳng trong không gian toàn phần $E$. Bức tranh này giải thích độ cong (@fig:lcc-horizontal), và nó dẫn đến một mô tả của tất cả các phân thớ phẳng.

## Các mặt phẳng ngang

Cho $e \in E$ nằm trên $p$. Các vectơ thẳng đứng tại $e$ là các vectơ tiếp xúc với thớ $E_p$. Chúng tạo thành một không gian $V_e$, và $V_e = E_p$ vì thớ là một không gian vectơ. Gọi $H_e$ là tập hợp mọi vận tốc tại $e$ của các lát cắt song song dọc theo các đường cong đi qua $p$ và có giá trị $e$ ở đó.

::: figure fig:lcc-horizontal {fig=g8-lcc-horizontal width=1.0}
Một liên thông xem như một trường các mặt phẳng ngang, với phân thớ đường $\mathbb{R}^2 \times \mathbb{R}$ có $\omega = \frac{1}{2}(x^1 dx^2 - x^2 dx^1)$ và $\Omega = dx^1 \wedge dx^2$. (a) Các mặt phẳng $H_e$ tại một số điểm $e$ nằm trên một đường tròn bao quanh một diện tích bằng $1$. (b) Lát cắt song song trên đường tròn đó. Nó bắt đầu ở độ cao $1$ và kết thúc ở độ cao $e^{-1} = 0.37$, nên nó không khép lại.
:::

::: proposition prop:lcc-horizontal (Các mặt phẳng ngang và độ cong)
Cho $\nabla$ là một liên thông trên $\pi \colon E \to M$ với $n = \dim M$.

1. Tập $H_e$ là một không gian vectơ có số chiều $n$, và $T_eE = V_e \oplus H_e$. Vậy mỗi trường vectơ $X$ trên $M$ có đúng một nâng ngang $X^h$, tức là trường trên $E$ có giá trị trong $H$ và $d\pi(X^h) = X$.
2. Một lát cắt dọc theo một đường cong là song song khi và chỉ khi vận tốc của nó nằm ngang tại mỗi điểm.
3. Phần thẳng đứng của $[X^h, Y^h]$ tại $e$ là $-R(X, Y) e$. Vậy $H$ đối hợp khi và chỉ khi $\nabla$ phẳng.
:::

::: proof
Ta làm việc trên một khung, với các tọa độ $y^i$ trên các thớ và $\eta = dy + \omega y$ như trong @eq:lcc-eta. Theo @eq:lcc-along-curve, một lát cắt dọc theo một đường cong là song song khi và chỉ khi $\eta$ triệt tiêu trên vận tốc của nó. Vậy $H_e \subseteq \ker \eta_e$. Trên $V_e$, ánh xạ $\eta$ là $\dot{y} \mapsto \dot{y}$, tức là ánh xạ đồng nhất của $E_p$. Vậy $\eta_e$ là toàn ánh, hạt nhân của nó có số chiều $n$ và là một phần bù của $V_e$. Ngược lại, cho $w \in \ker \eta_e$. Lấy một đường cong có vận tốc $d\pi(w)$ tại $p$ và lát cắt song song dọc theo nó đi qua $e$, với vận tốc $w'$. Khi đó $w - w'$ thẳng đứng và nằm trong $\ker \eta_e$, nên $w = w' \in H_e$. Do đó $H_e = \ker \eta_e$, và điều này cho phần 1 và phần 2. Phần thẳng đứng của một vectơ là giá trị của nó qua $\eta$. Theo @eq:dfm-invariant-formula và @eq:lcc-d-eta, $\eta([X^h, Y^h]) = -d\eta(X^h, Y^h) = -\Omega(X, Y) \, y$, vì $\eta$ triệt tiêu trên $X^h$ và $Y^h$. Các nâng của các trường trong một khung của $TM$ sinh ra $H$ gần mỗi điểm. Vậy $H$ đối hợp khi và chỉ khi mọi giá trị này bằng $0$. Đó là phần 3.
:::

## Holonomy

Gọi $\mathcal{C}_p$ là tập hợp các đường cong trơn từng khúc trong $M$ bắt đầu và kết thúc tại $p$.

::: definition def:lcc-holonomy (Nhóm holonomy)
**Nhóm holonomy** của $\nabla$ tại $p$ là nhóm $\operatorname{Hol}_p(\nabla) = \{ P_c : c \in \mathcal{C}_p \}$ gồm các ánh xạ tuyến tính $E_p \to E_p$.
:::

Đây là một nhóm, vì $P_{c_1} P_c$ ứng với đường đi theo $c$ rồi theo $c_1$, và $P_c^{-1}$ ứng với đường cong ngược. Một đường cong $c$ từ $p$ đến $q$ cho $\operatorname{Hol}_q(\nabla) = P_c \operatorname{Hol}_p(\nabla) P_c^{-1}$. Với một liên thông mêtric, nhóm này gồm các ánh xạ trực giao hoặc unita. Trên mặt cầu, @eq:lcc-latitude-angle nhận mọi giá trị giữa $0$ và $2\pi$, nên nhóm holonomy tại mỗi điểm là toàn bộ nhóm quay $\mathrm{SO}(2)$.

Định lý của Ambrose và Singer [@ambrosesinger1953] tính nhóm này từ độ cong. Với $M$ đơn liên, đó là một nhóm Lie có đại số Lie là không gian vectơ sinh bởi các ánh xạ $P_c^{-1} R(u, v) P_c$, với mọi đường cong $c$ xuất phát từ $p$ (@exr:lcc-ambrose-singer).

## Các phân thớ phẳng và nhóm cơ bản

::: lemma lem:lcc-homotopy (Phép vận chuyển phẳng và đồng luân)
Cho $\nabla$ là một liên thông phẳng. Nếu $c$ và $c_1$ đồng luân với hai đầu cố định, thì $P_c = P_{c_1}$.
:::

::: proof
Trên một tập mở liên thông $U$ có một khung song song, một lát cắt là song song khi và chỉ khi các thành phần của nó là hằng. Vậy $E|_U$ là hợp rời của các ảnh của các lát cắt song song trên $U$. Trang bị cho $E$ tôpô mịn hơn mà trong đó ảnh của mọi lát cắt song song địa phương đều mở. Khi đó $\pi \colon E \to M$ là một ánh xạ phủ, và các nâng của một đường cong là các lát cắt song song dọc theo nó. Theo @cor:covr-path-homotopy, các nâng của các đường cong đồng luân xuất phát từ cùng một điểm có cùng điểm cuối.
:::

Cho $M$ là một đa tạp liên thông, gọi $q \colon \tilde{M} \to M$ là phủ phổ dụng của nó (@thm:covr-universal), và chọn $\tilde{p}$ nằm trên $p$. Theo @thm:covr-deck-group, mỗi $\gamma = [c] \in \pi_1(M, p)$ cho một phép biến đổi phủ, ta viết là $x \mapsto \gamma x$. Nó đưa $\tilde{p}$ đến điểm cuối của nâng của $c$ xuất phát từ $\tilde{p}$. Cho $\rho \colon \pi_1(M, p) \to \mathrm{GL}(r)$ là một đồng cấu. Nhóm này tác động lên $\tilde{M} \times \mathbb{R}^r$ bởi
$$ \gamma \cdot (x, v) = (\gamma x, \rho(\gamma) v) , \qquad E_\rho = (\tilde{M} \times \mathbb{R}^r) / \pi_1(M, p) . $$ {#eq:lcc-flat-bundle}

Phép vận chuyển cần một đường cong trơn từng khúc. Mỗi đường đi đều đồng luân, với hai đầu cố định, với một đường cong như vậy. Để thấy điều này, chia nó thành hữu hạn khúc nằm trong các hình cầu của các bản đồ, và thay mỗi khúc bằng một đoạn thẳng trong bản đồ của nó. Vì thế, trong mọi lớp đồng luân dưới đây, ta lấy các đường cong trơn từng khúc.

::: theorem thm:lcc-flat-bundles (Các phân thớ phẳng)
Cho $M$ là một đa tạp liên thông và $p \in M$.

1. Thương $E_\rho$ là một phân thớ vectơ trên $M$, và liên thông tầm thường của $\tilde{M} \times \mathbb{R}^r$ cho một liên thông phẳng trên nó.
2. Cho $\nabla$ là một liên thông phẳng trên $E$. Khi đó $\rho([c]) = P_c^{-1}$ xác định một đồng cấu $\pi_1(M, p) \to \mathrm{GL}(E_p)$. Một cơ sở của $E_p$ biến nó thành một đồng cấu vào $\mathrm{GL}(r)$, và có một đẳng cấu $E_\rho \to E$ biến liên thông của $E_\rho$ thành $\nabla$.
3. Hai phân thớ $E_\rho$ và $E_\sigma$ đẳng cấu như các phân thớ có liên thông khi và chỉ khi $\sigma = h \rho h^{-1}$ với một $h \in \mathrm{GL}(r)$ nào đó.
:::

Nghịch đảo có mặt trong phần 2 vì $c \mapsto P_c$ đảo ngược thứ tự của các tích. Định lý vẫn đúng với $\mathbb{C}^r$.

::: proof
Phần 1. Cho $U \subseteq M$ là một tập mở liên thông và được phủ đều, với một lá $\tilde{U}$. Mỗi quỹ đạo trên $U$ có đúng một điểm trong $\tilde{U} \times \mathbb{R}^r$. Điều này cho một song ánh $E_\rho|_U \to U \times \mathbb{R}^r$. Một lá khác $\gamma \tilde{U}$ làm song ánh này thay đổi bởi ma trận hằng $\rho(\gamma)$. Vậy các song ánh này là các tầm thường hóa địa phương của một phân thớ vectơ, và mọi ma trận chuyển đều là hằng địa phương. Theo @eq:lcc-change-of-frame với $da = 0$, các liên thông tầm thường trùng nhau. Độ cong của chúng bằng $0$.

Phần 2. Theo @lem:lcc-homotopy, $\rho$ xác định tốt, và nó là một đồng cấu. Với $x \in \tilde{M}$, lấy một đường đi từ $\tilde{p}$ đến $x$, và gọi $c_x$ là ảnh của nó trong $M$. Mọi đường đi như vậy đều đồng luân với nhau, nên $\Phi(x, v) = P_{c_x} v$ là một ánh xạ xác định tốt $\tilde{M} \times E_p \to E$. Với $v$ cố định, gần mỗi điểm nó là hợp thành của $q$ với một lát cắt song song. Vậy $\Phi$ trơn, và nó biến liên thông tầm thường thành $\nabla$. Với $\gamma = [c]$, một đường đi từ $\tilde{p}$ đến $\gamma x$ gồm nâng của $c$, rồi đến ảnh qua $\gamma$ của đường đi đến $x$. Vậy $\Phi(\gamma x, \rho(\gamma) v) = P_{c_x} P_c \, \rho(\gamma) v = P_{c_x} v = \Phi(x, v)$, và $\Phi$ là hằng trên các quỹ đạo. Các thớ của $q$ là các quỹ đạo, và mỗi $P_{c_x}$ là một đẳng cấu. Vậy $\Phi$ cho một song ánh $E_\rho \to E$ tuyến tính trên các thớ và biến khung song song thành khung song song.

Phần 3. Trong $E_\rho$, lát cắt song song dọc theo $c$ bắt đầu từ lớp của $(\tilde{p}, v)$ kết thúc tại lớp của $(\gamma \tilde{p}, v)$, cũng là lớp của $(\tilde{p}, \rho(\gamma)^{-1} v)$. Vậy phép vận chuyển là $\rho(\gamma)^{-1}$. Một đẳng cấu bảo toàn các liên thông thì giao hoán với phép vận chuyển. Giá trị $h$ của nó tại $p$ thỏa mãn $h \rho(\gamma)^{-1} = \sigma(\gamma)^{-1} h$. Ngược lại, ánh xạ $(x, v) \mapsto (x, hv)$ chuyển qua được các thương.
:::

::: example ex:lcc-circle (Các phân thớ phẳng trên đường tròn)
Ở đây $\pi_1 = \mathbb{Z}$, và $\rho$ được cho bởi một ma trận $\rho(1)$. Với các phân thớ đường thực có liên thông mêtric, $\rho(1) = \pm 1$, như trong @fig:lcc-flat-bundle. Phân thớ đường phức của @pit:lcc-local-only với $\nabla = d + ia \, d\theta$ có các lát cắt song song $y_0 e^{-ia\theta}$. Vậy holonomy của nó là $e^{-2\pi ia}$, và $\rho(1) = e^{2\pi ia}$. Hai liên thông loại này đẳng cấu với nhau khi và chỉ khi các số $a$ của chúng khác nhau một số nguyên.
:::

::: figure fig:lcc-flat-bundle {fig=g8-lcc-flat-bundle width=1.0}
Hai phân thớ đường phẳng có mêtric trên đường tròn. (a) Mặt trụ, với $\rho(1) = 1$. Lát cắt song song khép lại. (b) Dải Möbius, với $\rho(1) = -1$. Lát cắt song song bắt đầu ở độ cao $0.6$ và trở về ở độ cao $-0.6$.
:::

Trên một đa tạp đơn liên, mỗi phân thớ phẳng đều tầm thường, theo phần 2. Vậy phân thớ tiếp xúc của $S^2$ không có liên thông phẳng nào, vì mỗi trường trên $S^2$ đều có một không điểm (@thm:ggb-poincare-hopf).

## Đồng nhất thức Bianchi

::: proposition prop:lcc-bianchi (Đồng nhất thức Bianchi)
Cho $\nabla$ là một liên thông trên một phân thớ vectơ thực hoặc phức $E$.

1. Trong mỗi khung, $d\Omega = \Omega \wedge \omega - \omega \wedge \Omega$.
2. Khi đó $2$-dạng $\operatorname{tr} \Omega$ không phụ thuộc vào khung, và nó đóng.
3. Nếu $\nabla' = \nabla + A$, thì $\operatorname{tr} \Omega' - \operatorname{tr} \Omega = d(\operatorname{tr} A)$.
:::

::: proof
Với phần 1, lấy $d$ của @eq:lcc-structure. Khi đó $d\Omega = d\omega \wedge \omega - \omega \wedge d\omega$. Thay $d\omega = \Omega - \omega \wedge \omega$, và các số hạng có ba thừa số $\omega$ triệt tiêu nhau.

Với phần 2, $\operatorname{tr}(a^{-1} \Omega a) = \operatorname{tr} \Omega$. Một $2$-dạng giao hoán với một $1$-dạng, nên $\operatorname{tr}(\Omega \wedge \omega) = \Omega^i_j \wedge \omega^j_i = \omega^j_i \wedge \Omega^i_j = \operatorname{tr}(\omega \wedge \Omega)$, và $d \operatorname{tr} \Omega = 0$ theo phần 1. Với phần 3, hai $1$-dạng phản giao hoán, nên $\operatorname{tr}(\omega \wedge \omega) = -\operatorname{tr}(\omega \wedge \omega) = 0$. Vậy $\operatorname{tr} \Omega = d \operatorname{tr} \omega$ trong mỗi khung. Ma trận của $\nabla'$ là $\omega + A$. Dạng $\operatorname{tr} A$ được xác định trên toàn bộ $M$, vì $A$ có giá trị trong $\operatorname{End} E$.
:::

Theo phần 3, lớp của $\operatorname{tr} \Omega$ trong đối đồng điều de Rham là của phân thớ, không phải của liên thông. Với một phân thớ thực, lớp này bằng $0$: một liên thông mêtric có ma trận $\Omega$ phản đối xứng trong các khung trực chuẩn, nên $\operatorname{tr} \Omega = 0$. Với một phân thớ phức, lớp này không nhất thiết bằng $0$. Trên phân thớ tự nhiên, tích phân của $\Omega$ là $2\pi i$ với mỗi liên thông, theo @eq:lcc-tautological-integral, phần 3 và @thm:stk-stokes. Vậy phân thớ này không có liên thông phẳng nào.

::: check chk:lcc-holonomy
1. Nhóm holonomy của liên thông tầm thường là gì? Với dải Möbius trong @fig:lcc-flat-bundle thì nhóm đó là gì?
2. Với những số thực $a$ nào thì nhóm holonomy của $d + ia \, d\theta$ trên đường tròn là hữu hạn?
3. Nhóm cơ bản của $\mathbb{R}P^2$ có hai phần tử. Có bao nhiêu phân thớ phẳng thực hạng $r$ trên $\mathbb{R}P^2$, sai khác các đẳng cấu bảo toàn liên thông?
:::
