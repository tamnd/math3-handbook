---
title: "Toán tử liên hợp"
source: content/N12-spectral-theory/02-self-adjointness/02-sadj-adjoint.md
source_hash: "9c755700"
translator: agent
reviewed_by: ""
---

Với một toán tử bị chặn $T$ trên $\mathcal{H}$, toán tử liên hợp là toán tử có $\langle T^* y, x \rangle = \langle y, T x \rangle$ với mọi $x, y$ (@def:sptr-hilbert-adjoint). Với một toán tử có miền xác định, ta giữ công thức này và hỏi với những $y$ nào nó có nghĩa.

::: definition def:sadj-adjoint (Toán tử liên hợp của toán tử có miền xác định trù mật)
Cho $A$ là một toán tử trong $\mathcal{H}$ có miền xác định $D(A)$ trù mật. Gọi $D(A^*)$ là tập các $y \in \mathcal{H}$ mà có một $z \in \mathcal{H}$ với
$$ \langle y, A x \rangle = \langle z, x \rangle \quad \text{với mọi } x \in D(A) , $$ {#eq:sadj-adjoint}
và đặt $A^* y = z$. Toán tử $A^*$ với miền xác định $D(A^*)$ là **toán tử liên hợp của toán tử có miền xác định trù mật** $A$, hay toán tử liên hợp của $A$.
:::

Vectơ $z$ là duy nhất, vì một vectơ trực giao với tập trù mật $D(A)$ là $0$. Đây là lý do ta yêu cầu $D(A)$ trù mật. Tính duy nhất làm cho $A^*$ là một toán tử tuyến tính. Theo định lý Riesz-Fréchet (@thm:hilb-riesz-frechet), $y \in D(A^*)$ khi và chỉ khi $|\langle y, A x \rangle| \le C \lVert x \rVert$ với một $C$ nào đó và mọi $x \in D(A)$. Nếu $A$ bị chặn và $D(A) = \mathcal{H}$, định nghĩa cho toán tử liên hợp của @def:sptr-hilbert-adjoint, với $D(A^*) = \mathcal{H}$.

Hai quy tắc suy ra ngay từ @eq:sadj-adjoint. Nếu $A \subset B$ và $D(A)$ trù mật, thì $B^* \subset A^*$: một toán tử lớn hơn cho nhiều điều kiện hơn trong @eq:sadj-adjoint, nên ít $y$ thỏa chúng hơn. Và $(\lambda A)^* = \bar\lambda A^*$ với $\lambda \ne 0$.

::: example ex:sadj-multiplication-adjoint (Một toán tử nhân)
Cho $(X, \mu)$ là một không gian độ đo $\sigma$-hữu hạn và $g$ là một hàm đo được trên $X$. Cho $M_g f = g f$ trên $D(M_g) = \{ f \in L^2(\mu) : g f \in L^2(\mu) \}$, trù mật theo @prop:ubd-multiplication-dense. Khi đó $M_g^* = M_{\bar g}$, với cùng miền xác định. Bao hàm $M_{\bar g} \subset M_g^*$ là đồng nhất thức $\int \overline{\bar g h} \, f \, d\mu = \int \bar h \, g f \, d\mu$; bao hàm kia là @exr:sadj-multiplication-adjoint. Nói riêng, $M_g^* = M_g$ khi $g$ là hàm thực.
:::

## Đạo hàm yếu

Với các toán tử vi phân, ta cần một sự kiện về các hàm có tích phân với mọi đạo hàm cấp $m$ của các hàm thử triệt tiêu.

::: lemma lem:sadj-weak-derivative (Hàm có đạo hàm yếu triệt tiêu)
Cho $(a, b)$ là một khoảng bị chặn, $m \in \{1, 2\}$, và $g \in L^2(a, b)$ với $\int_a^b \bar g \, \varphi^{(m)} \, dx = 0$ với mọi $\varphi \in C_c^\infty(a, b)$. Khi đó $g$ bằng hầu khắp nơi một đa thức có bậc nhỏ hơn $m$.
:::

::: proof
Cố định $\psi_0 \in C_c^\infty(a, b)$ với $\int \psi_0 = 1$. Với $\chi \in C_c^\infty(a, b)$, hàm $\chi - (\int \chi) \psi_0$ có tích phân $0$, nên nó là $\varphi'$ với $\varphi(x) = \int_a^x (\chi - (\int \chi) \psi_0)$, hàm này nằm trong $C_c^\infty(a, b)$. Với $m = 1$, giả thiết cho $\varphi$ này cho $\int (\bar g - k) \chi = 0$ với $k = \int \bar g \, \psi_0$. Vì $C_c^\infty(a, b)$ trù mật trong $L^2(a, b)$, $\bar g = k$ hầu khắp nơi. Với $m = 2$, giả thiết cho cùng $\varphi$ đó cho $\int \bar g \, \chi' = c \int \chi$ với $c = \int \bar g \, \psi_0'$. Vì $\int x \chi' = - \int \chi$, hàm $\bar g + c x$ thỏa giả thiết với $m = 1$, nên nó là hằng số.
:::

::: example ex:sadj-momentum-adjoint (Toán tử liên hợp của động lượng cực tiểu)
Cho $A_c = -i \frac{d}{dx}$ trên $C_c^\infty(0, 1)$, như trong @sec:sadj-opening. Ta chỉ ra rằng $A_c^* = A_{\max}$, toán tử $-i \frac{d}{dx}$ trên $H^1(0, 1)$.

Các hàm trong $H^1(0, 1)$ liên tục tuyệt đối, nên tích phân từng phần đúng cho chúng. Nếu $v \in H^1(0, 1)$ và $u \in C_c^\infty(0, 1)$, các số hạng biên triệt tiêu và $\langle v, A_c u \rangle = \langle -i v', u \rangle$. Vậy $A_{\max} \subset A_c^*$.

Đảo lại, cho $v \in D(A_c^*)$, $w = A_c^* v$ và $W(x) = \int_0^x w$. Với $\varphi \in C_c^\infty(0, 1)$, tích phân từng phần cho $\int \bar w \varphi = - \int \bar W \varphi'$, và @eq:sadj-adjoint nói rằng $\int \bar w \varphi = -i \int \bar v \varphi'$. Trừ hai đẳng thức, $\int \overline{(i v + W)} \, \varphi' = 0$ với mọi $\varphi$. Theo @lem:sadj-weak-derivative với $m = 1$, $i v + W = c$ là hằng số, nên $v = i W - i c$ nằm trong $H^1(0, 1)$ và $v' = i w$, tức là $w = -i v'$.
:::

## Đồ thị của toán tử liên hợp

Nhắc lại rằng đồ thị $\Gamma(A)$ của Chương 1 nằm trong không gian Hilbert $\mathcal{H} \oplus \mathcal{H}$. Cho $J(x, y) = (-y, x)$. Khi đó $J$ là unita và $J^2 = -1$.

::: proposition prop:sadj-adjoint-graph (Đồ thị của toán tử liên hợp)
Cho $D(A)$ trù mật. Khi đó $\Gamma(A^*) = (J \Gamma(A))^\perp$. Nói riêng, $A^*$ là đóng.
:::

Chứng minh là @exr:sadj-adjoint-graph: điều kiện $(y, z) \perp J(x, A x) = (-A x, x)$ là điều kiện $\langle y, A x \rangle = \langle z, x \rangle$ của @eq:sadj-adjoint. Một phần bù trực giao là đóng, nên $A^*$ là đóng. @fig:sadj-graph cho thấy hình ảnh với $\mathcal{H} = \mathbb{R}$.

::: figure fig:sadj-graph {fig=n12-sadj-graph width=0.85}
Trái: trong $\mathbb{R} \oplus \mathbb{R}$, đồ thị của $A x = \frac{1}{2} x$, ảnh của nó qua $J$, tức là đồ thị quay đi một góc vuông, và phần bù trực giao của ảnh này, tức là đồ thị của $A^*$. Ở đây $A^* = A$. Phải: bao đóng của một đồ thị chứa một vectơ $(0, z)$ với $z \ne 0$ thì không là đồ thị của một toán tử.
:::

::: theorem thm:sadj-closable (Tính đóng hóa được và toán tử liên hợp)
Cho $A$ có miền xác định trù mật.

1. $A$ đóng hóa được khi và chỉ khi $D(A^*)$ trù mật.
2. Nếu $A$ đóng hóa được, thì $\bar A = A^{**}$ và $(\bar A)^* = A^*$.
:::

::: proof
Vì $J$ là unita, nó đưa các phần bù trực giao thành các phần bù trực giao, và $J^{-1} = -J$ đưa một không gian con lên $J$ của nó. Theo @prop:sadj-adjoint-graph, $\Gamma(A^*) = J (\Gamma(A)^\perp)$, nên $\Gamma(A)^\perp = J \Gamma(A^*)$, và theo @thm:hilb-decomposition
$$ \overline{\Gamma(A)} = \Gamma(A)^{\perp\perp} = (J \Gamma(A^*))^\perp . $$ {#eq:sadj-graph-closure}
Giả sử $D(A^*)$ trù mật. Khi đó @prop:sadj-adjoint-graph áp dụng được cho $A^*$, và vế phải của @eq:sadj-graph-closure là $\Gamma(A^{**})$. Vậy bao đóng của đồ thị là đồ thị của một toán tử, $A$ đóng hóa được, và $\bar A = A^{**}$.

Giả sử $D(A^*)$ không trù mật, và chọn $z \ne 0$ trực giao với $D(A^*)$. Với $y \in D(A^*)$, $\langle (0, z), (-A^* y, y) \rangle = \langle z, y \rangle = 0$, nên $(0, z) \in (J \Gamma(A^*))^\perp = \overline{\Gamma(A)}$. Một không gian con đóng chứa $(0, z)$ với $z \ne 0$ không là một đồ thị, nên $A$ không đóng hóa được (@prop:ubd-closable-criterion).

Cuối cùng, một tập và bao đóng của nó có cùng phần bù trực giao, và $J \overline{\Gamma(A)} = \overline{J \Gamma(A)}$. Vậy $\Gamma((\bar A)^*) = (J \Gamma(\bar A))^\perp = (J \Gamma(A))^\perp = \Gamma(A^*)$.
:::

Chẳng hạn, $A_{\max}^* = A_c^{**} = \bar A_c$ theo @ex:sadj-momentum-adjoint, và @exr:sadj-derivative-adjoint tính nó trực tiếp.

## Hạt nhân, tổng và tích

::: proposition prop:sadj-kernel-range (Hạt nhân của toán tử liên hợp)
Nếu $D(A)$ trù mật, thì $\ker A^* = (\operatorname{ran} A)^\perp$.
:::

::: proof
Một vectơ $y$ nằm trong $\ker A^*$ khi và chỉ khi @eq:sadj-adjoint đúng với $z = 0$, tức là $\langle y, A x \rangle = 0$ với mọi $x \in D(A)$.
:::

Đây là @prop:sptr-kernel-range cho các toán tử có miền xác định. Vì $(\operatorname{ran} A)^{\perp\perp}$ là bao đóng của $\operatorname{ran} A$, ảnh của $A$ trù mật khi và chỉ khi $A^*$ là đơn ánh. Ta dùng điều này với $A - z$ thay cho $A$, cùng với phần 3 của @prop:sadj-sum-product.

::: proposition prop:sadj-sum-product (Tổng và tích)
Cho $A$ và $B$ là các toán tử trong $\mathcal{H}$.

1. Nếu $D(A + B) = D(A) \cap D(B)$ trù mật, thì $A^* + B^* \subset (A + B)^*$.
2. Nếu $D(A)$, $D(B)$ và $D(B A)$ trù mật, thì $A^* B^* \subset (B A)^*$.
3. Nếu $D(A)$ trù mật và $B$ bị chặn với $D(B) = \mathcal{H}$, thì $(A + B)^* = A^* + B^*$ và $(B A)^* = A^* B^*$. Nói riêng, $(A - z)^* = A^* - \bar z$ với $z \in \mathbb{C}$.
:::

::: proof
Với $y \in D(A^*) \cap D(B^*)$ và $x \in D(A) \cap D(B)$, $\langle y, (A + B) x \rangle = \langle (A^* + B^*) y, x \rangle$; đây là phần 1. Với $y \in D(A^* B^*)$, tức là $y \in D(B^*)$ với $B^* y \in D(A^*)$, và $x \in D(B A)$, $\langle y, B A x \rangle = \langle B^* y, A x \rangle = \langle A^* B^* y, x \rangle$; đây là phần 2.

Với phần 3, $D(B^*) = \mathcal{H}$. Nếu $y \in D((A + B)^*)$, thì $x \mapsto \langle y, A x \rangle = \langle y, (A + B) x \rangle - \langle B^* y, x \rangle$ bị chặn trên $D(A)$, nên $y \in D(A^*)$. Nếu $y \in D((B A)^*)$, thì $D(B A) = D(A)$ và $x \mapsto \langle B^* y, A x \rangle = \langle y, B A x \rangle$ bị chặn, nên $B^* y \in D(A^*)$. Trong cả hai trường hợp, miền xác định của toán tử liên hợp không lớn hơn miền xác định của vế phải, và các phần 1 và 2 cho điều còn lại.
:::

Các bao hàm có thể là thực sự. Cho $A$ có miền xác định trù mật và không bị chặn, và $B = -A$. Khi đó $(A + B)^* = 0$ trên $\mathcal{H}$, còn $A^* + B^*$ là $0$ trên $D(A^*)$. Và $D(A^*) \ne \mathcal{H}$: nếu không, $A^*$ sẽ đóng và xác định khắp nơi, nên bị chặn, và $A \subset A^{**}$ cũng vậy.

::: check chk:sadj-adjoint
1. Cho $A$ bị chặn với miền xác định trù mật $D \ne \mathcal{H}$. $A^*$ là gì, và $\bar A$ là gì?
2. Vì sao $(\bar A_c - z)^* = A_{\max} - \bar z$, và khi đó @prop:sadj-kernel-range nói gì về ảnh của $\bar A_c - z$?
:::
