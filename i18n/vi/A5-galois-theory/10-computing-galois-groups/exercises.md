---
title: Bài tập
source: content/A5-galois-theory/10-computing-galois-groups/exercises.md
source_hash: "83f439bb"
translator: agent
reviewed_by: ""
---

::: exercise exr:cgal-x3-9x-9 {level=1}
Chứng tỏ rằng $x^3 - 9x + 9$ bất khả quy trên $\mathbb{Q}$, tính biệt thức của nó, và tìm nhóm Galois của nó. Nó có bao nhiêu nghiệm thực?
:::

::: exercise exr:cgal-x3-3x-3 {level=1}
Tính biệt thức của $x^3 - 3x + 3$. Tìm nhóm Galois của nó trên $\mathbb{Q}$ và trên $\mathbb{Q}(\sqrt{-15})$.
:::

::: exercise exr:cgal-x3-2-patterns {level=1}
Phân tích $x^3 - 2$ modulo 17, 19 và 43. Gọi tên kiểu chu trình của hoán vị Frobenius trong mỗi trường hợp, và kiểm tra rằng nó nằm trong $S_3$.
:::

::: exercise exr:cgal-x4-plus-3 {level=1}
Tìm giải thức bậc ba và biệt thức của $x^4 + 3$. Dùng @alg:cgal-quartic để tìm nhóm Galois của nó.
:::

::: exercise exr:cgal-x4-5x-5 {level=2}
Chứng tỏ rằng $x^4 + 5x + 5$ bất khả quy trên $\mathbb{Q}$ và nhóm Galois của nó là $C_4$. (Biệt thức của nó là $5^3 \cdot 11^2$.)
:::

::: exercise exr:cgal-cyclic-cubic-7 {level=2}
Cho $c_k = 2\cos(2\pi k/7)$. Chứng tỏ rằng $c_1, c_2, c_3$ là các nghiệm của $x^3 + x^2 - 2x - 1$, và $c_1^2 - 2 = c_2$. Suy ra rằng nhóm của đa thức bậc ba này là $A_3$ mà không dùng biệt thức, và so sánh với $\Delta = 49$ từ @ex:cgal-cubic-discriminants.
:::

::: exercise exr:cgal-c3-c3 {level=2}
Cho $f_1 = x^3 + x^2 - 2x - 1$ và $f_2 = x^3 - 3x + 1$, với các trường phân rã $L_1$ và $L_2$. Kết thức của chúng là $-1$. Dùng các phân tích modulo 13, $f_1 \equiv (x + 3)(x + 5)(x + 6)$ với $f_2$ bất khả quy, để chứng tỏ rằng $L_1 \neq L_2$. Suy ra rằng $f_1f_2$ có nhóm $C_3 \times C_3$.
:::

::: exercise exr:cgal-a4-patterns {level=2}
Giải thích vì sao $x^4 + 8x + 12$ khả quy modulo mọi số nguyên tố $p \geq 5$. Những mẫu nào xuất hiện, và với mật độ nào?
:::

::: exercise exr:cgal-guess-from-shares {level=2 compute=true}
Dùng `Shares` của gói `examples/A5/galoisgroup` để đếm các mẫu của năm đa thức bậc bốn của @ex:cgal-quartic-groups trên 2000 số nguyên tố đầu tiên. Với mỗi đa thức, đoán nhóm có tỉ lệ kiểu chu trình gần nhất, và so sánh phỏng đoán với `Group`. Phép thử `TestGuessFromShares` làm việc này.
:::

::: exercise exr:cgal-lean-cubic-disc {level=2 lean=true}
Mathlib định nghĩa một đa thức bậc ba $ax^3 + bx^2 + cx + d$ là một cấu trúc `Cubic` với bốn trường, và biệt thức `Cubic.discr` của nó bằng công thức của @prop:cgal-cubic-formula. Chứng minh rằng biệt thức của $x^3 - 3x + 1$ là 81.

```lean
example : (⟨1, 0, -3, 1⟩ : Cubic ℚ).discr = 81 := by
  sorry
```
:::

::: lean exr:cgal-lean-cubic-disc
:::

::: exercise exr:cgal-biquadratic {level=3}
Cho $f = x^4 + bx^2 + d \in \mathbb{Q}[x]$ bất khả quy. Chứng tỏ rằng $R = (x - b)(x^2 - 4d)$ và $\Delta(f) = 16d(b^2 - 4d)^2$. Suy ra rằng nhóm của $f$ là $V_4$ khi $d$ là một bình phương, $C_4$ khi $d(b^2 - 4d)$ là một bình phương, và $D_4$ trong trường hợp còn lại.
:::

::: exercise exr:cgal-trinomial {level=3}
Chứng tỏ rằng
$$ \Delta(x^n + ax + b) = (-1)^{n(n-1)/2}\big(n^nb^{n-1} + (-1)^{n-1}(n - 1)^{n-1}a^n\big) . $$
(Với một nghiệm $\alpha$, chứng tỏ rằng $\alpha f'(\alpha) = -(n - 1)a\alpha - nb$, và lấy tích trên các nghiệm.) Kiểm tra các trường hợp $n = 2, 3$.
:::

::: exercise exr:cgal-sn-every-n {level=3}
Cho $n \geq 4$. Chứng tỏ rằng có một đa thức monic $f \in \mathbb{Z}[x]$ bậc $n$ với nhóm $S_n$, như sau. Chọn các đa thức monic $f_2, f_3, f_5$ bậc $n$ có các phân tích sau. Modulo 2, $f_2$ bất khả quy. Modulo 3, $f_3$ là tích của một nhân tử tuyến tính với một nhân tử bất khả quy bậc $n - 1$. Modulo 5, $f_5$ là tích của một đa thức bậc hai bất khả quy với các nhân tử bất khả quy phân biệt có bậc lẻ. Đặt $f = -15f_2 + 10f_3 + 6f_5$.

1. Chứng tỏ rằng $f$ monic và $f \equiv f_p \pmod p$ với $p = 2, 3, 5$.
2. Chứng tỏ rằng $G$ bắc cầu và chứa một $(n - 1)$-chu trình và một chuyển vị.
3. Chứng tỏ rằng một nhóm con bắc cầu của $S_n$ chứa hai phần tử này là $S_n$.
:::

::: exercise exr:cgal-q8 {level=3}
Cho $u = (2 + \sqrt 2)(3 + \sqrt 3)$, $K = \mathbb{Q}(\sqrt 2, \sqrt 3)$ và $a = \sqrt u$.

1. Chứng tỏ rằng $u$ không phải là một bình phương trong $K$, nên $L = K(a)$ có bậc 8.
2. Chứng tỏ rằng các liên hợp của $u$ trên $\mathbb{Q}$ là các bình phương trong $L$, nên $L/\mathbb{Q}$ là Galois. (Tính $u\,s(u)$, trong đó $s$ đổi dấu của $\sqrt 2$.)
3. Chứng tỏ rằng mọi phần tử của $\operatorname{Gal}(L/\mathbb{Q})$ di chuyển $\sqrt 2$ hoặc $\sqrt 3$ có cấp 4, với bình phương là $a \mapsto -a$. Suy ra rằng nhóm là $Q_8$.
:::

::: exercise exr:cgal-stickelberger {level=3}
Cho $f \in \mathbb{Z}[x]$ monic bậc $n$, cho $p$ là một số nguyên tố lẻ với $p \nmid \Delta(f)$, và cho $r$ là số nhân tử bất khả quy của $f$ modulo $p$. Chứng tỏ rằng $\Delta(f)$ là một bình phương modulo $p$ đúng khi $n - r$ chẵn. (Chứng minh của @thm:cgal-discriminant-square vẫn đúng trên $\mathbb{F}_p$, vì $\bar f$ tách được và $2 \neq 0$ trong $\mathbb{F}_p$. Áp dụng nó cho $\bar f$.) Kiểm tra điều này với $x^3 - 2$ và $p = 5, 7$.
:::

::: exercise exr:cgal-frobenius-divisions {level=4 source=frobenius1896}
Frobenius [@frobenius1896] không xếp các phần tử của $G$ vào các lớp liên hợp mà vào các phân lớp. Hai phần tử $\sigma, \tau$ nằm trong cùng một phân lớp khi $\langle\sigma\rangle$ và $\langle\tau\rangle$ là các nhóm con liên hợp. Định lý của ông cho mật độ của các số nguyên tố có lớp Frobenius nằm trong một phân lớp cho trước.

1. Chứng tỏ rằng một phân lớp là một hợp của các lớp liên hợp, và các phần tử của một phân lớp có cùng kiểu chu trình.
2. Chứng tỏ rằng trong $S_n$, mỗi phân lớp là một lớp liên hợp.
3. Với đa thức bậc năm cyclic của @ex:cgal-sextic-four, có nhóm $C_5$, tìm các phân lớp và các lớp liên hợp. Định lý Chebotarev nói được điều gì mà định lý Frobenius không nói?
:::

::: exercise exr:cgal-hilbert-x5-x-t {level=4 source=hilbert1892}
Hilbert [@hilbert1892] chứng minh rằng một đa thức bất khả quy theo $x$ và $t$ vẫn bất khả quy với nhiều giá trị hữu tỉ của $t$. Lấy $f_t = x^5 - x - t$.

1. Chứng tỏ rằng $f_1 = x^5 - x - 1$ có nhóm $S_5$, từ các phân tích của nó modulo 2 và 3. Biệt thức của nó là $2869 = 19 \cdot 151$.
2. Chứng tỏ rằng $f_0$ và $f_{30}$ khả quy trên $\mathbb{Q}$. Vậy một số giá trị của $t$ làm mất nhóm.
:::
