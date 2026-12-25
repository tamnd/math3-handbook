---
title: Bài tập
source: content/A5-galois-theory/05-finite-fields/exercises.md
source_hash: "bc24ab66"
translator: agent
reviewed_by: ""
---

::: exercise exr:ffld-f8-inverse {level=1}
Trong $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$ của @ex:ffld-f8, tính $(\alpha^2 + \alpha + 1)^{-1}$ và $\alpha^{100}$. Tìm phần tử $b$ với $b^2 = \alpha$.
:::

::: exercise exr:ffld-f13-generator {level=1}
Chứng tỏ rằng 2 sinh ra $\mathbb{F}_{13}^\times$ còn 3 thì không. Liệt kê mọi phần tử sinh của $\mathbb{F}_{13}^\times$.
:::

::: exercise exr:ffld-f64-subfields {level=1}
Vẽ dàn các trường con của $\mathbb{F}_{64}$ và của $\mathbb{F}_{4096}$. Những trường con nào của $\mathbb{F}_{64}$ chứa một phần tử cấp 7? Một phần tử cấp 9?
:::

::: exercise exr:ffld-frobenius-f27 {level=1}
Chứng tỏ rằng $x^3 - x - 1$ bất khả quy trên $\mathbb{F}_3$. Trong $\mathbb{F}_{27} = \mathbb{F}_3[x]/(x^3 - x - 1)$, gọi $\beta$ là lớp của $x$. Tính $\operatorname{Fr}(\beta)$ và $\operatorname{Fr}^2(\beta)$, và kiểm tra rằng tổng của chúng với $\beta$ bằng 0.
:::

::: exercise exr:ffld-f32-generators {level=2}
Chứng tỏ rằng mọi phần tử của $\mathbb{F}_{32}$ khác 0 và 1 đều sinh ra $\mathbb{F}_{32}^\times$. Suy ra rằng có sáu đa thức bậc năm bất khả quy monic trên $\mathbb{F}_2$, và mỗi đa thức đó đều nguyên thủy.
:::

::: exercise exr:ffld-discrete-log {level=2}
Dùng bảng của @ex:ffld-f16 để tính $(\alpha^3 + \alpha + 1)(\alpha^3 + \alpha^2 + \alpha)/(\alpha^2 + 1)$ và tìm $b$ với $b^2 = \alpha^3 + \alpha$. Sau đó tìm $\operatorname{ind}_{\alpha^7}(\alpha^3 + \alpha)$.
:::

::: exercise exr:ffld-count-degree-six {level=2}
Đếm các đa thức bất khả quy monic bậc 6 trên $\mathbb{F}_3$ và bậc 12 trên $\mathbb{F}_2$.
:::

::: exercise exr:ffld-sum-two-squares {level=2}
Chứng tỏ rằng mọi phần tử của một trường hữu hạn là tổng của hai bình phương. (Với $q$ lẻ, đếm các bình phương, và so sánh các tập $\{a^2\}$ và $\{c - b^2\}$.)
:::

::: exercise exr:ffld-x4-plus-1 {level=2}
Đa thức $x^4 + 1$ bất khả quy trên $\mathbb{Q}$. Chứng tỏ rằng nó khả quy trên $\mathbb{F}_p$ với mọi số nguyên tố $p$. (Với $p$ lẻ, chứng tỏ rằng một nghiệm nằm trong $\mathbb{F}_{p^2}$.)
:::

::: exercise exr:ffld-lfsr-cycles {level=2}
Chạy thanh ghi với đa thức phản hồi $x^4 + x^3 + x^2 + x + 1$ từ trạng thái $1000$, và liệt kê các trạng thái cho đến khi nó trở về. Mười lăm trạng thái khác không chia thành bao nhiêu chu trình? Cho chu trình của $1100$.
:::

::: exercise exr:ffld-primitive-table {level=2 compute=true}
Một đa thức bất khả quy monic $f$ bậc $n$ trên $\mathbb{F}_2$ là nguyên thủy khi lớp của $x$ sinh ra $(\mathbb{F}_2[x]/(f))^\times$. Đây không phải là nghĩa của A4, trong đó một đa thức nguyên bản có các hệ số với ước chung lớn nhất bằng 1. Dùng `Irreducibles` và `IsGenerator` của gói `examples/A5/gf` để đếm các đa thức nguyên thủy của mỗi bậc $n \leq 8$. So sánh các số đếm với $\varphi(2^n - 1)/n$.
:::

::: exercise exr:ffld-lean-generator {level=1 lean=true}
Chứng minh trong Lean rằng 3 sinh ra $\mathbb{F}_7^\times$, theo dạng của @prop:ffld-generators: $3^6 = 1$, trong khi $3^{6/2} \neq 1$ và $3^{6/3} \neq 1$. Trong `ZMod 7`, tactic `decide` có thể kiểm tra từng lũy thừa.

```lean
example : (3 : ZMod 7) ^ 6 = 1 ∧ (3 : ZMod 7) ^ 2 ≠ 1 ∧ (3 : ZMod 7) ^ 3 ≠ 1 := by
  sorry
```
:::

::: lean exr:ffld-lean-generator
:::

::: exercise exr:ffld-wilson {level=3}
Chứng tỏ rằng tích của mọi phần tử khác không của $\mathbb{F}_q$ bằng $-1$. Với $q = p$, đây là định lý Wilson. Chứng tỏ thêm rằng $\sum_{a \in \mathbb{F}_q} a^k = 0$ với $0 < k < q - 1$.
:::

::: exercise exr:ffld-euler-criterion {level=3}
Cho $q$ lẻ và $a \in \mathbb{F}_q^\times$. Chứng tỏ rằng $a$ là một bình phương đúng khi $a^{(q-1)/2} = 1$, và một nửa số phần tử của $\mathbb{F}_q^\times$ là bình phương. Suy ra rằng $-1$ là một bình phương trong $\mathbb{F}_q$ đúng khi $q \equiv 1 \pmod 4$.
:::

::: exercise exr:ffld-intersection {level=3}
Cho $m$ và $n$ chia hết $N$, và xem $\mathbb{F}_{p^m}$ và $\mathbb{F}_{p^n}$ như các trường con của $\mathbb{F}_{p^N}$. Chứng tỏ rằng giao của chúng là $\mathbb{F}_{p^d}$ với $d = \gcd(m, n)$, và trường con nhỏ nhất chứa cả hai là $\mathbb{F}_{p^e}$ với $e = \operatorname{lcm}(m, n)$.
:::

::: exercise exr:ffld-trace {level=3}
Cho $q$ là một lũy thừa của số nguyên tố, $n \geq 1$, và $\operatorname{Tr}(a) = a + a^q + a^{q^2} + \dots + a^{q^{n-1}}$ với $a \in \mathbb{F}_{q^n}$. Chứng tỏ rằng $\operatorname{Tr}$ là $\mathbb{F}_q$-tuyến tính, nó nhận giá trị trong $\mathbb{F}_q$, và nó ánh xạ $\mathbb{F}_{q^n}$ lên $\mathbb{F}_q$.
:::

::: exercise exr:ffld-closure {level=3}
Chứng tỏ rằng một trường đóng đại số là vô hạn. (Với một trường hữu hạn $K$, xét $1 + \prod_{a \in K}(x - a)$.) Sau đó cho $\Omega$ là hợp của dây chuyền $\mathbb{F}_{p^{1!}} \subset \mathbb{F}_{p^{2!}} \subset \mathbb{F}_{p^{3!}} \subset \cdots$, mỗi trường được đặt bên trong trường kế tiếp theo @thm:ffld-subfields. Chứng tỏ rằng mọi đa thức khác hằng trên $\Omega$ có một nghiệm trong $\Omega$.
:::

::: exercise exr:ffld-galois-imaginaries {level=4 source=galois1830}
Galois [@galois1830] lấy một đa thức $F$ bất khả quy bậc $\nu$ modulo $p$ và một ký hiệu $i$ với $F(i) = 0$. Chứng tỏ rằng $p^\nu$ biểu thức $a_0 + a_1i + \dots + a_{\nu-1}i^{\nu-1}$ tạo thành một trường, và mỗi biểu thức khác không thỏa $x^{p^\nu - 1} = 1$. Sau đó Galois khẳng định rằng một trong số chúng có cấp đúng bằng $p^\nu - 1$. Chứng minh điều này mà không dùng @prop:fab-field-cyclic, bằng cách đếm các phần tử của mỗi cấp $d$ chia hết $p^\nu - 1$.
:::

::: exercise exr:ffld-moore {level=4 source=moore1893}
Moore [@moore1893] đã chứng minh rằng mọi trường hữu hạn là một trong các trường của Galois. Hãy đưa ra một chứng minh tránh dùng trường phân rã. Cho $K$ có $p^n$ phần tử, cho $g$ sinh ra $K^\times$, và gọi $m$ là đa thức tối tiểu của nó trên $\mathbb{F}_p$. Chứng tỏ rằng $K \cong \mathbb{F}_p[x]/(m)$. Nếu $K'$ là một trường khác có $p^n$ phần tử, chứng tỏ rằng $m$ có một nghiệm trong $K'$, và suy ra $K \cong K'$.
:::
