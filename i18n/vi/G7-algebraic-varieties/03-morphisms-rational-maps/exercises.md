---
title: "Bài tập"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/exercises.md
source_hash: "84084672"
translator: agent
reviewed_by: ""
---

Như mọi khi trong cuốn sách này, $k$ là một trường đóng đại số.

::: exercise exr:mrat-conic {level=1}
Chứng tỏ rằng $[s : t] \mapsto [s^2 : st : t^2]$ là một đẳng cấu từ $\mathbb{P}^1$ đến đường conic $xz = y^2$ trong $\mathbb{P}^2$, trong mọi đặc số. Viết ánh xạ ngược bằng hai công thức. Có công thức nào trong số đó xác định ánh xạ ngược trên toàn bộ đường conic không?
:::

::: exercise exr:mrat-cusp-domain {level=1}
Cho $Y = V(y^2 - x^3) \subseteq \mathbb{A}^2$. Tìm miền xác định của hàm hữu tỉ $y/x$ trên $Y$. $(y/x)^2$ có xác định tại nhiều điểm hơn không?
:::

::: exercise exr:mrat-segre-image {level=1}
Cho $\sigma$ là phép nhúng Segre của $\mathbb{P}^1 \times \mathbb{P}^1$ vào $\mathbb{P}^3$ với ảnh $xw = yz$. Tìm các phương trình của các ảnh của $\{ [1 : 2] \} \times \mathbb{P}^1$, của $\mathbb{P}^1 \times \{ [1 : 2] \}$, và của đường chéo. Những ảnh nào trong số đó là đường thẳng?
:::

::: exercise exr:mrat-node-inverse {level=1}
Ánh xạ $\varphi(t) = (t^2 - 1, t^3 - t)$ đi từ $\mathbb{A}^1$ đến đường bậc ba có điểm nút $C = V(y^2 - x^3 - x^2)$. Tìm một ánh xạ hữu tỉ $C \dashrightarrow \mathbb{A}^1$ là nghịch đảo của $\varphi$. Cho $\operatorname{char} k \ne 2$. Chứng tỏ rằng nghịch đảo này không xác định tại $(0, 0)$.
:::

::: exercise exr:mrat-line-minus-point {level=2}
Chứng minh rằng $\mathbb{A}^1 \setminus \{ 0 \}$ là afin và không đẳng cấu với $\mathbb{A}^1$. Sau đó tìm mọi đẳng cấu từ $\mathbb{A}^1 \setminus \{ 0 \}$ đến chính nó.
:::

::: exercise exr:mrat-line-to-affine {level=2}
Không dùng @thm:mrat-complete trong bài tập này.

1. Chứng minh rằng mọi hàm chính quy trên $\mathbb{P}^1$ là hằng. Dùng các hạn chế của nó trên hai mảnh afin chuẩn.
2. Suy ra rằng mọi cấu xạ từ $\mathbb{P}^1$ đến một đa tạp afin là hằng.
3. Chứng minh rằng mọi cấu xạ từ $\mathbb{P}^n$ đến một đa tạp afin là hằng.
:::

::: exercise exr:mrat-graph {level=2}
Chứng minh @prop:mrat-graph.
:::

::: exercise exr:mrat-cremona-line {level=2}
Cho $\kappa$ là phép biến đổi Cremona bậc hai, và cho $L$ là đường thẳng $ax + by + cz = 0$ trong $\mathbb{P}^2$. Tìm ảnh của $L \cap \operatorname{dom} \kappa$ và bao đóng của nó trong các trường hợp sau: $abc \ne 0$; đúng một trong các số $a, b, c$ bằng $0$; đúng hai trong số chúng bằng $0$. Những đường thẳng nào có ảnh với bao đóng là một đường thẳng?
:::

::: exercise exr:mrat-complement {level=2}
Cho $F$ là một dạng khác không bậc $d \ge 1$ trong $S = k[x_0, \dots, x_n]$, và cho $X = \mathbb{P}^n \setminus V(F)$.

1. Cho $n = 2$ và $F = xy - z^2$. Theo @eq:mrat-hyperplane-section, $\nu_2$ chuyển $X$ thành một tập con đóng của $\mathbb{P}^5 \setminus H_F \cong \mathbb{A}^5$. Hãy chọn các tọa độ trên $\mathbb{A}^5$ này, viết chúng thành các hàm trên $X$, và tìm các phương trình của tập con đóng.
2. Chứng minh rằng các hàm chính quy trên $X$ là các thương $G/F^m$ với $m \ge 0$ và một dạng $G$ bậc $md$.
3. Cho $n \ge 1$ và $F = x_0x_1$. Chứng minh rằng $X$ không đẳng cấu với $\mathbb{A}^n$.
:::

::: exercise exr:mrat-quadric-plane {level=3}
1. Cho $F, G \in k[x, y, z]$ là các dạng có bậc $m, n \ge 1$. Chứng minh rằng $V(F, G) \subseteq \mathbb{P}^2$ khác rỗng. Gợi ý: giả sử nó rỗng, và ước lượng số chiều của phần bậc $d$ của iđêan $(F, G)$ với $d$ lớn.
2. Chứng minh rằng $\mathbb{P}^1 \times \mathbb{P}^1$ và $\mathbb{P}^2$ là song hữu tỉ.
3. Chứng minh rằng $\mathbb{P}^1 \times \mathbb{P}^1$ và $\mathbb{P}^2$ không đẳng cấu.
:::

::: exercise exr:mrat-to-affine {level=3}
Chứng minh @prop:mrat-to-affine.
:::

::: exercise exr:mrat-curve-extend {level=3}
1. Cho $X \subseteq \mathbb{P}^m$ là một đa tạp xạ ảnh. Chứng minh rằng mọi ánh xạ hữu tỉ $\mathbb{P}^1 \dashrightarrow X$ là một cấu xạ, tức là miền xác định của nó là $\mathbb{P}^1$.
2. Chứng tỏ rằng điều này sai khi thay bằng $\mathbb{P}^2$ ở vị trí của $\mathbb{P}^1$, và khi thay bằng $\mathbb{A}^1$ ở vị trí của $X$.
:::

::: exercise exr:mrat-pgl2 {level=3}
Chứng minh rằng mọi đẳng cấu từ $\mathbb{P}^1$ đến chính nó có dạng $[s : t] \mapsto [as + bt : cs + et]$ với $ae - bc \ne 0$. Không dùng @exr:mrat-pgln.
:::

::: exercise exr:mrat-resultant {level=3}
Cho $m, n \ge 1$. Một cặp dạng hai biến $F = \sum a_is^{m - i}t^i$ và $G = \sum b_js^{n - j}t^j$ là một điểm của $\mathbb{A}^{m + n + 2}$. Cho $R$ là tập các cặp có một không điểm chung trong $\mathbb{P}^1$.

1. Chứng minh bằng @thm:mrat-complete rằng $R$ là đóng.
2. Cho $\operatorname{Res}(F, G)$ là định thức của ánh xạ tuyến tính $S_{n - 1} \times S_{m - 1} \to S_{m + n - 1}$, $(A, B) \mapsto AF + BG$, trong các cơ sở gồm các đơn thức. Chứng minh rằng $R$ là siêu mặt $\operatorname{Res} = 0$, cả với các cặp có $a_0 = 0$ hoặc $b_0 = 0$.
3. So sánh $\operatorname{Res}$ với kết thức của hai đa thức trong A5 (@def:splf-resultant). Kết thức của $F(s, 1)$ và $G(s, 1)$ có thể bỏ sót điều gì?
:::

::: exercise exr:mrat-pgln {level=4 source=harris1992}
1. Cho $\varphi : \mathbb{P}^n \dashrightarrow \mathbb{P}^m$ là một ánh xạ hữu tỉ. Chứng minh rằng có các dạng $F_0, \dots, F_m$ cùng bậc và không có nhân tử chung cho $\varphi$ trên một tập mở khác rỗng, và rằng chúng là duy nhất sai khác một hằng số chung. Chứng minh rằng $\operatorname{dom} \varphi$ là tập mà chúng không cùng triệt tiêu.
2. Chứng minh rằng mọi đẳng cấu từ $\mathbb{P}^n$ đến chính nó được cho bởi một ma trận khả nghịch, sao cho nhóm các đẳng cấu này là $\mathrm{PGL}_{n + 1}(k)$.
:::

::: exercise exr:mrat-cubic-threefold {level=4 source=clemensgriffiths1972}
Cho $\operatorname{char} k \ne 2$, và cho $X = V(F) \subseteq \mathbb{P}^4$ là một siêu mặt bậc ba *trơn*: dạng $F$ bậc $3$ và năm đạo hàm riêng của nó không có không điểm chung. Giả sử $X$ chứa một đường thẳng $L$. (Mọi siêu mặt bậc ba như vậy đều chứa các đường thẳng.) Chứng minh rằng $X$ là đơn hữu tỉ, theo các bước sau.

1. Chứng minh rằng $X$ bất khả quy và không chứa mặt phẳng nào.
2. Chọn các tọa độ $[s : t : y]$ với $y = (y_1, y_2, y_3)$ sao cho $L$ được cho bởi $y = 0$. Chứng tỏ rằng
$$ F = a s^2 + b st + c t^2 + d s + e t + f , $$ {#eq:mrat-threefold}
trong đó $a, b, c$ là các dạng tuyến tính theo $y$, $d, e$ là các dạng bậc $2$, và $f$ là một dạng bậc $3$. Chứng tỏ rằng $\ell_p = as^2 + bst + ct^2$ không là dạng không theo $y$ với bất kỳ $p = [s : t] \in L$ nào.
3. Cho $p \in L$ và $\ell_p(y) = 0$ với $y \ne 0$. Chứng tỏ rằng một đường thẳng đi qua $p$ và một điểm $[u : v : y]$ gặp $X$ tại $p$ ít nhất hai lần, và tìm điểm chung thứ ba của nó với $X$. Từ đó dựng một ánh xạ hữu tỉ $\mathbb{A}^4 \dashrightarrow X$.
4. Một mặt phẳng chứa $L$ gặp $X$ theo $L$ và theo một đường conic. Chứng minh rằng đường conic này bất khả quy với ít nhất một mặt phẳng.
5. Chứng minh rằng ánh xạ của bước 3 là trội.
:::

::: exercise exr:mrat-quadric-f7 {level=2 compute=true}
Viết một chương trình cho các ánh xạ $\pi$ và $\rho$ của @eq:mrat-segre-plane trên $\mathbb{F}_7$. Với mỗi điểm của mặt phẳng, liệt kê các điểm của mặt bậc hai $xw = yz$ mà $\pi$ chuyển thành nó, và ảnh của nó qua $\rho$. Tại những điểm nào các ánh xạ không còn là một song ánh? Kiểm tra các con số bằng tay.
:::

::: exercise exr:mrat-segre-lean {level=2 lean=true}
Chứng minh rằng ánh xạ Segre của $\mathbb{P}^1 \times \mathbb{P}^1$ là đơn ánh, trong các tọa độ trên một trường bất kỳ: nếu $a'_ib'_j = c\,a_ib_j$ với mọi $i, j \in \{ 0, 1 \}$ với $c \ne 0$ và các vectơ khác không $a, a', b, b'$ thì $a'$ là một bội khác không của $a$. Sau đó chứng minh điều này trong Lean.

```lean
import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic

example {k : Type*} [Field k] {a a' b b' : Fin 2 → k} (ha' : a' ≠ 0) (hb' : b' ≠ 0)
    {c : k} (h : ∀ i j, a' i * b' j = c * (a i * b j)) :
    ∃ r : k, r ≠ 0 ∧ ∀ i, a' i = r * a i := by
  sorry
```
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một hàm không có cực điểm trên $\mathbb{P}^1$ là hằng, trong khi $\mathbb{A}^1$ có nhiều hàm như vậy. Bạn dùng điểm ở vô cực ở đâu?
- Thảo luận với nhóm của bạn: một cấu xạ có giá trị tại mọi điểm, còn một ánh xạ hữu tỉ có thể thiếu giá trị tại một số điểm. Tìm các ví dụ mà một công thức thứ hai cho giá trị còn thiếu, và các ví dụ mà không công thức nào có thể làm điều đó. Bạn chứng minh loại thứ hai như thế nào?
- Dạy lại ý chính bằng lời của bạn: vì sao trường các hàm hữu tỉ biết gần như mọi điều về một đa tạp, và nó quên điều gì? Dùng đường thẳng, đường tròn và đường bậc ba có điểm lùi.
- Dự án: chọn một mặt bậc hai có một điểm hữu tỉ, chẳng hạn mặt hyperboloid $x^2 + y^2 = z^2 + 1$. Viết một chương trình liệt kê các điểm hữu tỉ trên nó bằng @alg:mrat-param, và vẽ chúng. Cho người khác xem hình và ba điểm mà họ có thể kiểm tra bằng tay.
