---
title: "Định lý Riemann-Roch"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/03-rrcv-riemann-roch.md
source_hash: "0b57a0e4"
translator: agent
reviewed_by: ""
---

## Định lý

Bậc cho ta biết $\chi(\mathcal{E})$, còn tính đối ngẫu cho ta biết $h^1(\mathcal{E})$ là gì. Nhắc lại rằng mỗi lược đồ xạ ảnh khác rỗng có một [[dualizing-sheaf|bó đối ngẫu hóa]] $\omega^\circ$ (@def:sdua-dualizing) và rằng $p_a = 1 - \chi(\mathcal{O}_C)$ là giống số học (@def:sfin-arithmetic-genus).

::: lemma lem:rrcv-cm (Các điểm nhúng) {lean="none: được để lại cho một lượt sau"}
Một đường cong $C$ không có điểm nhúng khi và chỉ khi nó là Cohen-Macaulay. Nói riêng, một đường cong rút gọn là Cohen-Macaulay.
:::

::: proof
Nếu $C$ là Cohen-Macaulay thì $C$ không có điểm nhúng theo phần 2 của @prop:sdua-cm-rules. Bây giờ giả sử $C$ không có điểm nhúng, và cho $P$ là một điểm đóng. Mọi iđêan nguyên tố liên kết của $B = \mathcal{O}_{C, P}$ đều là tối tiểu. Iđêan tối đại $\mathfrak{n}$ không là tối tiểu, vì mọi thành phần của $C$ đều có số chiều $1$. Theo tính chất tránh nguyên tố (@prop:kpit-avoidance), $\mathfrak{n}$ có một phần tử không thuộc iđêan nguyên tố liên kết nào, và phần tử này không là ước của không (@thm:pdec-zero-divisors). Vậy $B$ có độ sâu $1 = \dim B$. Phần 5 của @prop:sdua-cm-rules cho ta phần còn lại. Một vành rút gọn không có iđêan nguyên tố nhúng.
:::

Phát biểu tiếp theo là **định lý Riemann-Roch cho bó** trên một đường cong.

::: theorem thm:rrcv-riemann-roch (Riemann-Roch cho bó) {lean="none: Mathlib không có các bó đối ngẫu hóa"}
Cho $C$ là một đường cong trên một trường $k$ với bó đối ngẫu hóa $\omega^\circ$. Cho $\mathcal{E}$ là một bó tự do địa phương hạng $r$ và $\mathcal{L}$ là một bó khả nghịch trên $C$.

1. Ta có
$$ h^0(\mathcal{E}) - \dim_k\operatorname{Hom}(\mathcal{E}, \omega^\circ) = \deg\mathcal{E} + r(1 - p_a) . $$ {#eq:rrcv-riemann-roch}

2. Nếu $\omega^\circ$ là khả nghịch thì $\deg\omega^\circ = 2p_a - 2$ và
$$ h^0(\mathcal{L}) - h^0(\omega^\circ \otimes \mathcal{L}^\vee) = \deg\mathcal{L} + 1 - p_a . $$ {#eq:rrcv-riemann-roch-line}

3. Nếu $C$ không có điểm nhúng thì $h^1(\mathcal{E}^\vee \otimes \omega^\circ) = h^0(\mathcal{E})$ và $\chi(\omega^\circ) = -\chi(\mathcal{O}_C)$.
:::

::: proof

1. Định nghĩa của $\omega^\circ$ cho ta $h^1(\mathcal{E}) = \dim_k\operatorname{Hom}(\mathcal{E}, \omega^\circ)$. Hãy thay đẳng thức này vào @eq:rrcv-euler.
2. Ở đây $\operatorname{Hom}(\mathcal{L}, \omega^\circ) = H^0(\omega^\circ \otimes \mathcal{L}^\vee)$, nên công thức cần tìm chính là phần 1. Với $\mathcal{L} = \mathcal{O}_C$ và với $\mathcal{L} = \omega^\circ$, công thức này nói rằng
$$ h^0(\mathcal{O}_C) - h^0(\omega^\circ) = 1 - p_a , \qquad h^0(\omega^\circ) - h^0(\mathcal{O}_C) = \deg\omega^\circ + 1 - p_a . $$
   Tổng của hai đẳng thức này là $0 = \deg\omega^\circ + 2 - 2p_a$.
3. Theo @lem:rrcv-cm và @thm:sdua-duality, tính đối ngẫu đúng ở mọi bậc. Vậy $H^1(\mathcal{E}^\vee \otimes \omega^\circ) \cong \operatorname{Ext}^1(\mathcal{E}, \omega^\circ)$ đối ngẫu với $H^0(\mathcal{E})$. Với $\mathcal{E} = \mathcal{O}_C$, điều này cho ta $\chi(\omega^\circ) = h^1(\mathcal{O}_C) - h^0(\mathcal{O}_C)$.
:::

Phần 1 cũng đúng khi có các điểm nhúng, nhưng phần 3 thì không. Cho $X \subset \mathbb{P}^2_k$ có iđêan $(x_0^2, x_0x_1)$. Đây là đường thẳng $L$ với một điểm nhúng $P$. Dãy $0 \to \kappa(P) \to \mathcal{O}_X \to \mathcal{O}_L \to 0$ cho ta $\chi(\mathcal{O}_X) = 2$. Với mỗi bó mạch lạc $\mathcal{F}$ trên $X$, ánh xạ $H^1(\mathcal{F}) \to H^1(\mathcal{F}|_L)$ là song ánh, vì bó hạt nhân có giá tại $P$. Vậy $\omega^\circ_X$ là $\omega_L \cong \mathcal{O}_L(-2)$, và $\chi(\omega^\circ_X) = -1$.

## Trường hợp Gorenstein

Ta gọi một đường cong là *Gorenstein* nếu $\omega^\circ$ là khả nghịch. Các đường cong trơn là Gorenstein, với $\omega^\circ = \Omega_C$ (@cor:sdua-smooth). Mọi đường cong phẳng và mọi giao đầy đủ cũng vậy, theo @eq:sdua-hypersurface và @eq:sdua-complete-intersection.

::: corollary cor:rrcv-vanishing (Bậc lớn) {lean="none: Mathlib không có các bó đối ngẫu hóa"}
Cho $C$ là một đường cong Gorenstein nguyên trên một trường $k$, và cho $\mathcal{L}$ là khả nghịch.

1. Nếu $\deg\mathcal{L} > 2p_a - 2$ thì $H^1(C, \mathcal{L}) = 0$ và $h^0(\mathcal{L}) = \deg\mathcal{L} + 1 - p_a$.
2. Nếu $\deg\mathcal{L} = 2p_a - 2$ thì $H^1(C, \mathcal{L}) \neq 0$ khi và chỉ khi $\mathcal{L} \cong \omega^\circ$.
:::

::: proof
Ta có $h^1(\mathcal{L}) = h^0(\omega^\circ \otimes \mathcal{L}^\vee)$, và bó $\omega^\circ \otimes \mathcal{L}^\vee$ có bậc $2p_a - 2 - \deg\mathcal{L}$. Bây giờ ta dùng @cor:rrcv-sections.
:::

Cho $C$ là trơn và liên thông hình học. Khi đó $H^0(C, \mathcal{O}_C) = k$ (@prop:vlc-constants), và $p_a = h^1(\mathcal{O}_C) = h^0(\Omega_C)$. Số này là *giống* $g$ của $C$. Một ước $K$ với $\mathcal{O}_C(K) \cong \Omega_C$ là một *ước chính tắc*. Ta viết $h^i(D)$ thay cho $h^i(\mathcal{O}_C(D))$, và viết $D \sim E$ khi $\mathcal{O}_C(D) \cong \mathcal{O}_C(E)$. Định lý có dạng
$$ h^0(D) - h^0(K - D) = \deg D + 1 - g , \qquad \deg K = 2g - 2 . $$ {#eq:rrcv-divisor-form}

::: example ex:rrcv-genus-two (Đường cong mở đầu)
Trên $y^2 = x^5 + 1$, dạng $dx/y$ chỉ có một không điểm, là một không điểm kép tại $P$. Vậy $K = 2P$, và $g = 2$. Định lý nói rằng $h^0(nP) - h^0((2 - n)P) = n - 1$. Số hạng thứ hai là $2, 1, 1$ với $n = 0, 1, 2$ và là $0$ với $n \geq 3$. Đây chính là bảng trong Mục 6.1.

Trên $y^2 = x^5$, bó đối ngẫu hóa cũng là $\mathcal{O}_C(2P)$. Ở đây $x : C \to \mathbb{P}^1_k$ là hữu hạn, và $x_\ast\mathcal{O}_C = \mathcal{O} \oplus \mathcal{O}(-3)$ với các cơ sở địa phương $1, y$ và $1, w = y/x^3$. Theo @prop:sdua-finite, $x_\ast\omega^\circ_C$ là $\mathcal{H}om(x_\ast\mathcal{O}_C, \mathcal{O}(-2)) \cong \mathcal{O}(-2) \oplus \mathcal{O}(1)$. Cho $\lambda$ là một cơ sở địa phương của $\mathcal{O}(1)$, nên $\lambda(1) = 0$. Vì $y^2$ và $w^2$ là các hàm trên đường thẳng, $y\lambda$ hoặc $w\lambda$ là một cơ sở địa phương của $\mathcal{O}(-2)$. Vậy $\lambda$ là một cơ sở địa phương trên $x_\ast\mathcal{O}_C$, và $\omega^\circ_C \cong x^\ast\mathcal{O}(1) = \mathcal{O}_C(2P)$.
:::

## Chứng minh trong G7

Cho $k$ là đóng đại số, và cho $C$ là nguyên và trơn, với trường hàm $K(C)$. G7 chứng minh @eq:rrcv-divisor-form bằng các [[repartition|phân bố]] và không dùng bó (@thm:cdiv-riemann-roch). Theo @prop:sdua-repartitions, không gian $\mathcal{R}/(\mathcal{R}(D) + K(C))$ của @def:cdiv-repartition là $H^1(C, \mathcal{O}_C(D))$. Vậy chỉ số đặc biệt $i(D)$ của @def:cdiv-index là $h^1(D)$ (@prop:cdiv-index), và giống trong G7 là $h^1(\mathcal{O}_C)$.

Trong G7, các dạng tuyến tính trên không gian này giữ vai trò của các vi phân. Theo @thm:sdua-residues, mỗi dạng tuyến tính như vậy biến $(r_P)_P$ thành $\sum_P\operatorname{Res}_P(r_P\omega)$ với một $\omega \in H^0(\Omega_C(-D))$ duy nhất. G7 chứng minh điều này trong đặc số $0$ (@prop:cdiv-canonical), và bây giờ nó đúng trong mọi đặc số. G6 có định lý giải tích, cho các mặt Riemann compact.

::: check chk:rrcv-riemann-roch

1. Cho $C$ là một đường cong trơn có giống $g$ và $D$ là một ước bậc $g - 1$. Định lý nói gì về $h^0(D)$ và $h^0(K - D)$?
2. Một đường cong phẳng bậc $4$ có $\omega^\circ \cong \mathcal{O}_C(1)$. Hãy kiểm tra đẳng thức $\deg\omega^\circ = 2p_a - 2$.
3. Cho $\mathcal{E}$ là tự do địa phương hạng $2$ trên một đường cong trơn có giống $g$, với $H^1(\mathcal{E}) = 0$ và $H^0(\mathcal{E}) = 0$. Tìm $\deg\mathcal{E}$.
:::
