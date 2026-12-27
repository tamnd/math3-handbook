---
title: Bài tập
source: content/F14-monoidal-categories/06-rigid-categories/exercises.md
source_hash: "3d0551a1"
translator: agent
reviewed_by: ""
---

::: exercise exr:rgpv-matrices {level=1}
Cho $V = K^2$ với các cơ sở của @ex:rgpv-matrices. Hãy viết zigzag thứ hai $(\operatorname{ev} \otimes 1_{V^*}) \circ (1_{V^*} \otimes \operatorname{coev})$ dưới dạng tích của một ma trận $2 \times 8$ và một ma trận $8 \times 2$, rồi tính nó.
:::

::: exercise exr:rgpv-super-dimension {level=1}
Cho $V$ là siêu không gian vectơ với $\dim V_0 = 2$ và $\dim V_1 = 3$. Hãy tìm $\dim V$ và $\dim(V \otimes V)$; với số thứ hai, hãy tính thêm một lần nữa bằng cách đếm các tensor cơ sở chẵn và lẻ. Vết của ánh xạ bằng $1$ trên $V_0$ và bằng $-1$ trên $V_1$ là gì?
:::

::: exercise exr:rgpv-circle {level=1}
Hãy tính $(e_1 e_3) e_2 (e_1 e_3)$ và $(e_1 e_3)^2$ trong $\mathrm{TL}_4(\delta)$, một lần bằng hình và một lần bằng các quan hệ @eq:rgpv-tl-relations.
:::

::: exercise exr:rgpv-one-zigzag {level=2}
1. Cho $X = K$ và $D = K^2$. Hãy tìm các ánh xạ tuyến tính $\operatorname{coev} \colon K \to X \otimes D$ và $\operatorname{ev} \colon D \otimes X \to K$ thỏa đẳng thức thứ nhất của @eq:rgpv-zigzag mà không thỏa đẳng thức thứ hai.
2. Cho $\operatorname{ev} \colon D \otimes X \to I$ và $\operatorname{coev} \colon I \to X \otimes D$ là các cấu xạ của một phạm trù monoidal thỏa đẳng thức thứ nhất. Chứng minh rằng $e = (\operatorname{ev} \otimes 1_D) \circ (1_D \otimes \operatorname{coev})$ là một lũy đẳng, tức là $e e = e$.
:::

::: exercise exr:rgpv-invertible {level=2}
Cho $c \colon I \to X \otimes Y$ và $p \colon Y \otimes X \to I$ là các đẳng cấu, và đặt $\varphi = (1_X \otimes p) \circ (c \otimes 1_X)$. Chứng minh rằng $Y$ là một vật đối ngẫu trái của $X$ với $\operatorname{coev} = c$ và $\operatorname{ev} = p \circ (1_Y \otimes \varphi^{-1})$. Sau đó chứng minh rằng $Y$ cũng là một vật đối ngẫu phải của $X$. Phần 2 của @exr:rgpv-one-zigzag giúp ích ở đây.
:::

::: exercise exr:rgpv-relation {level=2}
1. Cho $S$ là quan hệ "$<$" trên $\{1, 2, 3\}$. Hãy tìm $S^*$ bằng hai chỗ uốn, như trong @ex:rgpv-converse.
2. Phạm trù $\mathsf{Rel}$ có hai vô hướng, quan hệ rỗng và quan hệ đồng nhất của $\{\ast\}$. Với những quan hệ $R \subseteq X \times X$ nào thì $\operatorname{tr} R$ không rỗng? $\dim X$ là gì?
:::

::: exercise exr:rgpv-retract {level=2}
Cho $\mathcal{C}$ là một phạm trù monoidal trong đó mỗi lũy đẳng $p$ đều chẻ ra, tức là $p = i r$ với $r i = 1$. Cho $X$ là một vật có vật đối ngẫu trái, và cho $r \colon X \to Y$ và $i \colon Y \to X$ thỏa $r i = 1_Y$. Chứng minh rằng $Y$ có một vật đối ngẫu trái. Hãy bắt đầu với một cách chẻ của $(i r)^*$.
:::

::: exercise exr:rgpv-representation {level=2}
Cho $V$ là một biểu diễn hữu hạn chiều của một nhóm $G$ trên một trường $K$, với tác động $\rho$. Chứng minh rằng biểu diễn đối ngẫu $V^*$ của @def:rgal-dual là một vật đối ngẫu trái của $V$ trong $\operatorname{Rep}_K(G)$. Ánh xạ $\rho^*(g)$ là đối tác của ánh xạ nào?
:::

::: exercise exr:rgpv-rank {level=2}
Cho $K_1$ và $K_2$ là các trường và $R = K_1 \times K_2$. Hãy mô tả các $R$-môđun xạ ảnh hữu hạn sinh và tính $\dim M \in R$ trong phạm trù đóng compact gồm các môđun này. Khi nào $\dim M$ xác định $M$ sai khác một đẳng cấu?
:::

::: exercise exr:rgpv-swap-trace {level=2}
Cho $X$ là một vật của một phạm trù đóng compact. Với $h \colon X \otimes X \to X \otimes X$, đặt
$$ P(h) = (1_X \otimes \widetilde{\operatorname{ev}}_X) \circ (h \otimes 1_{X^*}) \circ (1_X \otimes \operatorname{coev}_X) \colon X \to X . $$
Chứng minh $\operatorname{tr}(h) = \operatorname{tr}(P(h))$ và $P(\sigma_{X, X}) = 1_X$. Suy ra $\operatorname{tr}(\sigma_{X, X}) = \dim X$, và kiểm tra điều này cho một siêu không gian vectơ.
:::

::: exercise exr:rgpv-cyclic-trace {level=2}
1. Với $X$ như trong @exr:rgpv-swap-trace, đặt $c_1 = 1_X$ và $c_n = (c_{n-1} \otimes 1_X) \circ (1_{X^{\otimes (n-2)}} \otimes \sigma_{X, X})$ khi $n \geq 2$. Đây là một hoán vị vòng quanh của $n$ nhân tử. Chứng minh $\operatorname{tr}(c_n) = \dim X$.
2. Cho $X$ là một không gian hữu hạn chiều, và cho một hoán vị có $k$ chu trình tác động lên $X^{\otimes n}$ bằng cách hoán vị các nhân tử. Hãy tìm vết của nó.
:::

::: exercise exr:rgpv-ev-epi {level=3}
Cho $\mathcal{C}$ là một phạm trù abel cứng với $\otimes$ cộng tính theo mỗi biến, và giả sử $I$ là vật đơn. Chứng minh rằng $\operatorname{ev}_X$ là một toàn cấu và $\operatorname{coev}_X$ là một đơn cấu với mỗi $X \neq 0$. Suy ra rằng nếu $X \otimes Y = 0$ thì $X = 0$ hoặc $Y = 0$.
:::

::: exercise exr:rgpv-normal-form {level=3}
Cho $d \neq 1$ là một cặp ghép phẳng từ $n$ đến $n$. Gọi $t$ là số lớn nhất sao cho điểm trên thứ $t$ không được nối với điểm dưới thứ $t$. Gọi $j$ là số lớn nhất sao cho hai điểm trên thứ $j$ và thứ $j + 1$ được nối với nhau.

1. Chứng minh rằng một từ dạng chuẩn có chữ cuối $e_q$ nối hai điểm trên thứ $q$ và thứ $q + 1$, và không nối hai điểm trên thứ $k$ và thứ $k + 1$ nào với $k > q$.
2. Chứng minh rằng khối cuối của từ dạng chuẩn của $d$ là $e_{t-1} e_{t-2} \cdots e_j$. Làm thế nào để có các khối khác từ hình?
3. Hãy đọc từ dạng chuẩn của cặp ghép từ $5$ đến $5$ nối các điểm trên $1, 4$ và $2, 3$, các điểm dưới $2, 3$ và $4, 5$, và nối điểm trên $5$ với điểm dưới $1$.
:::

::: exercise exr:rgpv-form {level=3}
Cho $b(e_i, e_j) = B_{ij}$ là một dạng song tuyến tính trên $V = K^2$ với một ma trận khả nghịch $B$, và đặt $C = B^{-1}$, $\delta = \sum_{i, j} B_{ij} C_{ij}$. Chứng minh rằng có một hàm tử tuyến tính monoidal ngặt $F$ từ $\mathsf{TL}(\delta)$ đến các không gian hữu hạn chiều với $F(1) = V$, đưa $\operatorname{ev}$ đến $b$ và $\operatorname{coev}$ đến $1 \mapsto \sum_{i, j} C_{ij} \, e_i \otimes e_j$. Với $q \in K^\times$, hãy tìm một dạng có $\delta = -q - q^{-1}$.
:::

::: exercise exr:rgpv-idempotent {level=4 source=ridoutsaintaubin2014}
Cho $p \neq 0$ là một lũy đẳng của $\mathrm{TL}_n(\delta)$ với $e_i p = 0$ cho mọi $i$. Chứng minh rằng hệ số của $1$ trong $p$ là $1$. Với $n = 2$ và $n = 3$, hãy tìm $p$ và mọi $\delta$ sao cho nó tồn tại. Vết của nó khi $n = 3$ là gì?
:::

::: exercise exr:rgpv-braid-check {level=2 compute=true}
Hãy tính $s_1 s_2 s_1 - s_2 s_1 s_2$ trong $\mathrm{TL}_3(\delta)$ cho mười số hữu tỉ $A$, với $\delta = -A^2 - A^{-2}$ và với $\delta = 2$. Với những số phức $A$ nào thì quan hệ bện đúng khi $\delta = 2$?
:::

::: exercise exr:rgpv-lean {level=2 lean=true}
Với $A = F(X)$, $B = G(X)$, $f = \theta_X$ và $f' = \theta_{X^*}$, hai giả thiết dưới đây là @eq:rgpv-theta-duals. Hãy chứng minh phần cốt lõi của @thm:rgpv-transformation-iso trong Lean. Trong Mathlib, `η_` là phép đối lấy giá trị và `ε_` là phép lấy giá trị của một ghép cặp chính xác (exact pairing).

```lean
import Mathlib.CategoryTheory.Monoidal.Rigid.Basic
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] {A A' B B' : C}
    [ExactPairing A A'] [ExactPairing B B'] (f : A ⟶ B) (f' : A' ⟶ B')
    (hη : η_ A A' ≫ (f ⊗ₘ f') = η_ B B') (hε : (f' ⊗ₘ f) ≫ ε_ B B' = ε_ A A') :
    IsIso f := by
  sorry
```
:::

## Cùng trao đổi

- Hãy dạy lại: kéo thẳng một sợi dây trên bàn, và dùng nó để giải thích vì sao $\sum_i e_i \otimes e^i$ không phụ thuộc vào cơ sở.
- Viễn tải lượng tử gửi một trạng thái và không gửi hạt nào. Vì sao nó không gửi được một thông điệp nhanh hơn ánh sáng? Bob biết gì trước khi hai bit đến nơi?
- Dự án: mở rộng gói Go để nó tính ma trận gồm các vết $\operatorname{tr}(\bar{a} b)$ cho mọi cặp ghép $a$ và $b$, trong đó $\bar{a}$ là $a$ lộn ngược. Với những $\delta$ nào thì định thức bằng $0$ khi $n = 2$ và khi $n = 3$?
