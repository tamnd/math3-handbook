---
title: "Bài tập"
source: content/T5-local-fields/01-absolute-values/exercises.md
source_hash: "0f43bab4"
translator: agent
reviewed_by: ""
---

::: exercise exr:labs-orders {level=1}
Hãy tìm mọi cấp của $\frac{t^3 + 1}{t^2 + t}$ trên $\mathbb{Q}$, trên $\mathbb{F}_2$ và trên $\mathbb{F}_3$. Hãy kiểm tra công thức tích trong mỗi trường hợp.
:::

::: exercise exr:labs-sizes {level=1}
Hãy viết ra các độ lớn của $\frac{12}{35}$ tại mọi chỗ của $\mathbb{Q}$. Sau đó hãy tìm mọi số hữu tỉ có cùng các độ lớn với $\frac{12}{35}$ tại $\infty$ và tại mọi số nguyên tố trừ $5$.
:::

::: exercise exr:labs-triples {level=1}
Trong các bộ ba sau, những bộ nào là ba cạnh của một tam giác trong $\mathbb{Q}_5$? Hãy cho ba điểm nếu có.

1. $1$, $\frac15$, $\frac15$;
2. $5$, $5$, $\frac{1}{25}$;
3. $\frac12$, $\frac12$, $\frac12$.
:::

::: exercise exr:labs-gauss-three {level=1}
Hãy tính chuẩn Gauss của $9x^2 + 3x + 1$ trên $\mathbb{Q}_3$ với $r = 1$, $3$ và $9$. Bạn thấy gì tại $r = 3$? Một nghiệm có thể có độ lớn nào?
:::

::: exercise exr:labs-restriction {level=2}
Cho $\lvert x \rvert$ là một giá trị tuyệt đối phi Archimedes trên $\mathbb{C}$. Hãy chứng tỏ rằng hạn chế của nó lên $\mathbb{Q}$ là tầm thường hoặc là một lũy thừa của $\lvert x \rvert_p$ với một số nguyên tố $p$. Trong mỗi trường hợp, đặc số của trường thặng dư của $\mathbb{C}$ là bao nhiêu?
:::

::: exercise exr:labs-no-boundary {level=2}
Xét $\mathbb{Q}$ với giá trị tuyệt đối $5$-adic. Hãy chứng tỏ rằng mọi đĩa có biên rỗng. Đường tròn $\{x \in \mathbb{Q} : \lvert x \rvert_5 = 1\}$ có mở không? Nó có đóng không? Nó có phải là một đĩa không?
:::

::: exercise exr:labs-algebraic-trivial {level=2}
Cho $k$ là một trường. Hãy chứng tỏ rằng mọi giá trị tuyệt đối trên $k(t)$ mà tầm thường trên $k(t^2)$ đều tầm thường. Sau đó hãy chứng tỏ khẳng định tổng quát: nếu $L/K$ là một mở rộng đại số thì mọi giá trị tuyệt đối trên $L$ mà tầm thường trên $K$ đều tầm thường.
:::

::: exercise exr:labs-switch {level=2}
Cho $K$ là một trường có giá trị tuyệt đối và $x \in K$.

1. Hãy tìm giới hạn của $\frac{1}{1 + x^n}$ khi $n \to \infty$ nếu $\lvert x \rvert < 1$ và nếu $\lvert x \rvert > 1$.
2. Cho $K$ là phi Archimedes và $0 < \lvert x \rvert < 1$. Hãy tìm khoảng cách chính xác từ $\frac{1}{1 + x^n}$ tới giới hạn của nó.
3. Lấy $K = \mathbb{Q}$ với $\lvert x \rvert_5$, và $x = 2$. Hãy chứng tỏ rằng $\frac{1}{1 + 2^n}$ không có giới hạn.
:::

::: exercise exr:labs-by-hand {level=2}
Hãy tìm bằng tay một số hữu tỉ $x$ với $x \equiv 3 \pmod 4$ và $x \equiv 1 \pmod 5$ theo nghĩa $\lvert x - 3 \rvert_2 \leq \frac14$ và $\lvert x - 1 \rvert_5 \leq \frac15$, và với $\lvert x - \sqrt 2 \rvert_\infty < 0.05$.
:::

::: exercise exr:labs-no-pole {level=2}
Cho $f \in k(t)$ không có cực điểm, tức là $\operatorname{ord}_P(f) \geq 0$ với mọi đa thức bất khả quy $P$ có hệ số cao nhất 1 và $\operatorname{ord}_\infty(f) \geq 0$, hoặc $f = 0$. Hãy chứng tỏ rằng $f \in k$. Những số hữu tỉ nào có $\lvert x \rvert_v \leq 1$ tại mọi chỗ $v$ của $\mathbb{Q}$?
:::

::: exercise exr:labs-all-values {level=3}
Hãy xây dựng một trường với một giá trị tuyệt đối phi Archimedes có nhóm giá trị gồm mọi số thực dương. Gợi ý: dùng các tổng của các lũy thừa $t^\gamma$ với các số mũ thực $\gamma \geq 0$.
:::

::: exercise exr:labs-free-radius {level=3}
Cho $K$ là một trường có giá trị tuyệt đối phi Archimedes với trường thặng dư $k$, và cho $r > 0$. Giả sử không có lũy thừa $r^n$ nào với $n \geq 1$ là độ lớn của một phần tử của $K^\times$. Hãy chứng tỏ rằng $K(x)$ với chuẩn Gauss ứng với $r$ có trường thặng dư $k$. Hãy so sánh với phần 3 của @thm:labs-gauss-norm.
:::

::: exercise exr:labs-exponents {level=3}
1. Ta dùng $\lvert p \rvert_p = \frac1p$ và giá trị tuyệt đối thông thường tại $\infty$. Với mỗi chỗ $v$ của $\mathbb{Q}$, cho $s_v$ là một số thực, sao cho $\prod_v \lvert x \rvert_v^{s_v} = 1$ với mọi $x \in \mathbb{Q}^\times$. Hãy chứng tỏ rằng mọi $s_v$ bằng nhau.
2. Cho $K$ là một trường bất kỳ, $S$ là một tập hữu hạn khác rỗng các chỗ của $K$, và $s_v \neq 0$ là một số thực với mỗi $v \in S$. Hãy chứng tỏ rằng có $x \in K^\times$ với $\prod_{v \in S} \lvert x \rvert_v^{s_v} \neq 1$.
:::

::: exercise exr:labs-sqrt-two {level=3}
Hãy tìm mọi giá trị tuyệt đối Archimedes trên $\mathbb{Q}(\sqrt 2)$. Có bao nhiêu chỗ Archimedes? Sau đó hãy tìm $a, b \in \mathbb{Q}$ sao cho $a + b\sqrt 2$ cách $1$ không quá $0.01$ tại một trong các chỗ này và cách $0$ không quá $0.01$ tại chỗ kia.
:::

::: exercise exr:labs-s-units {level=3}
Cho $S$ là một tập hữu hạn các chỗ của $k(t)$ tầm thường trên $k$. Gọi $U_S$ là nhóm gồm mọi $f \in k(t)^\times$ với $\lvert f \rvert_v = 1$ với mọi chỗ $v \notin S$ thuộc loại này. Hãy chứng tỏ rằng $U_S/k^\times$ là một nhóm abel tự do hữu hạn sinh, và tìm hạng của nó khi $S \neq \emptyset$.
:::

::: exercise exr:labs-rank-two {level=4 source=krull1932}
Với $f \in \mathbb{Q}(x, y)^\times$, gọi $a = \operatorname{ord}_x(f)$ là cấp tại đa thức $x$ của $\mathbb{Q}(y)[x]$. Khi đó $x^{-a}f$ có một giá trị $f_0 \in \mathbb{Q}(y)^\times$ tại $x = 0$. Đặt $b = \operatorname{ord}_y(f_0)$ và $w(f) = (a, b) \in \mathbb{Z}^2$. Ta sắp thứ tự $\mathbb{Z}^2$ giống như các từ trong một cuốn từ điển: $(a, b) > (0, 0)$ khi $a > 0$, hoặc $a = 0$ và $b > 0$.

1. Hãy chứng tỏ rằng $w$ là một định giá. Gọi $V$ là vành định giá của nó.
2. Hãy chứng tỏ rằng $V$ có đúng hai iđêan nguyên tố khác không. Người ta nói rằng $V$ có hạng $2$.
3. Hãy chứng tỏ rằng $V$ không phải là vành định giá của một giá trị tuyệt đối trên $\mathbb{Q}(x, y)$.

Krull đưa ra các định giá với giá trị trong các nhóm có thứ tự [@krull1932].
:::

::: exercise exr:labs-five-places {level=2 compute=true}
Hãy tính một số hữu tỉ $x$ với $\lvert x - 1 \rvert_2 \leq 2^{-10}$, $\lvert x - \frac13 \rvert_3 \leq 3^{-5}$, $\lvert x - 2 \rvert_5 \leq 5^{-4}$, $\lvert x \rvert_7 \leq 7^{-3}$ và $\lvert x - 1.41421356 \rvert_\infty \leq 10^{-6}$. Hãy kiểm tra mỗi điều kiện bằng một phép tính thứ hai.
:::

::: exercise exr:labs-lean {level=2 lean=true}
Trong Mathlib, lớp `IsUltrametricDist X` nói rằng không gian mêtric `X` thỏa mãn bất đẳng thức tam giác mạnh `dist_triangle_max x y z`. Hãy chứng minh quy tắc cho tam giác: nếu hai cạnh khác nhau thì cạnh thứ ba bằng cạnh lớn hơn trong hai cạnh đó. Không dùng bổ đề `dist_eq_max_of_dist_ne_dist`, vì đó chính là khẳng định này.

```lean
import Mathlib.Topology.MetricSpace.Ultra.Basic

example {X : Type*} [PseudoMetricSpace X] [IsUltrametricDist X] (x y z : X)
    (h : dist x y ≠ dist y z) :
    dist x z = max (dist x y) (dist y z) := by
  sorry
```
:::

::: lean exr:labs-lean
:::

## Thảo luận

- Cây của @fig:labs-tree là như nhau với $\mathbb{Q}_3$ và $\mathbb{F}_3((t))$. Cây trả lời được những câu hỏi nào về hai trường, và không trả lời được những câu hỏi nào?
- Công thức tích làm cho $\infty$ thành một chỗ như các số nguyên tố. Trong những khẳng định nào của chương này, chỗ $\infty$ của $\mathbb{Q}$ vẫn cần một chứng minh riêng?
- Dạy lại: hãy dùng cây của @fig:labs-tree để giải thích cho một người bạn vì sao mọi tam giác trong $\mathbb{Q}_3$ có hai cạnh bằng nhau.
- Một dự án nhỏ: hãy vẽ cây của $\mathbb{Z}_5$ xuống tới bán kính $\frac1{25}$. Hãy đánh dấu các đường đi của $\frac12$, $\frac13$ và $\frac23$, và đọc các khoảng cách giữa chúng từ hình vẽ.
