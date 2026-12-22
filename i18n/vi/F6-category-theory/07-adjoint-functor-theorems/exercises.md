---
title: Bài tập
source: content/F6-category-theory/07-adjoint-functor-theorems/exercises.md
source_hash: "01461966"
translator: agent
reviewed_by: ""
---

::: exercise exr:aft-grp-weakly-initial {level=1}
Cho $U \colon \mathsf{Grp} \to \mathsf{Set}$ là hàm tử quên và $S = \{a\}$. Hãy chứng minh rằng các cặp $(\mathbb{Z}/n, 1)$ với $n \ge 1$, cùng với $(\mathbb{Z}, 1)$, tạo thành một tập nghiệm tại $S$. Cặp nào trong số đó là một vật đầu của $(S \downarrow U)$?
:::

::: exercise exr:aft-subobjects-count {level=1}
Hãy đếm các vật con của $\mathbb{Z}/12$ trong $\mathsf{Grp}$. Sau đó hãy đếm các vật con trong $\mathsf{Top}$ của không gian thô có $2$ điểm.
:::

::: exercise exr:aft-interval-coseparator {level=1}
Cho $f, g \colon \{\ast\} \to S^1$ là các ánh xạ có giá trị $1$ và $i$. Hãy viết ra một $h \colon S^1 \to [0, 1]$ liên tục với $h \circ f \ne h \circ g$. Sau đó hãy chứng minh rằng không gian rời rạc $\{0, 1\}$ không là một vật đối tách trong $\mathsf{CHaus}$.
:::

::: exercise exr:aft-complete-lattice {level=1}
Cho $Q$ là các tập con của $\{0, 1\}$, sắp thứ tự theo quan hệ bao hàm, và cho $P = \{0 < 1\}$. Cho $G(A) = 1$ khi $0 \in A$, và $G'(A) = 1$ khi $A \ne \varnothing$, với giá trị $0$ trong các trường hợp còn lại. Hãy xác định ánh xạ nào trong $G$ và $G'$ bảo toàn mọi cận dưới lớn nhất. Hãy tìm liên hợp trái khi nó tồn tại, và giải thích sự thất bại của @alg:aft-poset khi nó không tồn tại.
:::

::: exercise exr:aft-initial-limit {level=2}
Cho $\mathcal{C}$ là một phạm trù. Hãy chứng minh rằng một vật $I$ là vật đầu khi và chỉ khi nó là đỉnh của một giới hạn của hàm tử đồng nhất $1_{\mathcal{C}}$. Với chiều đi từ một giới hạn $(L, p)$, trước hết hãy chứng minh rằng $p_L = 1_L$, bằng cách dùng điều kiện nón cho các cấu xạ $p_X \colon L \to X$.
:::

::: exercise exr:aft-free-ring {level=2}
Hãy chứng minh rằng một vành giao hoán sinh bởi một tập $T$ có nhiều nhất $\max(|T|, \aleph_0)$ phần tử. Hãy suy ra từ @thm:aft-general rằng hàm tử quên $\mathsf{CRing} \to \mathsf{Set}$ có một liên hợp trái, và gọi tên nó.
:::

::: exercise exr:aft-monoid-complete {level=2}
Cho $M$ là một vị nhóm có nhiều hơn một phần tử, xem như một phạm trù có một vật. Hãy chứng minh rằng $M$ không đầy đủ. Khi $M$ hữu hạn, hãy chứng minh trực tiếp rằng tích của hai bản sao của vật đó không tồn tại. Khi $M$ vô hạn, hãy chứng minh rằng tích của $|M|$ bản sao không tồn tại.
:::

::: exercise exr:aft-ab-solution-set {level=2}
Cho $U \colon \mathsf{Ab} \to \mathsf{Set}$ là hàm tử quên và $S = \{a\}$. Hãy làm theo dạng tường minh của chứng minh @prop:aft-free-group cho $\mathsf{Ab}$: cho $\Sigma$ là các cặp $(H, f)$ với $H$ là một nhóm abel trên một tập con của $\mathbb{N}$, cho $P = \prod_{(H, f) \in \Sigma} H$, và cho $p(a) = (f(a))_{(H, f)}$. Hãy chứng minh rằng $\langle p(a) \rangle \cong \mathbb{Z}$.
:::

::: exercise exr:aft-chaus-epi {level=2}
Hãy chứng minh rằng một cấu xạ $f \colon K \to L$ của $\mathsf{CHaus}$ mà $h \circ f = k \circ f$ chỉ khi $h = k$ là toàn ánh. Hãy dùng vật đối tách $[0, 1]$ và bổ đề Urysohn.
:::

::: exercise exr:aft-commuting-pairs {level=2}
Cho $H \colon \mathsf{Grp} \to \mathsf{Set}$ gửi $G$ đến tập các cặp phần tử $(a, b)$ với $a b = b a$. Hãy dùng @thm:aft-representable để chứng minh rằng $H$ biểu diễn được. Hãy tìm nhóm biểu diễn và phần tử phổ dụng.
:::

::: exercise exr:aft-weakly-terminal {level=3}
Hãy phát biểu và chứng minh đối ngẫu của @thm:aft-initial: một phạm trù đối đầy đủ có một tập cuối yếu thì có một vật cuối. Hãy phát biểu đối ngẫu của @thm:aft-general cho liên hợp phải. Hãy dùng nó để chứng minh rằng hàm tử quên $\mathsf{Top} \to \mathsf{Set}$ có một liên hợp phải, và xác định liên hợp phải đó.
:::

::: exercise exr:aft-small-cocomplete {level=3}
Hãy chứng minh rằng một phạm trù nhỏ đối đầy đủ là một tiền thứ tự. Sau đó hãy chứng minh rằng một phạm trù nhỏ là đầy đủ khi và chỉ khi nó đối đầy đủ, và rằng khi đó nó là một dàn đầy đủ, sai khác một tương đương.
:::

::: exercise exr:aft-haus-reflective {level=3}
Cho $\mathsf{Haus}$ là phạm trù con đầy của $\mathsf{Top}$ gồm các không gian Hausdorff. Hãy dùng @thm:aft-general để chứng minh rằng phép bao hàm $\mathsf{Haus} \to \mathsf{Top}$ có một liên hợp trái. Hãy tìm phản xạ của đường thẳng có hai gốc, tức thương của $\mathbb{R} \times \{0, 1\}$ đồng nhất $(x, 0)$ với $(x, 1)$ khi $x \ne 0$.
:::

::: exercise exr:aft-ab-coseparator {level=3}
Hãy chứng minh rằng $\mathbb{Q}/\mathbb{Z}$ là một vật đối tách trong $\mathsf{Ab}$. Với $a \ne 0$ trong $A$, trước hết hãy định nghĩa một đồng cấu $\langle a \rangle \to \mathbb{Q}/\mathbb{Z}$ khác không tại $a$. Sau đó hãy mở rộng nó lên $A$ bằng bổ đề Zorn, dùng việc mỗi phần tử của $\mathbb{Q}/\mathbb{Z}$ đều chia được cho $n$ với mỗi $n \ge 1$. Hãy suy ra từ @thm:aft-special rằng hàm tử quên $\mathsf{Ab} \to \mathsf{Set}$ có một liên hợp trái.
:::

::: exercise exr:aft-cocomplete {level=4 source=freyd1964}
Cho $\mathcal{A}$ là một phạm trù đầy đủ, lũy thừa tốt với một tập đối tách, và cho $J$ là một phạm trù nhỏ. Hãy chứng minh rằng phạm trù hàm tử $\mathcal{A}^J$ đầy đủ, và rằng hàm tử đường chéo $\Delta \colon \mathcal{A} \to \mathcal{A}^J$ bảo toàn giới hạn. Hãy suy ra từ @thm:aft-special rằng $\mathcal{A}$ đối đầy đủ. Hãy áp dụng điều này cho $\mathsf{CHaus}$, và mô tả đối tích của một họ vô hạn các điểm.
:::

::: exercise exr:aft-regular-open {level=4 source=hales1964}
Cho $C = \{0, 1\}^{\mathbb{N}}$ là không gian Cantor. Một tập mở $V$ là chính quy khi nó là phần trong của bao đóng của nó. Các tập mở chính quy tạo thành một đại số Boole đầy đủ $\operatorname{RO}(C)$, với cận trên nhỏ nhất của một họ là phần trong của bao đóng của hợp của họ đó. Hãy chứng minh rằng $\operatorname{RO}(C)$ được sinh, như một đại số Boole đầy đủ, bởi tập đếm được gồm các tập $\{x : x_n = 1\}$. Hãy chứng minh rằng nó có đúng $2^{\aleph_0}$ phần tử. Hãy giải thích vì sao điều này chưa chứng tỏ rằng không tồn tại đại số Boole đầy đủ tự do trên $\mathbb{N}$, và @thm:aft-gaifman-hales bổ sung điều gì.
:::

::: exercise exr:aft-compute {level=2 compute=true}
Cho $Q$ là các ước của $12$ và $P$ là các ước của $6$, cả hai sắp thứ tự theo quan hệ chia hết, và cho $G(y) = \gcd(y, 6)$.

1. Hãy dựng hai tập sắp thứ tự bộ phận bằng `galois.New`, như phép thử `TestMeets` làm, với các ước được liệt kê theo thứ tự tăng dần. Hãy kiểm tra bằng tay rằng $G$ bảo toàn các cận dưới lớn nhất, và so sánh với `PreservesMeets`.
2. Hãy tính liên hợp trái bằng tay từ @alg:aft-poset, và so sánh với `LeftAdjoint` và với `galois.LeftAdjoint`.
3. Hãy chạy `SolutionSet(Sym(4), 1)` và `SolutionSet(Sym(4), 2)`. Mỗi danh sách chứa bao nhiêu nhóm con của $S_4$, và bao nhiêu trong $576$ ánh xạ của danh sách thứ hai sinh ra toàn bộ $S_4$?
:::

::: exercise exr:aft-lean {level=2 lean=true}
Trong Mathlib, `SolutionSetCondition G` phát biểu điều kiện tập nghiệm của @def:aft-solution-set cho một hàm tử `G : D ⥤ C`, với tập chỉ số nằm trong một vũ trụ `w` là một tham số. Dưới đây, `SolutionSetCondition.{v} G` đặt `w` bằng vũ trụ `v` của các cấu xạ. Định lý `isRightAdjoint_of_preservesLimits_of_solutionSetCondition` là @thm:aft-general, và `solutionSetCondition_of_isRightAdjoint` là chiều đảo của nó. Hãy chứng minh hai mệnh đề sau:

```lean
import Mathlib.CategoryTheory.Adjunction.AdjointFunctorTheorems
open CategoryTheory Limits

universe v u u'

example {C : Type u} [Category.{v} C] {D : Type u'} [Category.{v} D]
    [HasLimits D] (G : D ⥤ C) [PreservesLimits G]
    (hG : SolutionSetCondition.{v} G) : G.IsRightAdjoint :=
  sorry

example {C : Type u} [Category.{v} C] {D : Type u'} [Category.{v} D]
    (G : D ⥤ C) [G.IsRightAdjoint] : SolutionSetCondition.{v} G :=
  sorry
```

Lưu ý rằng Mathlib viết `G.IsRightAdjoint` cho mệnh đề rằng $G$ có một liên hợp trái.
:::

::: lean exr:aft-lean
:::

## Cùng trao đổi

- Nhóm tự do có thể được dựng từ các từ rút gọn hoặc bằng @thm:aft-general. Hãy giải thích cho một người bạn mỗi cách dựng cho bạn biết điều gì mà cách kia không cho.
- Các số thứ tự và các đại số Boole đầy đủ không thỏa mãn điều kiện tập nghiệm vì những lý do khác nhau. Hãy mô tả hai lý do đó bằng lời của bạn.
- @thm:aft-freyd-preorder nói rằng tính đầy đủ và tính nhỏ không đi cùng nhau. Hãy thảo luận vì sao các định lý hàm tử liên hợp cần một tập các vật trong một phạm trù mà các vật của nó tạo thành một lớp thực sự.
- Định lý tổng quát chặn cỡ của các vật được sinh ra, còn định lý đặc biệt chặn các vật con và đòi một tập đối tách. Với các nhóm, các không gian vectơ và các không gian Hausdorff compact, định lý nào dễ áp dụng hơn?
- Một dự án nhỏ: với gói `aft`, hãy liệt kê các nhóm con của nhóm nhị diện cấp $8$ được sinh bởi hai phần tử, và đếm các ánh xạ $\{a, b\} \to D_4$ sinh ra mỗi nhóm con đó.
