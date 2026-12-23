---
title: "Lời giải"
source: content/G13-schemes/09-line-bundles-and-divisors/solutions.md
source_hash: "9b3dde84"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lbd-opening
1. Ta có $w\bar{w} = 6$. Trên $D(3)$, số $3$ là một phần tử khả nghịch, nên nó sinh ra iđêan, và iđêan ở đó là cả vành. Trên $D(2)$, ta có $3 = w\bar{w}/2$, nên $w$ sinh ra iđêan. Hai phần tử sinh thỏa mãn $w = (w/3) \cdot 3$. Trên $D(6)$, phần tử $w/3$ khả nghịch, vì $w$ chia hết $6$.
2. Trên $D(s)$, ta có $a = (sa)/s \in (b)$, nên $I_s = (b)$. Iđêan này là tự do, vì $b \neq 0$ và $A$ là một miền nguyên. Theo cùng cách, $I_t = (a)$ trên $D(t)$. Các tập $D(s)$ và $D(t)$ phủ $\operatorname{Spec} A$, vì $s + t = 1$.
3. Các tập $D(x)$ và $D(y)$ không phủ mặt phẳng. Gốc tọa độ còn thiếu, và ở đó iđêan cần hai phần tử sinh.
4. Trên $D(3)$, lát cắt $w$ là một cơ sở, nên nó không có không điểm ở đó. Trên $D(2)$, cơ sở là $2$, và $w = (w/2) \cdot 2$. Vậy $w$ không sinh ra $\widetilde{P}$ đúng tại các iđêan nguyên tố của $D(2)$ chứa $w$. Vì $A/(w) = \mathbb{Z}/6$, có hai iđêan nguyên tố chứa $w$, đó là $(2, w)$ và $(3, w)$. Chỉ $(3, w)$ nằm trong $D(2)$.
:::

::: answer chk:lbd-picard
1. Cấu xạ $\mathcal{O}_X \to \mathcal{L}$, $a \mapsto as$, là toàn ánh trên các thớ. Một phần tử sinh của một môđun tự do hạng $1$ là một cơ sở. Vậy cấu xạ này là song ánh trên các thớ.
2. Dấu này là một phần tử khả nghịch trên $U_1$, và ta có thể đổi cơ sở $e_1$ theo nó. Vậy bó là $\mathcal{O}(2)$. Với $s_0 = -t^2s_1$ và $s_1 \in \mathbb{Q}[t^{-1}]$, các lát cắt là các cặp mà $s_0$ là một đa thức theo $t$ có bậc nhiều nhất là $2$. Chúng tạo thành một không gian có số chiều $3$.
3. Cả hai nhóm là $0$. Không gian $\operatorname{Spec}\mathbb{Z}/12$ gồm hai điểm mở, và một bó khả nghịch là tự do gần mỗi điểm ấy. Điều này cho một cơ sở trên cả không gian. Vành thứ hai là địa phương.
4. Các lát cắt $x_0^3, x_1^3$ của $\mathcal{O}(3)$ là các kéo lùi của $x_0, x_1$, và hàm chuyển $t$ trở thành $t^3$. Vậy $f^\ast\mathcal{O}(1) = \mathcal{O}(3)$, và $f^\ast$ là phép nhân với $3$.
:::

::: answer chk:lbd-height-one
1. Ta có $\mathbb{Z} = \bigcap_p \mathbb{Z}_{(p)}$, vì một phân số tối giản nằm trong tất cả các vành này chỉ khi không có số nguyên tố nào chia hết mẫu của nó. Số $1/5$ nằm trong tất cả các vành ấy trừ $\mathbb{Z}_{(5)}$.
2. Vành $\mathbb{Z}[x]$ là chuẩn tắc, và iđêan nguyên tố $(5, x)$ có độ cao $2$. Vậy vành là $\mathbb{Z}[x]$.
3. Một điểm đóng của đường thẳng afin có đối chiều một. Hàm $1/t$ chính quy bên ngoài $t = 0$ và không mở rộng được.
4. Lớp của $xy$ trong $A/yA$ khác $0$, vì $x \notin A$. Các tích của $xy$ với $x^2$, $x^3$, $y$ và $xy$ là $x^3 \cdot y$, $x^4 \cdot y$, $xy \cdot y$ và $x^2y \cdot y$. Tất cả chúng đều nằm trong $yA$. Vậy linh hóa tử của lớp này là iđêan tối đại $(x^2, x^3, y, xy)$.
:::

::: answer chk:lbd-weil
1. Đó là $2V_+(y) - V_+(x) - V_+(x - z)$, và $2 - 1 - 1 = 0$.
2. Đó là $V(x - 2) + V(x + 2) - V(2) - V(3)$. Bốn phần tử này là các phần tử nguyên tố của $\mathbb{Z}[x]$.
3. Một đường thẳng có đối chiều $2$, nên $\operatorname{Cl}(U) = \mathbb{Z}$. Trong trường hợp thứ hai, các lớp của các thành phần là $1$ và $2$, và $\operatorname{Cl}(U) = \mathbb{Z}/(1, 2) = 0$.
4. Hàm $\ell^2/F$. Ước của nó trên $\mathbb{P}^2_k$ là $2V_+(\ell) - V_+(F)$.
:::

::: answer chk:lbd-cartier
1. Đặt $t = x_1/x_0$ và $s = 1/t$. Các phương trình là $t - 1$ trên $U_0$ và $s - 1$ trên $U_1$. Trên phần giao, $(t - 1)/(s - 1) = -t$ là một phần tử khả nghịch. Bó là $\mathcal{O}(1)$.
2. Đó là $t^{-n}k[t]$.
3. Chỉ $x + y$. Các phần tử $x$ và $y$ là các ước của không, vì $xy = 0$. Nếu $(x + y)g = 0$ thì $g$ bằng $0$ trên cả hai đường thẳng, và vành là rút gọn, nên $g = 0$.
4. Lược đồ $Z(x_0)$ là một đường thẳng. Lược đồ $Z(x_0x_1^2)$ là hợp của đường thẳng này và của đường thẳng kép $x_1^2 = 0$. Nó không rút gọn tại mỗi điểm với $x_1 = 0$. Điều này kể cả điểm chung của hai đường thẳng: với các tọa độ afin $a, b$ ở đó, vành là $k[a, b]/(ab^2)$, và $ab$ là lũy linh và khác $0$.
:::

::: answer chk:lbd-factorial
1. Với $M = V(v, w)$, ta có $\operatorname{div} v = 2M$ do tính đối xứng, và $\operatorname{div} w = L + M$. Vậy cả hai vế là $2L + 2M$.
2. Điểm ấy là đỉnh. Tại các điểm khác, $L$ được cho bởi một phương trình. Thớ thặng dư của tích tensor tại đỉnh có số chiều $2 \cdot 2 = 4$. Vậy tích tensor không khả nghịch, mặc dù $2L$ là một ước Cartier. Iđêan của $2L$ là $(u)$. Ảnh của tích tensor trong vành tọa độ là $(u, w)^2 = u \cdot (u, v, w)$, và tại đỉnh, ảnh này nhỏ hơn $(u)$.
3. Nhóm $\operatorname{Pic}(\mathbb{A}^n_k)$ là một nhóm con của $\operatorname{Cl}(\mathbb{A}^n_k) = 0$. Đỉnh có đối chiều $2$, nên $\operatorname{Cl}(X \setminus \{\text{đỉnh}\}) = \operatorname{Cl}(X) = \mathbb{Z}/2$. Bên ngoài đỉnh, các vành địa phương là chính quy, do đó là các miền phân tích duy nhất. Vậy $\operatorname{Pic}$ và $\operatorname{Cl}$ trùng nhau ở đó. Ta cũng thấy điều này một cách trực tiếp, vì $A_u = k[u, u^{-1}, w]$ và $A_v = k[v, v^{-1}, w]$ có sự phân tích duy nhất.
4. Iđêan tối đại $\mathfrak{m} = (t^2, t^3)$ có $\mathfrak{m}/\mathfrak{m}^2$ với số chiều $2$, nên nó không phải là iđêan chính. Vành $A$ là một miền nguyên, nên $t^2$ và $t^3$ không phải là các ước của không. Vành $A/t^2A$ có cơ sở $1, t^3$, và $A/t^3A$ có cơ sở $1, t^2, t^4$. Vậy các số chiều là $2$ và $3$.
:::

::: answer chk:lbd-maps
1. Đó là $(x_0 : x_1) \mapsto (x_0^2 : x_0x_1 : x_1^2)$, một phép nhúng đóng lên đường conic $y_0y_2 = y_1^2$. Kéo lùi của $y_0 - y_2$ là $x_0^2 - x_1^2 = (x_0 - x_1)(x_0 + x_1)$. Vậy ước là $(1 : 1) + (1 : -1)$. Với đặc số $2$, đó là $2(1 : 1)$.
2. Với cấu xạ đồng nhất, lấy $(\mathcal{O}(1); x_0, \dots, x_n)$. Với cấu xạ hằng, lấy $(\mathcal{O}_X; 1, 0, \dots, 0)$.
3. Điều kiện là $\gcd(f, g) = 1$. Hai cấu xạ trùng nhau khi và chỉ khi $(f', g') = \pm(f, g)$, vì $\pm 1$ là các tự đẳng cấu của $\mathcal{O}$.
4. Một cơ sở là $x_0x_1, x_0x_2, x_1x_2$. Chúng cùng triệt tiêu ở những chỗ mà ít nhất hai tọa độ bằng $0$. Vậy các điểm cơ sở là ba điểm đã cho.
:::

::: answer chk:lbd-ample
1. Trên một lược đồ afin, mỗi bó tựa mạch lạc sinh bởi các lát cắt toàn cục. Vậy $\mathcal{O}_X$ là dồi dào. Nó cũng là rất dồi dào: có một phép nhúng đóng $X \to \mathbb{A}^N_k = U_0 \subset \mathbb{P}^N_k$, và $\mathcal{O}(1)$ là tầm thường trên $U_0$.
2. Khẳng định thứ nhất là định nghĩa cho bó mạch lạc $\mathcal{M}$. Với $\mathcal{F} = \mathcal{O}_X$, các bó $\mathcal{L}^n$ sinh bởi các lát cắt toàn cục khi $n$ lớn. Lấy một số $n$ cho cả hai. Khi đó $\mathcal{M} \cong (\mathcal{L}^n \otimes \mathcal{M}) \otimes (\mathcal{L}^n)^{-1}$.
3. Nó cho biết rằng $X$ là Noether, và mỗi $B_i$ có hữu hạn phần tử sinh trên $A$. Nếu không có điều này, ta sẽ cần vô hạn lát cắt $t_{ij}$.
4. Với mọi $d$. Lược đồ này là một điểm, nên $\mathcal{O}(d) \cong \mathcal{O}$.
:::

::: answer chk:lbd-blow-up
1. Iđêan thứ nhất là $(p, pq) = (p)$, và iđêan thứ ba là $(pq)$. Hai cấu xạ này đi qua phép nổ. Iđêan thứ hai $(p, q^2)$ không phải là iđêan chính tại gốc tọa độ, vì $p$ và $q^2$ độc lập tuyến tính trong $(p, q^2)/(p, q)(p, q^2)$.
2. Iđêan $(x)$ là lũy linh, nên phép nổ là rỗng.
3. Chứng minh dùng $T \setminus f^{-1}(Z)$, và tập này khi đó là rỗng. Với $T = \operatorname{Spec} k$ và gốc tọa độ của mặt phẳng, mỗi điểm hữu tỉ của $E$ cho một cấu xạ $g$ với $b \circ g = f$.
4. Iđêan là $(t, t(t + 1)) = (t)$, nên $s = t + 1$. Phép nâng là $t \mapsto (x, s) = (t, t + 1)$. Tại $t = 0$, đó là điểm $s = 1$ của $E$, tức là hướng của tiếp tuyến $y = x$.
:::

::: answer chk:lbd-computing
1. Dạng này bất khả quy trên $\mathbb{F}_2$, nên bậc là $2$. Hàm $(x_0^2 + x_0x_1 + x_1^2)/x_0^2$ có điểm này là một không điểm cấp $1$ và có một cực điểm cấp $2$ tại $(0 : 1)$.
2. Đặt $P_{\pm} = (\pm 1, 0)$. Khi đó $\operatorname{div} y = P + P_+ + P_- - 3Q$. Cũng như với $x$, ta có $\operatorname{div}(x - 1) = 2P_+ - 2Q$, nên ước thứ hai là $2P_+ - 2P$.
3. Vành của $U$ là $k[t_1, t_1^{-1}, \dots, t_n, t_n^{-1}]$ với $t_i = x_i/x_0$, và các phần tử khả nghịch của nó là các hằng số nhân với các đơn thức. Các hàng là $\epsilon_i - \epsilon_0$ với $i = 1, \dots, n$, trong đó $\epsilon_0, \dots, \epsilon_n$ là cơ sở chuẩn tắc của $\mathbb{Z}^{n + 1}$. Thương là $\mathbb{Z}$, cho bởi tổng các tọa độ.
4. Ước chung lớn nhất của các phần tử là $2$ và định thức là $-8$. Vậy nhóm là $\mathbb{Z}/2 \oplus \mathbb{Z}/4$.
:::

## Bài tập

::: solution exr:lbd-number
Ước là $2(2) + (3) - (5) - (7)$. Ước bằng $0$ đúng với $\pm 1$, tức là các phần tử khả nghịch của $\mathbb{Z}$.
:::

::: solution exr:lbd-line-function
Ước là $(0 : 1) + (1 : 0) - 2(1 : -1)$. Ba điểm này khác nhau với mỗi đặc số. Bậc là $1 + 1 - 2 = 0$.
:::

::: solution exr:lbd-cubic
Lớp là $3$ qua $\deg : \operatorname{Cl}(\mathbb{P}^2_k) \cong \mathbb{Z}$. Nếu $\ell_i$ là phương trình của $L_i$ thì $\operatorname{div}(F/(\ell_1\ell_2\ell_3)) = C - L_1 - L_2 - L_3$.
:::

::: solution exr:lbd-two-lines
Lớp của một đường thẳng là $1$, và theo @prop:lbd-open, nhóm lớp là $\mathbb{Z}/(1, 1) = 0$. Một phần tử khả nghịch $f$ có ước $aL_1 + bL_2$ trên $\mathbb{P}^2_k$ với $a + b = 0$. Vậy $f$ và $(\ell_1/\ell_2)^a$ có cùng ước, và thương của chúng là một hằng số. Các phần tử khả nghịch là $c(\ell_1/\ell_2)^a$ với $c \in k^\times$ và $a \in \mathbb{Z}$.
:::

::: solution exr:lbd-square
1. Ta có $P^2 = (4, 2w, w^2)$ và $w^2 = -4 + 2\sqrt{-5} = 2(-2 + \sqrt{-5})$. Vậy $P^2 = 2 \cdot (2, w, -2 + \sqrt{-5})$. Iđêan thứ hai chứa $w - (-2 + \sqrt{-5}) = 3$ và $2$, nên nó chứa $1$. Do đó $P^2 = (2)$.
2. Ta có $g^2 = w^2/4 = (-2 + \sqrt{-5})/2$. Số $v_2 = 2$ là một phần tử khả nghịch trên $D(2)$. Phần tử $v_3 = -2 + \sqrt{-5}$ khả nghịch trên $D(3)$, vì $v_3 \cdot (-2 - \sqrt{-5}) = 9$. Theo @prop:lbd-transition, điều này một lần nữa có nghĩa là $\widetilde{P} \otimes \widetilde{P}$ tầm thường.
:::

::: solution exr:lbd-quadric-class
Gọi $X$ là tích này, và đặt $F_1 = \{\infty\} \times \mathbb{P}^1_k$ và $F_2 = \mathbb{P}^1_k \times \{\infty\}$. Lược đồ $X$ được phủ bởi bốn mặt phẳng và là nguyên. Phần bù của $F_1 \cup F_2$ là mặt phẳng $\operatorname{Spec} k[s, t]$. Nhóm lớp của nó là $0$ và các phần tử khả nghịch của nó là các hằng số. Theo @prop:lbd-class-open, $\operatorname{Cl}(X) = \mathbb{Z}F_1 \oplus \mathbb{Z}F_2$.

Đường chéo $\Delta$ là $s = t$ trên mặt phẳng. Hàm $s - t$ có một cực điểm cấp $1$ dọc theo $F_1$: với $s' = 1/s$, nó là $(1 - s't)/s'$, và $1 - s't$ không triệt tiêu trên cả $F_1$. Điều tương tự đúng với $F_2$. Vậy $\operatorname{div}(s - t) = \Delta - F_1 - F_2$, và lớp của $\Delta$ là $(1, 1)$.
:::

::: solution exr:lbd-open-affine-space
Theo @prop:lbd-open, ánh xạ $\operatorname{Cl}(\mathbb{A}^n_k) = 0 \to \operatorname{Cl}(U)$ là toàn ánh. Theo @thm:lbd-factorial, $\operatorname{Pic}(U)$ là một nhóm con của $\operatorname{Cl}(U)$. Với các lược đồ con đóng, khẳng định này sai. Nón bậc hai trong $\mathbb{A}^3_k$ có nhóm lớp $\mathbb{Z}/2$.

Nhóm Picard cũng có thể khác $0$. Cho $\operatorname{char} k \neq 2$ và $g = x^3 - x$. Vành $A = k[x, y]/(y^2 - g)$ là một miền nguyên chuẩn tắc (@exr:mph-normal-double-cover) có số chiều $1$, nên nó là một miền Dedekind. Khi đó iđêan tối đại $(x, y)$ là khả nghịch. Giả sử $a + by$ với $a, b \in k[x]$ sinh ra nó. Khi đó $A/(a + by)$ có số chiều $1$ trên $k$. Số chiều này là bậc của định thức $a^2 - b^2g$ của phép nhân với $a + by$. Nhưng $a^2$ có bậc chẵn, còn $b^2g$ có bậc lẻ và ít nhất là $3$, hoặc bằng $0$. Vậy bậc là chẵn hoặc ít nhất là $3$, mâu thuẫn.
:::

::: solution exr:lbd-two-sections
Các lát cắt $x_0^2$ và $x_1^2$ sinh ra $\mathcal{O}(2)$, vì chúng là các cơ sở trên $U_0$ và $U_1$. Cấu xạ là $(x_0 : x_1) \mapsto (x_0^2 : x_1^2)$, và trên $U_0$ nó là ánh xạ $t \mapsto t^2$. Vành $k[t]$ là nguyên trên $k[t^2]$, nên $U_0 \to U_0$ là toàn ánh. Điều tương tự đúng với $U_1$. Ảnh là $\mathbb{P}^1_k$.

Các lát cắt $x_0^2$ và $x_0x_1$ cùng triệt tiêu tại $(0 : 1)$, và không sinh ra bó. Bên ngoài điểm cơ sở này, chúng cho $(x_0^2 : x_0x_1) = (x_0 : x_1)$. Đây là phép bao hàm của $U_0$, với ảnh $U_0$. Nó mở rộng được thành cấu xạ đồng nhất của $\mathbb{P}^1_k$, ứng với một họ khác, $(\mathcal{O}(1); x_0, x_1)$. Với $x_0x_1$ và $x_1^2$, hãy đổi chỗ các tọa độ.
:::

::: solution exr:lbd-segre
Đặt $\mathcal{O}(1, 1) = p^\ast\mathcal{O}(1) \otimes q^\ast\mathcal{O}(1)$ trên tích. Các lát cắt $x_iy_j$ của nó sinh ra nó, vì $x_iy_j$ là một cơ sở trên $U_i \times U_j$. Ở đó phép nhúng Segre được cho bởi các thương $(x_ky_l)/(x_iy_j)$. Theo @thm:lbd-maps, nó là cấu xạ của họ này, và kéo lùi của $\mathcal{O}(1)$ là $\mathcal{O}(1, 1)$. Theo cùng cách, phép nhúng Veronese là cấu xạ của $\mathcal{O}(d)$ với tất cả các đơn thức bậc $d$. Vậy kéo lùi của $\mathcal{O}(1)$ là $\mathcal{O}(d)$.

Kéo lùi của siêu phẳng $\sum_e c_ez_e = 0$ là lược đồ không điểm của dạng $\sum_e c_ex^e$. Dạng này khác $0$, vì các đơn thức độc lập tuyến tính. Mỗi dạng $F \neq 0$ bậc $d$ đều xuất hiện. Vậy các kéo lùi là tất cả các ước hữu hiệu có lớp $d$.
:::

::: solution exr:lbd-random-functions
1. Hàm `Zeros` trong `examples/G13/divisors` chia một đa thức cho tất cả các đa thức monic theo thứ tự của bậc. Vậy mỗi ước mà nó tìm được là bất khả quy. Cấp tại $\infty$ là $\deg g - \deg f$. Phép thử `TestLine` cộng các cấp nhân với bậc của các điểm và được $0$ với tất cả các cặp.
2. Trên $\mathbb{F}_2$, lấy $f/g = 1/(t^2 + t + 1)$. Các cấp là $-1$ tại một điểm bậc $2$, và $2$ tại $\infty$. Tổng của chúng là $1$.
3. Với $a \in \mathbb{F}_p$ cố định, ánh xạ $f \mapsto f(a)$ từ không gian các đa thức này đến $\mathbb{F}_p$ là tuyến tính và toàn ánh. Vậy một phần $1/p$ của tất cả các $f$ triệt tiêu tại $a$. Tổng trên $p$ phần tử $a$ là $1$. Trong phép thử, không kể đa thức $0$, các trung bình là $0.970$, $0.965$ và $0.995$ với $p = 2, 3, 5$.
:::

::: solution exr:lbd-lean
Trong Mathlib, cấp là `IsDiscreteValuationRing.addVal R`, một định giá cộng tính với các giá trị trong `ℕ∞`. Chứng minh thứ nhất là bổ đề của thư viện.

```lean
import Mathlib.RingTheory.DiscreteValuationRing.Basic

open IsDiscreteValuationRing

example {R : Type*} [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]
    (a b : R) : addVal R (a * b) = addVal R a + addVal R b :=
  addVal_mul

example {R : Type*} [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]
    {a b ϖ : R} (hϖ : Irreducible ϖ) (ha : a ≠ 0) (hb : b ≠ 0) :
    addVal R (a * b) = addVal R a + addVal R b := by
  obtain ⟨m, u, rfl⟩ := eq_unit_mul_pow_irreducible ha hϖ
  obtain ⟨n, v, rfl⟩ := eq_unit_mul_pow_irreducible hb hϖ
  have h : (u : R) * ϖ ^ m * (v * ϖ ^ n) = ((u * v : Rˣ) : R) * ϖ ^ (m + n) := by
    push_cast; ring
  rw [h, addVal_def' (u * v) hϖ, addVal_def' u hϖ, addVal_def' v hϖ]
  push_cast; rfl
```

Chứng minh thứ hai là chứng minh trên giấy: từ $a = u\varpi^m$ và $b = v\varpi^n$ ta được $ab = uv\varpi^{m + n}$. Nếu $a$ hoặc $b$ bằng $0$ thì cả hai vế là $\infty$.
:::

::: solution exr:lbd-cone-n
1. Trong $A$, ta có thể thay $uv$ bằng $w^n$. Vậy các phần tử $u^iw^c$ và $v^iw^c$ với $i, c \geq 0$ sinh ra không gian vectơ $A$. Ta viết mỗi $w^c$ với $c \geq n$ thành $(uv)^qw^r$, nên các phần tử $u^av^bw^r$ với $0 \leq r < n$ sinh ra không gian vectơ $A$. Ảnh của chúng là $s^{na + r}t^{nb + r}$. Các đơn thức này khác nhau với các $(a, b, r)$ khác nhau, vì $r$ là số dư của số mũ của $s$ theo môđun $n$, và khi đó $a$ và $b$ được xác định. Vậy ánh xạ là đơn ánh. Ảnh gồm các tổ hợp của các đơn thức $s^at^b$ với $a \equiv b \pmod n$.
2. Cho $s^at^b$ bậc $a - b$ trong $\mathbb{Z}/n$. Điều này biến $k[s, t]$ thành một vành phân bậc, và $A$ là phần bậc $0$ của nó. Cho $f$ thuộc trường các thương của $A$ và nguyên trên $A$. Khi đó $f$ nguyên trên $k[s, t]$, nên $f \in k[s, t]$. Viết $f = g/h$ với $g, h \in A$, $h \neq 0$. Với các phần $f_i$ của $f$, đẳng thức $hf = g$ cho $hf_i = 0$ với $i \neq 0$. Vậy $f_i = 0$ với $i \ne 0$, và $f \in A$. Đặc số không đóng vai trò gì.
3. Vành $A/(u, w)$ là $k[v]$, nên $\mathfrak{p} = (u, w)$ là nguyên tố. Nó là tối tiểu trên $(u)$, vì $w^n = uv$. Vậy $L = V(\mathfrak{p})$ là một ước nguyên tố, và nó là ước nguyên tố duy nhất trong $V(u)$. Trong $A_{\mathfrak{p}}$, phần tử $v$ khả nghịch và $u = w^n/v$. Vậy $w$ sinh ra iđêan tối đại, $v_L(w) = 1$ và $v_L(u) = n$. Do đó $\operatorname{div} u = nL$, và do tính đối xứng, $\operatorname{div} v = nM$. Từ $n\operatorname{div} w = \operatorname{div} u + \operatorname{div} v$, ta được $\operatorname{div} w = L + M$.

   Trên $D(w)$, phần tử $u$ khả nghịch, vì nó chia hết $w^n$, và $v = w^n/u$. Vậy $A_w = k[u, u^{-1}, w, w^{-1}]$ là một miền phân tích duy nhất với các phần tử khả nghịch $cu^aw^b$. Theo @prop:lbd-class-open, $\operatorname{Cl}(\operatorname{Spec} A)$ là $\mathbb{Z}L \oplus \mathbb{Z}M$ theo môđun $nL$ và $L + M$. Đồng cấu $aL + bM \mapsto a - b$ đến $\mathbb{Z}/n$ là toàn ánh. Hạt nhân của nó được sinh bởi $nL$ và $L + M$, vì $aL + bM = (a - b)L + b(L + M)$. Vậy nhóm là $\mathbb{Z}/n$.
:::

::: solution exr:lbd-ample-quadric
Cho $a, b \geq 0$. Các tích của $x_0^a, x_1^a$ với $y_0^b, y_1^b$ sinh ra $\mathcal{O}(a, b)$. Ngược lại, cho $\mathcal{O}(a, b)$ sinh bởi các lát cắt toàn cục. Thu hẹp của nó lên lược đồ con đóng $\{x\} \times \mathbb{P}^1_k$ với một điểm hữu tỉ $x$ là $\mathcal{O}(b)$, và thu hẹp này sinh bởi các lát cắt toàn cục. Vậy $b \geq 0$, và do tính đối xứng, $a \geq 0$.

Cho $a, b > 0$. Các phép nhúng Veronese $\mathbb{P}^1_k \to \mathbb{P}^a_k$ và $\mathbb{P}^1_k \to \mathbb{P}^b_k$ cho một phép nhúng đóng của các tích. Lấy hợp thành của nó với phép nhúng Segre. Theo @exr:lbd-segre, kéo lùi của $\mathcal{O}(1)$ qua hợp thành này là $\mathcal{O}(a, b)$. Vậy $\mathcal{O}(a, b)$ là rất dồi dào đối với $k$, và dồi dào theo @thm:lbd-ample.

Cho $\mathcal{O}(a, b)$ là dồi dào. Theo @lem:lbd-ample-rules, thu hẹp $\mathcal{O}(b)$ lên $\{x\} \times \mathbb{P}^1_k$ là dồi dào. Vậy $b > 0$ theo @ex:lbd-ample-pn, và do tính đối xứng, $a > 0$.
:::

::: hint exr:lbd-cusp
Một đẳng cấu giữa hai bó con của bó hằng $k(t)$ là phép nhân với một hàm $f$. Hàm này phải thỏa mãn điều gì tại các điểm của $\mathbb{P}^1_k$ khác $t = 0$, và điều gì tại $c$? Với phần 3, hãy nhúng $\mathcal{L}$ vào $\nu_\ast\nu^\ast\mathcal{L}$, và dùng đồng cấu $g \mapsto g'(0)/g(0)$ trên các phần tử khả nghịch.
:::

::: solution exr:lbd-cusp
1. Trên $D_+(z)$, vành của $C$ là $k[x, y]/(y^2 - x^3) \cong k[t^2, t^3]$. Trên $D_+(y)$, đường cong là $z = x^3$, một đường thẳng với tọa độ $x = 1/t$. Các điểm của $C$ với $y = 0$ có $x = 0$, nên $D_+(y) \cap C = C \setminus \{c\}$, và $\nu$ là một đẳng cấu trên tập này. Vành $\mathcal{O}_{C, c}$ gồm các $f/h$ với $f, h \in k[t^2, t^3]$ và $h(0) \neq 0$. Khi đó $f'(0) = h'(0) = 0$, nên $(f/h)'(0) = 0$. Ngược lại, cho $g = f/h$ với $f, h \in k[t]$, $h(0) = 1$ và $g'(0) = 0$. Nhân $f$ và $h$ với $1 - h'(0)t$. Đa thức $h$ mới không có hạng tử tuyến tính, và $f = gh$ mới cũng không có. Vậy cả hai đều thuộc $k[t^2, t^3]$.
2. Lược đồ $C$ là nguyên, và nó chính quy tại $P_a$. Vậy $P_a$ là một ước Cartier hữu hiệu, và $\nu^\ast\mathcal{O}_C(P_a) \cong \mathcal{O}_{\mathbb{P}^1}([a])$, trong đó $[a]$ là ước của điểm $t = a$. Một đẳng cấu $\mathcal{O}_C(P_a) \to \mathcal{O}_C(P_b)$ là phép nhân với một $f \in k(t)^\times$ nào đó. Tại các điểm khác $c$, nó cho thấy rằng ước của $f$ trên $\mathbb{P}^1_k$ là điểm $a$ trừ điểm $b$, sai khác một bội của điểm $0$. Tại $c$, cả hai bó là $\mathcal{O}_{C, c}$, nên $f$ là một phần tử khả nghịch của $\mathcal{O}_{C, c}$, và điểm $0$ không xuất hiện. Vậy với $a \neq b$, ta có $f = \lambda(t - a)/(t - b)$, trong đó một nhân tử với $\infty$ được bỏ đi. Khi đó $f'(0)/f(0) = -1/a + 1/b$, với $1/\infty = 0$. Số này khác $0$ khi $a \ne b$, mâu thuẫn với $f \in \mathcal{O}_{C, c}$.

   Các bó $\mathcal{O}_C(P_a)$ có bậc $1$. Vậy bậc là một đồng cấu từ $\operatorname{Pic}(C)$ lên $\mathbb{Z}$. Lớp của $\mathcal{O}_C(P_1) \otimes \mathcal{O}_C(P_\infty)^\vee$ nằm trong hạt nhân của nó và khác $0$. Một đồng cấu từ $\mathbb{Z}$ lên $\mathbb{Z}$ là đơn ánh. Vậy $\operatorname{Pic}(C) \not\cong \mathbb{Z}$. Điều này cũng đúng với $k = \mathbb{F}_2$.
3. Cho $\mathcal{L}$ có bậc $0$, và cố định một đẳng cấu $\nu^\ast\mathcal{L} \cong \mathcal{O}_{\mathbb{P}^1}$. Tích tensor của đơn ánh $\mathcal{O}_C \to \nu_\ast\mathcal{O}_{\mathbb{P}^1}$ với $\mathcal{L}$ nhúng $\mathcal{L}$ vào $\nu_\ast\nu^\ast\mathcal{L} \cong \nu_\ast\mathcal{O}_{\mathbb{P}^1}$. Bên ngoài $c$, ảnh là toàn bộ bó này. Tại $c$, ảnh là $g\mathcal{O}_{C, c}$, và $g$ sinh ra môđun $R = k[t]_{(t)}$ trên $R$. Vậy $g$ là một phần tử khả nghịch của $R$, duy nhất sai khác các phần tử khả nghịch của $\mathcal{O}_{C, c}$. Một đẳng cấu $\nu^\ast\mathcal{L} \cong \mathcal{O}$ khác làm thay đổi $g$ bởi một hằng số. Ngược lại, mỗi phần tử khả nghịch $g$ của $R$ cho một bó như vậy. Tích của các phần tử khả nghịch ứng với tích tensor. Vậy hạt nhân của bậc là $R^\times/\mathcal{O}_{C, c}^\times$. Ánh xạ $g \mapsto g'(0)/g(0)$ là một đồng cấu $R^\times \to k$ theo quy tắc đạo hàm của một tích. Nó là toàn ánh, nhờ $g = 1 + \beta t$, và hạt nhân của nó là $\mathcal{O}_{C, c}^\times$ theo phần 1.
:::

::: solution exr:lbd-point-ideal
1. Cho $\mathfrak{m}$ là một iđêan tối đại của $k[x, y]$. Độ cao của nó là $2$. Nếu $\mathfrak{m}$ khả nghịch thì $\mathfrak{m}$ sẽ sinh ra một iđêan chính trong địa phương hóa tại $\mathfrak{m}$. Theo @thm:kpit-principal, độ cao của nó sẽ nhiều nhất là $1$.
2. Lược đồ $\widetilde{X}$ được phủ bởi hai mặt phẳng. Vậy nó là nguyên và phân tích duy nhất địa phương, và $\operatorname{Pic} = \operatorname{Cl}$. Ước $E$ là $\mathbb{P}^1_k$, và đó là một lược đồ nguyên. Phần bù của $E$ là mặt phẳng bỏ đi gốc tọa độ. Nhóm lớp của nó là $0$ và các phần tử khả nghịch của nó là các hằng số. Theo @prop:lbd-class-open, nhóm là $\mathbb{Z}E$ không có quan hệ nào.
3. Cho $C$ được cho bởi $f = f_m + f_{m + 1} + \cdots$ với các dạng $f_i$ bậc $i$ và $f_m \neq 0$, $m \geq 1$. Trên mảnh với $y = sx$, kéo lùi là $x^m(f_m(1, s) + xf_{m + 1}(1, s) + \cdots)$, và $f_m(1, s) \neq 0$. Vậy $b^{-1}(C) = mE + C'$, và $C'$ không chứa $E$. Điều kiện là $m = 1$: phần tuyến tính của $f$ khác $0$. Đây là các đường cong chính quy tại gốc tọa độ.
:::

::: hint exr:lbd-constant-maps
Những bó $\mathcal{O}(d)$ nào có thể là $\varphi^\ast\mathcal{O}(1)$? Cần bao nhiêu phương trình để mô tả tập rỗng trong $\mathbb{P}^n_k$?
:::

::: solution exr:lbd-constant-maps
Ta có $\varphi^\ast\mathcal{O}(1) \cong \mathcal{O}(d)$ với một $d \in \mathbb{Z}$ nào đó (@cor:lbd-pic-pn). Các kéo lùi của các tọa độ là các dạng $F_0, \dots, F_m$ bậc $d$ trong $S = k[x_0, \dots, x_n]$, và chúng sinh ra $\mathcal{O}(d)$. Vậy $d \geq 0$.

Giả sử $d > 0$. Không có điểm nào của $\mathbb{P}^n_k$ là một không điểm chung của các $F_i$. Theo @lem:prj-radical, một lũy thừa của mỗi $x_j$ nằm trong $I = (F_0, \dots, F_m)$. Vì $I \subseteq S_+ = (x_0, \dots, x_n)$, iđêan nguyên tố $S_+$ là tối tiểu trên $I$. Theo @thm:kpit-height, độ cao của nó nhiều nhất là $m + 1 \leq n$. Nhưng độ cao của nó là $n + 1$, mâu thuẫn.

Vậy $d = 0$, và các $F_i$ là các hằng số $c_i$, không phải tất cả đều bằng $0$. Theo @thm:lbd-maps, $\varphi$ là hợp thành của $\mathbb{P}^n_k \to \operatorname{Spec} k$ và điểm hữu tỉ $(c_0 : \dots : c_m)$.
:::

::: solution exr:lbd-two-origins
1. Đặt $X = U_1 \cup U_2$ với $U_i \cong \operatorname{Spec} k[t]$ và $U_1 \cap U_2 = \operatorname{Spec} k[t, t^{-1}]$, dán bằng ánh xạ đồng nhất. Một bó khả nghịch là tự do trên mỗi $U_i$, vì $k[t]$ là một miền iđêan chính. Vậy nó được cho bởi một phần tử khả nghịch $g_{12} = \lambda t^d$. Các phần tử khả nghịch trên $U_1$ và $U_2$ là các hằng số. Theo @prop:lbd-transition, lớp đẳng cấu được xác định bởi $d$, mỗi $d$ đều xuất hiện, và tích tensor cộng các số $d$. Vậy $\operatorname{Pic}(X) \cong \mathbb{Z}$.
2. Bó $\mathcal{O}_X(o_1)$ có các cơ sở $e_1 = t^{-1}$ trên $U_1$ và $e_2 = 1$ trên $U_2$. Vậy $e_2 = te_1$ và $d = 1$. Theo cùng cách, $\mathcal{O}_X(o_2)$ có $d = -1$. Điều này phù hợp với $\operatorname{div} t = o_1 + o_2$.
3. Các lát cắt của bó ứng với số $d$ là các cặp $(s_1, s_2)$ đa thức với $s_1 = t^ds_2$. Với $d > 0$, mỗi $s_1$ triệt tiêu tại $o_1$, và với $d < 0$, mỗi $s_2$ triệt tiêu tại $o_2$. Vậy chỉ $\mathcal{O}_X$ sinh bởi các lát cắt toàn cục. Không có bó $\mathcal{L}$ nào là dồi dào: cho $\mathcal{L}$ ứng với số $d$ và $\mathcal{F}$ ứng với số $e$. Khi đó $\mathcal{F} \otimes \mathcal{L}^n$ ứng với số $e + nd$. Với $e = 1$ và $d = 0$, số này không bao giờ bằng $0$, và với $d \ne 0$, nó bằng $0$ với nhiều nhất một $n$.
:::

::: hint exr:lbd-claborn
Với phần 1 và $\mathfrak{p} \in T$, lấy $x \in \mathfrak{p}^{-1}$ với $x \notin A$. Khi đó $x\mathfrak{p}$ là một iđêan của $A$. Vì sao nó không nằm trong $\mathfrak{p}$? Với phần 2 và $y \in J$, hãy xét iđêan gồm tất cả các $a \in A$ với $ay \in A$.
:::

::: solution exr:lbd-claborn
Các phần từ 1 đến 3 chỉ dùng A7. Khẳng định ở đầu phần 4 được lấy từ nguồn, và ta không chứng minh nó.

1. Cho $\mathfrak{p} \notin T$. Khi đó $B \subseteq A_{\mathfrak{p}}$, nên $\mathfrak{p}B \subseteq \mathfrak{p}A_{\mathfrak{p}}$ không chứa $1$. Cho $\mathfrak{p} \in T$. Vì $\mathfrak{p}^{-1} \neq A$, có một $x \in \mathfrak{p}^{-1}$ với $x \notin A$. Theo sự phân tích duy nhất, $v_{\mathfrak{q}}(x) \geq 0$ với mọi $\mathfrak{q} \neq \mathfrak{p}$. Vậy $x \in B$ và $v_{\mathfrak{p}}(x) = -1$. Iđêan $x\mathfrak{p}$ của $A$ không nằm trong $\mathfrak{p}$, vì nó chứa một phần tử với $v_{\mathfrak{p}} = 0$. Vậy $x\mathfrak{p} + \mathfrak{p} = A$, và $1 = xa + a'$ với $a, a' \in \mathfrak{p}$. Đây là một phần tử của $\mathfrak{p}B$.
2. Cho $y \in J$ và $\mathfrak{a} = \{a \in A : ay \in A\}$. Iđêan này là tích của các lũy thừa $\mathfrak{p}^{-v_{\mathfrak{p}}(y)}$ trên các $\mathfrak{p}$ với $v_{\mathfrak{p}}(y) < 0$, và tất cả các iđêan nguyên tố này thuộc $T$. Theo phần 1, $\mathfrak{a}B = B$. Vậy $1 = \sum a_ib_i$ với $a_i \in \mathfrak{a}$ và $b_i \in B$, và $y = \sum (a_iy)b_i$ với $a_iy \in J \cap A$. Do đó $J = (J \cap A)B$.

   Vậy mỗi iđêan của $B$ được sinh bởi một iđêan hữu hạn sinh của $A$, và $B$ là Noether. Nó đóng nguyên trong $K$, vì nó là một giao của các vành định giá rời rạc. Cho $Q$ là một iđêan nguyên tố khác không của $B$ và $\mathfrak{p} = Q \cap A$. Khi đó $Q = \mathfrak{p}B$. Vậy $\mathfrak{p} \neq 0$, và $\mathfrak{p}$ là tối đại trong $A$. Theo phần 1, $\mathfrak{p} \notin T$. Ngược lại, cho $\mathfrak{p} \notin T$. Iđêan $\mathfrak{p}B$ nằm trong một iđêan tối đại $Q = \mathfrak{q}B$ với $\mathfrak{q} = Q \cap A \supseteq \mathfrak{p}$. Vậy $\mathfrak{q} = \mathfrak{p}$, và $\mathfrak{p}B$ là tối đại. Do đó mọi iđêan nguyên tố khác không là tối đại. Vì $T$ không chứa tất cả các iđêan tối đại, $B \neq K$. Vậy $B$ là một miền Dedekind.
3. Quy tắc $I \mapsto IB$ là một đồng cấu từ các iđêan phân của $A$ đến các iđêan phân của $B$. Nó là toàn ánh theo phần 2 và sự phân tích duy nhất, và nó đưa các iđêan chính đến các iđêan chính. Vậy $\operatorname{Cl}(A) \to \operatorname{Cl}(B)$ xác định được và là toàn ánh. Các lớp của $\mathfrak{p} \in T$ đi đến $0$. Cho $IB = xB$ với $x \in K^\times$, và $x^{-1}I = \prod \mathfrak{p}^{n_{\mathfrak{p}}}$. Khi đó $\prod_{\mathfrak{p} \notin T}(\mathfrak{p}B)^{n_{\mathfrak{p}}} = B$, nên $n_{\mathfrak{p}} = 0$ với $\mathfrak{p} \notin T$. Vậy $[I]$ nằm trong nhóm con sinh bởi các $[\mathfrak{p}]$ với $\mathfrak{p} \in T$.
4. Cho $G$ là một nhóm abel. Với $G = 0$, lấy $\mathbb{Z}$. Với $G \ne 0$, viết $G \cong F/H$ với một nhóm abel tự do $F$ và một nhóm con $H \neq F$. Lấy $A$ với $\operatorname{Cl}(A) \cong F$ từ nguồn. Gọi $T$ là tập các iđêan tối đại có lớp thuộc $H \setminus \{0\}$. Các lớp của chúng là tất cả các phần tử của $H$ trừ $0$, nên chúng sinh ra $H$. Một lớp bên ngoài $H$ chứa một iđêan tối đại, nên $T$ không phải là tập tất cả các iđêan tối đại. Theo phần 3, $\operatorname{Cl}(B) \cong F/H \cong G$.

Trong [@claborn1966], miền $A$ đến từ một vành đa thức với vô hạn biến trên một miền Krull có nhóm lớp tự do. Ở đó một tập các phần tử nguyên tố được làm cho khả nghịch. Nhờ đó mọi iđêan nguyên tố khác không còn lại là tối đại và nhóm lớp không thay đổi. Bước chuyển từ $F$ đến $F/H$ cũng có trong nguồn, cho các miền Krull.
:::
