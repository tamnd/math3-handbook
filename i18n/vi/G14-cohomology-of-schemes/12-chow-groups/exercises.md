---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/12-chow-groups/exercises.md
source_hash: "02bb3f46"
translator: agent
reviewed_by: ""
---

Các quy ước của Mục 12.1 vẫn có hiệu lực, và $K$ là một trường bất kỳ.

::: exercise exr:chgr-monomial {level=1}
Tìm các chu trình của các lược đồ con $x^2y^3 = 0$ và $x^2y^3 = x^3y^2 = 0$ của $\mathbb{A}^2$.
:::

::: exercise exr:chgr-quadratic-quotient {level=1}
Tìm ước của $(x^2 - y^2)/z^2$ trên $\mathbb{P}^2$, kể cả trong đặc số $2$. Phần dương có bậc bao nhiêu?
:::

::: exercise exr:chgr-punctured {level=1}
Tính $A_k(\mathbb{A}^n \setminus \{0\})$ với mọi $k$ và mọi $n \geq 1$.
:::

::: exercise exr:chgr-plane-complement {level=2}
Cho $C \subset \mathbb{P}^2$ là một đa tạp con có số chiều $1$ và bậc $d$. Chỉ ra rằng $A_1(\mathbb{P}^2 \setminus C) \cong \mathbb{Z}/d$. Với một hợp của các đường cong có bậc $d_1, \dots, d_m$, nhóm này là gì?
:::

::: exercise exr:chgr-genus-one {level=2}
Cho $E$ là một đường cong xạ ảnh trơn liên thông hình học có giống $1$, và $P \neq Q$ là các điểm hữu tỉ. Chỉ ra rằng $[P] \not\sim [Q]$. Cho $O$ là một điểm hữu tỉ. Tìm một điểm hữu tỉ $R$ với $[P] + [Q] \sim [R] + [O]$.
:::

::: exercise exr:chgr-not-proper {level=2}
Xét $f : \mathbb{A}^1 \to \operatorname{Spec}K$. Định nghĩa $f_\ast$ trên các $0$-chu trình bằng các bậc. Chỉ ra rằng nó không tương thích với tương đương hữu tỉ. Chỉ ra điều tương tự cho phép nhúng $\mathbb{A}^1 \to \mathbb{P}^1$.
:::

::: exercise exr:chgr-blow-up {level=2}
Cho $b : X \to \mathbb{P}^2$ là phép nổ của một điểm hữu tỉ $p$, $E$ là ước ngoại lệ, và $H$ là nghịch ảnh của một đường thẳng không chứa $p$. Chỉ ra rằng $A_2(X) = \mathbb{Z}$, $A_1(X) = \mathbb{Z}[E] \oplus \mathbb{Z}[H]$ và $A_0(X) = \mathbb{Z}$. Tìm lớp của biến đổi ngặt của một đường thẳng đi qua $p$.
:::

::: exercise exr:chgr-nodal {level=2}
Giả sử $\operatorname{char}K \neq 2$.

1. Chỉ ra rằng $A_0(C) = \mathbb{Z}$ với đường bậc ba có điểm nút $C : y^2z = x^2z + x^3$.
2. Cho $K = \mathbb{Q}$ và $C' : y^2z = 2x^2z + x^3$. Chỉ ra rằng $A_0(C') \cong \mathbb{Z} \oplus \mathbb{Z}/2$.
:::

::: exercise exr:chgr-normal-order {level=3 compute=true}
Giả sử $\operatorname{char}K \neq 2$ và $m \geq 1$, và gọi $o$ là gốc tọa độ trên đường cong $y^2 = x^{2m}(1 + x)$.

1. Cho $m = 2$. Tìm các điểm nằm trên $o$ trong phép chuẩn hóa, và tìm các cấp của $x$, $y$, $y - x^2$ và $y + x^2$ tại $o$.
2. Tìm một hàm có cấp $1$ tại $o$ mà không chính quy ở đó. Tìm một hàm có cấp $0$ sao cho, trên phép chuẩn hóa, cả nó và nghịch đảo của nó đều không chính quy tại ít nhất một điểm nằm trên $o$.
3. Tính các cấp của $y$ và $y - x^m$ với $m \leq 5$ bằng gói `examples/G14/chow`, hoặc bằng tay. Tìm quy tắc cho mọi $m$ và chứng minh nó.
:::

::: exercise exr:chgr-affine-genus-one {level=3}
Cho $E$ là một đường cong xạ ảnh trơn liên thông có giống $1$ trên $\mathbb{C}$, $O \in E$ và $U = E \setminus \{O\}$. Chỉ ra rằng $U$ là afin và $A_0(U) \cong E(\mathbb{C}) \neq 0$.
:::

::: exercise exr:chgr-tame {level=4 source=stacksproject2026}
Cho $A$ là một miền nguyên địa phương Noether có số chiều $2$ và là miền phân tích duy nhất, chẳng hạn một vành chính quy (@thm:rrsf-factorial), với trường các thương $L$. Với một iđêan nguyên tố $\mathfrak{p}$ có độ cao $1$ và định giá $v$, và với $a, b \in L^\times$, gọi $\partial_{\mathfrak{p}}(a, b)$ là lớp của $(-1)^{v(a)v(b)}a^{v(b)}b^{-v(a)}$ trong $\kappa(\mathfrak{p})^\times$.

1. Chỉ ra rằng $\partial_{\mathfrak{p}}$ là nhân tính theo $a$ và theo $b$, và $\partial_{\mathfrak{p}}(a, -a) = 1$.
2. Chỉ ra rằng $\sum_{\mathfrak{p}}\operatorname{ord}_{A/\mathfrak{p}}(\partial_{\mathfrak{p}}(a, b)) = 0$. Hãy đưa về các phần tử khả nghịch và các phần tử nguyên tố.
3. Cho $W$ là một đa tạp có số chiều $k + 1$ với các vành địa phương $\mathcal{O}_{W,V}$ phân tích duy nhất, $D$ là một ước Cartier trên $W$ và $r \in K(W)^\times$. Không dùng phép nổ, chỉ ra rằng $c_1(\mathcal{O}_W(D)) \cap \operatorname{div}_W(r) = 0$. Với $T \subset W$ có đối chiều $1$ và một phương trình địa phương $f$ của $D$, hãy xem $\partial_T(r, f)$ như một lát cắt hữu tỉ của một lũy thừa của $\mathcal{O}_W(D)|_T$.
:::

::: exercise exr:chgr-lean {level=2 lean=true}
Cho $p$ là một phần tử nguyên tố của một miền nguyên. Chỉ ra bằng Lean rằng các số mũ đúng của $p$ trong $a$ và trong $b$ cộng lại thành số mũ đúng của $p$ trong $ab$. Trong một vành định giá rời rạc, đây là phần 1 của @prop:chgr-order.

```lean
import Mathlib.Algebra.Prime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

theorem order_mul {R : Type*} [CommRing R] [IsDomain R] {p a b : R} (hp : Prime p) {m n : ℕ}
    (ha : p ^ m ∣ a ∧ ¬ p ^ (m + 1) ∣ a) (hb : p ^ n ∣ b ∧ ¬ p ^ (n + 1) ∣ b) :
    p ^ (m + n) ∣ a * b ∧ ¬ p ^ (m + n + 1) ∣ a * b := by
  sorry
```
:::

## Cùng trao đổi

1. Cấp của một hàm không cho biết các nhánh được dán với nhau như thế nào. Khi nào đây là một lợi thế, và khi nào là một mất mát?
2. Vì sao các điểm trên một đường cong afin có thể tương đương với $0$?
3. Hãy giải thích cho một người bạn vì sao câu “một đường conic cắt chính nó tại bốn điểm” có nghĩa.

Dự án: mở rộng gói Go cho $\mathbb{P}^1 \times \mathbb{P}^1 \times \mathbb{P}^1$. Những bộ ba ước nào cho ta số $1$?
