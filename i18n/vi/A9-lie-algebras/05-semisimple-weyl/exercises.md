---
title: "Bài tập"
source: content/A9-lie-algebras/05-semisimple-weyl/exercises.md
source_hash: "d088296b"
translator: agent
reviewed_by: ""
---

Trừ khi một bài tập nói khác, $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$, và các môđun đều hữu hạn chiều.

::: exercise exr:ssla-parts {level=1}
Tìm phân tích Jordan trừu tượng của
$$ x = \begin{bmatrix} 3 & 1 & 0 \\ -1 & 1 & 0 \\ 0 & 0 & -4 \end{bmatrix} \in \mathfrak{sl}_3(\mathbb{C}) $$
và các trị riêng của $\operatorname{ad} x$.
:::

::: exercise exr:ssla-casimir-c2 {level=1}
Tính phần tử Casimir của $\operatorname{tr}(xy)$ trên $\mathbb{C}^2$ từ cơ sở $e + f$, $h$, $e - f$ của $\mathfrak{sl}_2$. Kiểm tra rằng nó là $\tfrac32I$.
:::

::: exercise exr:ssla-line-e {level=1}
Tìm mọi môđun con của $\mathbb{C}^2$ đối với $\mathbb{C}e$, đối với $\mathfrak{b}_2$ và đối với $\mathfrak{sl}_2$. Trong mỗi trường hợp, những môđun con nào có phần bù?
:::

::: exercise exr:ssla-cube {level=1}
Viết $V(1) \otimes V(1) \otimes V(1)$ thành một tổng trực tiếp của các môđun $V(m)$ của $\mathfrak{sl}_2$. Các trị riêng của $ef + \tfrac12h^2 + fe$ trên nó là gì?
:::

::: exercise exr:ssla-derivation-parts {level=2}
Chứng minh lại @lem:ssla-derivation-parts theo cách khác. Cho $b : L \otimes L \to L$ là ánh xạ tuyến tính với $b(x \otimes y) = [x, y]$. Chỉ ra rằng $D$ là một phép suy dẫn khi và chỉ khi $Db = bD'$ với $D' = D \otimes 1 + 1 \otimes D$. Tìm các phần của $D'$.
:::

::: exercise exr:ssla-casimir-commutes {level=2}
Chứng minh lại @prop:ssla-casimir-commutes theo cách khác. Cho $\beta$ không suy biến, đối xứng và bất biến trên một đại số Lie $L$ trên một trường $k$. Dùng đẳng cấu $L \otimes L \to \operatorname{End}(L)$ đưa $u \otimes v$ đến $z \mapsto \beta(v, z)u$. Phần tử nào đi đến $\operatorname{id}$?
:::

::: exercise exr:ssla-casimir-scalar {level=2}
Cho $L$ đơn, và cho $V$ là một môđun bất khả quy không tầm thường.

1. Chỉ ra rằng $\beta_V = j\kappa$ với một số $j \neq 0$.
2. Chỉ ra rằng $c_\kappa$ tác động lên $V$ như $j\dim L/\dim V$. Tìm $j$ cho $V(m)$.
:::

::: exercise exr:ssla-sl-n {level=2}
Chỉ ra rằng phần tử Casimir của $\operatorname{tr}(xy)$ trên $\mathfrak{sl}_n$ tác động lên $\mathbb{C}^n$ như $(n^2 - 1)/n$, bằng một phép tính với các đơn vị ma trận. Vậy nó là $8/3$ với $n = 3$.
:::

::: exercise exr:ssla-codim-one {level=2}
Cho $V$ là một môđun trên $L$, và $W$ là một môđun con có đối chiều $1$. Chứng minh lại @lem:ssla-codim-one bằng quy nạp theo $\dim V$. Chuyển sang một tác động trung thành, và dùng $V = \ker c^N \oplus \operatorname{im} c^N$ với $c = c_V$ và $N = \dim V$.
:::

::: exercise exr:ssla-converse {level=2}
Cho $L \neq 0$ là một đại số Lie hữu hạn chiều bất kỳ trên $\mathbb{C}$ sao cho mọi môđun con của mọi môđun có một phần bù. Chỉ ra rằng $L$ nửa đơn.
:::

::: exercise exr:ssla-compute-sl3 {level=2 compute=true}
Dùng các hàm Go `Gram`, `Dual` và `Casimir` để tính phần tử Casimir của $\mathfrak{sl}_3$ với dạng vết của $\mathbb{C}^3$. Kiểm tra vô hướng $8/3$ trên $\mathbb{C}^3$ và vô hướng $6$ trên môđun phụ hợp.
:::

::: exercise exr:ssla-lean {level=2 lean=true}
Chứng minh trong Lean rằng một toán tử trên một không gian hữu hạn chiều trên một trường hoàn hảo là tổng của một toán tử nửa đơn và một toán tử lũy linh giao hoán với nhau. Dùng `Module.End.exists_isNilpotent_isSemisimple`.

```lean
import Mathlib

example (K V : Type*) [Field K] [PerfectField K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (f : Module.End K V) :
    ∃ s n : Module.End K V, s.IsSemisimple ∧ IsNilpotent n ∧ Commute s n ∧ f = s + n := by
  sorry
```
:::

::: exercise exr:ssla-weyl {level=3}
Chứng minh @thm:ssla-weyl từ @prop:ssla-whitehead. Với một môđun con $W \subseteq V$, lấy một phép chiếu tuyến tính $\pi$ bất kỳ của $V$ lên $W$. Xét các ánh xạ $x\pi$ trong $\operatorname{Hom}(V, W)$.
:::

::: exercise exr:ssla-preserve-jordan {level=3}
Chứng minh @thm:ssla-preserve-jordan không dùng @prop:ssla-parts-in-l. Cho $\varphi(x) = s + n$ là phân tích của toán tử $\varphi(x)$. Chỉ ra rằng $s - \varphi(x_s)$ giao hoán với $\varphi(L)$, và xét nó trên các môđun con bất khả quy.
:::

::: exercise exr:ssla-whitehead {level=3}
Chứng minh @prop:ssla-whitehead không dùng @lem:ssla-codim-one.

1. Cho $V$ trung thành và bất khả quy, với $c_V = \lambda$. Chỉ ra rằng $\delta(x) = xv$ với $v = \lambda^{-1}\sum_i x_i\delta(y_i)$.
2. Chứng minh mệnh đề cho mọi $V$ bất khả quy, rồi cho mọi $V$ bằng quy nạp theo $\dim V$.
:::

::: exercise exr:ssla-so4 {level=3}
Cho $L = A \times B$ với $A = B = \mathfrak{sl}_2(\mathbb{C})$. Theo @prop:lalg-so4 đây là $\mathfrak{so}_4(\mathbb{C})$. Cho $(a, b)$ tác động lên $V(m) \otimes V(n)$ bởi $a \otimes 1 + 1 \otimes b$. Chỉ ra rằng các môđun này bất khả quy, rằng không có hai môđun nào trong số đó đẳng cấu, và rằng mọi môđun bất khả quy trên $L$ đẳng cấu với một môđun trong số đó.
:::

::: exercise exr:ssla-casimir-waerden {level=4 source=casimirwaerden1935}
Đây là ý tưởng của chứng minh đại số đầu tiên, cho $\mathfrak{sl}_2(\mathbb{C})$. Không dùng Mục 5.5, @prop:sltw-complete-reducibility hay @exr:sltw-second-proof. Phần 2 lặp lại bước chính của Mục 2.7, còn phần 1 và phần 3 là mới. Đặt $c = ef + \tfrac12h^2 + fe$, và cho $W \subseteq V$ là các môđun với $W \cong V(m)$ và $V/W \cong V(n)$.

1. Cho $m \neq n$. Chỉ ra rằng $W$ có một phần bù.
2. Cho $m = n$. Chỉ ra rằng $ef^{m+1}v = (m + 1)f^m(h - m)v$ với mọi $v \in V$ có $ev = 0$. Suy ra rằng $h$ là đường chéo trên không gian riêng suy rộng của $h$ ứng với $m$, và rằng $W$ có một phần bù.
3. Chứng minh tính hoàn toàn khả quy cho mọi môđun của $\mathfrak{sl}_2(\mathbb{C})$.
:::

::: exercise exr:ssla-weyl-su2 {level=4 source=weyl1925}
Cho $V$ là một môđun của $\mathfrak{sl}_2(\mathbb{C})$. Dùng hai sự kiện từ [@hall2015]. Có một biểu diễn liên tục $\Phi$ của $G = \operatorname{SU}(2)$ trên $V$ với $\Phi(\exp x) = \exp(x_V)$ cho $x \in \mathfrak{su}_2$. Có một tích phân tuyến tính trên các hàm liên tục trên $G$, với $\int F\,dg \ge 0$ cho $F \ge 0$, $\int 1\,dg = 1$ và $\int F(ug)\,dg = \int F(g)\,dg$ cho $u \in G$.

1. Chỉ ra rằng $V$ có một tích trong Hermite với $\langle \Phi(g)v, \Phi(g)w \rangle = \langle v, w \rangle$ cho mọi $g \in G$.
2. Chỉ ra rằng mọi $x \in \mathfrak{su}_2$ tác động bằng một toán tử phản Hermite. Suy ra định lý Weyl cho $\mathfrak{sl}_2(\mathbb{C})$.
3. Suy ra rằng $h$ chéo hóa được trên $V$ với các trị riêng nguyên.
:::
