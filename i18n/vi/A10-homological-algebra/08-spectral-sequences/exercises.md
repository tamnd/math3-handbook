---
title: "Bài tập"
source: content/A10-homological-algebra/08-spectral-sequences/exercises.md
source_hash: "ba027361"
translator: agent
reviewed_by: ""
---

::: exercise exr:spsq-target {level=1}
1. $d_3$ từ vị trí $(2, 5)$ kết thúc ở đâu?
2. Vi phân nào đi từ $(0, 4)$ đến $(4, 1)$?
3. Trong đồng điều, $d^3$ từ vị trí $(5, 3)$ kết thúc ở đâu?
:::

::: exercise exr:spsq-one-row {level=1}
Cho $E_2^{p,q} \Rightarrow H^{p+q}$, và cho $E_2^{p,q} = 0$ với mọi $q \neq b$. Chỉ ra rằng $H^n \cong E_2^{n-b,b}$ với mọi $n$.
:::

::: exercise exr:spsq-last-page {level=1}
Cho $E$ là một dãy phổ ở góc phần tư thứ nhất bắt đầu ở $a = 2$. Vi phân cuối cùng có thể đi đến $(3, 0)$ ở trên trang nào, và nó bắt đầu ở đâu? Từ trang nào trở đi thì vật tại $(3, 0)$ bằng $E_\infty^{3,0}$?
:::

::: exercise exr:spsq-checkerboard {level=1}
Cho $E_2^{p,q} \Rightarrow H^{p+q}$ là một dãy phổ ở góc phần tư thứ nhất với $E_2^{p,q} = 0$ mỗi khi $p$ hoặc $q$ lẻ. Chỉ ra rằng nó suy biến ở trang $2$. Với các không gian vectơ, hãy biểu diễn $\dim H^n$ theo trang $2$.
:::

::: exercise exr:spsq-edge {level=2}
Chứng minh @prop:spsq-edge.
:::

::: exercise exr:spsq-two-columns {level=2}
Chứng minh @prop:spsq-two-columns. Vì sao dãy không có dạng này khi hai cột là $0$ và $2$?
:::

::: exercise exr:spsq-euler {level=2}
1. Chứng minh @eq:spsq-euler.
2. Cho $A^p$ và $B^q$ là các không gian vectơ bằng $0$ với hầu hết mọi chỉ số, tất cả đều hữu hạn chiều, và cho $E_2^{p,q} = A^p \otimes B^q$. Chỉ ra rằng đặc trưng Euler của giới hạn là tích của các đặc trưng Euler của $A$ và $B$.
:::

::: exercise exr:spsq-homology-five {level=2}
Cho $E^2_{p,q} \Rightarrow H_{p+q}$ là một dãy phổ đồng điều ở góc phần tư thứ nhất. Ở đây $H_n$ có một bộ lọc tăng $0 = F_{-1}H_n \subseteq F_0H_n \subseteq \cdots \subseteq F_nH_n = H_n$ với $E^\infty_{p,q} \cong F_pH_{p+q}/F_{p-1}H_{p+q}$. Chỉ ra rằng
$$ H_2 \to E^2_{2,0} \xrightarrow{\ d^2\ } E^2_{0,1} \to H_1 \to E^2_{1,0} \to 0 $$
là khớp.
:::

::: exercise exr:spsq-injective-couple {level=2}
1. Trong một cặp khớp, cho $i$ là đơn ánh. Chỉ ra rằng mọi $d_r$ bằng $0$ và $E_r = E \cong D/iD$ với mọi $r$.
2. Tìm mọi trang với $D = K[t]$ và $i$ là phép nhân với $t^2$.
3. Điều gì đúng khi $i$ là toàn ánh?
:::

::: exercise exr:spsq-order {level=2}
Cho $E_2^{p,q} \Rightarrow H^{p+q}$ là một dãy phổ ở góc phần tư thứ nhất gồm các nhóm abel hữu hạn.

1. Chỉ ra rằng $\lvert H^n \rvert$ là ước của tích các cấp của những $E_2^{p,q}$ với $p + q = n$.
2. Cho $E_2^{0,1} = \mathbb{Z}/4$, $E_2^{1,0} = \mathbb{Z}/3$, $E_2^{2,0} = \mathbb{Z}/2$, và cho mọi vị trí khác bằng $0$. Tìm mọi $H^1$ và $H^2$ có thể có.
:::

::: exercise exr:spsq-one-step {level=3}
Chứng minh @prop:spsq-explicit bằng quy nạp theo $r$. Cũng chỉ ra rằng $j_r(i^{r-1}x) = [jx]$ và $k_r[e] = ke$.
:::

::: exercise exr:spsq-limit-iso {level=3}
Cho $f\colon E \to E'$ và $h\colon H \to H'$ tương thích, trong đó $E$ và $E'$ hội tụ.

1. Cho một ví dụ trên một trường trong đó mọi $h^n$ là đẳng cấu, nhưng không $f_r$ nào là đẳng cấu. (Gợi ý: lấy $E = 0$.)
2. Cho một ví dụ trong đó $h$ là một đẳng cấu còn $f_\infty$ thì không.
3. Giả sử mọi $h^n$ là đẳng cấu và $f_\infty$ là toàn cấu tại mọi vị trí. Chỉ ra rằng $f_\infty$ là một đẳng cấu.
:::

::: exercise exr:spsq-seven-term {level=3}
Cho $E_2^{p,q} \Rightarrow H^{p+q}$ ở góc phần tư thứ nhất, và cho $N$ là hạt nhân của cấu xạ cạnh $H^2 \to E_2^{0,2}$. Chỉ ra rằng dãy
$$ 0 \to E_2^{1,0} \to H^1 \to E_2^{0,1} \xrightarrow{d_2} E_2^{2,0} \to N \to E_2^{1,1} \xrightarrow{d_2} E_2^{3,0} $$
là khớp.
:::

::: exercise exr:spsq-bockstein-torsion {level=3}
Trong cặp khớp của @ex:spsq-bockstein, cho mọi $H^n(C)$ là hữu hạn sinh. Với $s \geq 1$ cho $c_s^n$ là số hạng tử $\mathbb{Z}/\ell^s$ trong phép phân tích $H^n(C)$ thành các nhóm cyclic có cấp là lũy thừa của số nguyên tố hoặc vô hạn.

1. Chỉ ra rằng $E_r$ ở bậc $n$ có số chiều $\operatorname{rank} H^n(C) + \sum_{s \geq r} (c_s^n + c_s^{n+1})$ trên $\mathbb{F}_\ell$. (Gợi ý: dùng @eq:spsq-explicit, trước hết trên $\operatorname{im} j$ rồi trên $\operatorname{im} k$.)
2. Tìm hạng của $d_r$ từ bậc $n$ đến bậc $n + 1$.
3. Tất cả các trang cùng nhau chứa thông tin nào về $H(C)$?
:::

::: exercise exr:spsq-realize {level=4 source=weibel1994}
Dự án. Với những họ số chiều $e_2(p, q)$ và $e_\infty(p, q)$ nào ở góc phần tư thứ nhất thì có một dãy phổ hội tụ gồm các không gian vectơ hữu hạn chiều với các trang $2$ và $\infty$ này?

1. Chỉ ra rằng điều này đúng khi và chỉ khi $e_2 - e_\infty$ là một tổng các cặp. Một cặp có giá trị $1$ tại một vị trí $(p, q)$ và tại $(p + r, q - r + 1)$ với một $r \geq 2$ nào đó, và $0$ ở mọi chỗ khác.
2. Cho một ví dụ với $e_\infty = 0$ trong đó đặc trưng Euler của $e_2$ bằng $0$, nhưng không có dãy phổ như vậy.
3. Bây giờ lấy các nhóm abel hữu hạn sinh. Cho chỉ $E_2^{0,1}$ và $E_2^{2,0}$ khác không. Những cặp $(H^1, H^2)$ nào xuất hiện? Sau đó thêm $E_2^{1,0}$.
:::

::: exercise exr:spsq-conditional {level=4 source=boardman1999}
Cho $C = F^0C \supseteq F^1C \supseteq \cdots$ là một phức có lọc với vô hạn bước. Boardman nói rằng dãy phổ của nó *hội tụ có điều kiện* đến $H(C)$ nếu $\lim_p H^n(F^pC) = 0$ và $R^1\lim_p H^n(F^pC) = 0$ với mọi $n$.

1. Cho $C = \mathbb{Z}$ ở bậc $0$ với $F^p = \ell^p\mathbb{Z}$ với một số nguyên tố $\ell$. Tìm mọi trang. Chỉ ra rằng điều kiện thứ nhất đúng còn điều kiện thứ hai thì không.
2. Cho $C' = \mathbb{Z}_\ell$ với $F^p = \ell^p\mathbb{Z}_\ell$. Chỉ ra rằng cả hai điều kiện đều đúng, và $C \to C'$ là một đẳng cấu trên trang $1$, nhưng không phải trên đối đồng điều. Giả thiết nào của @thm:spsq-mapping không được thỏa mãn?
3. Dự án. Đọc các Mục 5 đến 7 trong bài báo của Boardman. Phải thêm điều kiện nào về các trang vào sự hội tụ có điều kiện, để bộ lọc của $H(C)$ có trang giới hạn làm các tầng và không mất gì ở vô hạn? Kiểm tra rằng điều kiện đó đúng khi mọi nhóm $E_1^{p,q}$ là hữu hạn.
:::

::: exercise exr:spsq-compute-random {level=2 compute=true}
Viết một chương trình tạo ra một phức có lọc ngẫu nhiên trên $\mathbb{F}_2$ với $60$ phần tử cơ sở trong $6$ tầng và các bậc $0$, $1$ và $2$. Tìm tổng số chiều của mỗi trang bằng @alg:spsq-pages. Kiểm tra rằng trang cuối cùng có số chiều của đối đồng điều, mà bạn tính từ các hạng.
:::

::: exercise exr:spsq-lean-row {level=2 lean=true}
Cho trang thứ hai của một dãy phổ bằng $0$ ở ngoài hàng $q = 0$. Chứng minh rằng vi phân của nó bằng $0$.

```lean
import Mathlib

open CategoryTheory Limits

example {C : Type*} [Category C] [Abelian C]
    (E : E₂CohomologicalSpectralSequence C)
    (h : ∀ pq : ℤ × ℤ, pq.2 ≠ 0 → IsZero ((E.page 2).X pq))
    (pq pq' : ℤ × ℤ) : (E.page 2).d pq pq' = 0 := by
  sorry
```
:::

::: lean exr:spsq-lean-row
:::
