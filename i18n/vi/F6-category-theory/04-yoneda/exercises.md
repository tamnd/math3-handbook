---
title: Bài tập
source: content/F6-category-theory/04-yoneda/exercises.md
source_hash: "44cf6469"
translator: agent
reviewed_by: ""
---

::: exercise exr:yon-abelian {level=1}
Chứng minh rằng hàm tử quên $\mathsf{Ab} \to \mathsf{Set}$ được biểu diễn bởi $\mathbb{Z}$, với phần tử phổ dụng $1 \in \mathbb{Z}$. Cặp $(\mathbb{Z}, -1)$ có cũng là một phần tử phổ dụng không?
:::

::: exercise exr:yon-products-of-sets {level=1}
Chứng minh rằng hàm tử đồng nhất của $\mathsf{Set}$ được biểu diễn bởi một tập có một phần tử, và hàm tử $X \mapsto X \times X$, $f \mapsto f \times f$ được biểu diễn bởi một tập có hai phần tử. Hãy cho một phần tử phổ dụng của mỗi hàm tử.
:::

::: exercise exr:yon-empty-presheaf {level=1}
Cho $E$ là tiền bó trên $\mathsf{Set}$ với $E(X) = \varnothing$ với mọi tập $X$. Tiền bó $E$ có biểu diễn được không? Còn tiền bó trên $\mathsf{Set}$ với $F(X) = \{0\}$ với mọi $X$ thì sao?
:::

::: exercise exr:yon-down-set-representable {level=1}
Cho $P$ là một tập sắp thứ tự bộ phận, và cho $D$ là một tập dưới của $P$, xem như một tiền bó với $D(x) = \{\ast\}$ khi $x \in D$ và $D(x) = \varnothing$ trong trường hợp còn lại. Chứng minh rằng $D$ biểu diễn được khi và chỉ khi $D$ có một phần tử lớn nhất, và khi đó nó là $\mathord{\downarrow} x$ với $x$ là phần tử đó.
:::

::: exercise exr:yon-power-units {level=2}
Cho $U \colon \mathsf{CRing} \to \mathsf{Set}$ gửi một vành đến nhóm các phần tử khả nghịch của nó. Hãy dùng @prop:yon-ring-units và bổ đề Yoneda để tìm mọi phép biến đổi tự nhiên $U \Rightarrow U$. Những phép nào trong số đó là đồng cấu nhóm tại mỗi vành?
:::

::: exercise exr:yon-idempotents {level=2}
Một phần tử $e$ của một vành là lũy đẳng khi $e^2 = e$ (A4, @def:rng-idempotent). Chứng minh rằng hàm tử $\mathsf{CRing} \to \mathsf{Set}$ gửi $R$ đến tập các phần tử lũy đẳng của nó được biểu diễn bởi $\mathbb{Z}[x]/(x^2 - x)$. Chứng minh rằng vành này đẳng cấu với $\mathbb{Z} \times \mathbb{Z}$.
:::

::: exercise exr:yon-equivalence-relations {level=2}
Với một tập $X$, cho $Q(X)$ là tập các quan hệ tương đương trên $X$. Với một ánh xạ $f \colon Y \to X$ và một quan hệ $\sim$ trên $X$, cho $Q(f)(\sim)$ là quan hệ trên $Y$ với $y \approx y'$ khi $f(y) \sim f(y')$.

1. Chứng minh rằng $Q$ là một tiền bó trên $\mathsf{Set}$.
2. Chứng minh rằng $Q$ không biểu diễn được. (Hãy so sánh $Q(\{0\})$ và $Q(\{0, 1\})$ với các tập hom.)
:::

::: exercise exr:yon-down-set-meets {level=2}
Cho $P$ là một tập sắp thứ tự bộ phận, và gửi $x$ đến $\mathord{\downarrow} x$.

1. Chứng minh rằng nếu $x$ và $y$ có một cận dưới lớn nhất $x \wedge y$ thì $\mathord{\downarrow} (x \wedge y) = \mathord{\downarrow} x \cap \mathord{\downarrow} y$.
2. Trong tập các ước của $12$, hãy so sánh $\mathord{\downarrow} 4 \cup \mathord{\downarrow} 6$ với $\mathord{\downarrow} 12$. Vậy ánh xạ này không gửi các cận trên nhỏ nhất đến các hợp.
:::

::: exercise exr:yon-closed-sets {level=2}
Cho $C$ là tiền bó trên $\mathsf{Top}$ gửi một không gian đến tập các tập đóng của nó, và gửi một ánh xạ liên tục $f$ đến $Z \mapsto f^{-1}(Z)$. Chứng minh rằng $C$ được biểu diễn bởi không gian Sierpiński $S$, và hãy cho một phần tử phổ dụng. Chứng minh rằng $C$ đẳng cấu với tiền bó các tập mở, và tìm một đẳng cấu tự nhiên.
:::

::: exercise exr:yon-covariant-power-set {level=2}
Cho $\mathcal{P}_\ast \colon \mathsf{Set} \to \mathsf{Set}$ gửi $X$ đến tập các tập con của nó và gửi $f$ đến $S \mapsto f(S)$. Chứng minh rằng $\mathcal{P}_\ast$ là một hàm tử và nó không biểu diễn được. (Hãy xét $\mathcal{P}_\ast(\varnothing)$ trước.)
:::

::: exercise exr:yon-covariant-direct {level=3}
Hãy chứng minh trực tiếp dạng hiệp biến của bổ đề Yoneda (@cor:yon-covariant), không dùng phạm trù đối. Với một hàm tử $G \colon \mathcal{C} \to \mathsf{Set}$ và một vật $X$, chứng minh rằng $\alpha \mapsto \alpha_X(1_X)$ là một song ánh từ các phép biến đổi tự nhiên $\operatorname{Hom}(X, -) \Rightarrow G$ đến $G(X)$, và hãy cho ánh xạ ngược.
:::

::: exercise exr:yon-truth-values {level=3}
Cho $P$ là một tập sắp thứ tự bộ phận.

1. Chứng minh rằng một tiền bó trên $P$ có nhiều nhất một phần tử trong mỗi tập $F(x)$ là một tập dưới, sai khác đẳng cấu tự nhiên.
2. Chứng minh rằng giữa hai tiền bó như vậy có nhiều nhất một phép biến đổi tự nhiên, và có một phép như vậy khi và chỉ khi tập dưới của tiền bó thứ nhất chứa trong tập dưới của tiền bó thứ hai.
3. Hãy suy ra @prop:yon-down-sets từ @thm:yon-embedding.
:::

::: exercise exr:yon-frac-direct {level=3}
Cho $R$ là một miền nguyên. Giả sử một trường $K$ và một đồng cấu đơn ánh $\iota \colon R \to K$ có tính chất của A4, @thm:idom-universal: mỗi đồng cấu đơn ánh $\varphi \colon R \to L$ vào một trường là $\Phi \circ \iota$ với đúng một $\Phi \colon K \to L$. Không dùng bổ đề Yoneda, hãy chứng minh rằng $K \cong \operatorname{Frac} R$ qua đúng một đẳng cấu gửi $\iota(a)$ đến $a/1$. Hãy so sánh chứng minh của bạn với chứng minh của @thm:yon-unique.
:::

::: exercise exr:yon-abelian-elements {level=3}
Cho $U \colon \mathsf{Ab} \to \mathsf{Set}$ là hàm tử quên.

1. Hãy mô tả phạm trù $\operatorname{el}(U)$: các vật, các cấu xạ và phép hợp thành của nó.
2. Tìm mọi vật đầu của $\operatorname{el}(U)$, và các đẳng cấu giữa chúng.
3. Tìm mọi vật cuối của $\operatorname{el}(U)$.
:::

::: exercise exr:yon-ext {level=4 source=yoneda1954}
Cho $p$ là một số nguyên tố. Một mở rộng của $\mathbb{Z}/p$ bởi $\mathbb{Z}/p$ là một nhóm abel $E$ cùng với một đồng cấu đơn ánh $i \colon \mathbb{Z}/p \to E$ và một đồng cấu toàn ánh $q \colon E \to \mathbb{Z}/p$ với $\operatorname{im} i = \ker q$. Hai mở rộng là tương đương khi có một đẳng cấu $E \to E'$ tương thích với $i$ và $q$.

1. Chứng minh rằng $E$ có $p^2$ phần tử, nên nó là $\mathbb{Z}/p^2$ hoặc $\mathbb{Z}/p \times \mathbb{Z}/p$.
2. Chứng minh rằng có đúng $p$ lớp mở rộng: một lớp với $E = \mathbb{Z}/p \times \mathbb{Z}/p$, và $p - 1$ lớp với $E = \mathbb{Z}/p^2$.

Yoneda đã biến các lớp như vậy thành một nhóm, với mở rộng chẻ ra là phần tử không. Đó là một mô tả của $\operatorname{Ext}^1(\mathbb{Z}/p, \mathbb{Z}/p) \cong \mathbb{Z}/p$ không cần đến môđun xạ ảnh.
:::

::: exercise exr:yon-enriched {level=4 source=kelly1982}
Cho $A$ là một đại số trên một trường $K$, và cho $\mathsf{B}A$ là phạm trù có một vật $\ast$ và có các phần tử của $A$ làm cấu xạ. Một tiền bó $K$-tuyến tính trên $\mathsf{B}A$ là một tiền bó $F$ với $F(\ast)$ là một không gian vectơ, mỗi $F(a)$ là một ánh xạ tuyến tính, và $a \mapsto F(a)$ tuyến tính.

1. Chứng minh rằng một tiền bó $K$-tuyến tính trên $\mathsf{B}A$ là một $A$-môđun phải $M$, và $\operatorname{Hom}(-, \ast)$ là $A$ tác động lên chính nó bằng phép nhân bên phải.
2. Chứng minh rằng các đồng cấu môđun $A \to M$ tạo thành một không gian vectơ, và $\varphi \mapsto \varphi(1)$ là một đẳng cấu tuyến tính lên $M$. Đây là bổ đề Yoneda cho các phạm trù $K$-tuyến tính.
3. Hãy suy ra rằng các đồng cấu $A \to A$ của các $A$-môđun phải tạo thành một đại số đẳng cấu với $A$.
:::

::: exercise exr:yon-graph-compute {level=2 compute=true}
Cho $F$ là đồ thị có các đỉnh $0$ và $1$ và ba cạnh $0 \to 1$, $1 \to 0$ và $1 \to 1$, xem như một tiền bó trên cặp song song. Đây là tiền bó của phép thử `TestGraph`.

1. Theo bổ đề Yoneda, có bao nhiêu phép biến đổi tự nhiên $\operatorname{Hom}(-, 0) \Rightarrow F$ và $\operatorname{Hom}(-, 1) \Rightarrow F$? Hãy chạy `Nats` và so sánh.
2. Tìm bằng tay mọi phép biến đổi tự nhiên $F \Rightarrow F$, tức là các ánh xạ từ đồ thị vào chính nó. Kiểm tra rằng `Nats(F, F)` tìm được $2$ phép.
3. Đếm bằng tay số vật và số cấu xạ của $\operatorname{el}(F)$, và so sánh với `Elements`. Hãy thay đổi $F$ sao cho `Terminal` tìm được một vật cuối.
:::

::: exercise exr:yon-lean-iso {level=2 lean=true}
Trong Mathlib, phép nhúng Yoneda là `yoneda : C ⥤ Cᵒᵖ ⥤ Type v`, và `Yoneda.fullyFaithful` nói rằng nó đầy đủ và trung thành. Một chứng minh `hF : F.FullyFaithful` rằng `F` đầy đủ và trung thành có `hF.preimageIso`, biến một đẳng cấu `F.obj X ≅ F.obj Y` thành một đẳng cấu `X ≅ Y`. Hãy chứng minh @cor:yon-iso:

```lean
import Mathlib.CategoryTheory.Yoneda
open CategoryTheory

example {C : Type*} [Category C] (X Y : C) (e : yoneda.obj X ≅ yoneda.obj Y) : X ≅ Y :=
  sorry
```

Song ánh của @thm:yon-lemma là `yonedaEquiv`, và một phép biểu diễn của một tiền bó `F` bởi `X` là cấu trúc `F.RepresentableBy X`.
:::

::: lean exr:yon-lean-iso
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn biết về nhóm vì sao câu “một nhóm được biết qua tác động của nó lên chính nó” và câu “một vật được biết qua các cấu xạ đi vào nó” là cùng một mệnh đề.
- Các tập trước đã chứng minh rằng nhóm tự do, vành đa thức và tích tensor là duy nhất sai khác đẳng cấu, mỗi cái theo một cách riêng. Hãy thảo luận xem @thm:yon-unique bổ sung gì cho các chứng minh đó, và điều gì nó không chứng minh: nó không cho thấy các vật đó tồn tại.
- Bổ đề Yoneda thay một vật bằng một hàm tử, một thứ lớn hơn nhiều. Vì sao đây là một cái lợi chứ không phải một cái thiệt? Hãy lấy tập sắp thứ tự bộ phận các ước của $12$ và các tập dưới của nó làm ví dụ.
- Hãy thảo luận khẳng định “một tính chất phổ dụng là một vật cuối”. Những ví dụ nào của @ex:yon-universal là vật cuối và những ví dụ nào là vật đầu, và trong những phạm trù nào?
- Một dự án nhỏ: với gói `yoneda`, hãy tìm mọi tiền bó trên cặp song song có nhiều nhất hai đỉnh và hai cạnh, sai khác đẳng cấu, và liệt kê những tiền bó nào trong số đó biểu diễn được.
