---
title: "Phép cắt cụt và tim"
source: content/A10-homological-algebra/12-derived-categories/07-dcat-t-structures.md
source_hash: "b0bdac2a"
translator: agent
reviewed_by: ""
---

## Hai nửa của một phạm trù tam giác

Phạm trù $\mathcal{A}$ nằm trong $\mathsf{D}(\mathcal{A})$ như các phức có đối đồng điều ở bậc $0$. Có tìm được nó không nếu chỉ biết phạm trù tam giác? Ta cần biết những vật nào nằm bên trái $0$, và những vật nào nằm bên phải.

::: definition def:dcat-t-structure (t-cấu trúc)
Một **t-cấu trúc** trên một phạm trù tam giác $\mathcal{T}$ là một cặp phạm trù con đầy $\mathcal{T}^{\le 0}$ và $\mathcal{T}^{\ge 1}$, đóng đối với các đẳng cấu, với các tính chất sau.

1. $\operatorname{Hom}(X, Y) = 0$ với $X$ trong $\mathcal{T}^{\le 0}$ và $Y$ trong $\mathcal{T}^{\ge 1}$.
2. $\mathcal{T}^{\le 0}[1] \subseteq \mathcal{T}^{\le 0}$ và $\mathcal{T}^{\ge 1}[-1] \subseteq \mathcal{T}^{\ge 1}$.
3. Mỗi vật $X$ nằm trong một tam giác phân biệt $A \to X \to B \to A[1]$ với $A$ trong $\mathcal{T}^{\le 0}$ và $B$ trong $\mathcal{T}^{\ge 1}$.

Ta viết $\mathcal{T}^{\ge 0} = \mathcal{T}^{\ge 1}[1]$. **Tim của t-cấu trúc** là $\mathcal{T}^{\le 0} \cap \mathcal{T}^{\ge 0}$.
:::

::: lean def:dcat-t-structure
:::

Trong $\mathsf{D}(\mathcal{A})$ lấy các phức có $H^i = 0$ với $i > 0$, và các phức có $H^i = 0$ với $i < 1$. Đây là *t-cấu trúc chuẩn* (@exr:dcat-standard). Tam giác trong tính chất 3 là tam giác cắt cụt @eq:dcat-truncation, và tim là $\mathcal{A}$ theo @thm:dcat-embedding.

::: theorem thm:dcat-heart (Tim là phạm trù abel) {lean="none: Mathlib không có tim của một t-cấu trúc như một phạm trù abel"}
Cho $\mathcal{H}$ là tim của một t-cấu trúc trên $\mathcal{T}$. Khi đó $\mathcal{H}$ là một phạm trù abel. Một dãy $0 \to A \to B \to C \to 0$ trong $\mathcal{H}$ là khớp đúng khi $A \to B \to C$ là hai cấu xạ đầu của một tam giác phân biệt trong $\mathcal{T}$.
:::

Đây là một định lý của Beilinson, Bernstein và Deligne [@beilinsonbernsteindeligne1982], và chúng tôi không chứng minh nó. Hạt nhân và đối hạt nhân của $f\colon A \to B$ được tìm trong nón của $f$, bằng phép cắt cụt.

## Một tim khác trong cùng phạm trù

Một phạm trù tam giác có thể có nhiều t-cấu trúc. Ta thay đổi t-cấu trúc chuẩn trên $\mathsf{D}(\mathsf{Ab})$ ở một bậc. Mọi nhóm abel $G$ có nhóm con xoắn $tG$, và $G/tG$ là không xoắn. Không có đồng cấu khác không nào từ một nhóm xoắn đến một nhóm không xoắn.

::: proposition prop:dcat-tilt (Một t-cấu trúc nghiêng) {lean="none: phát biểu dùng tim của một t-cấu trúc như một phạm trù abel, mà Mathlib không có"}
Cặp sau là một t-cấu trúc trên $\mathsf{D}(\mathsf{Ab})$:

- $\mathcal{T}^{\le 0}$ gồm các $X$ có $H^i(X) = 0$ với $i > 0$ và có $H^0(X)$ là một nhóm xoắn;
- $\mathcal{T}^{\ge 1}$ gồm các $X$ có $H^i(X) = 0$ với $i < 0$ và có $H^0(X)$ là một nhóm không xoắn.

Tim của nó gồm các $X$ có $H^{-1}(X)$ là một nhóm không xoắn, $H^0(X)$ là một nhóm xoắn, và không có đối đồng điều nào khác.
:::

Chứng minh là @exr:dcat-tilt. Theo @thm:dcat-hereditary mỗi vật của tim mới là một tổng $F[1] \oplus T$ với một nhóm không xoắn $F$ và một nhóm xoắn $T$. @fig:dcat-t-structure cho thấy nhát cắt đã di chuyển thế nào: các nhóm không xoắn đã dịch đi một bậc, còn các nhóm xoắn đứng yên.

::: figure fig:dcat-t-structure {fig=a10-dcat-t-structure width=0.95}
Hai t-cấu trúc trên $\mathsf{D}(\mathsf{Ab})$. Ở từng bậc, đối đồng điều có một phần xoắn $t$ và một phần không xoắn $f$. Nhát cắt chuẩn đi giữa hai bậc. Nhát cắt nghiêng đi qua giữa bậc $0$. Các khung cho thấy hai tim.
:::

::: example ex:dcat-tilt (Các dãy khớp trong tim mới)
Quay tam giác $\mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to \mathbb{Z}[1]$ với $n \geq 1$. Các vật $\mathbb{Z}/n$ và $\mathbb{Z}[1]$ nằm trong tim. Vậy
$$ 0 \to \mathbb{Z}/n \to \mathbb{Z}[1] \xrightarrow{\ n\ } \mathbb{Z}[1] \to 0 $$ {#eq:dcat-tilt}
là khớp ở đó, sai khác dấu của mũi tên $n$. Trong $\mathsf{Ab}$ phép nhân với $n$ trên $\mathbb{Z}$ là đơn cấu với đối hạt nhân $\mathbb{Z}/n$. Trong tim mới nó là toàn cấu trên $\mathbb{Z}[1]$, với hạt nhân $\mathbb{Z}/n$. Theo cùng cách, $\mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ cho dãy khớp $0 \to \mathbb{Q}/\mathbb{Z} \to \mathbb{Z}[1] \to \mathbb{Q}[1] \to 0$.
:::

Cùng công thức này dùng được cho mỗi phạm trù abel có một cặp lớp như vậy, gọi là một *cặp xoắn* [@happelreitensmalo1996]. Trong hình học, các bó nghịch (tiếng Anh: perverse sheaf) là tim của một t-cấu trúc trên một phạm trù dẫn xuất của các bó [@beilinsonbernsteindeligne1982].

::: check chk:dcat-t-structures
1. Trong t-cấu trúc chuẩn, với những $n$ nào thì $X[n]$ nằm trong tim nếu $X$ nằm trong tim và $X \neq 0$?
2. Những vật nào của tim nghiêng cũng nằm trong $\mathsf{Ab}$?
3. Chỉ ra rằng tam giác trong tính chất 3 là duy nhất sai khác đẳng cấu. (Gợi ý: tìm $\operatorname{Hom}(A, B')$ và $\operatorname{Hom}(A, B'[-1])$ cho hai tam giác như vậy.)
:::
