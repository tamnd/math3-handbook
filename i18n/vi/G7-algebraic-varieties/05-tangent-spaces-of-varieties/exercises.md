---
title: "Bài tập"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/exercises.md
source_hash: "a6dc4e51"
translator: agent
reviewed_by: ""
---


Như mọi khi trong cuốn sách này, $k$ là một trường đóng đại số.

::: exercise exr:tspc-cone {level=1}
Cho $X = V(xy - z^3) \subseteq \mathbb{A}^3$. Tìm $T_pX$ tại gốc tọa độ và tại $(1, 1, 1)$, trong mọi đặc số. Tại những điểm nào của $X$ không gian tiếp xúc là cùng một không gian con của $k^3$ như tại $(1, 1, 1)$?
:::

::: exercise exr:tspc-singular-cubic {level=1}
Tìm các điểm kỳ dị của đường cong $y^2 = x^3 - 3x + 2$ trong $\mathbb{A}^2$ trong mọi đặc số. Dời điểm kỳ dị về gốc tọa độ và quyết định xem bạn thấy một điểm nút hay một điểm lùi.
:::

::: exercise exr:tspc-umbrella {level=1}
Tìm tập các điểm kỳ dị của mặt $x^2w = y^2z$ trong $\mathbb{P}^3$ trong mọi đặc số.
:::

::: exercise exr:tspc-cusp-map {level=1}
Cho $C = V(y^2 - x^3) \subseteq \mathbb{A}^2$ và $\varphi : \mathbb{A}^1 \to C$, $t \mapsto (t^2, t^3)$. Tìm $d_t\varphi$ với mọi $t$. Với những $t$ nào nó là đơn ánh, và với những $t$ nào nó là toàn ánh lên $T_{\varphi(t)}C$? Hãy xem cả các đặc số $2$ và $3$.
:::

::: exercise exr:tspc-product {level=2}
Chứng minh @prop:tspc-product. *Gợi ý:* dùng các ánh xạ $x \mapsto (x, q)$ và $y \mapsto (p, y)$.
:::

::: exercise exr:tspc-chain {level=2}
Chứng minh @prop:tspc-chain.
:::

::: exercise exr:tspc-orthogonal {level=2}
Cho $\mathrm{O}_n(k) = \{ A : A^{\mathsf{T}}A = E \} \subseteq \mathbb{A}^{n^2}$.

1. Cho $\operatorname{char} k \ne 2$. Chứng tỏ rằng không gian tiếp xúc tại $E$ là không gian các ma trận với $A^{\mathsf{T}} = -A$, và tìm $\dim_E \mathrm{O}_n(k)$. *Gợi ý:* đếm số phương trình để có một chặn dưới.
2. Cho $\operatorname{char} k = 2$ và $n = 1$. Điều gì không ổn?
:::

::: exercise exr:tspc-linear-space {level=2}
Cho $F$ là một dạng bậc $d \ge 2$ theo $x_0, \dots, x_n$ triệt tiêu trên một không gian con tuyến tính của $\mathbb{P}^n$ có số chiều $m \ge n/2$. Chứng minh rằng $F$ là một dạng kỳ dị. Những mặt trơn nào trong $\mathbb{P}^3$, có mọi thành phần đều có số chiều $2$, chứa một mặt phẳng?
:::

::: exercise exr:tspc-euler {level=2}
Cho $\operatorname{char} k = p > 0$, và cho $F$ là một dạng bậc $d \ge 2$ theo $n + 1$ biến.

1. Giả sử $p \nmid d$. Chứng tỏ rằng $F$ kỳ dị đúng tại các không điểm chung của những đạo hàm riêng của nó.
2. Giả sử $p \mid d$ và $d \ge 3$. Chứng tỏ rằng $x^d + y^{d - 1}z + z^{d - 1}x$ là một dạng trơn, mặc dù các đạo hàm riêng của nó có một không điểm chung trong $\mathbb{P}^2$.
3. Giả sử $p \mid d$, và cho $q$ là một không điểm chung của các đạo hàm riêng của $F$. Tìm một dạng $G$ bậc $d/p$ sao cho $F + G^p$ và mọi đạo hàm của nó triệt tiêu tại $q$.
:::

::: exercise exr:tspc-one-equation {level=3}
Cho $X \subseteq \mathbb{A}^n$ là một đa tạp afin và $p \in X$. Chứng minh rằng hai phát biểu sau là tương đương.

1. $p$ là một điểm trơn của $X$ và $\dim_p X = n - 1$.
2. Có một đa thức $f \in I(X)$ với $d_pf \ne 0$ sinh ra iđêan của $X$ trong vành địa phương $\mathcal{O}_{\mathbb{A}^n,p}$.
:::

::: exercise exr:tspc-determinantal {level=3}
Cho $1 \le r < \min(m, n)$, và cho $M_r \subseteq \mathbb{A}^{mn}$ là đa tạp các ma trận $m \times n$ có hạng nhiều nhất là $r$. Chứng minh rằng $\operatorname{Sing} M_r = M_{r - 1}$. *Gợi ý:* với một ma trận $A$ có hạng nhỏ hơn hãy nhìn các đường thẳng $A + tE_{ij}$. Với hạng $r$ hãy dùng các ma trận khả nghịch ở cả hai phía.
:::

::: exercise exr:tspc-finite-iso {level=3}
Cho $\varphi : X \to Y$ là một cấu xạ hữu hạn song ánh sao cho $d_p\varphi$ là đơn ánh với mọi $p \in X$. Chứng minh rằng $\varphi$ là một đẳng cấu. Giả thiết nào không thỏa mãn với $t \mapsto (t^2, t^3)$ lên đường cong có điểm lùi?
:::

::: exercise exr:tspc-group {level=3}
Một *nhóm đại số* là một đa tạp tựa xạ ảnh $G$ với một cấu trúc nhóm sao cho phép nhân $G \times G \to G$ và phép nghịch đảo $G \to G$ là các cấu xạ. Chứng minh rằng $G$ là trơn, rằng các thành phần của nó rời nhau, và rằng tất cả chúng có cùng số chiều.
:::

::: exercise exr:tspc-pencil {level=3}
Cho $\operatorname{char} k \ne 2$, $n \ge 2$ và $a_0, \dots, a_n \in k$. Chứng minh rằng, với các $a_i$ khác nhau, đa tạp
$$ X = V\Big( \sum_{i = 0}^n x_i^2 , \ \sum_{i = 0}^n a_ix_i^2 \Big) \subseteq \mathbb{P}^n $$
là trơn có số chiều thuần $n - 2$. Chứng tỏ rằng $X$ kỳ dị nếu $n = 3$, $a_0 = a_1$ và $a_0, a_2, a_3$ khác nhau.
:::

::: exercise exr:tspc-biduality {level=4 source=harris1992}
Cho $\operatorname{char} k = 0$, và cho $X \subsetneq \mathbb{P}^n$ là một đa tạp xạ ảnh bất khả quy khác rỗng. Cho $C_X \subseteq \mathbb{P}^n \times \check{\mathbb{P}}^n$ là bao đóng của tập các cặp $(p, H)$ với một điểm trơn $p$ của $X$ và $\mathbb{T}_pX \subseteq H$.

1. Chứng tỏ rằng $C_X$ là bất khả quy có số chiều $n - 1$, và ảnh của nó trong $\check{\mathbb{P}}^n$ là $X^*$.
2. Cho $(p, H)$ là một điểm tổng quát của $C_X$. Chứng tỏ rằng $\mathbb{T}_HX^*$ nằm trong siêu phẳng gồm mọi $H'$ với $p \in H'$. *Gợi ý:* lấy vi phân của $\sum_i h_ip_i = 0$, và dùng @lem:tspc-generic-surjective.
3. Suy ra rằng $C_X$ và $C_{X^*}$ bằng nhau sau khi đổi chỗ hai nhân tử, và $X^{**} = X$.
:::

::: exercise exr:tspc-kleiman {level=4 source=kleiman1974}
Cho $\operatorname{char} k = 0$, cho $X, Y \subseteq \mathbb{P}^n$ là các đa tạp xạ ảnh bất khả quy trơn, và $G = \mathrm{GL}_{n + 1}(k)$. Chứng minh rằng có một tập mở khác rỗng $V \subseteq G$ sao cho với mỗi $g \in V$ các đa tạp $gX$ và $Y$ cắt nhau hoành hoặc hoàn toàn không gặp nhau. *Gợi ý:* đặt $W = \{ (g, x) \in G \times X : gx \in Y \}$. Chứng tỏ rằng $W$ là trơn, và nghiên cứu phép chiếu $W \to G$.
:::

::: exercise exr:tspc-cubic-count {level=2 compute=true}
Một dạng bậc ba theo $x, y, z$ trên $\mathbb{F}_q$ có $10$ hệ số. Sai khác một nhân tử hằng có $(q^{10} - 1)/(q - 1)$ dạng như thế.

1. Cho $F$ là một dạng kỳ dị trên bao đóng đại số của $\mathbb{F}_q$. Chứng tỏ rằng nó có một điểm kỳ dị có tọa độ trong $\mathbb{F}_q$, $\mathbb{F}_{q^2}$ hoặc $\mathbb{F}_{q^3}$.
2. Đếm các dạng bậc ba trơn và kỳ dị với $q = 2$ và $q = 3$ bằng một chương trình. Tỉ lệ các dạng kỳ dị là bao nhiêu? So sánh nó với $1/q$.
:::

::: exercise exr:tspc-fermat-lean {level=2 lean=true}
Chứng minh trong Lean rằng các đạo hàm riêng của $x^3 + y^3 + z^3$ chỉ có không điểm chung $0$ nếu $3 \ne 0$ trong trường.

```lean
import Mathlib.Algebra.MvPolynomial.PDeriv

open MvPolynomial in
example {K : Type*} [Field K] (h3 : (3 : K) ≠ 0) (v : Fin 3 → K) :
    (∀ i, eval v (pderiv i (∑ j, X j ^ 3 : MvPolynomial (Fin 3) K)) = 0) ↔ v = 0 := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao mặt nón có mặt phẳng tiếp xúc tại mọi điểm trừ một điểm, mà không dùng từ “giới hạn”.
- Thảo luận với nhóm của bạn: một hình vẽ thực của một đường cong không cho thấy chỗ gãy nào, nhưng đường cong lại kỳ dị ở đó. Điều này có thể xảy ra như thế nào, và bạn tin phép thử nào?
- Dạy lại ý chính bằng lời của bạn: vì sao việc đếm các cặp (điểm, siêu phẳng) chứng minh rằng hầu hết các thiết diện phẳng của một mặt trơn là trơn?
- Dự án: chọn một họ các đường cong phẳng với một tham số $t$, chẳng hạn $y^2 = x^3 + tx + 1$. Tìm các giá trị của $t$ có đường cong kỳ dị trên $\mathbb{C}$ và trên $\overline{\mathbb{F}}_p$ với $p$ nhỏ. Tìm một số nguyên tố mà với nó mọi đường cong trong họ của bạn đều kỳ dị.
