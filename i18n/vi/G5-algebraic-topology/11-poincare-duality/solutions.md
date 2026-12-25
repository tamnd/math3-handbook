---
title: "Lời giải"
source: content/G5-algebraic-topology/11-poincare-duality/solutions.md
source_hash: "dca1a1f4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pdual-examples
1. Các ô đối ngẫu là $4$ đỉnh ở tâm các tam giác, $6$ cạnh, mỗi cạnh cắt ngang một cạnh cũ, và $4$ ô $2$ chiều. Mỗi đỉnh nằm trên $3$ cạnh, nên ô đối ngẫu của nó là một tam giác. Chúng lại lập thành mặt của một tứ diện: tứ diện là đối ngẫu của chính nó.
2. Ô đối ngẫu của nó là một ngũ giác, và $5$ tam giác gặp đỉnh đó, mỗi tam giác ứng với một góc của ngũ giác.
3. Với hệ số trong $\mathbb{Z}/2$, các dấu không quan trọng. Đối biên của $s^*$ là tổng các đơn hình chứa $s$ làm một mặt. Biên của ô đối ngẫu của $s$ là tổng các ô đối ngẫu của chính các đơn hình đó.
:::

::: answer chk:pdual-orientation
1. Cho $a < x < b$. Ánh xạ biên gửi $H_1(\mathbb{R} \mid x)$ lên hạch của phép tăng của $H_0(\mathbb{R} \setminus x) \cong \mathbb{Z}^2$, được sinh bởi $[b] - [a]$. Hai định hướng địa phương là $\pm ([b] - [a])$: “sang phải” và “sang trái”.
2. Một đa tạp liên thông có nhóm cơ bản cấp lẻ thì không có nhóm con chỉ số $2$, nên phần 4 của @prop:pdual-orientation-cover áp dụng được.
3. Mỗi đường tròn có hai định hướng, và chúng có thể được chọn độc lập. Vậy $M$ có $4$ định hướng, và $\hat{M}$ có $4$ thành phần, hai thành phần trên mỗi đường tròn.
:::

::: answer chk:pdual-fundamental-class
1. Một định hướng của $M$ hạn chế được lên một tập con mở $U$, vì các hình cầu trong $U$ là các hình cầu trong $M$ và phép cắt bỏ đồng nhất các nhóm địa phương. Nếu một đa tạp đóng liên thông là định hướng được, thì phần 1 của @thm:pdual-top-homology sẽ cho $H_n(M) \cong \mathbb{Z}$.
2. $[S^2] = \pm ([1, 2, 3] - [0, 2, 3] + [0, 1, 3] - [0, 1, 2])$, biên của đơn hình đặc $[0, 1, 2, 3]$.
3. Có. Theo @prop:cell-rpn, $H_3(\mathbb{R}P^3) \cong \mathbb{Z}$, vì $3$ lẻ. Theo phần 2 của @thm:pdual-top-homology, một đa tạp đóng liên thông không định hướng được $3$ chiều có $H_3 = 0$.
:::

::: answer chk:pdual-cap
1. $\varphi \frown \sigma = \varphi([v_0, v_1, v_2]) \, [v_2, v_3]$.
2. Ở đây $p = 0$ và $\varphi \frown \sigma = \varphi(v_0) [v_0, v_1]$, nên $\partial (\varphi \frown \sigma) = \varphi(v_0) (v_1 - v_0)$. Ở phía còn lại, $\varphi \frown \partial \sigma = \varphi(v_1) v_1 - \varphi(v_0) v_0$ và $\delta \varphi \frown \sigma = (\varphi(v_1) - \varphi(v_0)) v_1$. Hiệu của chúng là $\varphi(v_0) (v_1 - v_0)$.
3. Theo phần 3, $(\alpha \smile \beta) \frown [T] = \beta \frown (\alpha \frown [T]) = \beta \frown [b]$. Đây là một lớp trong $H_0(T)$, và phép tăng của nó là $\beta(b) = 1$ theo @eq:pdual-cap-top, nên nó bằng $[\mathrm{pt}]$. Theo @eq:cup-torus, $\alpha \smile \beta = \gamma$, và $\gamma \frown [T] = [\mathrm{pt}]$ theo phép tính của Mục 11.4.
:::

::: answer chk:pdual-duality
1. Theo @eq:pdual-hc-rn, $H^1_c(\mathbb{R}) \cong \mathbb{Z}$ và các nhóm khác bằng $0$. Đối ngẫu nói rằng $H^0_c(\mathbb{R}) \cong H_1(\mathbb{R}) = 0$ và $H^1_c(\mathbb{R}) \cong H_0(\mathbb{R}) \cong \mathbb{Z}$.
2. $H^2(M) \cong H_1(M) \cong \mathbb{Z}$ theo @thm:pdual-closed. Ngoài ra $H_2(M) \cong H^1(M) \cong \operatorname{Hom}(H_1(M), \mathbb{Z}) \cong \mathbb{Z}$ theo @eq:coh-uct-z, vì $H_0(M)$ tự do.
3. $\mathbb{R}^n$ không compact, nên $H^n_c$ là một giới hạn trên các tập compact chứ không phải $H^n$ của toàn không gian. Thật ra $H^n(\mathbb{R}^n) = 0$, vì $\mathbb{R}^n$ co rút được, trong khi $H^n_c(\mathbb{R}^n) \cong \mathbb{Z}$.
:::

::: answer chk:pdual-consequences
1. $b_0 = b_4 = 1$, $b_1 = b_3 = 1$ và $b_2 = 3$, nên $\chi(M) = 1 - 1 + 3 - 1 + 1 = 3$.
2. Ma trận có hai khối $\left( \begin{smallmatrix} 0 & 1 \\ -1 & 0 \end{smallmatrix} \right)$ trên đường chéo và các số không ở chỗ khác. Định thức của nó là $1 \cdot 1 = 1$.
3. Phép ghép cặp $H^2(\mathbb{C}P^2) \times H^2(\mathbb{C}P^2) \to \mathbb{Z}$. Ma trận của nó là $(\langle x \smile x, [\mathbb{C}P^2] \rangle)$, và nó có định thức $\pm 1$.
:::

## Bài tập

::: solution exr:pdual-torus-form
$Q_T(2 \alpha + \beta, \alpha + \beta) = 2 Q_T(\alpha, \beta) + Q_T(\beta, \alpha) = 2 - 1 = 1$, vì $Q_T(\alpha, \alpha) = Q_T(\beta, \beta) = 0$. $Q_T(\alpha + \beta, \alpha + \beta) = 0$, vì dạng này là thay phiên. Trong cơ sở $u = \alpha + \beta$, $v = \beta$, ta có $Q_T(u, v) = Q_T(\alpha, \beta) = 1$ và $Q_T(v, u) = -1$. Vậy ma trận lại là $\left( \begin{smallmatrix} 0 & 1 \\ -1 & 0 \end{smallmatrix} \right)$, với định thức $1$.
:::

::: solution exr:pdual-three-manifold
$H_0 = \mathbb{Z}$, $H_3 = \mathbb{Z}$, $H_1 = \mathbb{Z}^2$ và $H_2 \cong H^1 \cong \operatorname{Hom}(H_1, \mathbb{Z}) \cong \mathbb{Z}^2$. Theo @eq:coh-uct-z, $H^0 = \mathbb{Z}$, $H^1 = \mathbb{Z}^2$, $H^2 = \mathbb{Z}^2$ và $H^3 = \mathbb{Z}$.

Với $H_1 = \mathbb{Z}^2 \oplus \mathbb{Z}/3$, vẫn có $H_2 \cong H^1 \cong \mathbb{Z}^2$, tự do. Khi đó $H^2 \cong \mathbb{Z}^2 \oplus \mathbb{Z}/3$, trong đó phần xoắn dịch lên từ $H_1$, và $H^3 \cong \mathbb{Z}$. Điều này phù hợp với $H^2 \cong H_1$ từ @thm:pdual-closed.
:::

::: solution exr:pdual-cpn-betti
$\mathbb{C}P^2$ có $1, 0, 1, 0, 1$ và $\mathbb{C}P^3$ có $1, 0, 1, 0, 1, 0, 1$. Cả hai đọc như nhau từ hai đầu. $\mathbb{C}P^n$ có $n + 1$ ô, tất cả đều có số chiều chẵn, nên $\chi(\mathbb{C}P^n) = n + 1$.
:::

::: solution exr:pdual-lean-det
Công thức $\det \left( \begin{smallmatrix} a & b \\ c & d \end{smallmatrix} \right) = a d - b c$ cho $0 \cdot 0 - 1 \cdot (-1) = 1$.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic

example : Matrix.det !![(0 : ℤ), 1; -1, 0] = 1 := by
  rw [Matrix.det_fin_two_of]
  norm_num
```
:::

::: solution exr:pdual-rp2
Theo @prop:coh-rpn, $H^\bullet(\mathbb{R}P^2) = \mathbb{Z}, 0, \mathbb{Z}/2$. Vậy $H^0 = \mathbb{Z}$ nhưng $H_2 = 0$, và $H^2 = \mathbb{Z}/2$ nhưng $H_0 = \mathbb{Z}$. Với hệ số $\mathbb{Z}/2$, @thm:coh-uct-homology cho $H_k(\mathbb{R}P^2; \mathbb{Z}/2) \cong \mathbb{Z}/2$ với $k = 0, 1, 2$: ở bậc $2$ từ $\operatorname{Tor}(\mathbb{Z}/2, \mathbb{Z}/2)$, ở bậc $1$ từ $\mathbb{Z}/2 \otimes \mathbb{Z}/2$. @prop:coh-rpn cho $\mathbb{Z}/2$ ở mỗi bậc với đối đồng điều. Vậy các nhóm của @thm:pdual-closed khớp nhau ở mỗi bậc, và ánh xạ là $a \mapsto a \frown [\mathbb{R}P^2]$ với lớp cơ bản hệ số $\mathbb{Z}/2$.
:::

::: solution exr:pdual-odd-euler
$\chi(\mathbb{R}P^3) = 1 - 0 + 0 - 1 = 0$, $\chi(L(m, r)) = 1 - 0 + 0 - 1 = 0$, và $\chi(T^3) = 1 - 3 + 3 - 1 = 0$. Ở số chiều $4$, $\chi(\mathbb{C}P^2) = 3$ và $\chi(S^4) = 2$, trong khi $S^1 \times S^3$ có các ô ở các số chiều $0, 1, 3, 4$ và $\chi = 1 - 1 - 1 + 1 = 0$. Với $n = 4$, $(-1)^{4-k} = (-1)^k$, nên các số hạng của $k$ và $4 - k$ bằng nhau và cộng dồn thay vì triệt tiêu.
:::

::: solution exr:pdual-cp2-ring
$\mathbb{C}P^2$ là một đa tạp đóng đã định hướng $4$ chiều với $H^2 = \mathbb{Z} x$ và $H^4 \cong \mathbb{Z}$, như trong chứng minh của @prop:pdual-cpn. Phép ghép cặp $H^2 \times H^2 \to \mathbb{Z}$ có ma trận $1 \times 1$ là $(\langle x \smile x, [\mathbb{C}P^2] \rangle)$, có định thức $\pm 1$ theo @thm:pdual-pairing. Vậy $x^2$ nhận giá trị $\pm 1$ trên phần tử sinh $[\mathbb{C}P^2]$ của $H_4$, và $x^2$ sinh $H^4$.

Vì $f^*$ bảo toàn tích cup, $f^*(x^2) = (d x)^2 = d^2 x^2$. Cho $f_* [\mathbb{C}P^2] = e [\mathbb{C}P^2]$. Theo tính tự nhiên,
$$ e \langle x^2, [\mathbb{C}P^2] \rangle = \langle x^2, f_* [\mathbb{C}P^2] \rangle = \langle f^* x^2, [\mathbb{C}P^2] \rangle = d^2 \langle x^2, [\mathbb{C}P^2] \rangle , $$
và $\langle x^2, [\mathbb{C}P^2] \rangle = \pm 1$, nên $e = d^2 \ge 0$.
:::

::: solution exr:pdual-z2-class
Mỗi cạnh của một mặt được tam giác phân nằm trên đúng hai tam giác. Vậy biên của tổng tất cả $10$ tam giác bằng hai lần tổng các cạnh, tức là bằng $0$ modulo $2$. Không có đơn hình $3$ chiều nào, nên các chu trình nguyên $2$ chiều chính là $H_2(\mathbb{R}P^2) = 0$ theo @thm:shom-simplicial-singular. Một tổng các tam giác với các dấu $\pm 1$ khác $0$, nên nó không là một chu trình. Tổng đó là một phần tử khác không của $H_2(\mathbb{R}P^2; \mathbb{Z}/2) \cong \mathbb{Z}/2$, và theo phần 2 của @thm:pdual-fundamental-class, đây là $[\mathbb{R}P^2]$.

Với chai Klein, @eq:coh-klein-boundary cho $\partial (\sigma + \tau) = 2 b \equiv 0$ modulo $2$. Trên $\mathbb{Z}$, $\partial (x \sigma + y \tau) = (y - x) a + (x + y) b + (x - y) c$ chỉ bằng $0$ khi $x = y = 0$.
:::

::: solution exr:pdual-noncompact
Nếu $M$ được $R$-định hướng, $H_n(M; R) \cong H^0_c(M; R)$. Với $K \subseteq M$ compact, một lớp của $H^0(M \mid K; R)$ là một hàm hằng địa phương trên $M$, nên là một hằng số, triệt tiêu trên $M \setminus K \ne \emptyset$. Vậy $H^0(M \mid K; R) = 0$ và $H_n(M; R) = 0$.

Trong trường hợp tổng quát, cho $z$ là một chu trình biểu diễn $\alpha \in H_n(M; R)$. Ảnh của nó là compact, nên nó nằm trong một tập mở $U$ có bao đóng compact. Đặt $V = M \setminus \bar{U}$. Với $x \in V$, xích $z$ nằm trong $M \setminus x$, nên $\alpha_x = 0$. Các điểm mà tại đó họ nhất quán $x \mapsto \alpha_x$ triệt tiêu lập thành một tập vừa mở vừa đóng, nên họ đó triệt tiêu trên toàn bộ $M$, vốn liên thông. Theo phần 2 của @lem:pdual-compact, ảnh của $\alpha$ trong $H_n(M \mid \bar{U}; R) = H_n(M, V; R)$ bằng $0$. Trong dãy của bộ ba $(M, U \cup V, V)$,
$$ H_{n+1}(M, U \cup V; R) \to H_n(U \cup V, V; R) \to H_n(M, V; R) , $$
nhóm đầu tiên là $H_{n+1}(M \mid \bar{U} \setminus U; R) = 0$ theo phần 1 của @lem:pdual-compact. Vậy $z$ bằng $0$ trong $H_n(U \cup V, V; R) \cong H_n(U; R)$, và $z$ là biên trong $U$, do đó trong $M$.

Theo đối ngẫu, $H^k_c(S^1 \times \mathbb{R}) \cong H_{2-k}(S^1)$, bằng $0$, $\mathbb{Z}$, $\mathbb{Z}$ với $k = 0, 1, 2$. $M_g \setminus \{ x \}$ co rút biến dạng về một tổng nêm của $2 g$ đường tròn, nên $H^k_c$ bằng $0$, $\mathbb{Z}^{2g}$, $\mathbb{Z}$. Dải Möbius mở có kiểu đồng luân của một đường tròn, và với $\mathbb{Z}/2$, $H^k_c$ bằng $0$, $\mathbb{Z}/2$, $\mathbb{Z}/2$.
:::

::: solution exr:pdual-pairing-compute
Chương trình của `examples/G5/duality` cho các ô đối ngẫu $14, 21, 7$ với mặt xuyến, $26, 39, 11$ với giống $2$ và $38, 57, 15$ với giống $3$, tức là số tam giác, số cạnh và số đỉnh. Các ma trận ghép cặp có cỡ $2$, $4$ và $6$, phản đối xứng, và có định thức $1$. Với mặt xuyến, ma trận là $\left( \begin{smallmatrix} 0 & -1 \\ 1 & 0 \end{smallmatrix} \right)$. Với $\mathbb{R}P^2$, phép ghép cặp nguyên thất bại, vì các tam giác không thể định hướng, và phép ghép cặp modulo $2$ là $(1)$. Phép kiểm thử `TestDualTorus`, `TestDualGenusTwoAndRP2` và `TestPairing` kiểm tra các giá trị này.
:::

::: solution exr:pdual-top-homology-proof
Theo @thm:coh-uct-homology, $H_k(M \mid x; \mathbb{Z}/2) \cong H_k(M \mid x) \otimes \mathbb{Z}/2 \oplus \operatorname{Tor}(H_{k-1}(M \mid x), \mathbb{Z}/2)$. Các nhóm nguyên bằng $\mathbb{Z}$ ở bậc $n$ và bằng $0$ ở các bậc khác, nên nhóm này bằng $\mathbb{Z}/2$ ở bậc $n$ và bằng $0$ ở các bậc khác. Nhóm $\mathbb{Z}/2$ có một phần tử sinh, nên có đúng một cách chọn $\mu_x$ tại mỗi điểm. Với một hình cầu $B$, lớp khác không của $H_n(M \mid B; \mathbb{Z}/2) \cong \mathbb{Z}/2$ hạn chế thành lớp khác không tại mỗi điểm của $B$ theo @lem:pdual-convex. Vậy các lựa chọn này nhất quán địa phương, và chúng lập thành $\mathbb{Z}/2$-định hướng duy nhất.

Bây giờ lấy $A = M$ trong @lem:pdual-compact với $R = \mathbb{Z}/2$. Phần 1 cho $H_k(M; \mathbb{Z}/2) = 0$ với $k > n$. Phần 3, áp dụng cho định hướng đó, cho một lớp có giá trị khác không tại mỗi điểm, nên $H_n(M; \mathbb{Z}/2) \ne 0$. Theo phần 2, một lớp được xác định bởi họ nhất quán của nó. Với $M$ liên thông, hai họ nhất quán trùng nhau trên một tập vừa mở vừa đóng, nên một họ được xác định bởi giá trị của nó tại một điểm. Giá trị đó nằm trong $\mathbb{Z}/2$, nên $H_n(M; \mathbb{Z}/2) \cong \mathbb{Z}/2$. Trên $\mathbb{Z}$, định hướng xuất hiện ở phần 3: một họ có các giá trị là phần tử sinh chỉ tồn tại khi $M$ định hướng được. Với $\mathbb{Z}/2$, bước này là miễn phí.
:::

::: solution exr:pdual-cap-cup-proof
Cho $\varphi$ có bậc $p$, và viết $\sigma \vert [v_i, \ldots, v_j]$ cho một mặt của $\sigma \colon \Delta^n \to X$. Khi đó
$$ f_\# (f^\# \varphi \frown \sigma) = \varphi(f \sigma \vert [v_0, \ldots, v_p]) \, f \sigma \vert [v_p, \ldots, v_n] = \varphi \frown f_\# \sigma . $$
Nếu $\psi$ có bậc $n - p$, thì $\psi(\varphi \frown \sigma) = \varphi(\sigma \vert [v_0, \ldots, v_p]) \, \psi(\sigma \vert [v_p, \ldots, v_n])$, bằng $(\varphi \smile \psi)(\sigma)$ theo @eq:cup-cup. Nếu $\psi$ có bậc $q$ với $p + q \le n$, đặt $\tau = \sigma \vert [v_p, \ldots, v_n]$. Khi đó
$$ \psi \frown (\varphi \frown \sigma) = \varphi(\sigma \vert [v_0, \ldots, v_p]) \, \psi(\sigma \vert [v_p, \ldots, v_{p+q}]) \, \sigma \vert [v_{p+q}, \ldots, v_n] , $$
vì $q + 1$ đỉnh đầu tiên của $\tau$ là $v_p, \ldots, v_{p+q}$. Đây là $(\varphi \smile \psi) \frown \sigma$. Cả ba đồng nhất thức đều tuyến tính theo $\sigma$, nên chúng đúng với các xích. Theo @prop:pdual-cap-boundary, tích cap của một đối chu trình và một chu trình là một chu trình, và nó thay đổi một biên khi một trong hai thay đổi một đối biên hoặc một biên. Vậy các đồng nhất thức chuyển xuống các lớp.
:::

::: solution exr:pdual-duality-rn
Bao lồi của một tập compact $K \subseteq U$ là compact và nằm trong $U$, nên các tập lồi compact $C \subseteq U$ là đồng cuối. Theo phép cắt bỏ và @lem:pdual-convex, $H_\bullet(U \mid C)$ bằng $\mathbb{Z} g_C$ ở bậc $n$ và bằng $0$ ở các bậc khác, và các ánh xạ hạn chế giữa hai tập như vậy là các đẳng cấu, vì cả hai đều hạn chế đẳng cấu về một điểm chung. Theo @thm:coh-uct, $H^n(U \mid C; R) \cong \operatorname{Hom}(\mathbb{Z} g_C, R) \cong R$ và các nhóm khác bằng $0$. Vậy $H^n_c(U; R) \cong R$ và $H^k_c(U; R) = 0$ với $k \ne n$. Vì $U$ co rút được, $H_0(U; R) \cong R$ qua phép tăng và $H_j(U; R) = 0$ với $j > 0$.

Vậy ở các bậc $k \ne n$ cả hai nhóm đều bằng $0$, và ở bậc $n$ chỉ cần tìm ảnh của một phần tử sinh. Cho $\varphi(g_C) = 1$, và cho $\mu_C = u g_C$ với một phần tử khả nghịch $u$ của $R$. Theo @eq:pdual-cap-top, $\varepsilon(\varphi \frown \mu_C) = \varphi(\mu_C) = u$. Vậy $D_U$ gửi phần tử sinh tới $u$ lần phần tử sinh, và nó là một đẳng cấu. Định hướng ngược lại thay $u$ bởi $-u$.
:::

::: solution exr:pdual-cp2-sum
Đặt $M' = M \setminus B$ và $N' = N \setminus B'$, với các hình cầu mở nhỏ, sao cho $M \# N = M' \cup N'$ với $M' \cap N'$ là một vành cổ $S^3 \times (-1, 1)$ của mặt cầu dán $S$. Dãy Mayer-Vietoris, với $H^1(S^3) = H^2(S^3) = 0$, cho $H^2(M \# N) \cong H^2(M') \oplus H^2(N')$. Cùng lập luận cho $M = M' \cup \bar{B}$ cho $H^2(M) \cong H^2(M')$, và tương tự với $N$. Phép co $c \colon M \# N \to M \vee N$ co $S$ về một điểm cảm sinh các đẳng cấu này. Nó bảo toàn tích cup, và theo @prop:cup-wedge, tích của các lớp từ $M$ và từ $N$ triệt tiêu. Hợp của $c$ với phép co $M \vee N \to M$ là một phép đồng phôi gần mỗi điểm trong của $M'$, nên nó gửi $[M \# N]$ tới $[M]$ theo @thm:pdual-top-homology. Do đó $Q_{M \# N} = Q_M \oplus Q_N$.

Theo @thm:cup-kunneth, $H^2(S^2 \times S^2)$ có cơ sở $a = \mathrm{pr}_1^* u$, $b = \mathrm{pr}_2^* u$, với $a^2 = b^2 = 0$ và $a b$ là một phần tử sinh của $H^4$. Vậy ma trận là $\left( \begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix} \right)$, có ký số $0$. Dạng của $\mathbb{C}P^2 \# \mathbb{C}P^2$ là $\left( \begin{smallmatrix} 1 & 0 \\ 0 & 1 \end{smallmatrix} \right)$, có ký số $2$. Một tương đương đồng luân $h$ gửi $[X]$ tới $\pm [Y]$ và cho $Q_Y(a, b) = \pm Q_X(h^* a, h^* b)$ theo @prop:pdual-cap-cup. Vậy nó bảo toàn giá trị tuyệt đối của ký số, và hai không gian khác nhau.

$\mathbb{C}P^2 \# \overline{\mathbb{C}P^2}$ có dạng $\left( \begin{smallmatrix} 1 & 0 \\ 0 & -1 \end{smallmatrix} \right)$, có ký số $0$. Nó có một vectơ với $Q(v, v) = 1$, là số lẻ. Trên $S^2 \times S^2$, $Q(x a + y b, x a + y b) = 2 x y$ luôn chẵn. Đổi dấu không đổi tính chẵn lẻ, nên hai không gian này cũng khác nhau.
:::

::: solution exr:pdual-degree-one
Theo tính tự nhiên (@prop:pdual-cap-cup), $f_*(f^* a \frown [M]) = a \frown f_* [M] = a \frown [N]$. Mỗi $y \in H_k(N)$ bằng $a \frown [N]$ với một $a \in H^{n-k}(N)$ nào đó theo @thm:pdual-closed, nên $y = f_*(f^* a \frown [M])$ và $f_*$ là toàn ánh. Nếu $f^* a = 0$, thì $a \frown [N] = 0$, nên $a = 0$, và $f^*$ là đơn ánh. Một ánh xạ $S^2 \to T$ với $f_* [S^2] = [T]$ sẽ cho một toàn ánh $H_1(S^2) = 0 \to H_1(T) \cong \mathbb{Z}^2$, điều này không thể.
:::

::: solution exr:pdual-hc-mv
Cho $M = S^1 \times \mathbb{R}$ và $C_r = S^1 \times [-r, r]$. Mỗi tập compact nằm trong một $C_r$ nào đó. Không gian $M$ có kiểu đồng luân của $S^1$, và $M \setminus C_r$ là hai bản sao của $S^1$, sai khác đồng luân. Trong dãy đối đồng điều của cặp $(M, M \setminus C_r)$, các ánh xạ hạn chế $H^j(M) \cong \mathbb{Z} \to H^j(M \setminus C_r) \cong \mathbb{Z}^2$ với $j = 0, 1$ là các ánh xạ đường chéo, vốn là đơn ánh. Vậy $H^0(M \mid C_r) = 0$, còn $H^1(M \mid C_r)$ và $H^2(M \mid C_r)$ là các đối hạch $\mathbb{Z}^2 / \Delta \cong \mathbb{Z}$. Các ánh xạ hạn chế với $r < s$ là các đẳng cấu, nên $H^\bullet_c(M) = 0, \mathbb{Z}, \mathbb{Z}$, như đối ngẫu dự đoán trong @exr:pdual-noncompact.

$M$ có kiểu đồng luân của $S^1$, nhưng $H^2_c(S^1) = H^2(S^1) = 0$. Vậy $H^\bullet_c$ không phải là một bất biến đồng luân. Cho $f \colon M \to N$ là riêng. Với $K \subseteq N$ compact, $f$ ánh xạ $(M, M \setminus f^{-1}(K))$ vào $(N, N \setminus K)$, và cho $H^k(N \mid K) \to H^k(M \mid f^{-1}(K)) \to H^k_c(M)$. Các ánh xạ này giao hoán với các ánh xạ hạn chế với $K \subseteq L$. Vậy chúng xác định một ánh xạ trên tổng triệt tiêu các quan hệ, và do đó một ánh xạ $H^k_c(N) \to H^k_c(M)$.
:::

::: solution exr:pdual-poincare1899b
Với một đơn hình $k$ chiều $s$, ô đối ngẫu $s^\vee$ có số chiều $n - k$, và biên của nó là hợp của các ô $t^\vee$ với các đơn hình $(k+1)$ chiều $t$ chứa $s$. Hãy định hướng $s^\vee$ sao cho $s$ và $s^\vee$ cùng nhau cho định hướng của $M$ tại tâm của $s$. Khi đó biên tế bào là $\partial s^\vee = \epsilon_k \sum_t [t : s] \, t^\vee$, trong đó $[t : s]$ là số liên thuộc của $\delta s^* = \sum_t [t : s] \, t^*$ và $\epsilon_k = \pm 1$ chỉ phụ thuộc vào $k$, như @eq:pdual-dual-matrices chứng tỏ với $n = 2$. Vậy $s^* \mapsto s^\vee$, với các dấu cố định ở mỗi bậc, là một đẳng cấu từ phức đối xích của $\mathcal{K}$ vào phức xích tế bào của các ô đối ngẫu, với $k$ được gửi tới $n - k$. Theo @thm:cell-cellular-singular và @thm:shom-simplicial-singular cùng với @cor:coh-quasi-iso, điều này cho $H_{n-k}(M) \cong H^k(M)$. Khi đó @eq:coh-uct-z cho tính đối xứng của các số Betti và của phần xoắn, như trong @cor:pdual-betti-symmetry. Với $\mathbb{R}P^2$, các đơn hình không thể được định hướng nhất quán, nên các dấu $\epsilon_k [t : s]$ không thể chọn được, và đẳng cấu chỉ tồn tại modulo $2$, như phần 2 của @prop:pdual-dual-surface nói.
:::

::: solution exr:pdual-lefschetz1926
Đường cong $c_1$ là $t \mapsto t (p, q)$ với $t \in [0, 1)$, và $c_2$ là $u \mapsto u (r, s)$. Chúng cắt nhau tại nơi $t (p, q) - u (r, s) \in \mathbb{Z}^2$, tức là nơi $A (t, u) \in \mathbb{Z}^2$ với ma trận $A$ có các cột $(p, q)$ và $(- r, - s)$. Tập $A^{-1} \mathbb{Z}^2$ là một dàn chứa $\mathbb{Z}^2$ với chỉ số $|\det A| = |p s - q r|$. Các điểm của nó trong $[0, 1)^2$ biểu diễn các lớp kề, nên có $|p s - q r|$ giao điểm. Tại mỗi giao điểm, các vectơ tiếp xúc là $(p, q)$ và $(r, s)$, nên mọi giao điểm đều có dấu của $p s - q r$.

Trong đồng điều, $[c_1] = p [a] + q [b]$ và $[c_2] = r [a] + s [b]$. Vì $\alpha \frown [T] = [b]$ và $\beta \frown [T] = - [a]$, các lớp là $a_1 = q \alpha - p \beta$ và $a_2 = s \alpha - r \beta$. Theo phần 2 của @prop:pdual-cap-cup,
$$ Q_T(a_1, a_2) = \langle a_2, a_1 \frown [T] \rangle = (s \alpha - r \beta)(p a + q b) = p s - q r . $$
Vậy dạng giao khớp với số giao điểm đếm có dấu.
:::
