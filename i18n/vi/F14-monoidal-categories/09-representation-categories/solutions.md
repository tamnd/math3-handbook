---
title: "Lời giải"
source: content/F14-monoidal-categories/09-representation-categories/solutions.md
source_hash: "b1ecddf7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rphf-opening
1. Cả hai hợp thành đều đưa $v \otimes w$ đến $gw \otimes gv$.
2. Trong $D_4$ có sáu phần tử: $1$, $r^2$ và bốn phép phản xạ. Trong $Q_8$ có hai phần tử, là $1$ và $-1$.
3. Các phép đối xứng là các ma trận trực giao. Trong một cơ sở trực chuẩn, $e_1 \otimes e_1 + e_2 \otimes e_2$ là bất biến, như đối với $D_4$.
:::

::: answer chk:rphf-modules
1. Đó là đường thẳng $K$ mà mỗi $g \in G$ tác động lên như 1, tức là biểu diễn tầm thường.
2. Cho $k$ là một vectơ sinh ra $K_-$. Từ $\Delta(x) = 1 \otimes x + x \otimes g$, ta được $x (e_0 \otimes k) = -e_1 \otimes k$ và $x (k \otimes e_0) = k \otimes e_1$. Trong cả hai trường hợp, $x$ đưa vectơ cơ sở còn lại đến 0.
3. Nếu $x$ là nguyên thủy thì $x (v \otimes w) = xv \otimes w + v \otimes xw$. Nếu $x$ có kiểu nhóm thì $x (v \otimes w) = xv \otimes xw$.
:::

::: answer chk:rphf-comodules
1. Đó là không gian $K^2$ với $\rho(e_1) = e_1 \otimes 1$ và $\rho(e_2) = e_1 \otimes x + e_2 \otimes 1$. Đối với phần tử ở góc của ma trận, @eq:rphf-coefficients nói rằng $\Delta(x) = 1 \otimes x + x \otimes 1$ và $\varepsilon(x) = 0$. Các phần tử khác thì rõ ràng.
2. Ta có $\Delta(x^2) = x^2 \otimes 1 + 2 x \otimes x + 1 \otimes x^2$. Khi đặc số khác 2, đó là không gian con sinh bởi $1$, $x$ và $x^2$. Khi đặc số bằng 2, đó là không gian con sinh bởi $1$ và $x^2$.
3. Chứng minh lấy một cơ sở của $C$ và so sánh các hệ số. Một môđun trên một vành không nhất thiết có cơ sở.
:::

::: answer chk:rphf-fusion
1. Tích $s \otimes V$ là bất khả quy, vì một biểu diễn con của nó cho một biểu diễn con của $V$. Số chiều của tích là 2, và $V$ là biểu diễn bất khả quy duy nhất có số chiều này.
2. Đó là các cột của bảng đặc trưng theo thứ tự $1, s, V$: cột $(1, 1, 2)$ với trị riêng $2$, cột $(1, -1, 0)$ với $0$, và cột $(1, 1, -1)$ với $-1$.
3. Đó là $\mathbb{Z}[s] / (s^2 - 1)$ với $s$ là biểu diễn dấu.
:::

::: answer chk:rphf-indicators
1. Giá trị $\nu$ là trung bình của $\chi^2$, và $\chi^2$ cũng là một đặc trưng. Vậy $\nu = 1$ nếu $\chi^2 = 1$, và $\nu = 0$ nếu $\chi^2 \neq 1$.
2. Đó là phần tử đơn vị và ba phép chuyển vị. Hai chu trình độ dài 3 có bình phương là các chu trình độ dài 3. Vậy $\nu = \frac{1}{6} (4 \cdot 2 + 2 \cdot (-1)) = 1$.
3. Trong đẳng thức $\sigma \circ \varphi_{V, V}^{-1} = \varphi_{V, V}^{-1} \circ F(\sigma)$. Đẳng thức này chuyển dấu từ phạm trù này sang phạm trù kia.
:::

::: answer chk:rphf-integrals
1. Vì $th = ht = \varepsilon(h) t$.
2. Đẳng thức $\sum a_i \otimes \Delta(b_i) = \sum a_i \otimes b_i \otimes 1$ cho $\sum a_i \otimes b_i \in H \otimes 1$, nếu ta áp dụng $\varepsilon$ vào nhân tử ở giữa. Vậy không gian các phần tử đối bất biến là $H \otimes 1$, và $\Phi((a \otimes 1) \otimes h) = \sum a h_1 \otimes h_2$. Đây là một ánh xạ trượt, và nó khả nghịch vì $H$ có một ánh xạ đối cực.
3. Ở đây $\sum t_1 \otimes S(t_2) = \sum_g \delta_g \otimes \delta_g$. Vậy $\bar{\pi}(m) = \sum_g \delta_g \pi(\delta_g m)$. Công thức này giữ lại phần bảo toàn bậc của $\pi$ và bỏ đi phần còn lại.
:::

::: answer chk:rphf-r-matrices
1. Với $r = (\varepsilon \otimes 1)(R)$, vế trái trở thành $R$ và vế phải trở thành $(1 \otimes r) R$. Vì $R$ khả nghịch, ta có $r = 1$.
2. Khi đó $A \otimes A$ giao hoán, nên $\Delta(a) R = \Delta^{\mathrm{op}}(a) R$ và $\Delta = \Delta^{\mathrm{op}}$.
3. Với $R = 1 \otimes 1$. R-ma trận kia cho $-1$.
:::

## Bài tập

::: solution exr:rphf-fourth-power
Từ $V^3 = 1 + s + 3V$, ta được $V^4 = V + sV + 3V^2 = 2V + 3 (1 + s + V) = 3 + 3s + 5V$. Số chiều là $3 + 3 + 10 = 16 = 2^4$.
:::

::: solution exr:rphf-function-integrals
Vì $\lambda(\delta_a) = 1$ với mỗi $a$, vế trái là $\sum_b \delta_b \, \lambda(\delta_{b^{-1} a}) = \sum_b \delta_b = 1$, và vế phải là $\lambda(\delta_a) 1 = 1$. Ta có $\lambda(1) = |G|$. Số này bằng 0 khi và chỉ khi đặc số của $K$ chia hết $|G|$. Theo @thm:rphf-maschke cho đại số đối ngẫu $K[G]$, đây là các trường mà trên đó $K[G]$ không nửa đơn.
:::

::: solution exr:rphf-laurent
Đối đại số $C$ là $K[\mathbb{Z}]$ với $x^n$ ứng với $n \in \mathbb{Z}$. Theo @ex:rphf-comodules, một đối môđun là một không gian phân bậc theo $\mathbb{Z}$. Một đối môđun có số chiều 2 được cho bởi hai bậc $a \leq b$ của các vectơ cơ sở của nó. Với $V$ có các bậc $a, b$, đối môđun $V \otimes V$ có các bậc $2a, a + b, a + b, 2b$, và $V^*$ có các bậc $-a, -b$, vì $S(x) = x^{-1}$.
:::

::: solution exr:rphf-cyclic-ring
Các đặc trưng bất khả quy là $\chi_j(k) = \zeta^{jk}$ với $j = 0, 1, 2$, trong đó $\zeta = e^{2 \pi \mathrm{i} / 3}$, và $\chi_i \chi_j = \chi_{i + j}$. Vậy $R(\mathbb{Z}/3) = \mathbb{Z}[y] / (y^3 - 1)$ với $y = \chi_1$. Đối với $y$, ma trận là
$$ N = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{pmatrix} . $$
Các cột của bảng đặc trưng là $(1, \zeta^k, \zeta^{2k})$ với $k = 0, 1, 2$, và $N$ nhân cột này với $\zeta^k$.
:::

::: solution exr:rphf-sweedler-dual
1. Ta có $(gf)(v) = f(gv)$, nên $g e^0 = e^0$ và $g e^1 = -e^1$. Tiếp theo $(x e^1)(e_0) = e^1(gx e_0) = e^1(-e_1) = -1$, và tất cả các giá trị khác của $x e^0$ và $x e^1$ bằng 0. Vậy $x e^1 = -e^0$ và $x e^0 = 0$.
2. Trong $P$, mỗi vectơ riêng của $g$ mà $x$ không đưa đến 0 có trị riêng 1. Trong $P^*$, vectơ $e^1$ không bị $x$ đưa đến 0 và có trị riêng $-1$. Vậy hai môđun không đẳng cấu. Trong $P \otimes K_-$, ta có $g (e_0 \otimes k) = -e_0 \otimes k$, $g(e_1 \otimes k) = e_1 \otimes k$ và $x (e_0 \otimes k) = -e_1 \otimes k$. Vậy ánh xạ $e^1 \mapsto e_0 \otimes k$, $e^0 \mapsto e_1 \otimes k$ là một đẳng cấu.
3. Ta có $S^2(x) = S(gx) = S(x) S(g) = gxg = gxg^{-1}$, nên $v \mapsto \widehat{gv}$ là một đẳng cấu, như ta đã thấy sau @prop:rphf-dual. Ánh xạ thông thường không phải là một đẳng cấu môđun, vì $S^2(x) = -x$ và $h \hat{v}$ là ảnh của $S^2(h) v$. Với $h = x$ và $v = e_0$, hai vế khác nhau một dấu.
:::

::: solution exr:rphf-fusion-d4
Gọi $E$ là tổng của bốn đường thẳng. Khi đó $V^2 = E$ và $E V = 4V$. Bằng quy nạp, $V^{2m} = 4^{m - 1} E$ và $V^{2m - 1} = 4^{m - 1} V$ với $m \geq 1$. Vậy trong một lũy thừa chẵn, mỗi đường thẳng có bội $4^{m - 1}$ và $V$ không xuất hiện, còn trong một lũy thừa lẻ, chỉ có $V$ xuất hiện.
:::

::: solution exr:rphf-subcomodule
1. Theo luật thứ nhất, $\Delta(\varphi_f(v)) = \sum f(v_0) v_1 \otimes v_2 = \sum \varphi_f(v_0) \otimes v_1 = (\varphi_f \otimes 1)(\rho(v))$. Theo luật thứ hai, $\varepsilon(\varphi_f(v)) = f\bigl( \sum v_0 \varepsilon(v_1) \bigr) = f(v)$.
2. Với cơ sở đối ngẫu $e^1, \dots, e^n$, ánh xạ $v \mapsto (\varphi_{e^1}(v), \dots, \varphi_{e^n}(v))$ là một ánh xạ đối môđun. Nếu $v$ được đưa đến 0 thì $e^i(v) = \varepsilon(\varphi_{e^i}(v)) = 0$ với mọi $i$, nên $v = 0$. Với khẳng định thứ hai, lấy $f \neq 0$. Khi đó $\varphi_f \neq 0$, và hạt nhân của nó là một đối môđun con, theo lập luận thông thường cho một ánh xạ trên một trường. Vậy hạt nhân là 0.
:::

::: solution exr:rphf-tensor-coefficients
Hệ số $c_{ij}$ là $\varphi_f(e_j)$ với $f = e^i$ trong @exr:rphf-subcomodule. Vậy $C(V)$ là không gian con sinh bởi tất cả các $\varphi_f(v)$ với $f \in V^*$ và $v \in V$, và không cần cơ sở nào. Một cơ sở của $V \oplus W$ ghép từ các cơ sở của $V$ và $W$ có các hệ số của $V$, các hệ số của $W$ và các số không. Theo @eq:rphf-comodule-tensor, $\rho(e_j \otimes e'_l) = \sum_{i, k} e_i \otimes e'_k \otimes c_{ij} c'_{kl}$. Vậy các hệ số của $V \otimes W$ là các tích $c_{ij} c'_{kl}$, và chúng sinh ra không gian của tất cả các tổ hợp của các tích $ab$.
:::

::: solution exr:rphf-modular
1. Ta có $\varepsilon(t) = p = 0$ và $t^2 = \varepsilon(t) t = 0$. Đặt $y = g - 1$. Trong $K[z]$, ta có $(z - 1)^p = z^p - 1$, nên $(z - 1)^{p - 1} = (z^p - 1) / (z - 1) = 1 + z + \dots + z^{p - 1}$. Bây giờ thay $z = g$.
2. Đại số này là $K[y] / (y^p)$ với cơ sở $1, y, \dots, y^{p - 1}$. Cho $a \neq 0$ thuộc môđun con $N$, và gọi $y^i$ là lũy thừa thấp nhất trong $a$. Khi đó $y^{p - 1 - i} a$ là một bội khác 0 của $y^{p - 1} = t$. Nếu $N$ là một phần bù của $K t$ thì $N \neq 0$, nên $t \in N$, mâu thuẫn.
:::

::: solution exr:rphf-z2-matrices
Các $p_i$ thỏa mãn $p_0 + p_1 = 1$, $p_i^2 = p_i$ và $p_0 p_1 = 0$. Trên $V_i \otimes W_j$, phần tử $R$ tác động bởi $r_{ij}$. Phép đối nhân là $\Delta(p_i) = \sum_{a + b = i} p_a \otimes p_b$, với $a + b$ tính trong $\mathbb{Z}/2$. Các hệ số của $p_a \otimes p_b \otimes p_c$ trong @eq:rphf-r-hexagons là
$$ r_{a + b, c} = r_{ac} \, r_{bc} , \qquad r_{a, b + c} = r_{ac} \, r_{ab} . $$
Vì $R$ khả nghịch, không có $r_{ij}$ nào bằng 0. Vậy $r_{0c} = r_{0c}^2$ cho $r_{0c} = 1$, và tương tự $r_{a0} = 1$. Cuối cùng $r_{11}^2 = r_{01} = 1$, nên $r_{11} = 1$ hoặc $r_{11} = -1$. Cả hai giá trị đều thỏa mãn các đẳng thức, và @eq:rphf-r-intertwiner đúng vì đại số này giao hoán và đối giao hoán. Hai phần tử đó là $1 \otimes 1$ và @eq:rphf-super.
:::

::: solution exr:rphf-sweedler-r
1. Với $p_0, p_1$ như trong @exr:rphf-z2-matrices, ta có $R_0 = p_0 \otimes 1 + p_1 \otimes g$. Bây giờ $xg = -gx$ cho $(1 \otimes x) R_0 = p_0 \otimes x - p_1 \otimes gx$. Vì $p_0 g = p_0$ và $p_1 g = -p_1$, phần tử này là $R_0 (g \otimes x)$. Đẳng thức kia là ảnh gương, vì $R_0 = 1 \otimes p_0 + g \otimes p_1$. Ta cũng dùng hai đẳng thức này dưới dạng $(g \otimes x) R_0 = R_0 (1 \otimes x)$ và $(x \otimes g) R_0 = R_0 (x \otimes 1)$, vì $R_0$ giao hoán với $g \otimes 1$ và $1 \otimes g$.
2. Với $a = g$: các phần tử $R_0$ và $u$ giao hoán với $g \otimes g$. Với $a = x$, ta có
$$ R_0 \, \Delta(x) = R_0 (1 \otimes x) + R_0 (x \otimes g) = (g \otimes x + x \otimes 1) R_0 = \Delta^{\mathrm{op}}(x) R_0 . $$
Hơn nữa $u \, \Delta(x) = 0 = \Delta(x) u$, vì mỗi hạng tử chứa $x^2$ hoặc $x g x = -g x^2$. Vậy $R_b \Delta(x) = R_0 \Delta(x) = R_0 \Delta(x) (1 \otimes 1 + bu) = \Delta^{\mathrm{op}}(x) R_b$. Các phần tử $a$ thỏa mãn @eq:rphf-r-intertwiner tạo thành một đại số con, vì $\Delta$ và $\Delta^{\mathrm{op}}$ là các đồng cấu, và $g$ cùng với $x$ sinh ra $H$.
3. Với $R_0$, các đẳng thức đúng trong các lũy thừa tensor của $K[\mathbb{Z}/2]$, theo @prop:rphf-super. Đặt $w = x \otimes g \otimes gx$. Khi đó $(\Delta \otimes 1)(u) = u_{23} + w$, và vì $\Delta(gx) = g \otimes gx + gx \otimes 1$, ta cũng có $(1 \otimes \Delta)(u) = w + u_{12}$. Theo phần 1, $(1 \otimes gx) R_0 = R_0 (g \otimes gx)$, nên $u_{13} (R_0)_{23} = (R_0)_{23} w$. Tương tự $u_{13} (R_0)_{12} = (R_0)_{12} w$. Do đó
$$ \begin{aligned} (R_b)_{13} (R_b)_{23} &= (R_0)_{13} (R_0)_{23} (1 + bw) (1 + b u_{23}) , \\ (R_b)_{13} (R_b)_{12} &= (R_0)_{13} (R_0)_{12} (1 + bw) (1 + b u_{12}) . \end{aligned} $$
Ở đây $w u_{23} = 0$ vì $(gx)^2 = 0$, và $w u_{12} = 0$ vì $x^2 = 0$. Vậy cả hai tích đúng là những gì @eq:rphf-r-hexagons đòi hỏi. Với khẳng định cuối cùng, $R_0$ không thay đổi qua phép đổi chỗ và $R_0^2 = 1$. Theo phần 1,
$$ (gx \otimes x) R_0 = (gx \otimes 1) R_0 (g \otimes x) = R_0 (gx \otimes g) (g \otimes x) = R_0 (gxg \otimes gx) = -R_0 u . $$
Vậy $(R_b)_{21} R_b = R_0 (1 + b \, gx \otimes x) R_0 (1 + bu) = R_0^2 (1 - bu) (1 + bu) = 1$, vì $u^2 = 0$. Nếu áp dụng phép đổi chỗ vào đẳng thức này, ta được $R_b (R_b)_{21} = 1$, nên $R_b$ khả nghịch.
:::

::: solution exr:rphf-taft
1. Đặt $t = \sum_{j = 0}^{n - 1} g^j x^{n - 1}$. Khi đó $gt = t = \varepsilon(g) t$. Hệ thức $gx = qxg$ cho $x g^j = q^{-j} g^j x$, nên $xt = \sum_j q^{-j} g^j x^n = 0 = \varepsilon(x) t$. Các phần tử $h$ với $ht = \varepsilon(h) t$ tạo thành một đại số con, và $g$ cùng với $x$ sinh ra $H$. Vậy $t$ là một tích phân trái. Phần tử này khác 0, vì các $g^j x^{n - 1}$ là các bội của những phần tử cơ sở khác nhau. Vì $n \geq 2$, ta có $\varepsilon(t) = 0$, và @thm:rphf-maschke áp dụng được.
2. Cho $M$ là một môđun đơn. Hạt nhân của $x$ trên $M$ là một môđun con, vì $xv = 0$ cho $x g v = q^{-1} g x v = 0$. Hạt nhân này khác 0, vì $x^n = 0$. Vậy nó là $M$. Nếu $H$ nửa đơn thì $H$ là một tổng của các môđun đơn, và $x$ tác động lên $H$ bởi 0. Nhưng $x \cdot 1 = x \neq 0$.
:::

::: solution exr:rphf-faithful
Gọi $a_1 = \chi(1), a_2, \dots, a_m$ là các giá trị của $\chi$, và cho $\psi$ là một đặc trưng bất khả quy. Bội của $\psi$ trong $V^{\otimes n}$ là $\frac{1}{|G|} \sum_k a_k^n s_k$ với $s_k = \sum_{\chi(g) = a_k} \overline{\psi(g)}$. Giả sử bội này bằng 0 với $n = 0, \dots, m - 1$. Đây là $m$ phương trình tuyến tính đối với $s_1, \dots, s_m$, và ma trận $(a_k^n)$ của chúng là một ma trận Vandermonde với các $a_k$ khác nhau, nên nó khả nghịch. Do đó $s_1 = 0$. Số $\chi(g)$ là một tổng của $\chi(1)$ căn của đơn vị, là các trị riêng của $g$. Nếu số này bằng $\chi(1)$ thì tất cả các căn đó bằng 1. Vì $g$ tác động bởi một ma trận chéo hóa được, nó tác động như ánh xạ đồng nhất, và $g = 1$. Vậy $s_1 = \overline{\psi(1)} \neq 0$, mâu thuẫn.
:::

::: hint exr:rphf-sub-hopf
Viết $g \sim h$ nếu $f(g) = f(h)$ với mọi $f \in A$. Trước hết hãy chỉ ra rằng $A$ chứa hàm bằng 1 trên một lớp và bằng 0 trên các lớp khác.
:::

::: solution exr:rphf-sub-hopf
*Đại số.* Mỗi $f \in A$ là hằng trên các lớp của $\sim$. Cho $C$ và $D$ là hai lớp khác nhau. Có $f \in A$ với $f(C) \neq f(D)$, và khi đó $(f - f(D)) / (f(C) - f(D))$ là một phần tử của $A$ có giá trị 1 trên $C$ và 0 trên $D$. Với một $C$ cố định, ta nhân các hàm này trên tất cả các $D \neq C$. Tích thu được bằng 1 trên $C$ và bằng 0 trên các lớp khác. Vậy $A$ là không gian của tất cả các hàm là hằng trên các lớp.

*Nhóm.* Với $f \in A$, viết $\Delta(f) = \sum f_1 \otimes f_2$ với $f_1, f_2 \in A$. Khi đó $f(gk) = \sum f_1(g) f_2(k)$. Vậy $g \sim g'$ và $k \sim k'$ cho $gk \sim g'k'$. Gọi $N$ là lớp của $1$. Lớp này đóng đối với phép nhân, và vì $G$ hữu hạn, nó là một nhóm con. Với $n \in N$, ta có $gng^{-1} \sim g 1 g^{-1} = 1$, nên $N$ là chuẩn tắc. Cuối cùng, $g \sim h$ đúng khi và chỉ khi $g^{-1} h \sim 1$, nên các lớp là các lớp kề của $N$. Do đó $A$ là không gian các hàm trên $G/N$, và $\dim A = |G| / |N|$.
:::

::: solution exr:rphf-lean
Ba ánh xạ trong đề bài được hợp thành theo thứ tự $\Delta$, rồi hai tác động, rồi $f \otimes g$.

```lean
import Mathlib.RingTheory.Bialgebra.Basic
import Mathlib.RingTheory.Coalgebra.GroupLike
import Mathlib.RingTheory.TensorProduct.Maps
import Mathlib.Algebra.Algebra.Bilinear
open scoped TensorProduct

variable (K A V W : Type*) [Field K] [Ring A] [Bialgebra K A]
  [AddCommGroup V] [Module K V] [Module A V] [IsScalarTower K A V]
  [AddCommGroup W] [Module K W] [Module A W] [IsScalarTower K A W]

noncomputable def tensorAction : A →ₐ[K] Module.End K (V ⊗[K] W) :=
  (Module.endTensorEndAlgHom.comp
    (Algebra.TensorProduct.map (Algebra.lsmul K K V) (Algebra.lsmul K K W))).comp
    (Bialgebra.comulAlgHom K A)

example (g : A) (hg : IsGroupLikeElem K g) (v : V) (w : W) :
    tensorAction K A V W g (v ⊗ₜ w) = (g • v) ⊗ₜ (g • w) := by
  simp only [tensorAction, AlgHom.comp_apply, Bialgebra.comulAlgHom_apply,
    hg.comul_eq_tmul_self]
  rfl
```
:::
