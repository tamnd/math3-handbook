---
title: Bài tập
source: content/F6-category-theory/06-adjunctions/exercises.md
source_hash: "7649b019"
translator: agent
reviewed_by: ""
---

::: exercise exr:adj-free-abelian-counit {level=1}
Cho $F \colon \mathsf{Set} \to \mathsf{Ab}$ gửi $S$ đến $\mathbb{Z}^{(S)}$, là liên hợp trái của hàm tử quên $U$. Hãy mô tả đơn vị tại $S = \{a, b\}$. Với $A = \mathbb{Z}/3$, hãy mô tả đối đơn vị $\varepsilon_A \colon \mathbb{Z}^{(U(A))} \to A$, tính giá trị của nó tại $2 e_1 + e_2$, và chứng minh rằng nó là toàn ánh nhưng không là đơn ánh.
:::

::: exercise exr:adj-coproduct-count {level=1}
Cho $X$, $Y$ và $Z$ là các tập có $2$, $1$ và $3$ phần tử. Hãy đếm các ánh xạ $X \sqcup Y \to Z$ và các cặp ánh xạ $X \to Z$ và $Y \to Z$. Hãy đếm các ánh xạ $Z \to X \times Y$ và các cặp ánh xạ $Z \to X$ và $Z \to Y$. Những phép liên hợp nào của @sec:adj-gallery giải thích hai đẳng thức này?
:::

::: exercise exr:adj-floor {level=1}
Hãy dùng liên thông Galois $i \dashv \lfloor - \rfloor$ giữa $\mathbb{Z}$ và $\mathbb{R}$ để chứng minh rằng $\lfloor r + n \rfloor = \lfloor r \rfloor + n$ với $n \in \mathbb{Z}$, và rằng $\lfloor \lfloor r \rfloor / m \rfloor = \lfloor r/m \rfloor$ với mỗi số nguyên $m \ge 1$. Gợi ý: hãy chứng minh rằng một số nguyên $k$ không vượt quá vế trái khi và chỉ khi nó không vượt quá vế phải.
:::

::: exercise exr:adj-dihedral {level=1}
Cho $D_4$ là nhóm nhị diện cấp $8$, với phép quay $r$ cấp $4$ và một phép phản xạ $s$. Hãy tính $D_4^{\mathrm{ab}}$, và dùng @prop:adj-abelianization để đếm các đồng cấu từ $D_4$ đến nhóm nhân $\mathbb{C}^{\times}$.
:::

::: exercise exr:adj-group-ring {level=2}
Cho $G$ là một nhóm và $R$ là một vành. Hãy chứng minh rằng một đồng cấu vành $h \colon \mathbb{Z}[G] \to R$ thu hẹp thành một đồng cấu nhóm $g \mapsto h(e_g)$ từ $G$ đến $R^{\times}$, và rằng mỗi đồng cấu nhóm $G \to R^{\times}$ đến từ đúng một $h$. Hãy chứng minh rằng song ánh này là tự nhiên, nên $\mathbb{Z}[-] \dashv (-)^{\times}$. Hãy mô tả đơn vị và đối đơn vị.
:::

::: exercise exr:adj-pi0 {level=2}
Cho $X$ là một không gian liên thông đường địa phương, và cho $\pi_0(X)$ là tập các thành phần liên thông đường của nó.

1. Hãy chứng minh rằng mỗi thành phần liên thông đường của $X$ là mở, và rằng một ánh xạ từ $X$ đến một không gian rời rạc là liên tục khi và chỉ khi nó hằng trên mỗi thành phần liên thông đường.
2. Hãy suy ra rằng $\mathsf{Top}(X, D(S)) \cong \mathsf{Set}(\pi_0(X), S)$, tự nhiên theo $X$ và $S$, nên $\pi_0$ là liên hợp trái của $D$ trên các không gian liên thông đường địa phương.
3. Hãy chứng minh rằng điều này sai với $X = \mathbb{Q}$: các thành phần liên thông đường của nó là các điểm, nhưng không phải mọi ánh xạ $\mathbb{Q} \to \{0, 1\}$ đều liên tục.
:::

::: exercise exr:adj-fractions {level=2}
Cho $\mathsf{Dom}_1$ là phạm trù các miền nguyên với các đồng cấu vành đơn ánh, và cho $\mathsf{Field}$ là phạm trù các trường, một phạm trù con đầy của $\mathsf{Dom}_1$. Hãy dùng A4, @thm:idom-universal để chứng minh rằng [[field-of-fractions|trường các thương]] là liên hợp trái của phép bao hàm, với đơn vị $a \mapsto a/1$. $\mathsf{Field}$ có phản xạ trong $\mathsf{Dom}_1$ không? Hãy mô tả $\operatorname{Frac}$ trên một cấu xạ $\mathbb{Z} \to \mathbb{Z}[i]$.
:::

::: exercise exr:adj-ring-forgetful {level=2}
Hãy chứng minh rằng hàm tử quên $\mathsf{Ring} \to \mathsf{Set}$ không có liên hợp phải, và rằng hàm tử quên $\mathsf{Ab} \to \mathsf{Set}$ không có liên hợp phải. Hãy chứng minh theo hai cách rằng phép bao hàm $\mathsf{Ab} \to \mathsf{Grp}$ bảo toàn tích và bộ cân bằng: bằng @thm:adj-preserves-limits, và bằng tính toán trực tiếp.
:::

::: exercise exr:adj-mono {level=2}
Cho $F \dashv G$ với $G \colon \mathcal{D} \to \mathcal{C}$. Hãy chứng minh trực tiếp từ @eq:adj-natural rằng $G$ gửi đơn cấu đến đơn cấu. Hãy suy ra rằng mỗi đơn cấu của $\mathsf{Grp}$ là một ánh xạ đơn ánh. Hãy cho một ví dụ về một liên hợp trái không bảo toàn đơn cấu.
:::

::: exercise exr:adj-two-origins {level=2}
Hãy tính phản xạ Hausdorff (@prop:adj-hausdorff) của đường thẳng có hai gốc của G1, @prop:spq-two-origins. Hãy tính phản xạ Hausdorff của $\mathbb{R}$ với tôpô đối hữu hạn.
:::

::: exercise exr:adj-representable {level=3}
Cho $G \colon \mathcal{D} \to \mathcal{C}$ là một hàm tử giữa các phạm trù nhỏ địa phương. Hãy chứng minh rằng $G$ có một liên hợp trái khi và chỉ khi, với mỗi vật $X$ của $\mathcal{C}$, hàm tử $\mathcal{C}(X, G(-)) \colon \mathcal{D} \to \mathsf{Set}$ là biểu diễn được. Hãy chứng minh rằng một phần tử phổ dụng của hàm tử này (@def:yon-universal-element) là một mũi tên phổ dụng từ $X$ đến $G$.
:::

::: exercise exr:adj-polarity {level=3}
Cho $R \subseteq X \times Y$ là một quan hệ. Với $A \subseteq X$ và $B \subseteq Y$, đặt
$$ A' = \{ y : (a, y) \in R \text{ với mọi } a \in A \} , \qquad B' = \{ x : (x, b) \in R \text{ với mọi } b \in B \} . $$

1. Hãy chứng minh rằng $A \subseteq B'$ khi và chỉ khi $B \subseteq A'$, nên hai ánh xạ tạo thành một liên thông Galois giữa $\mathcal{P}(X)$ và $\mathcal{P}(Y)^{\mathrm{op}}$.
2. Hãy chứng minh rằng các tập đóng $A = A''$ tạo thành một dàn đầy đủ, và dàn này phản đẳng cấu với dàn các tập đóng $B = B''$.
3. Lấy $X = Y = \{1, 2, 3, 4, 6, 12\}$ và $(x, y) \in R$ khi $x$ chia hết $y$. Hãy tính $A'$ và $A''$ với $A = \{2, 3\}$ và với $A = \{4\}$, và mô tả mọi tập đóng.
:::

::: exercise exr:adj-faithful {level=3}
Cho $F \dashv G$ với đối đơn vị $\varepsilon$. Hãy chứng minh rằng $G$ trung thành khi và chỉ khi mỗi $\varepsilon_Y$ là một toàn cấu. Hãy phát biểu mệnh đề đối ngẫu cho $F$ và đơn vị. Hãy kiểm tra mệnh đề trên phép liên hợp $D \dashv U$ giữa tập và không gian.
:::

::: exercise exr:adj-reflective-limits {level=3}
Cho $\mathcal{A}$ là một phạm trù con phản xạ của $\mathcal{C}$, với phản xạ $R$ và phép bao hàm $I$.

1. Cho $D$ là một biểu đồ trong $\mathcal{A}$ sao cho $I \circ D$ có một giới hạn $(L, p)$ trong $\mathcal{C}$. Hãy chứng minh rằng $\eta_L$ là một đẳng cấu, nên $L$ đẳng cấu với một vật của $\mathcal{A}$, và rằng $\mathcal{A}$ có một giới hạn của $D$.
2. Hãy chứng minh rằng nếu $I \circ D$ có một đối giới hạn $S$ trong $\mathcal{C}$, thì $R(S)$ là một đối giới hạn của $D$ trong $\mathcal{A}$.
3. Hãy suy ra rằng $\mathsf{CHaus}$ là đầy đủ và đối đầy đủ. Hãy mô tả đối tích của hai không gian Hausdorff compact, và đối tích của một họ đếm được các không gian một điểm.
:::

::: exercise exr:adj-kan {level=4 source=kan1958}
Bài báo của Kan dùng tích tensor và Hom của các nhóm abel làm một ví dụ chính. Với các nhóm abel $A$, $B$ và $C$, cho $\operatorname{Hom}(B, C)$ là nhóm các đồng cấu $B \to C$.

1. Hãy chứng minh rằng $\operatorname{Hom}(A \otimes B, C) \cong \operatorname{Hom}(A, \operatorname{Hom}(B, C))$, tự nhiên theo $A$ và $C$, nên $- \otimes B \dashv \operatorname{Hom}(B, -)$ trên $\mathsf{Ab}$.
2. Hãy suy ra rằng $- \otimes B$ bảo toàn tổng trực tiếp và đối hạt nhân, và rằng $\operatorname{Hom}(B, -)$ bảo toàn tích và hạt nhân.
3. Hãy dùng phần 2 và đối hạt nhân của phép nhân với $m$ trên $\mathbb{Z}$ để tính $\mathbb{Z}/m \otimes \mathbb{Z}/n$.
:::

::: exercise exr:adj-lawvere {level=4 source=lawvere1969}
Lawvere đọc các lượng từ của logic như các liên hợp. Cho $p \colon X \times Y \to Y$ là phép chiếu, và cho $p^\ast \colon \mathcal{P}(Y) \to \mathcal{P}(X \times Y)$ là nghịch ảnh.

1. Hãy chứng minh rằng $\exists_p \dashv p^\ast \dashv \forall_p$, trong đó $\exists_p(A) = \{ y : (x, y) \in A \text{ với ít nhất một } x \}$ và $\forall_p(A) = \{ y : (x, y) \in A \text{ với mọi } x \}$.
2. Hãy suy ra rằng $\exists_p$ bảo toàn hợp và $\forall_p$ bảo toàn giao. Hãy cho một ví dụ với $X = Y = \{0, 1\}$ trong đó $\forall_p$ không bảo toàn một hợp.
3. Cho $g \colon Y' \to Y$ là một ánh xạ, và cho $p' \colon X \times Y' \to Y'$ là phép chiếu. Hãy chứng minh rằng $g^\ast \circ \exists_p = \exists_{p'} \circ (1_X \times g)^\ast$. Trong logic, điều này nói rằng phép thế giao hoán với lượng từ.
:::

::: exercise exr:adj-galois-compute {level=2 compute=true}
Cho $f \colon \{0, 1, 2, 3\} \to \{0, 1, 2\}$ là ánh xạ có bảng giá trị $(0, 0, 1, 2)$.

1. Hãy dựng các tập sắp thứ tự bộ phận của các tập con bằng `subsets(4)` và `subsets(3)`, như kiểm thử `TestImages` làm, và bảng của nghịch ảnh $f^\ast$ trên các mặt nạ bit. Hãy tìm $f_\ast(\{0, 3\})$ và $\forall_f(\{0, 1, 2\})$ bằng tay, rồi so sánh với `LeftAdjoint` và `RightAdjoint`.
2. Hãy dùng `Closure` để liệt kê các tập con đóng của $\{0, 1, 2, 3\}$, và dùng `Closure` với hai ánh xạ đổi chỗ cho nhau, như trong kiểm thử `TestFixedPoints`, để liệt kê các tập con đóng của $\{0, 1, 2\}$. Hãy kiểm tra rằng hai danh sách có cùng độ dài.
3. Cho $G$ là ánh xạ hằng từ các tập con của $\{0, 1, 2\}$ đến toàn bộ tập $\{0, 1, 2, 3\}$. Hãy dự đoán xem `LeftAdjoint` có tìm được một liên hợp dưới không, và nó là gì. Hãy kiểm tra bằng chương trình.
:::

::: exercise exr:adj-lean-triangle {level=2 lean=true}
Trong Mathlib, một phép liên hợp `adj : F ⊣ G` là một cấu trúc với các trường `unit` và `counit`, và trường `right_triangle_components` phát biểu đẳng thức tam giác thứ hai tại mỗi vật. Song ánh giữa các tập hom là `adj.homEquiv X Y`, và `Adjunction.homEquiv_unit` phát biểu @eq:adj-transpose. Hãy chứng minh đẳng thức tam giác thứ hai, rồi chứng minh rằng chuyển vị của đối đơn vị $\varepsilon_Y$ là cấu xạ đồng nhất của $G(Y)$:

```lean
import Mathlib.CategoryTheory.Adjunction.Basic
open CategoryTheory

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (Y : D) :
    adj.unit.app (G.obj Y) ≫ G.map (adj.counit.app Y) = 𝟙 (G.obj Y) :=
  sorry

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (Y : D) :
    adj.homEquiv (G.obj Y) Y (adj.counit.app Y) = 𝟙 (G.obj Y) := by
  sorry
```

Lưu ý rằng Mathlib viết phép hợp thành theo thứ tự của các mũi tên: `f ≫ g` là $g \circ f$.
:::

::: lean exr:adj-lean-triangle
:::

## Cùng trao đổi

- Nhóm tự do, nhóm abel tự do, môđun tự do và vành đa thức là bốn cách dựng trong các tập trước. Hãy giải thích cho một người bạn @def:adj-adjunction nói gì về cả bốn cùng lúc, và vì sao tính tự nhiên là một phần của định nghĩa.
- Một phép liên hợp có thể được cho bởi các tập hom, bởi một đơn vị và một đối đơn vị, hoặc bởi các mũi tên phổ dụng. Định nghĩa nào dễ kiểm tra nhất trong các ví dụ của @sec:adj-gallery, và định nghĩa nào dễ dùng nhất trong chứng minh?
- Một liên hợp phải bảo toàn giới hạn. Hãy thảo luận vì sao các hàm tử quên của đại số có liên hợp trái, trong khi hàm tử quên từ các trường đến các tập thì không.
- Liên thông Galois xuất hiện trong tôpô, đại số, lý thuyết thứ tự và logic. Hãy tìm thêm một liên thông Galois trong một môn bạn biết, và mô tả các phần tử đóng của nó.
- Một dự án nhỏ: với gói `galois`, hãy tìm mọi cặp ánh xạ đơn điệu giữa xích $0 < 1 < 2$ và tập sắp thứ tự bộ phận các tập con của $\{0, 1\}$ tạo thành liên thông Galois, và đếm chúng.
