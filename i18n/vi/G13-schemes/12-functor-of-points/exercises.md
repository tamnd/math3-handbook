---
title: "Bài tập"
source: content/G13-schemes/12-functor-of-points/exercises.md
source_hash: "59b3027a"
translator: agent
reviewed_by: ""
---

::: exercise exr:fop-integer-circle {level=1}
Tìm mọi điểm của đường tròn $x^2 + y^2 = 1$ trên $\mathbb{Z}$. Chúng tạo thành nhóm nào?
:::

::: exercise exr:fop-gl2-six {level=1}
Nhóm $\operatorname{GL}_2(\mathbb{Z}/6)$ có bao nhiêu phần tử? Dùng các điểm trên $\mathbb{Z}/2$ và $\mathbb{Z}/3$.
:::

::: exercise exr:fop-mu4 {level=1}
Mô tả các điểm và bậc của các điểm của lược đồ $\mu_4$ trên $\mathbb{F}_5$, $\mathbb{F}_7$ và $\mathbb{F}_2$. Tìm nhóm $\mu_4(k)$ trong mỗi trường hợp.
:::

::: exercise exr:fop-cross {level=1}
Tìm không gian tiếp xúc của $xy = 0$ tại gốc tọa độ bằng các số đối ngẫu. Làm tương tự tại điểm $(1, 0)$.
:::

::: exercise exr:fop-idempotents {level=2}
Chứng tỏ rằng hàm tử $F(A) = \{ e \in A : e^2 = e \}$ được biểu diễn bởi một lược đồ afin. Tập $F(T)$ có nghĩa gì với một lược đồ $T$?
:::

::: exercise exr:fop-squares {level=2}
Cho $F(A) = \{ a^2 : a \in A \}$. Chứng tỏ rằng không có lược đồ nào biểu diễn $F$. So sánh các phần tử của $F(\mathbb{Q})$ và $F(\mathbb{Q}(\sqrt{2}))$.
:::

::: exercise exr:fop-circle-gm {level=2}
Cho $R$ là một vành chứa $1/2$ và một phần tử $i$ với $i^2 = -1$. Chứng tỏ rằng đường tròn trên $R$ và $\mathbb{G}_m$ là các lược đồ nhóm đẳng cấu trên $R$. Kiểm tra số điểm với $R = \mathbb{F}_{13}$.
:::

::: exercise exr:fop-characters {level=2}
Cho $k$ là một trường. Tìm mọi đồng cấu của các lược đồ nhóm $\mathbb{G}_m \to \mathbb{G}_m$ trên $k$.
:::

::: exercise exr:fop-count-subspaces {level=2}
Cho $q$ là số phần tử của một trường hữu hạn. Chứng tỏ rằng $\mathbb{F}_q^n$ có $\prod_{i = 0}^{r - 1}(q^n - q^i)/(q^r - q^i)$ không gian con có số chiều $r$. Kiểm tra điều này với $r = 2$, $n = 4$ và $q = 2, 3$.
:::

::: exercise exr:fop-sequences {level=3}
Cho $k = \mathbb{F}_2$, và gọi $F(A)$ là tập mọi dãy $(a_1, a_2, \dots)$ gồm các phần tử của một $k$-đại số $A$ và chỉ có hữu hạn số hạng khác không.

1. Chứng tỏ rằng $F$ là một bó Zariski trên các $k$-đại số, và tìm $T_0F$.
2. Chứng tỏ rằng không có $k$-lược đồ nào biểu diễn $F$. So sánh số chiều của $T_0F$ với số chiều của đối ngẫu của $\mathfrak{m}/\mathfrak{m}^2$.
:::

::: exercise exr:fop-separated {level=3}
Cho $G$ là một lược đồ nhóm trên một trường $k$.

1. Chứng tỏ rằng một cấu xạ $\operatorname{Spec} k \to X$ của các $k$-lược đồ là một phép nhúng đóng.
2. Chứng tỏ rằng $G$ tách trên $k$. Mô tả đường chéo như một nghịch ảnh của phần tử đơn vị.
:::

::: exercise exr:fop-orthogonal {level=3}
Cho $k$ là một trường và $\operatorname{O}_n$ là lược đồ nhóm với $\operatorname{O}_n(A) = \{ M : M^{\mathsf{T}}M = 1 \}$. Tìm không gian tiếp xúc của nó tại $1$ và số chiều của không gian này. Xét cả trường hợp $\operatorname{char} k = 2$. Lược đồ $\operatorname{O}_1$ có trơn không?
:::

::: exercise exr:fop-alpha-mu {level=3}
1. Chứng tỏ rằng $\alpha_p$ và $\mu_p$ đẳng cấu khi xem như các lược đồ trên $\mathbb{F}_p$.
2. Chứng tỏ rằng mỗi đồng cấu $\alpha_p \to \mathbb{G}_m$ của các lược đồ nhóm trên $\mathbb{F}_p$ là tầm thường. Vậy $\alpha_p$ và $\mu_p$ không đẳng cấu khi xem như các lược đồ nhóm.
:::

::: exercise exr:fop-distinct-points {level=3}
Cho $\Delta \in \mathbb{Z}[c_1, \dots, c_n]$ là biệt thức của đa thức trong @eq:fop-monic, và cho $T$ là một lược đồ Noether địa phương. Chứng tỏ rằng $Z \in F_n(T)$ étale trên $T$ khi và chỉ khi cấu xạ $T \to \mathbb{A}^n$ của $Z$ có ảnh nằm trong tập mở mà ở đó $\Delta \neq 0$.
:::

::: exercise exr:fop-frobenius {level=3}
Cho $k$ là một trường đặc số $p$, và cho $G$ là $\mathbb{G}_a$ hoặc $\mathbb{G}_m$ trên $k$, với đồng cấu $\varphi : G \to G$, $a \mapsto a^p$.

1. Tìm hạt nhân $K$ của $\varphi$, và chứng tỏ rằng $\varphi$ là một song ánh trên các điểm của không gian $G$.
2. Chứng tỏ rằng $K$ không tầm thường. Chứng tỏ rằng $\varphi$ là toàn ánh khi xem như ánh xạ $G(A) \to G(A)$ nếu $A$ là một trường đóng đại số, nhưng điều này không đúng với mọi $k$-đại số $A$.
:::

::: exercise exr:fop-hilbert-tangent {level=4 source=grothendieck1961b}
Cho $k$ là một trường, $B$ là một $k$-đại số và $I \subseteq B$ là một iđêan. Một *biến dạng* của $I$ là một iđêan $J \subseteq B[\varepsilon] = B \otimes_k k[\varepsilon]$ có ảnh $I$ trong $B$ sao cho $B[\varepsilon]/J$ phẳng trên $k[\varepsilon]$.

1. Chứng tỏ rằng một môđun $M$ trên $k[\varepsilon]$ là phẳng khi và chỉ khi mỗi $m \in M$ với $\varepsilon m = 0$ nằm trong $\varepsilon M$.
2. Dựng một song ánh từ $\operatorname{Hom}_B(I, B/I)$ đến tập các biến dạng của $I$.
3. Tìm số chiều của không gian tiếp xúc của lược đồ Hilbert tại iđêan $I = (x, y)^2$ của $k[x, y]$.
:::

::: exercise exr:fop-count-mod-m {level=2 compute=true}
1. Dùng máy đếm các hạng tử trực tiếp hạng $r$ của $(\mathbb{Z}/m)^n$, với $r$, $n$ và $m$ nhỏ. Dùng các ma trận có các định thức con sinh ra iđêan đơn vị.
2. Tìm một công thức dạng tích, và so sánh. Với những $m$ nào thì số phần tử của $\operatorname{Gr}(1, 2)(\mathbb{Z}/m)$ và $m + 1$ bằng nhau?
:::

::: exercise exr:fop-lean {level=2 lean=true}
Chứng minh trong Lean rằng các đa thức Laurent biểu diễn hàm tử các phần tử khả nghịch. Nghĩa là, mỗi phần tử khả nghịch $u$ của một vành $A$ là ảnh của $T$ qua đúng một đồng cấu $\mathbb{Z}[T, T^{-1}] \to A$.

```lean
import Mathlib

open LaurentPolynomial

example (A : Type*) [CommRing A] (u : Aˣ) :
    ∃! f : ℤ[T;T⁻¹] →+* A, f (T 1) = u := by
  sorry
```
:::

::: lean exr:fop-lean
:::

## Cùng trao đổi

1. “Một lược đồ là điều mà nó làm với các vành.” Bạn được gì từ câu này, và điều gì bạn thấy rõ hơn trong không gian cùng với bó của nó?
2. Một điểm của một không gian moduli là một đối tượng. Hãy giải thích cho một người bạn vì sao một đối tượng có một phép đối xứng gây ra vấn đề cho không gian của mọi đối tượng như vậy.
3. Bổ đề Yoneda nói rằng ta biết một đối tượng qua các ánh xạ đến nó. Hãy tìm các ví dụ ngoài toán học mà ở đó ta biết một thứ qua các quan hệ của nó, và nói xem phép so sánh hỏng ở đâu.

Dự án: chọn bốn đường thẳng trong không gian ở vị trí tổng quát. Những đường thẳng nào gặp cả bốn? Mô tả các đường thẳng gặp một đường thẳng cho trước bằng một phương trình theo các tọa độ Plücker. Rồi đếm các nghiệm trên một vài trường hữu hạn bằng chương trình của @sec:fop-computing. Có bao nhiêu lần ta được $0$, $1$ hay $2$ đường thẳng như vậy trên $\mathbb{F}_p$?
