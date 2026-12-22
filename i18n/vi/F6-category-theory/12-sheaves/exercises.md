---
title: Bài tập
source: content/F6-category-theory/12-sheaves/exercises.md
source_hash: "1c7c2b87"
translator: agent
reviewed_by: ""
---

::: exercise exr:shv-continuous-presheaf {level=1}
Chứng minh rằng các hàm liên tục tạo thành một tiền bó vành $C$ trên $\mathbb{R}$, với các đồng cấu vành làm ánh xạ thu hẹp. Chứng minh rằng phép thu hẹp $C(\mathbb{R}) \to C((0, 1))$ không là đơn ánh và cũng không là toàn ánh.
:::

::: exercise exr:shv-two-components {level=1}
Cho $X = (0, 1) \cup (2, 3)$ và cho $P$ là tiền bó hằng trên $X$ với giá trị $\{0, 1\}$. Với phủ của $X$ bởi hai khoảng của nó, hãy đếm số họ tương thích và số phần tử của $P(X)$. Tập $P^{\#}(X)$ có bao nhiêu phần tử?
:::

::: exercise exr:shv-constant-stalks {level=1}
Chứng minh rằng mỗi thớ của bó hằng $\underline{A}$ là $A$, và hai hàm hằng địa phương có cùng mầm tại $x$ khi và chỉ khi chúng nhận cùng một giá trị tại $x$.
:::

::: exercise exr:shv-section-restriction {level=1}
Cho $E \subseteq X$ là một không gian con và $p \colon E \to X$ là phép nhúng của nó. Chứng minh rằng $\Gamma(U, p)$ là một điểm khi $U \subseteq E$ và là tập rỗng trong trường hợp ngược lại, và hãy cho các ánh xạ thu hẹp. Chứng minh rằng thớ tại $x$ là một điểm khi $x$ là một điểm trong của $E$, và là tập rỗng trong trường hợp ngược lại.
:::

::: exercise exr:shv-indiscrete {level=2}
Cho $X$ mang tôpô chỉ có hai tập mở $\varnothing$ và $X$. Chứng minh rằng $F \mapsto F(X)$ là một tương đương từ $\mathsf{Sh}(X)$ tới $\mathsf{Set}$, và tính các thớ của một bó.
:::

::: exercise exr:shv-sierpinski-morphisms {level=2}
Chứng minh @prop:shv-sierpinski. Chứng minh rằng một cấu xạ giữa các bó trên không gian Sierpiński là một hình vuông giao hoán, và đếm bằng tay $8$ bó trên $S$ mà các tập của chúng có $1$ hoặc $2$ phần tử.
:::

::: exercise exr:shv-locally-bounded {level=2}
Cho $B'(U)$ là tập mọi hàm bị chặn $U \to \mathbb{R}$, liên tục hay không. Chứng minh rằng các hàm bị chặn địa phương, tức là bị chặn trên một tập mở quanh mỗi điểm, tạo thành một bó, và bó đó là bó hóa của $B'$. Hãy cho một lát cắt trên $(0, 1)$ không nằm trong $B'((0, 1))$.
:::

::: exercise exr:shv-skyscraper-image {level=2}
Cho $i \colon \{x\} \to X$ là phép nhúng của một điểm. Chứng minh rằng $i_\ast A \cong x_\ast A$. Với tiền bó $O$ các tập con mở trên không gian span và $|A| = 2$, hãy đếm các cấu xạ $O \to a_\ast A$ bằng @thm:shv-image-adjunction.
:::

::: exercise exr:shv-germ-units {level=2}
Thớ $C_x$ của bó các hàm liên tục trên $\mathbb{R}$ là một vành. Chứng minh rằng mầm của $f$ là một phần tử khả nghịch khi và chỉ khi $f(x) \ne 0$. Suy ra rằng các mầm với $f(x) = 0$ tạo thành iđêan tối đại duy nhất của $C_x$.
:::

::: exercise exr:shv-equalizer-ab {level=3}
Cho $F$ là một tiền bó nhóm abel. Chứng minh rằng $F$ là một bó khi và chỉ khi, với mỗi phủ của mỗi tập mở $U$, dãy $0 \to F(U) \to \prod F(U_i) \to \prod F(U_i \cap U_j)$ là khớp, với các ánh xạ $e$ và $p - q$ của @eq:shv-equalizer.
:::

::: exercise exr:shv-separated {level=3}
Chứng minh rằng một tiền bó $F$ thỏa điều kiện tính địa phương của @def:shv-sheaf khi và chỉ khi mỗi ánh xạ $\eta_U \colon F(U) \to F^{\#}(U)$ là đơn ánh.
:::

::: exercise exr:shv-double-cover {level=3}
Cho $p \colon S^1 \to S^1$ là ánh xạ $z \mapsto z^2$ của đường tròn đơn vị trong $\mathbb{C}$. Chứng minh rằng $p$ là một phép đồng phôi địa phương, và bó các lát cắt của nó có $2$ phần tử trên mỗi cung mở $A \ne S^1$ và không có phần tử nào trên $S^1$. Suy ra rằng bó này là hằng địa phương nhưng không là bó hằng.
:::

::: exercise exr:shv-polynomial {level=3}
Cho $\mathrm{Pol}(U)$ là tập các hàm trên một tập mở $U \subseteq \mathbb{R}$ là thu hẹp của các đa thức. Chứng minh rằng $\mathrm{Pol}$ là một tiền bó thỏa tính địa phương, và bó hóa của nó là bó các hàm là đa thức ở gần mỗi điểm. Chứng minh rằng hai tiền bó này trùng nhau trên mỗi khoảng mở và khác nhau trên $(0, 1) \cup (2, 3)$.
:::

::: exercise exr:shv-images-compose {level=3}
Cho $f \colon X \to Y$ và $g \colon Y \to Z$ là liên tục. Chứng minh rằng $(g \circ f)_\ast = g_\ast \circ f_\ast$ và $(g \circ f)^{-1} \cong f^{-1} \circ g^{-1}$. Với phép nhúng $j$ của một tập mở $U$, chứng minh rằng $j^{-1} j_\ast F \cong F$.
:::

::: exercise exr:shv-leray {level=4 source=leray1946}
Các bó đầu tiên của Leray gán các môđun cho các tập đóng của một không gian. Với một tập đóng $K \subseteq \mathbb{R}$, chứng minh rằng mỗi hàm liên tục trên $K$ mở rộng được lên $\mathbb{R}$, bằng nội suy tuyến tính trên các khoảng trống bị chặn. Chứng minh rằng ánh xạ từ $\operatorname{colim}_{U \supseteq K} C(U)$ tới $C(K)$ là toàn ánh, và nó không là đơn ánh với $K = \{0\}$.
:::

::: exercise exr:shv-godement {level=4 source=godement1958}
Cuốn sách của Godement xây dựng đối đồng điều bó, thứ đo sự thất bại của việc dán trong @prop:shv-exponential. Cho $Q$ là đối hạt nhân tiền bó của $\exp$ ở đó. Chứng minh rằng $Q(D) = 0$ với mỗi đĩa mở $D \subseteq \mathbb{C} \setminus \{0\}$. Với $g \in C(X, \mathbb{C}^\times)$, hãy nâng $t \mapsto g(e^{it})$ dọc theo $\exp$ thành một hàm liên tục $L$ trên $[0, 2 \pi]$, và chứng minh rằng $g \mapsto (L(2 \pi) - L(0)) / (2 \pi i)$ cho một đẳng cấu $Q(X) \cong \mathbb{Z}$.
:::

::: exercise exr:shv-compute {level=2 compute=true}
Với gói `sheaf`, hãy liệt kê các tiền bó trên không gian span mà các tập của chúng có $1$ hoặc $2$ phần tử, và kiểm tra rằng $26$ trong số $904$ tiền bó đó là bó. Giải thích số $26$ bằng @ex:shv-span. Lặp lại cho không gian Sierpiński, với $36$ tiền bó và $8$ bó, và cho một tôpô trên $3$ điểm do bạn chọn.
:::

::: exercise exr:shv-lean {level=2 lean=true}
Trong Mathlib, một bó các kiểu trên một không gian `X` là một `TopCat.Sheaf (Type) X`, và `Opens.leSupr U i` là phép nhúng của `U i` vào hợp. Chứng minh điều kiện tính địa phương của @def:shv-sheaf bằng `TopCat.Sheaf.eq_of_locally_eq`.

```lean
import Mathlib.Topology.Sheaves.SheafCondition.UniqueGluing
open CategoryTheory TopologicalSpace Opposite

example {X : TopCat.{0}} (F : TopCat.Sheaf (Type 0) X) {ι : Type} (U : ι → Opens X)
    (s t : F.1.obj (op (iSup U)))
    (h : ∀ i, F.1.map (Opens.leSupr U i).op s = F.1.map (Opens.leSupr U i).op t) :
    s = t := by
  sorry
```
:::

::: lean exr:shv-lean
:::

## Cùng trao đổi

- Tính liên tục, tính khả vi và tính hằng địa phương là các tính chất địa phương, còn tính bị chặn thì không. Hãy tìm một điều kiện khác trên các hàm, và xác định xem nó có cho một bó hay không.
- Một bó là một hàm tử, một không gian trên $X$, và một họ các thớ được dán bởi các lát cắt. Trong ba cách nhìn này, cách nào làm cho mỗi chứng minh của chương dễ nhất?
- Một dự án nhỏ: với gói `sheaf`, hãy tính bó hóa của các tiền bó ngẫu nhiên trên $29$ tôpô trên $3$ điểm, và kiểm tra rằng mỗi ánh xạ đơn vị $\eta \colon P \to P^{\#}$ là một song ánh trên các thớ.
