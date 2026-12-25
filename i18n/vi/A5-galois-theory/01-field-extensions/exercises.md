---
title: Bài tập
source: content/A5-galois-theory/01-field-extensions/exercises.md
source_hash: "3b26cbe4"
translator: agent
reviewed_by: ""
---

::: exercise exr:fext-sqrt5-i {level=1}
Tìm $[\mathbb{Q}(\sqrt 5, i) : \mathbb{Q}]$ và một cơ sở của $\mathbb{Q}(\sqrt 5, i)$ trên $\mathbb{Q}$. Hãy liệt kê ba trường trung gian bậc 2.
:::

::: exercise exr:fext-minpoly-1-sqrt3 {level=1}
Tìm các đa thức tối tiểu trên $\mathbb{Q}$ của $1 + \sqrt 3$ và của $(1 + \sqrt 3)/2$. Đa thức tối tiểu của $1 + \sqrt 3$ trên $\mathbb{Q}(\sqrt 3)$ là gì?
:::

::: exercise exr:fext-inverse-2-sqrt3 {level=1}
Viết $1/(2 + \sqrt 3)$ và $1/(1 - 2\sqrt 3)$ dưới dạng $a + b\sqrt 3$ với $a$ và $b$ hữu tỉ. Kiểm tra cả hai đáp số bằng chuẩn của @ex:fext-norms.
:::

::: exercise exr:fext-sqrt6-sqrt3 {level=1}
Chứng minh rằng $\sqrt 2 \notin \mathbb{Q}(\sqrt 6)$ và $\sqrt 2 \notin \mathbb{Q}(\sqrt 3)$. Từ đó suy ra ba trường $\mathbb{Q}(\sqrt 2)$, $\mathbb{Q}(\sqrt 3)$ và $\mathbb{Q}(\sqrt 6)$ của @fig:fext-sqrt2-sqrt3-lattice là khác nhau.
:::

::: exercise exr:fext-pi-ring {level=1}
Cho $\pi$ siêu việt trên $\mathbb{Q}$, như Lindemann đã chứng minh. Chứng minh rằng $1/\pi$ không có dạng $f(\pi)$ với $f \in \mathbb{Q}[x]$. Từ đó suy ra $\mathbb{Q}[\pi] \neq \mathbb{Q}(\pi)$.
:::

::: exercise exr:fext-sqrt23-minpoly {level=2}
Chứng minh rằng $x^4 - 10x^2 + 1$ là đa thức tối tiểu của $\sqrt 2 + \sqrt 3$ trên $\mathbb{Q}$ theo hai cách.

1. Dùng @prop:fext-sqrt2-sqrt3 và @thm:fext-degree-minpoly.
2. Chứng minh trực tiếp rằng đa thức không có nghiệm hữu tỉ và không là tích của hai đa thức bậc hai hữu tỉ. (Gợi ý: theo bổ đề Gauss về đa thức, có thể lấy các đa thức bậc hai trong $\mathbb{Z}[x]$.)

Sau đó chứng minh rằng nó phân tích được trên $\mathbb{Q}(\sqrt 2)$, và cho các nhân tử.
:::

::: exercise exr:fext-sqrt2-sqrt3-not-iso {level=2}
Chứng minh rằng không có đồng cấu vành nào $\mathbb{Q}(\sqrt 2) \to \mathbb{Q}(\sqrt 3)$. (Gợi ý: $\sqrt 2$ có thể đi tới đâu?) Vậy hai trường không đẳng cấu, dù cả hai đều có bậc 2 trên $\mathbb{Q}$.
:::

::: exercise exr:fext-cbrt2-sqrt2 {level=2}
Chứng minh rằng $[\mathbb{Q}(\sqrt[3]{2}, \sqrt 2) : \mathbb{Q}] = 6$, và $\mathbb{Q}(\sqrt[3]{2}, \sqrt 2) = \mathbb{Q}(\sqrt[6]{2})$. Đa thức tối tiểu của $\sqrt[6]{2}$ là gì?
:::

::: exercise exr:fext-norm-cubic {level=2}
Cho $\theta = \sqrt[3]{2}$. Viết ma trận của phép nhân với $\beta = a + b\theta + c\theta^2$ trên cơ sở $1, \theta, \theta^2$, và chứng minh rằng
$$ N(\beta) = a^3 + 2b^3 + 4c^3 - 6abc , \qquad \operatorname{Tr}(\beta) = 3a . $$
Dùng công thức để kiểm tra rằng $N(1 + \theta) = 3$ và $N(1 + \theta + \theta^2) = 1$, và giải thích giá trị thứ hai bằng @eq:fext-cbrt-inverse và @prop:fext-norm-multiplicative.
:::

::: exercise exr:fext-norm-conjugates {level=2}
1. Chứng minh rằng $x^4 - 10x^2 + 1 = \prod (x - (\pm\sqrt 2 \pm \sqrt 3))$, tích lấy trên bốn cách chọn dấu.
2. Cho $L = K(\alpha)$ có bậc $n$ trên $K \subseteq \mathbb{C}$, và cho $\alpha_1, \dots, \alpha_n$ là các nghiệm phức của $m_\alpha$, tính cả bội. Chứng minh rằng $N(\alpha) = \alpha_1 \cdots \alpha_n$ và $\operatorname{Tr}(\alpha) = \alpha_1 + \dots + \alpha_n$.
3. Từ đó suy ra chuẩn của $1 + \sqrt 2 + \sqrt 3$ từ $\mathbb{Q}(\sqrt 2, \sqrt 3)$ xuống $\mathbb{Q}$ là tích của bốn số $1 \pm \sqrt 2 \pm \sqrt 3$, và nó bằng $-8$.
:::

::: exercise exr:fext-sqrt2-cbrt3-minpoly {level=2 compute=true}
Cho $\gamma = \sqrt 2 + \sqrt[3]{3}$. Viết các lũy thừa $\gamma^0, \dots, \gamma^6$ trong cơ sở $\sqrt 2^{\,i}\sqrt[3]{3}^{\,j}$ ($0 \le i \le 1$, $0 \le j \le 2$) của $\mathbb{Q}(\sqrt 2, \sqrt[3]{3})$, bằng tay hoặc bằng gói `examples/A5/numfield`. Giải để tìm quan hệ phụ thuộc tuyến tính, và kiểm tra rằng
$$ m_\gamma = x^6 - 6x^4 - 6x^3 + 12x^2 - 36x + 1 . $$
Sau đó tính $N(\gamma)$ và $\operatorname{Tr}(\gamma)$ từ $m_\gamma$, và kiểm tra chúng bằng `Norm` và `Trace`.
:::

::: exercise exr:fext-lean-tower {level=2 lean=true}
Trong Mathlib, một mở rộng $L/K$ là một cặp trường với một instance `Algebra K L`, và bậc $[L : K]$ là `Module.finrank K L`. Một tháp $F \subseteq K \subseteq L$ là ba instance như vậy cùng với `IsScalarTower F K L`, và công thức tháp là định lý `Module.finrank_mul_finrank`. Hãy hoàn thành chứng minh.

```lean
example (F K L : Type*) [Field F] [Field K] [Field L] [Algebra F K] [Algebra K L] [Algebra F L]
    [IsScalarTower F K L] (h1 : Module.finrank F K = 2) (h2 : Module.finrank K L = 3) :
    Module.finrank F L = 6 := by
  sorry
```

Phát biểu này ứng với ví dụ nào của chương?
:::

::: lean exr:fext-lean-tower
:::

::: exercise exr:fext-simple-structure-direct {level=3}
Chứng minh một phần của @thm:fext-simple-structure mà không dùng vành thương. Cho $\alpha$ đại số trên $K$ với đa thức tối tiểu $m$ bậc $n$, và cho $K[\alpha]$ là tập các $f(\alpha)$ với $f \in K[x]$.

1. Dùng phép chia cho $m$ để chứng minh rằng $1, \alpha, \dots, \alpha^{n-1}$ sinh ra $K[\alpha]$, và dùng tính tối tiểu của $m$ để chứng minh rằng chúng độc lập.
2. Dùng thuật toán Euclid mở rộng để chứng minh rằng mọi phần tử khác không của $K[\alpha]$ có một nghịch đảo trong $K[\alpha]$.
3. Từ đó suy ra $K[\alpha] = K(\alpha)$ và $[K(\alpha) : K] = n$.
:::

::: exercise exr:fext-sum-module {level=3}
Bài tập này cho một chứng minh thứ hai rằng tổng của các phần tử đại số là đại số, theo cách của Dedekind. Cho $\alpha$ và $\beta$ đại số trên $K$ với bậc $d$ và $e$, và cho $V$ là bao tuyến tính trên $K$ của $de$ tích $\alpha^i\beta^j$ với $0 \le i < d$ và $0 \le j < e$.

1. Chứng minh rằng $\alpha V \subseteq V$ và $\beta V \subseteq V$.
2. Từ đó suy ra phép nhân với $\gamma = \alpha + \beta$ là một ánh xạ tuyến tính của $V$, và đa thức đặc trưng $\chi$ của nó có bậc không quá $de$.
3. Dùng định lý Cayley-Hamilton và $1 \in V$ để chứng minh rằng $\chi(\gamma) = 0$.
4. Chạy lập luận này với $\alpha = \sqrt 2$ và $\beta = \sqrt 3$, và so sánh $\chi$ với @exr:fext-sqrt23-minpoly.
:::

::: exercise exr:fext-prime-degree {level=3}
Cho $L/K$ là một mở rộng có bậc nguyên tố $p$.

1. Chứng minh rằng các trường trung gian duy nhất là $K$ và $L$.
2. Chứng minh rằng $L = K(\alpha)$ với mọi $\alpha \in L \setminus K$.
3. Chứng minh rằng $x^3 - 2$ không có nghiệm trong bất kỳ trường $E \subseteq \mathbb{C}$ nào có bậc 2 trên $\mathbb{Q}$.
:::

::: exercise exr:fext-norm-tower {level=3}
Cho $K \subseteq E \subseteq L$ là các mở rộng hữu hạn, với $r = [L : E]$, và cho $\beta \in E$.

1. Lấy một cơ sở $e_1, \dots, e_s$ của $E$ trên $K$ và một cơ sở $\ell_1, \dots, \ell_r$ của $L$ trên $E$. Chứng minh rằng trên cơ sở gồm các tích $e_i\ell_j$, ma trận của phép nhân với $\beta$ trên $L$ là chéo khối, với $r$ bản sao của ma trận của $\beta$ trên $E$.
2. Từ đó suy ra $N_{L/K}(\beta) = N_{E/K}(\beta)^r$ và $\operatorname{Tr}_{L/K}(\beta) = r\operatorname{Tr}_{E/K}(\beta)$.
3. Kiểm tra ba giá trị của @pit:fext-norm-depends.
:::

::: exercise exr:fext-quadratic {level=3}
Cho $K$ là một trường với $1 + 1 \neq 0$, và cho $L/K$ là một mở rộng bậc 2.

1. Chứng minh rằng $L = K(\alpha)$ với một $\alpha$ nào đó thỏa $\alpha^2 = d \in K$, trong đó $d$ không là một bình phương trong $K$. (Gợi ý: hãy đưa $m_\beta$ về dạng bình phương đủ với một $\beta \notin K$ nào đó.)
2. Chứng minh rằng $K(\sqrt d) = K(\sqrt{d'})$, với các phần tử $d$ và $d'$ không là bình phương, khi và chỉ khi $d/d'$ là một bình phương trong $K$.
3. Trên $\mathbb{F}_2$, chứng minh rằng $\mathbb{F}_4 = \mathbb{F}_2(\alpha)$ với $\alpha^2 + \alpha + 1 = 0$ không có dạng $\mathbb{F}_2(\sqrt d)$.
:::

::: exercise exr:fext-kronecker {level=4 source=kronecker1887}
Kronecker tính toán với một nghiệm của một đa thức bất khả quy $m$ như với lớp của $x$ trong $K[x]/(m)$, và ông không bao giờ chọn nghiệm đó là số phức nào. Cho $L_0 = \mathbb{Q}[x]/(x^3 - 2)$, và cho $t$ là lớp của $x$.

1. Chứng minh rằng $t \mapsto \sqrt[3]{2}$, $t \mapsto \omega\sqrt[3]{2}$ và $t \mapsto \omega^2\sqrt[3]{2}$ xác định ba đồng cấu đơn ánh $L_0 \to \mathbb{C}$, và chúng là các đồng cấu duy nhất như vậy.
2. Từ đó suy ra ba trường $\mathbb{Q}(\omega^k\sqrt[3]{2})$ đẳng cấu với nhau, dù chỉ một trong số chúng nằm trong $\mathbb{R}$.
3. Chỉ dùng các bậc, chứng minh rằng $x^2 + x + 1$ không có nghiệm trong $L_0$. Cách của Kronecker để đi tới một trường trong đó $x^3 - 2$ có đủ mọi nghiệm là ghép thêm một nghiệm của $x^2 + x + 1$ vào $L_0$ theo cùng cách đó. Chứng minh rằng kết quả có bậc 6 trên $\mathbb{Q}$.
:::

::: exercise exr:fext-steinitz {level=4 source=steinitz1910}
Steinitz đã chứng minh rằng một mở rộng hữu hạn là đơn khi và chỉ khi nó chỉ có hữu hạn trường trung gian. Bài tập này chứng minh một chiều với một trường vô hạn $K$.

1. Cho $L = K(\alpha, \beta)$ có hữu hạn trường trung gian. Xét các trường $K(\alpha + c\beta)$ với $c \in K$. Chứng minh rằng hai giá trị khác nhau $c \neq c'$ cho cùng một trường, và từ đó suy ra $\beta$ và $\alpha$ nằm trong trường đó. Vậy $L = K(\alpha + c\beta)$.
2. Bằng quy nạp, suy ra $L = K(\theta)$ mỗi khi $L/K$ hữu hạn và có hữu hạn trường trung gian.
3. Tìm một $c \in \mathbb{Q}$ sao cho $\mathbb{Q}(\sqrt[3]{2}, \omega) = \mathbb{Q}(\sqrt[3]{2} + c\,\omega)$, và kiểm tra nó bằng `MinPoly`.
:::
