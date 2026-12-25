---
title: Bài tập
source: content/A5-galois-theory/02-splitting-fields/exercises.md
source_hash: "bd574225"
translator: agent
reviewed_by: ""
---

::: exercise exr:splf-x2-x-1 {level=1}
Tìm trường phân rã của $x^2 + x + 1$ trên $\mathbb{Q}$ và trên $\mathbb{F}_2$, và bậc của nó trong mỗi trường hợp. Trên $\mathbb{F}_3$, chứng minh rằng $x^2 + x + 1 = (x - 1)^2$, nên trường phân rã là $\mathbb{F}_3$ và hai nghiệm trùng nhau.
:::

::: exercise exr:splf-two-quadratics {level=1}
Tìm bậc trên $\mathbb{Q}$ của trường phân rã của $(x^2 - 2)(x^2 - 3)$, và của $(x^2 - 2)(x^2 - 8)$. Giải thích sự khác nhau.
:::

::: exercise exr:splf-sum-squares {level=1}
Viết $x^2 + y^2 + z^2$ và $x^2y^2 + x^2z^2 + y^2z^2$ thành các đa thức theo $e_1$, $e_2$ và $e_3$, bằng thuật toán của @alg:splf-symmetric-reduce. Dùng biểu thức thứ nhất để tính tổng các bình phương của các nghiệm của $x^3 - 4x^2 + x + 6$, và kiểm tra lại với các nghiệm $-1, 2, 3$.
:::

::: exercise exr:splf-aut-quadratic {level=1}
Cho $d \in \mathbb{Q}$ không là một bình phương. Chứng minh rằng $\operatorname{Aut}(\mathbb{Q}(\sqrt d)/\mathbb{Q})$ có hai phần tử, và cho các phần tử đó. Chứng minh thêm rằng $\operatorname{Aut}(\mathbb{F}_4/\mathbb{F}_2)$ có hai phần tử, và phần tử khác ánh xạ đồng nhất là $\beta \mapsto \beta^2$.
:::

::: exercise exr:splf-x4-minus-2 {level=2}
Cho $\delta = \sqrt[4]{2}$ và $L = \mathbb{Q}(\delta, i)$, trường phân rã của $x^4 - 2$ (@ex:splf-six).

1. Chứng minh rằng $[L : \mathbb{Q}] = 8$.
2. Chứng minh rằng $\operatorname{Aut}(L/\mathbb{Q})$ có 8 phần tử, mỗi phần tử được xác định bởi cặp $(\sigma(\delta), \sigma(i))$ với $\sigma(\delta) \in \{\pm\delta, \pm i\delta\}$ và $\sigma(i) = \pm i$.
3. Chứng minh rằng các tự đẳng cấu tác động lên hình vuông của @fig:splf-x4-minus-2-roots như tám phép đối xứng của nó, nên nhóm là nhóm nhị diện $D_4$ (A3, @def:grp-dihedral).
:::

::: exercise exr:splf-x6-minus-1 {level=2}
Chứng minh rằng trường phân rã của $x^6 - 1$ trên $\mathbb{Q}$ là $\mathbb{Q}(\omega)$ với $\omega = e^{2\pi i/3}$, có bậc 2. (Gợi ý: phân tích $x^6 - 1$ thành bốn nhân tử bất khả quy.) Trường phân rã của $x^6 + 3$ là gì?
:::

::: exercise exr:splf-aut-fourth-root {level=2}
Chứng minh rằng $\operatorname{Aut}(\mathbb{Q}(\sqrt[4]{2})/\mathbb{Q})$ có cấp 2, dù bậc là 4. Nhóm này giữ cố định trường trung gian nào?
:::

::: exercise exr:splf-f2-cubic {level=2}
Cho $\beta$ là một nghiệm của $x^3 + x + 1$ trên $\mathbb{F}_2$, và $L = \mathbb{F}_2(\beta)$.

1. Chứng minh rằng $L$ có 8 phần tử và là trường phân rã của $x^3 + x + 1$.
2. Chứng minh rằng $\phi(\gamma) = \gamma^2$ là một $\mathbb{F}_2$-tự đẳng cấu của $L$, và $\operatorname{Aut}(L/\mathbb{F}_2)$ là nhóm cyclic cấp 3, sinh bởi $\phi$.
:::

::: exercise exr:splf-newton-cubes {level=2}
Dùng hằng đẳng thức Newton để viết $p_3 = \sum x_i^3$ và $p_4 = \sum x_i^4$ theo $n \geq 4$ biến thành các đa thức theo các $e_k$. Kiểm tra rằng đáp số cho $p_3$ khớp với @ex:splf-sum-cubes khi $n = 3$. Phép thử `TestNewtonSymbolic` của gói `symmetric` kiểm tra $p_4$.
:::

::: exercise exr:splf-resultant-sextic {level=2 compute=true}
Dùng `ResultantY` của gói `examples/A5/symmetric` để tính $h(y) = \operatorname{Res}_x\bigl(x^2 - 2, (y - x)^3 - 3\bigr)$. Dưới dạng một `Bivariate`, $(y - x)^3 - 3$ có các hệ số $y^3 - 3$, $-3y^2$, $3y$ và $-1$ của $x^0, \dots, x^3$. Kiểm tra rằng
$$ h(y) = y^6 - 6y^4 - 6y^3 + 12y^2 - 36y + 1 , $$
rằng $h$ có nghiệm $\sqrt 2 + \sqrt[3]{3}$, và rằng nó là đa thức tối tiểu đã tìm được trong @exr:fext-sqrt2-cbrt3-minpoly. Vì sao $h$ bất khả quy? (Gợi ý: @ex:fext-sqrt2-cbrt3.)
:::

::: exercise exr:splf-lean-algebraic {level=2 lean=true}
Trong Mathlib, `Algebra.IsAlgebraic K L` nói rằng mọi phần tử của $L$ đều đại số trên $K$, và `FiniteDimensional K L` nói rằng $L/K$ là hữu hạn. Định lý nói rằng một mở rộng hữu hạn là đại số (@thm:fext-finite-algebraic) là `Algebra.IsAlgebraic.of_finite`. Hãy hoàn thành chứng minh.

```lean
example (K L : Type*) [Field K] [Field L] [Algebra K L] [FiniteDimensional K L] :
    Algebra.IsAlgebraic K L := by
  sorry
```

Nó cho kết quả nào của chương này đối với một trường phân rã?
:::

::: lean exr:splf-lean-algebraic
:::

::: exercise exr:splf-extension-count {level=3}
Cho $L/K$ là một mở rộng hữu hạn và $M/K$ là một mở rộng bất kỳ. Chứng minh rằng có nhiều nhất $[L : K]$ đồng cấu $L \to M$ giữ cố định $K$. (Gợi ý: viết $L = K(\gamma_1, \dots, \gamma_r)$, và dùng phần thứ hai của @thm:splf-extension cho từng phần tử sinh một, cùng với công thức tháp.)
:::

::: exercise exr:splf-uniqueness-tower {level=3}
Cho $L$ là một trường phân rã của $f$ trên $K$, và cho $E$ là một trường với $K \subseteq E \subseteq L$.

1. Chứng minh rằng $L$ là một trường phân rã của $f$ trên $E$.
2. Cho $\sigma \colon E \to L$ là một đồng cấu giữ cố định $K$. Chứng minh rằng $\sigma$ mở rộng được thành một tự đẳng cấu của $L$. (Gợi ý: $L$ cũng là một trường phân rã của $f = f^\sigma$ trên $\sigma(E)$.)
3. Suy ra rằng phép nhúng $\mathbb{Q}(\sqrt[3]{2}) \to \mathbb{Q}(\sqrt[3]{2}, \omega)$ với $\sqrt[3]{2} \mapsto \omega\sqrt[3]{2}$ mở rộng được thành một tự đẳng cấu theo đúng hai cách.
:::

::: exercise exr:splf-symmetric-induction {level=3}
Hãy cho một chứng minh thứ hai cho phần tồn tại của @thm:splf-symmetric-fundamental, bằng quy nạp theo số biến $n$ rồi theo bậc toàn phần. Cho $p$ đối xứng theo $n$ biến, và cho $\bar p = p(x_1, \dots, x_{n-1}, 0)$.

1. Chứng minh rằng $\bar p$ đối xứng, và viết $\bar p = \bar q(\bar e_1, \dots, \bar e_{n-1})$ theo giả thiết quy nạp, trong đó $\bar e_k$ là $e_k$ với $x_n = 0$.
2. Chứng minh rằng $p - \bar q(e_1, \dots, e_{n-1})$ đối xứng và chia hết cho $x_n$, do đó chia hết cho $e_n = x_1 \cdots x_n$.
3. Kết thúc bằng quy nạp theo bậc toàn phần.
:::

::: exercise exr:splf-degree-divides {level=3}
Chứng minh rằng bậc của trường phân rã của một đa thức bậc $n$ chia hết $n!$, chứ không chỉ nhiều nhất là $n!$. (Gợi ý: quy nạp theo $n$ cho mọi trường cùng lúc. Nếu $f$ bất khả quy, hãy ghép thêm một nghiệm. Nếu $f = gh$ với $\deg g = k$, hãy dùng việc $k!\,(n - k)!$ chia hết $n!$.)
:::

::: exercise exr:splf-sylvester {level=3}
Cho $f$ và $g$ monic có bậc $m$ và $n$, với các nghiệm $\alpha_1, \dots, \alpha_m$ và $\beta_1, \dots, \beta_n$. Hãy coi các $\alpha_i$ và $\beta_j$ là các biến, để các hệ số của $f$ và $g$ là $\pm$ các đa thức đối xứng sơ cấp của chúng.

1. Chứng minh rằng $\det S(f, g) = 0$ khi $\alpha_i = \beta_j$ với một $i$ và $j$ nào đó. (Gợi ý: nếu $f$ và $g$ có nhân tử chung $x - \gamma$, thì $(g/(x - \gamma))f - (f/(x - \gamma))g = 0$ cho một quan hệ phụ thuộc tuyến tính giữa các hàng của $S$.)
2. Suy ra rằng $\det S(f, g)$ chia hết cho $\prod_{i, j}(\alpha_i - \beta_j)$.
3. Chứng minh rằng cả hai có bậc toàn phần $mn$ theo các $\alpha_i$ và $\beta_j$, và cả hai bằng $(-1)^{mn}(\beta_1 \cdots \beta_n)^m$ khi mọi $\alpha_i = 0$. Kết luận rằng $\operatorname{Res}(f, g) = \det S(f, g)$.
:::

::: exercise exr:splf-lagrange {level=4 source=lagrange1771}
Lagrange đã nghiên cứu các biểu thức của các nghiệm chỉ nhận ít giá trị khi các nghiệm được hoán vị. Cho $\alpha_1, \alpha_2, \alpha_3$ là các nghiệm của $x^3 + px + q$, khi đó $e_1 = 0$, $e_2 = p$ và $e_3 = -q$. Đặt
$$ t = \alpha_1 + \omega\alpha_2 + \omega^2\alpha_3, \qquad t' = \alpha_1 + \omega^2\alpha_2 + \omega\alpha_3 . $$

1. Chứng minh rằng sáu hoán vị của các nghiệm gửi $t^3$ tới $t^3$ hoặc tới $t'^3$.
2. Chứng minh rằng $tt' = e_1^2 - 3e_2 = -3p$ và $t^3 + t'^3 = 2e_1^3 - 9e_1e_2 + 27e_3 = -27q$.
3. Suy ra rằng $t^3$ và $t'^3$ là các nghiệm của $z^2 + 27qz - 27p^3$, và $\alpha_1 = (t + t')/3$. Đây là công thức Cardano, tìm được bằng các hàm đối xứng.
:::

::: exercise exr:splf-newton-arithmetica {level=4 source=newton1707}
Newton đã phát biểu các hằng đẳng thức của @prop:splf-newton-identities trong cuốn Arithmetica Universalis của ông như một quy tắc cho tổng các lũy thừa của các nghiệm, không có chứng minh.

1. Cho $m \geq n$. Nhân $x_i^n - e_1x_i^{n-1} + \dots + (-1)^ne_n = 0$ với $x_i^{m-n}$ và lấy tổng theo $i$. Chứng minh rằng điều này cho hằng đẳng thức với $p_m$.
2. Cho $m < n$, và cho $P$ là vế trái của hằng đẳng thức với $p_m$, một đa thức đối xứng bậc $m$ theo $n$ biến. Chứng minh rằng $P$ trở thành vế trái của hằng đẳng thức theo $m$ biến khi $x_{m+1} = \dots = x_n = 0$, và vì vậy trở thành 0 theo phần 1.
3. Chứng minh rằng một đa thức đối xứng bậc $m < n$ triệt tiêu khi $x_{m+1} = \dots = x_n = 0$ thì bằng không. Điều này hoàn tất một chứng minh của các hằng đẳng thức mà không cần đạo hàm.
4. Dùng quy tắc để tìm $p_5$ và $p_6$ với các nghiệm của $x^3 - 6x^2 + 11x - 6$, và kiểm tra lại với các nghiệm $1, 2, 3$.
:::
