---
title: "Bài tập"
source: content/A10-homological-algebra/03-resolutions/exercises.md
source_hash: "578afab4"
translator: agent
reviewed_by: ""
---

::: exercise exr:resl-z6-z36 {level=1}
Tìm một giải thức tự do của $\mathbb{Z}/6$ trên $\mathbb{Z}/36$, và chỉ ra rằng $\operatorname{pd} \mathbb{Z}/6 = \infty$ trên vành này.
:::

::: exercise exr:resl-zn-over-z {level=1}
Chỉ ra rằng dãy $0 \to \mathbb{Z}/n \to \mathbb{Q}/\mathbb{Z} \xrightarrow{n} \mathbb{Q}/\mathbb{Z} \to 0$ của @ex:resl-z-injective là khớp với $n \geq 1$. Với $m \geq 1$, áp dụng $\operatorname{Hom}(\mathbb{Z}/m, -)$ cho hai số hạng nội xạ, và tìm đối đồng điều.
:::

::: exercise exr:resl-lift-three {level=1}
Cho $P$ là giải thức $\mathbb{Z} \xrightarrow{4} \mathbb{Z}$ của $\mathbb{Z}/4$. Tìm mọi cấu xạ nâng của phép nhân với $3$ trên $\mathbb{Z}/4$ lên $P$, và một đồng luân giữa hai cấu xạ nâng bất kỳ trong số đó.
:::

::: exercise exr:resl-pd-sum {level=1}
Chỉ ra rằng $\operatorname{pd}(M \oplus N) = \max(\operatorname{pd} M, \operatorname{pd} N)$ trong một phạm trù abel có đủ vật xạ ảnh.
:::

::: exercise exr:resl-unique {level=2}
Chứng minh @cor:resl-unique từ @thm:resl-comparison.
:::

::: exercise exr:resl-schanuel {level=2}
Chứng minh @prop:resl-schanuel. (Gợi ý: cho $W$ là hạt nhân của $(f, -f')\colon P \oplus P' \to M$. Dùng phủ để chỉ ra rằng $W \to P'$ là toàn cấu với hạt nhân $K$.)
:::

::: exercise exr:resl-finite-groups {level=2}
Chỉ ra rằng $0$ là vật xạ ảnh duy nhất trong phạm trù các nhóm abel hữu hạn. (Gợi ý: nâng một ánh xạ khác không $P \to \mathbb{Z}/p$ qua $\mathbb{Z}/p^m$ với mọi $m$.)
:::

::: exercise exr:resl-product {level=2}
Cho $I$ là tích của một họ vật $I_j$ trong một phạm trù abel, và giả sử tích đó tồn tại. Chỉ ra rằng $I$ là nội xạ khi mọi $I_j$ là nội xạ, và mọi $I_j$ là nội xạ khi $I$ là nội xạ.
:::

::: exercise exr:resl-zn-injective {level=2}
Dùng tiêu chuẩn Baer để chỉ ra rằng $\mathbb{Z}/n$ là một môđun nội xạ trên $\mathbb{Z}/n$. $\mathbb{Z}/2$ có nội xạ trên $\mathbb{Z}/4$ không, và trên $\mathbb{Z}/6$ thì sao?
:::

::: exercise exr:resl-finite-index {level=2}
Cho $A$ là một nhóm abel không xoắn và $B$ là một nhóm con có chỉ số hữu hạn. Chỉ ra rằng một bao nội xạ của $A$ là một bao nội xạ của $B$. Cho một ví dụ về một nhóm $A$ có xoắn mà điều này sai.
:::

::: exercise exr:resl-minimal-summand {level=3}
Chứng minh @prop:resl-minimal-injective.

1. Cho $\varphi\colon I \to J$ và $\psi\colon J \to I$ nâng $1_M$. Chỉ ra bằng quy nạp theo $n$ rằng $\psi^n\varphi^n$ là một đẳng cấu.
2. Suy ra rằng $J \cong I \oplus T$ với một phức $T$ các môđun nội xạ, và rằng $T$ co rút được.
3. Chỉ ra rằng $T = 0$ khi $J$ cũng tối tiểu, và rằng $I$ có độ dài $\operatorname{id} M$.
:::

::: exercise exr:resl-pid {level=3}
Cho $R$ là một miền iđêan chính. Chỉ ra rằng $\operatorname{id} M \leq 1$ với mọi $R$-môđun $M$. Với những $M$ hữu hạn sinh nào thì $\operatorname{id} M = 0$?
:::

::: exercise exr:resl-truncated-hull {level=3}
Cho $k$ là một trường, $n \geq 1$ và $R = k[x]/(x^n)$. Chỉ ra rằng $R$ là một $R$-môđun nội xạ, và rằng $x^{n-1}R \subseteq R$ làm cho nó thành một bao nội xạ của $k$. Tìm giải thức nội xạ tối tiểu của $k$.
:::

::: exercise exr:resl-finite-space {level=3}
Cho $X$ là một không gian tôpô hữu hạn, và cho $U_x$ là tập mở nhỏ nhất chứa $x$. Chỉ ra rằng $\mathsf{Sh}(X, \mathsf{Ab})$ có đủ vật xạ ảnh. (Gợi ý: chỉ ra rằng $\operatorname{Hom}(\mathbb{Z}_{U_x}, \mathcal{F}) \cong \mathcal{F}(U_x) = \mathcal{F}_x$ với bó $\mathbb{Z}_{U_x}$ của @sec:resl-enough-injectives.)
:::

::: exercise exr:resl-finitistic {level=4 source=cummings2024}
Cho $R$ là một đại số hữu hạn chiều trên một trường $k$. *Chiều finitistic* của $R$ là cận trên đúng của các số $\operatorname{pd} M$ trên mọi môđun hữu hạn sinh $M$ với $\operatorname{pd} M < \infty$.

1. Chỉ ra rằng nó là $0$ với $R = k[x]/(x^n)$.
2. Cho $R$ là vành các ma trận tam giác trên $2 \times 2$ trên $k$. Chỉ ra rằng nó là $1$. (Gợi ý: $\operatorname{rad} P$ là xạ ảnh với mỗi môđun trong hai môđun xạ ảnh không phân tích được $P$.)
3. Dự án. Chiều finitistic có hữu hạn với mọi $R$ không? Đọc về câu hỏi này, giả thuyết chiều finitistic, và báo cáo câu trả lời đã được biết với những lớp đại số nào.
:::

::: exercise exr:resl-perfect {level=4 source=bass1960}
Một vành $R$ là *hoàn chỉnh trái* khi mỗi $R$-môđun trái có một phủ xạ ảnh (@sec:resl-hulls).

1. Chỉ ra rằng $\mathbb{Z}/2$ không có phủ xạ ảnh trên $\mathbb{Z}$. Vậy $\mathbb{Z}$ không hoàn chỉnh.
2. Cho $R = k[x]/(x^2)$ với một trường $k$. Chỉ ra rằng $R$ hoàn chỉnh.
3. Dự án. Tên bài báo của Bass [@bass1960] thông báo một tổng quát hóa đồng điều của các vành nửa nguyên sơ. Đọc bài báo đó hay một giáo trình về các vành hoàn chỉnh, và chứng minh một chiều của một đặc trưng mà bạn tìm thấy.
:::

::: exercise exr:resl-ranks {level=2 compute=true}
Cho $R = \mathbb{F}_2[x, y]/(x^2, y^2)$. Tính các hạng của mười số hạng đầu tiên của giải thức tự do tối tiểu của $\mathbb{F}_2$ trên $R$. Rồi chứng minh công thức mà bạn thấy. (Gợi ý: lấy tích tensor của hai giải thức trên $\mathbb{F}_2$.)
:::

::: exercise exr:resl-lean {level=2 lean=true}
Chỉ ra trong Lean rằng hai giải thức xạ ảnh của một vật của một phạm trù abel tương đương đồng luân với nhau.

```lean
import Mathlib

open CategoryTheory

example {C : Type*} [Category C] [Abelian C] {X : C}
    (P Q : ProjectiveResolution X) :
    Nonempty (HomotopyEquiv P.complex Q.complex) := by
  sorry
```
:::

::: lean exr:resl-lean
:::
