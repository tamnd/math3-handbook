---
title: "Bài tập"
source: content/F11-homotopy-type-theory/11-structure-identity-principle/exercises.md
source_hash: "288bb3a9"
translator: agent
reviewed_by: ""
---

::: exercise exr:sipr-inverse-laws {level=1}
Trong một tiền phạm trù, cho $f : a \cong b$ và $g : b \cong c$. Hãy viết ra các đường làm cho $f^{-1} \circ g^{-1}$ là một nghịch đảo của $g \circ f$, và gọi tên mỗi luật được dùng. Sau đó chứng minh $(f^{-1})^{-1} = f$ như các đẳng cấu.
:::

::: exercise exr:sipr-opening-iso {level=1}
Hãy tìm cả hai đẳng cấu từ $T_1$ tới $T_2$ trong @fig:sipr-tables. Sau đó hãy tìm một đẳng cấu từ $T_3$ tới $T_4$ khác với đẳng cấu trong @sec:sipr-opening.
:::

::: exercise exr:sipr-commutative {level=1}
Với một nhóm $G = (X, m)$, cho $Q(G)$ là kiểu $\prod_{x, y} m(x, y) = m(y, x)$. Chỉ ra rằng $Q(G)$ là một mệnh đề. Chứng minh $Q(G) \to Q(G')$ với $\varphi : G \cong G'$ theo hai cách: bằng phép vận chuyển dọc theo đường của @cor:sipr-groups, và bằng tay. Chứng minh nào dùng tính đơn trị?
:::

::: exercise exr:sipr-thin {level=2}
Cho $\mathcal{A}$ là một phạm trù đơn trị trong đó mỗi $\mathrm{hom}(a, b)$ là một mệnh đề. Chứng minh rằng $\mathcal{A}_0$ là một tập hợp và $a \le b := \mathrm{hom}(a, b)$ là một thứ tự bộ phận trên nó.
:::

::: exercise exr:sipr-groupoid {level=2}
Cho $X$ là một $1$-kiểu. Hãy định nghĩa một tiền phạm trù với các vật $X$, $\mathrm{hom}(x, y) := (x = y)$, $1_x := \mathrm{refl}_x$ và $q \circ p := p \bullet q$. Chứng minh $\mathrm{idtoiso}(p) = p$ với mọi $p$, rồi suy ra rằng nó là một phạm trù đơn trị.
:::

::: exercise exr:sipr-given-equivalence {level=2}
Cho $W := \sum_{G : \mathrm{Group}_{\mathcal{U}_0}} (X_G \simeq \mathrm{Fin}(4))$. Chứng minh rằng $W$ tương đương với tập hợp $\mathrm{Grp}(\mathrm{Fin}(4))$ các cấu trúc nhóm trên $\mathrm{Fin}(4)$, tập hợp này có $16$ phần tử. Bạn dùng tiên đề đơn trị nào?
:::

::: exercise exr:sipr-two-element {level=2}
Cho $\mathcal{T}$ là phạm trù con đầy của $\mathsf{Set}_0$ trên các tập hợp $X$ có $\| X \simeq \mathbf{2} \|$. Chứng minh rằng $\mathcal{T}$ đơn trị, rằng hai vật bất kỳ bằng nhau theo nghĩa tồn tại thuần túy, và rằng các vòng tại $\mathbf{2}$ tạo thành một tập hợp có hai phần tử.
:::

::: exercise exr:sipr-injections {level=2}
Cho $\mathsf{Inj}_i$ có các tập hợp của $\mathcal{U}_i$ làm các vật và các ánh xạ đơn ánh làm các cấu xạ. Chứng minh rằng nó là một tiền phạm trù có cùng các đẳng cấu như $\mathsf{Set}_i$, và rằng nó đơn trị.
:::

::: exercise exr:sipr-pointed {level=2}
Dùng @cor:sipr-principle-sets cho các tập hợp có điểm gốc với các ánh xạ bảo toàn điểm gốc. Chỉ ra rằng $(X, x) = (Y, y)$ tương đương với $\sum_{f : X \cong Y} (f(x) = y)$, và đếm các vòng tại $(\mathrm{Fin}(3), 0)$.
:::

::: exercise exr:sipr-topology {level=2}
Hãy hoàn thành phần 4 của @ex:sipr-more-structures: kiểm tra các phần 2 đến 4 của @def:sipr-notion-of-structure cho các tôpô với các ánh xạ liên tục, và gọi tên các tiên đề mà bạn dùng.
:::

::: exercise exr:sipr-two-operations {level=2}
Cho $m, m'$ là các phép toán hai ngôi trên một tập hợp $X$ sao cho $\mathrm{id}_X$ là một đồng cấu từ $(X, m)$ tới $(X, m')$. Chứng minh $m = m'$. Sau đó hãy cho hai thứ tự bộ phận trên $\mathbf{2}$ mà $\mathrm{id}$ chỉ đơn điệu theo một chiều.
:::

::: exercise exr:sipr-opposite-product {level=2}
Cho $\mathcal{A}$ và $\mathcal{B}$ là đơn trị. Hãy so sánh các đẳng cấu của $\mathcal{A}^{\mathrm{op}}$ với các đẳng cấu của $\mathcal{A}$, và chứng minh rằng $\mathcal{A}^{\mathrm{op}}$ đơn trị. Sau đó chứng minh rằng $\mathcal{A} \times \mathcal{B}$, với các cặp làm các vật và các cấu xạ, là đơn trị.
:::

::: exercise exr:sipr-magma-count {level=2 compute=true}
Hãy đếm các magma chỉ sai khác một đẳng cấu bằng chương trình trong `examples/F11/structures`. Xác nhận rằng: trên $2$ tên, có $10$ lớp trong số $16$ bảng; trên $3$ tên, có $3330$ lớp trong số $19683$ bảng; với các magma có tính kết hợp, có $5$ lớp trong số $8$ bảng và $24$ lớp trong số $113$ bảng. Hãy kiểm tra $3330$ bằng bổ đề Burnside, và kiểm tra rằng $\sum 1/|\mathrm{Aut}|$ trên các lớp bằng $16/2$ và $19683/6$.
:::

::: exercise exr:sipr-sixteen {level=2}
Hãy đếm các cấu trúc nhóm trên $\mathrm{Fin}(4)$ mà không dùng định lý quỹ đạo-nhóm con ổn định: chọn đơn vị, rồi chọn phần còn lại. Chỉ ra rằng có $12$ bảng cyclic và $4$ bảng Klein.
:::

::: exercise exr:sipr-groups-direct {level=3}
Chứng minh rằng tiền phạm trù các nhóm trong $\mathcal{U}_i$ với các đồng cấu là đơn trị, từ @def:sipr-univalent-category và @thm:sipr-sets-univalent, mà không dùng @thm:sipr-principle.
:::

::: exercise exr:sipr-equivalence-path {level=3}
Cho $\mathcal{A}$ và $\mathcal{B}$ là các phạm trù đơn trị với các vật trong $\mathcal{U}_i$ và các cấu xạ trong $\mathcal{U}_j$, và cho $F : \mathcal{A} \to \mathcal{B}$ là đầy đủ và trung thành, đồng thời toàn ánh cốt yếu. Chứng minh rằng $F_0$ là một tương đương. Sau đó hãy dựng một đường từ $\mathcal{A}$ tới $\mathcal{B}$ trong kiểu các tiền phạm trù như vậy, và nói rõ bạn dùng các tiên đề đơn trị nào.
:::

::: exercise exr:sipr-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy chuyển tính chất “giao hoán” dọc theo một đẳng cấu nhóm. Hãy điền chứng minh, và so sánh công sức bỏ ra với @cor:sipr-groups và @exr:sipr-commutative.

```lean
import Mathlib.Algebra.Group.Equiv.Defs

example {G H : Type} [Mul G] [Mul H] (e : G ≃* H)
    (hG : ∀ a b : G, a * b = b * a) : ∀ x y : H, x * y = y * x := by
  sorry
```
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao “các nhóm đẳng cấu thì bằng nhau” là sai trong lý thuyết tập hợp nhưng là một định lý ở đây. Tiên đề đơn trị đóng vai trò gì?
- @sec:sipr-opening nói rằng có hai đường từ $T_1$ tới $T_2$. Một đường giữa các nhóm là một phép đặt lại tên, hay còn hơn thế?
- *Dạy lại cho người khác.* Hãy vẽ @fig:sipr-skeleton, và giải thích vì sao $\mathcal{F}$ và $\mathsf{FinSet}$ có cùng các cấu xạ nhưng không có cùng các đường.
- Dự án: mở rộng `examples/F11/structures` cho các thứ tự bộ phận trên $4$ tên, và liệt kê các lớp cùng với các nhóm tự đẳng cấu của chúng.
