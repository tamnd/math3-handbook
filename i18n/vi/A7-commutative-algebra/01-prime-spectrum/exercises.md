---
title: "Bài tập"
source: content/A7-commutative-algebra/01-prime-spectrum/exercises.md
source_hash: "f10e99d7"
translator: agent
reviewed_by: ""
---

::: exercise exr:prsp-primes-zn {level=1}
Tìm các iđêan nguyên tố của $\mathbb{Z}/12$ và của $\mathbb{Z}/30$. Iđêan nào trong số đó là tối đại? Tìm giá trị của phần tử $7$ tại mỗi điểm của hai phổ này.
:::

::: exercise exr:prsp-nilradical-examples {level=1}
Tìm căn lũy linh của $\mathbb{Z}/72$ và liệt kê các phần tử của nó. Sau đó tìm các iđêan nguyên tố và căn lũy linh của $k[x]/(x^3 - x^2)$ với một trường $k$.
:::

::: exercise exr:prsp-field-product {level=1}
Cho $k$ là một trường. Tìm $\operatorname{Spec} k$ và $\operatorname{Spec}(k \times k)$ cùng với tôpô của chúng. Những điểm nào là đóng?
:::

::: exercise exr:prsp-spec-z-topology {level=1}
1. Chứng minh rằng hai tập mở khác rỗng bất kỳ của $\operatorname{Spec}\mathbb{Z}$ đều giao nhau.
2. Chứng minh rằng bao đóng của một tập vô hạn gồm các iđêan nguyên tố khác không là $\operatorname{Spec}\mathbb{Z}$.
3. Trang bị cho tập các iđêan nguyên tố khác không tôpô của một tập con. Nó có tựa compact không? Hai điểm phân biệt bất kỳ có các tập mở rời nhau bao quanh chúng không?
:::

::: exercise exr:prsp-closed-sets {level=2}
Chứng minh @prop:prsp-closed-sets.
:::

::: exercise exr:prsp-idempotents {level=2}
Chứng minh @prop:prsp-idempotents theo ba bước.

1. Cho $e$ và $e'$ là các phần tử lũy đẳng với $D(e) = D(e')$. Chứng minh rằng $e(1 - e')$ lũy đẳng và triệt tiêu tại mọi điểm. Suy ra $e = ee' = e'$.
2. Cho $\operatorname{Spec} A = V(I) \cup V(J)$ với $V(I) \cap V(J) = \emptyset$. Chứng minh rằng $I + J = A$ và $IJ \subseteq \operatorname{nil}(A)$.
3. Viết $1 = a + b$ với $a \in I$ và $b \in J$, và chọn $n$ sao cho $(ab)^n = 0$. Chứng minh rằng $(a^n) + (b^n) = A$. Dùng định lý phần dư Trung Hoa để tìm một phần tử lũy đẳng $e$ với $V(1 - e) = V(J)$.
:::

::: exercise exr:prsp-dual-numbers {level=2}
Chứng minh rằng $\operatorname{Spec} k[x]/(x^2)$ và $\operatorname{Spec} k$ đồng phôi, mặc dù hai vành không đẳng cấu. Tổng quát hơn, chứng minh rằng ánh xạ thương $A \to A/\operatorname{nil}(A)$ cho một phép đồng phôi giữa các phổ với mọi vành $A$.
:::

::: exercise exr:prsp-real-line {level=2}
Cho $\operatorname{ev}_z : \mathbb{R}[x] \to \mathbb{C}$ là phép tính giá trị tại $z \in \mathbb{C}$.

1. Chứng minh rằng $\ker\operatorname{ev}_z$ là một iđêan tối đại của $\mathbb{R}[x]$, và tìm một phần tử sinh.
2. Chứng minh rằng mọi điểm đóng của $\operatorname{Spec}\mathbb{R}[x]$ đều có dạng $\ker\operatorname{ev}_z$ với một $z$ nào đó.
3. Chứng minh rằng $\ker\operatorname{ev}_z = \ker\operatorname{ev}_w$ đúng khi $w = z$ hoặc $w = \bar{z}$. Vậy các điểm đóng là các điểm thực và các cặp điểm phức liên hợp.
:::

::: exercise exr:prsp-nil-polynomial {level=2}
Chứng minh rằng căn lũy linh của $A[x]$ là $\operatorname{nil}(A)[x]$, tập các đa thức có mọi hệ số đều lũy linh.
:::

::: exercise exr:prsp-basic-open {level=2}
Cho $f, g \in A$.

1. Chứng minh rằng $D(f) \subseteq D(g)$ đúng khi $f \in \operatorname{rad}(g)$, tức là khi $f^n = ag$ với một $n \ge 1$ và một $a \in A$ nào đó.
2. Chứng minh rằng $D(f)$ tựa compact.
:::

::: exercise exr:prsp-correspondence {level=3}
Chứng minh các phần 2 và 3 của @thm:prsp-correspondence.
:::

::: exercise exr:prsp-dim-zx {level=3}
Bài tập này liệt kê các iđêan nguyên tố của $\mathbb{Z}[x]$ theo loại và hoàn tất chứng minh của @prop:prsp-dim-zx.

1. Cho $P \neq 0$ là một iđêan nguyên tố với $P \cap \mathbb{Z} = 0$. Cho $f \in P$ là một phần tử khác không có bậc nhỏ nhất. Chứng minh rằng bạn có thể lấy $f$ nguyên bản, rằng $f$ bất khả quy có bậc dương, và rằng $P = (f)$. Dùng bổ đề Gauss (A4, @thm:pring-gauss-lemma).
2. Chứng minh rằng mọi iđêan nguyên tố chứa thực sự một iđêan $(f)$ như vậy đều chứa một số nguyên tố. Gợi ý: một ước chung trong $\mathbb{Q}[x]$.
3. Cho $P \cap \mathbb{Z} = (p)$. Chứng minh rằng $P = (p)$ hoặc $P = (p, g)$ với một đa thức monic $g$ mà rút gọn theo môđun $p$ của nó là bất khả quy.
4. Suy ra rằng mọi iđêan nguyên tố của $\mathbb{Z}[x]$ thuộc một trong bốn loại của @sec:prsp-opening, và rằng $\dim\mathbb{Z}[x] = 2$.
:::

::: exercise exr:prsp-reduced-dim-zero {level=3}
Cho $A$ là một vành rút gọn có số chiều $0$, và cho $f \in A$.

1. Cho $\mathfrak{p}$ là một iđêan nguyên tố với $f \in \mathfrak{p}$. Chứng minh rằng $sf = 0$ với một $s \notin \mathfrak{p}$ nào đó. Gợi ý: nếu $0$ không có dạng $sf^n$ với $s \notin \mathfrak{p}$, hãy tìm một iđêan nguyên tố nằm trong $\mathfrak{p}$ tránh mọi phần tử này, như trong @thm:prsp-nilradical.
2. Suy ra rằng $D(f)$ là đóng.
3. Chứng minh rằng $(f) = (e)$ với một phần tử lũy đẳng $e$.
:::

::: exercise exr:prsp-localization-image {level=3}
Cho $p$ là một số nguyên tố, và cho $\mathbb{Z}_{(p)} \subseteq \mathbb{Q}$ là vành các phân số $a/b$ với $p \nmid b$.

1. Chứng minh rằng các iđêan nguyên tố của $\mathbb{Z}_{(p)}$ là $(0)$ và $p\mathbb{Z}_{(p)}$.
2. Chứng minh rằng phép nhúng $\mathbb{Z} \to \mathbb{Z}_{(p)}$ biến $\operatorname{Spec}\mathbb{Z}_{(p)}$ lên $\{(0), (p)\}$.
3. Chứng minh rằng $\{(0), (p)\}$ không mở cũng không đóng trong $\operatorname{Spec}\mathbb{Z}$. Vậy ảnh của một ánh xạ liên tục giữa các phổ không nhất thiết mở hay đóng.
:::

::: exercise exr:prsp-hochster {level=4 source=hochster1969}
Chứng minh rằng $\operatorname{Spec} A$ là một không gian phổ. Tức là, chứng minh rằng nó tựa compact và $T_0$, rằng các tập mở tựa compact của nó tạo thành một cơ sở và đóng với các giao hữu hạn, và rằng mọi tập đóng bất khả quy có một điểm tổng quát duy nhất.
:::

::: exercise exr:prsp-krull-transfinite {level=4 source=krull1929}
Chứng minh rằng mọi iđêan thực sự $I$ của một vành $A$ đều nằm trong một iđêan tối đại, như Krull đã làm năm 1929, bằng quy nạp siêu hạn theo một thứ tự tốt trên $A$ thay cho bổ đề Zorn.
:::

::: exercise exr:prsp-compute-65 {level=2 compute=true}
Dùng @alg:prsp-fibre-zx để liệt kê các iđêan nguyên tố của $\mathbb{Z}[x]$ chứa cả $65$ lẫn $x^2 + 1$. Kiểm tra rằng có bốn iđêan như vậy và tất cả đều tối đại.
:::

::: exercise exr:prsp-lean {level=2 lean=true}
Trong Mathlib, căn lũy linh của một vành giao hoán `R` là `nilradical R`, và `sInf` của một tập các iđêan là giao của chúng. Chứng minh @thm:prsp-nilradical dưới dạng này bằng `nilradical_eq_sInf`.

```lean
import Mathlib

example (R : Type*) [CommRing R] :
    nilradical R = sInf {J : Ideal R | J.IsPrime} := by
  sorry
```
:::

::: lean exr:prsp-lean
:::
