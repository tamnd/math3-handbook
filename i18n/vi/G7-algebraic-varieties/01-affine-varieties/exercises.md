---
title: "Bài tập"
source: content/G7-algebraic-varieties/01-affine-varieties/exercises.md
source_hash: "9b6cdfeb"
translator: agent
reviewed_by: ""
---

Trường $k$ là đóng đại số, có đặc số bất kỳ, trừ khi bài tập nói khác.

::: exercise exr:avar-plane-line {level=1}
Tìm các thành phần của $V(xy, xz) \subseteq \mathbb{A}^3$, các iđêan của chúng, và các điểm nằm trên hai thành phần. Chứng tỏ rằng iđêan $(xy, xz)$ là giao của các iđêan của các thành phần.
:::

::: exercise exr:avar-two-points {level=1}
Cho $X = \{(0, 0), (1, 1)\} \subseteq \mathbb{A}^2$. Chứng tỏ rằng $I(X) = (x - y, x^2 - x)$, và tìm một vành quen thuộc đẳng cấu với $k[X]$.
:::

::: exercise exr:avar-integers-closure {level=1}
Cho $k = \mathbb{C}$. Tìm bao đóng của các tập sau: $\mathbb{Z}$ trong $\mathbb{A}^1$, $\{(n, n^2) : n \in \mathbb{Z}\}$ trong $\mathbb{A}^2$, và $\{(n, 2^n) : n \in \mathbb{N}\}$ trong $\mathbb{A}^2$.
:::

::: exercise exr:avar-pullback-sum {level=1}
Cho $\varphi : \mathbb{A}^1 \to \mathbb{A}^2$ là ánh xạ $t \mapsto (t^2, t^3)$.

1. Tính $\varphi^*(x + y)$ và $\varphi^*(xy - x)$.
2. Dùng phần 1 để tìm các điểm tại đó đường thẳng $x + y = 0$ cắt đường bậc ba có điểm lùi $y^2 = x^3$.
3. Tìm một đa thức $g$ với $\varphi^*g = t^7$.
:::

::: exercise exr:avar-square-irreducible {level=2}
Cho $K$ là một trường bất kỳ và $g \in K[x]$.

1. Chứng tỏ rằng $y^2 - g(x)$ là bất khả quy trong $K[x, y]$ khi và chỉ khi $g$ không là bình phương của một đa thức trong $K[x]$.
2. Suy ra rằng $y^2 - x^3 - x^2$, $y^2 - x^3$ và $y^2 - x^3 + x^2$ là bất khả quy trên mọi trường.
3. Tìm các thành phần của $V(y^2 - (x^2 - 1)^2) \subseteq \mathbb{A}^2$. Xét riêng trường hợp đặc số $2$.
:::

::: exercise exr:avar-graph {level=2}
Cho $\varphi : X \to Y$ là một ánh xạ đa thức giữa các đa tạp afin, và $\Gamma = \{(p, \varphi(p)) : p \in X\} \subseteq X \times Y$ là đồ thị của nó.

1. Chứng tỏ rằng $\Gamma$ là đóng trong $X \times Y$ và đẳng cấu với $X$.
2. Cho $k$ có đặc số $p > 0$, và cho $h : \mathbb{A}^1 \to \mathbb{A}^1$ là ánh xạ với $h(a)^p = a$. Chứng tỏ rằng đồ thị của $h$ là đóng trong $\mathbb{A}^2$ và $h$ không phải là một ánh xạ đa thức.
:::

::: exercise exr:avar-pullback-onto {level=2}
Chứng minh phần 2 của @prop:avar-pullback-properties. Sau đó quyết định xem các ánh xạ $t \mapsto (t^2, t^3, t^4)$ và $t \mapsto (t^2, t^3, t^4 + t)$ có là đẳng cấu từ $\mathbb{A}^1$ lên các đa tạp con đóng của $\mathbb{A}^3$ không.
:::

::: exercise exr:avar-hyperbola-line {level=2}
Cho $H = V(xy - 1) \subseteq \mathbb{A}^2$.

1. Tìm mọi phần tử khả nghịch của $k[H]$.
2. Chứng tỏ rằng mọi ánh xạ đa thức $\mathbb{A}^1 \to H$ là ánh xạ hằng. Suy ra rằng $H$ và $\mathbb{A}^1$ không đẳng cấu.
3. Tìm mọi đẳng cấu từ $H$ đến $H$.
:::

::: exercise exr:avar-sl2 {level=2}
1. Chứng tỏ rằng $xw - yz - 1$ là bất khả quy trong $k[x, y, z, w]$. Suy ra rằng $\mathrm{SL}_2(k)$ là một siêu mặt bất khả quy trong $\mathbb{A}^4$, và tìm iđêan của nó.
2. Chứng tỏ rằng $\mathrm{SL}_n(k)$ là bất khả quy với mọi $n \geq 1$. (Gợi ý: chia hàng đầu của một ma trận khả nghịch cho định thức.)
:::

::: exercise exr:avar-diagonal {level=3}
Cho $\mathbb{A}^2 = \mathbb{A}^1 \times \mathbb{A}^1$ mang tôpô tích của các tôpô Zariski trên hai đường thẳng.

1. Chứng tỏ rằng đường chéo $V(x - y)$ không đóng trong tôpô này.
2. Chứng tỏ rằng các tập đóng của tôpô này là mặt phẳng và các hợp hữu hạn của các đường thẳng đứng, các đường nằm ngang và các điểm.
3. Với những đa thức $f \in k[x, y]$ nào thì $V(f)$ là đóng trong tôpô này?
:::

::: exercise exr:avar-product-ring {level=3}
1. Chứng tỏ rằng ánh xạ $\tau$ của @prop:avar-product-ring là đơn ánh. (Gợi ý: viết một phần tử của hạt nhân thành $\sum_i f_i \otimes g_i$ với $g_1, \dots, g_r$ độc lập tuyến tính trên $k$.)
2. Suy ra rằng $I(X \times Y)$ được sinh bởi $I(X)$ và $I(Y)$.
3. Cho $K = \mathbb{F}_p(s)$ và $L = K[z]/(z^p - s)$. Chứng tỏ rằng $L$ là một trường và $L \otimes_K L$ có một phần tử lũy linh khác $0$. Vì sao điều này không mâu thuẫn với phần 1?
:::

::: exercise exr:avar-connected {level=3}
Cho $X$ là một đa tạp afin khác rỗng.

1. Chứng tỏ rằng $X$ là liên thông khi và chỉ khi $0$ và $1$ là các phần tử lũy đẳng duy nhất của $k[X]$.
2. Chứng tỏ rằng $k[X] \cong k[Y] \times k[Z]$ khi $X$ là hợp của hai tập con đóng rời nhau $Y$ và $Z$.
3. Tìm một phần tử lũy đẳng khác $0$ và $1$ trong $k[X]$ với $X = V(xy, x^2 - x) \subseteq \mathbb{A}^2$.
:::

::: exercise exr:avar-real-one-equation {level=3}
Với một trường $K$ và một tập $S \subseteq K[x_1, \dots, x_n]$ cho $V_K(S)$ là tập các không điểm chung của $S$ trong $K^n$.

1. Chứng tỏ rằng với mọi $S \subseteq \mathbb{R}[x_1, \dots, x_n]$ có một đa thức $f$ với $V_{\mathbb{R}}(S) = V_{\mathbb{R}}(f)$.
2. Cho $K$ là một trường không đóng đại số. Tìm một đa thức $h \in K[u, v]$ có không điểm duy nhất trong $K^2$ là $(0, 0)$. Suy ra rằng phần 1 đúng khi $K$ thay cho $\mathbb{R}$.
3. Chứng tỏ rằng phần 1 là sai với mọi trường đóng đại số khi $n \geq 2$.
:::

::: exercise exr:avar-space-curve {level=3}
1. Cho $X$ là ảnh của $t \mapsto (t, t^2, t^3)$ trong $\mathbb{A}^3$. Chứng tỏ rằng $X$ là đóng và $I(X) = (y - x^2, z - x^3)$.
2. Cho $Y$ là ảnh của $t \mapsto (t^3, t^4, t^5)$. Chứng tỏ rằng $Y = V(xz - y^2, \, x^3 - yz, \, z^2 - x^2y)$.
3. Chứng tỏ rằng $I(Y)$ không thể được sinh bởi hai phần tử. (Gợi ý: cho $x$, $y$, $z$ các trọng số $3$, $4$, $5$. Tìm các phần tử của $I(Y)$ có trọng số nhỏ nhất, và so sánh $I(Y)$ với $\mathfrak{m}I(Y)$ với $\mathfrak{m} = (x, y, z)$.)
:::

::: exercise exr:avar-commuting {level=4 source=motzkintaussky1955}
Cho $C_n \subseteq \mathbb{A}^{2n^2}$ là đa tạp các cặp $(A, B)$ ma trận cỡ $n \times n$ trên $k$ với $AB = BA$. Chứng tỏ rằng $C_n$ là bất khả quy.

Một ma trận $B$ được gọi là cyclic nếu có một vectơ $v$ sao cho $v, Bv, \dots, B^{n-1}v$ là một cơ sở của $k^n$.

1. Cho $B$ là cyclic và $AB = BA$. Chứng tỏ rằng $A$ là một đa thức theo $B$.
2. Chứng tỏ rằng bao đóng của tập các cặp $(A, B) \in C_n$ với $B$ cyclic là bất khả quy.
3. Chứng tỏ rằng với mọi ma trận $A$ có một ma trận cyclic $R$ với $AR = RA$.
4. Cho $(A, B) \in C_n$. Hãy nhìn vào các cặp $(A, (1 - s)B + sR)$ với $s \in k$, và hoàn thành chứng minh.
:::

::: exercise exr:avar-ax {level=4 source=ax1969}
Cho $X \subseteq \mathbb{A}^n$ là một đa tạp afin và $\varphi : X \to X$ là một ánh xạ đa thức đơn ánh. Chứng tỏ rằng $\varphi$ là toàn ánh. (Gợi ý: một ánh xạ từ một tập hữu hạn đến chính nó có tính chất này. Nếu $c \in X$ không nằm trong ảnh, hãy dùng Nullstellensatz để viết sự kiện này và tính đơn ánh thành các đồng nhất thức giữa các đa thức. Một trường hữu hạn sinh như một vành thì hữu hạn, theo A7, @prop:nlst-z-residue.) Có phải mọi ánh xạ đa thức toàn ánh $\mathbb{A}^1 \to \mathbb{A}^1$ đều là đơn ánh không?
:::

::: exercise exr:avar-node-points {level=2 compute=true}
1. Dùng @alg:avar-points để đếm các điểm của $y^2 = x^3 + x^2$ trên $\mathbb{F}_p$ với các số nguyên tố $p \leq 31$. Giải thích các con số.
2. Với $p = 7$ và $p = 11$, đếm các điểm của $y^2 = x^3 + cx^2$ trên $\mathbb{F}_p$ với mỗi $c \neq 0$. Tìm một quy tắc cho số điểm và chứng minh nó với mọi số nguyên tố lẻ.
:::

::: exercise exr:avar-lean {level=2 lean=true}
Trong Mathlib, `MvPolynomial.zeroLocus k J` là tập các không điểm trong $k^n$ của một iđêan `J`, và `X 0`, `X 1` là các biến của `MvPolynomial (Fin 2) k`. Chứng minh rằng $V(xy) = V(x) \cup V(y)$. Bổ đề `MvPolynomial.zeroLocus_span` mô tả các không điểm của một iđêan được cho bởi các phần tử sinh.

```lean
import Mathlib

open MvPolynomial

example (k : Type*) [Field k] :
    zeroLocus k (Ideal.span {(X 0 * X 1 : MvPolynomial (Fin 2) k)}) =
      zeroLocus k (Ideal.span {(X 0 : MvPolynomial (Fin 2) k)}) ∪
      zeroLocus k (Ideal.span {(X 1 : MvPolynomial (Fin 2) k)}) := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao hình thực của một đường cong có thể giấu đi các điểm.
- Thảo luận: hai tập con mở khác rỗng của một đường thẳng luôn gặp nhau. Những thói quen nào từ $\mathbb{R}^n$ không còn đúng ở đây?
- Dạy lại ý chính: làm sao một vành các hàm có thể biết hình dạng của một đa tạp?
- Dự án: chọn một đường cong phẳng được tham số hóa. Đếm các điểm của nó trên $\mathbb{F}_7$ từ phương trình và từ tham số, và giải thích mỗi sự khác nhau.
