---
title: Lời giải
source: content/F14-monoidal-categories/04-hopf-algebras/solutions.md
source_hash: "11f1eb96"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hpfm-monoids
1. Phần tử duy nhất ấy tác động như ánh xạ đồng nhất. Vậy mỗi tập hợp có đúng một cấu trúc như thế, và các môđun là các tập hợp.
2. Hình thứ nhất bằng $\mu$, theo luật đơn vị. Vậy các cỡ là $(2, 2)$: ánh xạ đưa 1 và 2 đến 1, và đưa 3 và 4 đến 2.
3. Có một cấu xạ $n \to 1$, và có $n$ cấu xạ $1 \to n$.
:::

::: answer chk:hpfm-coalgebras
1. Đó là tổng của $d_i \otimes d_j \otimes d_k$ trên $i + j + k = 2$. Sáu số hạng có các chỉ số $(2, 0, 0)$, $(0, 2, 0)$, $(0, 0, 2)$, $(1, 1, 0)$, $(1, 0, 1)$ và $(0, 1, 1)$.
2. $(f * g)(e_{ij}) = \sum_k f(e_{ik}) g(e_{kj}) = 2$ với mọi $i, j$.
3. Không. $\Delta(e_{11}) = e_{11} \otimes e_{11} + e_{12} \otimes e_{21}$.
:::

::: answer chk:hpfm-bialgebras
1. $\Delta(1) = 1 \otimes 1$ và $\varepsilon(1) = 1$. Đó là hai tiên đề nói rằng $\eta$ là một cấu xạ đối đại số.
2. $\Delta(xy) = xy \otimes 1 + x \otimes y + y \otimes x + 1 \otimes xy$.
3. Không có phần tử nào, vì $\varepsilon(x)$ bằng 1 với một phần tử kiểu nhóm và bằng 0 với một phần tử nguyên thủy.
:::

::: answer chk:hpfm-antipode
1. $S(vw) = S(w) S(v) = (-w)(-v) = wv$.
2. Phần 5, vì $K[G]$ đối giao hoán.
3. $\sum S(x_1) x_2 S(x_3) = \sum \varepsilon(x_1) S(x_2) = S(x)$.
:::

::: answer chk:hpfm-hopf-monoids
1. Ở chỗ dùng @prop:hpfm-set-comonoid: cấu trúc đối vị nhóm là duy nhất, và mỗi cấu xạ là một cấu xạ đối vị nhóm.
2. $\beta(g \otimes h) = g \otimes gh$ và $\beta^{-1}(g \otimes h) = g \otimes g^{-1} h$.
3. $\beta(0 \otimes 0) = 0 \otimes 0$ và $\beta(0 \otimes 1) = 0 \otimes 0$, trong đó 0 là phần tử của $M$ chứ không phải vectơ không.
:::

::: answer chk:hpfm-taft
1. $c(2, 1) = 1 + q$ và $c(3, 1) = 1 + q + q^2$. Số thứ nhất bằng 0 với $q = -1$. Số thứ hai bằng 0 khi và chỉ khi $q$ là một căn nguyên thủy bậc ba của đơn vị, hoặc $q = 1$ trong đặc số 3.
2. Với $AB = x \otimes xg$, ta được $\Delta(x^2) = A^2 + (1 + q) AB + B^2 = 1 \otimes x^2 + (1 + q) \, x \otimes xg + x^2 \otimes g^2$.
3. Ở đó $q^2 = 1$ có nghĩa là $(q - 1)^2 = 0$, nên $q = 1$. Không có căn nguyên thủy bậc hai nào của đơn vị.
:::

::: answer chk:hpfm-frobenius
1. Đó là $x^2, x, 1$, vì $\tau(x^i x^j) = 1$ khi và chỉ khi $i + j = 2$.
2. Không. Hạt nhân của nó sinh bởi $x$, và đó là một iđêan.
3. Các nghiệm là 0 và các đồng cấu $S_3 \to \mathbb{C}^\times$. Đó là hàm hằng 1 và hàm dấu.
:::

## Bài tập

::: solution exr:hpfm-counit
Áp dụng $\varepsilon \otimes \varepsilon'$ cho $\Delta(c)$. Ta có $\sum \varepsilon(c_1) \varepsilon'(c_2) = \varepsilon\bigl( \sum c_1 \varepsilon'(c_2) \bigr) = \varepsilon(c)$, và tương tự nó bằng $\varepsilon'\bigl( \sum \varepsilon(c_1) c_2 \bigr) = \varepsilon'(c)$. Đây là chứng minh rằng đơn vị của một vị nhóm là duy nhất, lật ngược lại.
:::

::: solution exr:hpfm-ordinal-count
Một cấu xạ $m \to n$ là một danh sách các cỡ $k_1, \dots, k_n \ge 0$ có tổng $m$. Viết nó thành một hàng gồm $m$ dấu chấm và $n - 1$ vạch, trong đó các vạch ngăn các nhóm. Có $\binom{m + n - 1}{m}$ hàng như thế. Với $m = 4$ và $n = 3$, đó là $\binom{6}{4} = 15$.
:::

::: solution exr:hpfm-two-variables
$\Delta(x^2 y) = (x^2 \otimes 1 + 2 x \otimes x + 1 \otimes x^2)(y \otimes 1 + 1 \otimes y)$. Khai triển, ta được
$$ x^2 y \otimes 1 + x^2 \otimes y + 2 xy \otimes x + 2 x \otimes xy + y \otimes x^2 + 1 \otimes x^2 y . $$
:::

::: solution exr:hpfm-cocommutative
Phép đối xứng giữ nguyên $g \otimes g$, nên $\sigma \circ \Delta = \Delta$ trên cơ sở $G$ của $K[G]$. Với $f \in K^G$, hàm $\sigma(\Delta(f))$ đưa $(g, h)$ đến $f(hg)$. Vậy $K^G$ đối giao hoán khi và chỉ khi $f(gh) = f(hg)$ với mọi $f$, $g$ và $h$. Lấy $f$ là hàm bằng 1 tại $gh$ và bằng 0 tại các phần tử khác. Khi đó ta được $gh = hg$.
:::

::: solution exr:hpfm-matrix-dual
Gọi $f_{ij}$ là cơ sở đối ngẫu của $e_{ij}$. Khi đó $(f_{ij} * f_{kl})(e_{ab}) = \sum_c f_{ij}(e_{ac}) f_{kl}(e_{cb})$. Một số hạng bằng 1 khi và chỉ khi $a = i$, $c = j = k$ và $b = l$. Vậy $f_{ij} * f_{kl}$ là $f_{il}$ nếu $j = k$ và bằng 0 trong các trường hợp khác. Đây là quy tắc của các ma trận $e_{ij}$. Đơn vị là $\varepsilon = \sum_i f_{ii}$.
:::

::: solution exr:hpfm-maps
1. Với $g \in G(C)$, ta có $\Delta(f(g)) = (f \otimes f)(g \otimes g) = f(g) \otimes f(g)$ và $\varepsilon(f(g)) = \varepsilon(g) = 1$.
2. Một đồng cấu $G \to H$ mở rộng thành một ánh xạ tuyến tính $K[G] \to K[H]$, và ánh xạ này tương thích với tích, đơn vị, phép đối nhân và đối đơn vị trên cơ sở. Ngược lại, một ánh xạ song đại số đưa $G = G(K[G])$ vào $G(K[H]) = H$ theo phần 1 và @prop:hpfm-grouplike, và nó tương thích với tích. Hai cách dựng là ngược của nhau, vì $G$ là một cơ sở.
:::

::: solution exr:hpfm-functions
1. Các hàm $\delta_m \otimes \delta_n$ ứng với một cơ sở của không gian các hàm trên $M \times M$, nên $K^M \otimes K^M$ là đại số của các hàm này. Cả hai vế của luật đối kết hợp là $(l, m, n) \mapsto f(lmn)$. Các luật đối đơn vị là $f(1n) = f(n)$ và $f(m1) = f(m)$. Ngoài ra $\Delta(f f')(m, n) = f(mn) f'(mn)$, nên $\Delta$ tương thích với tích, và nó đưa hàm hằng 1 đến 1. Ánh xạ $\varepsilon$ là phép lấy giá trị tại 1, một đồng cấu.
2. $\Delta(f) = f \otimes f$ nói rằng $f(mn) = f(m) f(n)$, và $\varepsilon(f) = 1$ nói rằng $f(1) = 1$. Vậy các phần tử kiểu nhóm là các đồng cấu từ $M$ đến vị nhóm nhân của $K$. Chúng độc lập trong một không gian có số chiều $|M|$ theo @prop:hpfm-grouplike.
:::

::: solution exr:hpfm-matrices
Trong một song đại số, $\varepsilon \colon M_n(K) \to K$ là một đồng cấu đại số với $\varepsilon(1) = 1$. Với $i \neq j$ ta có $e_{ij}^2 = 0$, nên $\varepsilon(e_{ij})^2 = 0$ và $\varepsilon(e_{ij}) = 0$. Khi đó $\varepsilon(e_{ii}) = \varepsilon(e_{ij}) \varepsilon(e_{ji}) = 0$ với mỗi $i$, trong đó $j \neq i$ là một chỉ số nào đó. Vậy $\varepsilon(1) = \sum_i \varepsilon(e_{ii}) = 0$, mâu thuẫn.
:::

::: solution exr:hpfm-matrix-functions
1. Đại số $A$ là một đại số đa thức, nên $\Delta$ và $\varepsilon$ mở rộng thành các đồng cấu. Các luật của một đối đại số đúng trên các biến theo @ex:hpfm-coalgebras, và mọi ánh xạ trong đó đều là đồng cấu, nên chúng đúng trên $A$.
2. Trong các ma trận trên vành giao hoán $A \otimes A$, ma trận $(\Delta(x_{ij}))$ là tích của $(x_{ij} \otimes 1)$ và $(1 \otimes x_{ij})$. Định thức tương thích với tích, nên $\Delta(\det) = (\det \otimes 1)(1 \otimes \det) = \det \otimes \det$. Ngoài ra $\varepsilon(\det)$ là định thức của ma trận đơn vị, tức là 1. Trong một đại số Hopf, một phần tử kiểu nhóm là khả nghịch. Nhưng các phần tử khả nghịch của một vành đa thức trên một trường là các hằng số khác 0, và $\det$ không phải là hằng số.
:::

::: solution exr:hpfm-sl2
Đặt $D = ad - bc$. Theo @exr:hpfm-matrix-functions, $\Delta(D) = D \otimes D$ và $\varepsilon(D) = 1$. Trong $A \otimes A$, ảnh của $\Delta(D)$ là $1 \otimes 1$. Vậy $\Delta$ và $\varepsilon$ được xác định trên thương $A$, và các tiên đề đúng ở đó.

Ánh xạ đối cực nhận được từ ma trận nghịch đảo: $S(a) = d$, $S(b) = -b$, $S(c) = -c$, $S(d) = a$. Điều này tương thích với $ad - bc = 1$, và $A$ giao hoán, nên $S$ mở rộng thành một đồng cấu, và đồng cấu này cũng đảo thứ tự các tích. Theo @lem:hpfm-generators, ta kiểm tra các phần tử sinh. Với $a$ ta có $\Delta(a) = a \otimes a + b \otimes c$, và $S(a) a + S(b) c = da - bc = 1 = \varepsilon(a)$. Với $b$ ta có $\Delta(b) = a \otimes b + b \otimes d$, và $S(a) b + S(b) d = db - bd = 0$. Với các phần tử sinh $c$ và $d$ và với phía bên kia, ta gặp các phần tử còn lại của chính hai tích ma trận ấy.
:::

::: solution exr:hpfm-dimension-two
Đặt $\ker \varepsilon = \mathbb{C} x$. Đây là một iđêan, nên $x^2 = cx$. Sau khi thay $x$ bằng một bội của nó, ta có $x^2 = 0$ hoặc $x^2 = x$. Đại số có cơ sở $1, x$ và giao hoán. Theo các luật đối đơn vị, $\varepsilon \otimes 1$ và $1 \otimes \varepsilon$ đưa $\Delta(x) - x \otimes 1 - 1 \otimes x$ đến 0. Vậy phần tử này là $t \, x \otimes x$ với một số $t$ nào đó.

Nếu $x^2 = 0$, thì $0 = \Delta(x)^2 = 2 \, x \otimes x$, mâu thuẫn. Vậy $x^2 = x$, và $\Delta(x)^2 = x \otimes 1 + 1 \otimes x + (t^2 + 4t + 2) \, x \otimes x$. Phần tử này phải là $\Delta(x)$, nên $t^2 + 3t + 2 = 0$ và $t \in \{-1, -2\}$.

Với $t = -1$, phần tử $e = 1 - x$ thỏa mãn $\Delta(e) = e \otimes e$ và $\varepsilon(e) = 1$. Vậy nó có kiểu nhóm và do đó khả nghịch. Nhưng $e^2 = e$ cho $e = 1$, mâu thuẫn. Với $t = -2$, phần tử $g = 1 - 2x$ có kiểu nhóm với $g^2 = 1$, và $1, g$ là một cơ sở. Vậy $H = \mathbb{C}[\mathbb{Z}/2]$.
:::

::: solution exr:hpfm-lean
Một nghịch đảo trái và một nghịch đảo phải bằng nhau theo `left_inv_eq_right_inv`. Rồi ta áp dụng cả hai ánh xạ cho $x \otimes y$.

```lean
import Mathlib.RingTheory.HopfAlgebra.Convolution

open HopfAlgebra LinearMap TensorProduct WithConv

example {K H : Type*} [Field K] [Ring H] [HopfAlgebra K H]
    (hL : toConv (antipode K ∘ₗ mul' K H) * toConv (mul' K H) = 1)
    (hR : toConv (mul' K H) * toConv (mul' K H ∘ₗ
      map (antipode K) (antipode K) ∘ₗ (TensorProduct.comm K H H).toLinearMap) = 1)
    (x y : H) : antipode K (x * y) = antipode K y * antipode K x := by
  have h := left_inv_eq_right_inv hL hR
  have hxy := congrArg (fun f => f.ofConv (x ⊗ₜ[K] y)) h
  simpa using hxy
```

Mathlib có kết quả này mà không cần hai giả thiết ấy, với tên `HopfAlgebra.antipode_mul_antidistrib`.
:::

::: solution exr:hpfm-grouplike-taft
Ta gán cho $x^i g^j$ bậc $i$, và gán cho $x^i g^j \otimes x^k g^l$ bậc $i + k$. Phép nhân tương thích với bậc, còn $\Delta(g)$ và $\Delta(x)$ lần lượt có bậc 0 và 1. Vậy $\Delta$ đưa một phần tử bậc $i$ đến một phần tử bậc $i$. Cho $u$ có kiểu nhóm, và gọi $N$ là bậc lớn nhất xuất hiện trong $u$. Khi đó $\Delta(u)$ chỉ có các bậc không quá $N$. Nhưng $u \otimes u$ có một phần bậc $2N$ khác 0, là bình phương tensor của phần bậc $N$ của $u$. Vậy $2N \le N$ và $N = 0$. Do đó $u$ thuộc không gian sinh bởi các lũy thừa của $g$. Không gian này là đối đại số $K[\mathbb{Z}/n]$, và theo @prop:hpfm-grouplike các phần tử kiểu nhóm của nó là các lũy thừa của $g$.
:::

::: solution exr:hpfm-frobenius-unique
Vì $\Delta(a) = a \Delta(1)$, chỉ cần tìm $c = \Delta(1)$. Cho $e_1, \dots, e_n$ là một cơ sở của $A$ và viết $c = \sum_i e_i \otimes w_i$. Từ $\Delta(a) = c a$ và luật đối đơn vị, ta được $a = \sum_i e_i \tau(w_i a)$ với mọi $a$. Vậy $\tau(w_i a)$ là hệ số của $e_i$ trong $a$. Dạng $(x, y) \mapsto \tau(xy)$ không suy biến, nên điều này xác định mỗi $w_i$.
:::

::: solution exr:hpfm-sub-bialgebra
Các luật của đối đại số đúng trên $B$, và $1 \in B$, nên $B$ là một song đại số. Ánh xạ $\beta$ của $B$ là thu hẹp của ánh xạ $\beta$ của $H$ trên $B \otimes B$. Nó là đơn ánh theo @thm:hpfm-shear, và $B \otimes B$ có số chiều hữu hạn, nên nó là song ánh. Theo định lý ấy, $B$ có một ánh xạ đối cực $S_B$. Trong vị nhóm $\operatorname{Hom}(B, H)$, cả $S_B$ và thu hẹp của $S$ đều là nghịch đảo của phép nhúng, nên chúng bằng nhau và $S(B) \subseteq B$.

Với $H = K[G]$, cho $M$ là một vị nhóm con hữu hạn của $G$ và $B = K[M]$. Kết quả nói rằng $M$ là một nhóm con.
:::

::: hint exr:hpfm-commutative-pictures
Vẽ phần tử $S * (S \circ S)$ của $\operatorname{Hom}(H, H)$: một phép đối nhân, một hộp trên sợi trái, hai hộp trên sợi phải, và một phép nhân. Trước hết hãy chứng minh rằng $\mu \circ (S \otimes S) = S \circ \mu$. Đây là phần 2 của @thm:hpfm-antipode, trong đó các hình có một chỗ giao cắt, và $\mu \circ \sigma = \mu$ xóa nó đi. Bây giờ kéo một hộp $S$ từ mỗi sợi xuống qua phép nhân. Tiên đề của ánh xạ đối cực còn lại ở phía trên nó. Với kết quả đối ngẫu, hãy lật ngược mỗi hình.
:::
