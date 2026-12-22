---
title: Đạo hàm phức
source: content/N5-complex-analysis/01-holomorphic/05-hol-complex-derivative.md
source_hash: "84ca8531"
translator: agent
reviewed_by: ""
---

N1 định nghĩa [[derivative|đạo hàm]] của một hàm thực là giới hạn của các tỉ sai phân (@def:derivative). Cùng định nghĩa đó có nghĩa cho một hàm phức, vì ta chia được cho một số gia phức. Định nghĩa trông như cũ, nhưng giới hạn giờ được lấy khi $h \to 0$ trong mặt phẳng, từ mọi hướng cùng lúc. Điều này làm cho đạo hàm phức là một điều kiện mạnh hơn nhiều so với đạo hàm thực.

## Định nghĩa

::: definition def:hol-complex-differentiable (Đạo hàm phức)
Cho $U \subseteq \mathbb{C}$ mở, $f \colon U \to \mathbb{C}$ và $a \in U$. Hàm $f$ **khả vi phức** tại $a$ khi giới hạn
$$ f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h} $$ {#eq:hol-difference-quotient}
tồn tại, trong đó $h$ chạy qua các số phức $h \neq 0$ thỏa $a + h \in U$. Số $f'(a)$ là **đạo hàm phức** của $f$ tại $a$.
:::

::: lean def:hol-complex-differentiable
:::

Như trong N1, định nghĩa có thể viết ở một dạng không có phép chia.

::: proposition prop:hol-linear-approximation (Tính khả vi qua một xấp xỉ tuyến tính)
Hàm $f$ khả vi phức tại $a$ với $f'(a) = c$ khi và chỉ khi
$$ f(a + h) = f(a) + c h + r(h) h, \qquad \text{trong đó } r(h) \to 0 \text{ khi } h \to 0 , $$ {#eq:hol-linear-approximation}
với $r(0) = 0$. Khi đó $f$ liên tục tại $a$.
:::

::: proof
Nếu có giới hạn, đặt $r(h) = (f(a + h) - f(a))/h - c$ với $h \neq 0$. Ngược lại, @eq:hol-linear-approximation cho $(f(a + h) - f(a))/h = c + r(h) \to c$. Khi đó $f(a + h) - f(a) = (c + r(h)) h \to 0$.
:::

::: lean prop:hol-linear-approximation
:::

Vậy gần $a$, hàm $f$ gần với ánh xạ $z \mapsto f(a) + c(z - a)$. Theo @sec:hol-polar, khi $c \neq 0$ ánh xạ này quay một góc bằng một acgumen của $c$ và co giãn với hệ số $|c|$. Đạo hàm phức đòi hỏi $f$ trông giống một phép quay và một phép co giãn gần $a$, và đó là nguồn gốc sức mạnh của nó.

## Các quy tắc

::: proposition prop:hol-rules (Các quy tắc lấy đạo hàm phức)
Cho $f$ và $g$ khả vi phức tại $a$. Khi đó $f + g$, $fg$ và, khi $g(a) \neq 0$, $f/g$ khả vi phức tại $a$, với
$$ (f + g)' = f' + g', \qquad (fg)' = f'g + fg', \qquad \Big(\frac fg\Big)' = \frac{f'g - fg'}{g^2} . $$
Nếu $f$ khả vi phức tại $a$ và $g$ khả vi phức tại $f(a)$, thì $g \circ f$ khả vi phức tại $a$ với $(g \circ f)'(a) = g'(f(a)) f'(a)$.
:::

::: proof
Các chứng minh của N1 cho tổng, tích và thương (@thm:derivative-rules) và cho quy tắc dây chuyền (@thm:chain-rule) chỉ dùng các phép toán của trường, tính liên tục của $f$ và $g$ tại $a$, và các quy tắc về giới hạn. Mọi điều đó đều đúng cho số phức, nên các chứng minh chuyển sang nguyên văn. Với quy tắc dây chuyền, dạng @eq:hol-linear-approximation tránh được phép chia cho $f(a + h) - f(a)$, số này có thể bằng $0$.
:::

::: lean prop:hol-rules
:::

Các hàm hằng có đạo hàm $0$, và $z' = 1$. Vậy quy tắc tích và quy nạp cho $(z^n)' = n z^{n - 1}$ với $n \ge 1$, và mỗi đa thức $p(z) = \sum_{k=0}^{n} c_k z^k$ với hệ số phức khả vi phức tại mọi điểm, với $p'(z) = \sum_{k=1}^{n} k c_k z^{k - 1}$. Một hàm hữu tỉ $p/q$ khả vi phức tại mỗi điểm mà $q \neq 0$. Chẳng hạn $(1/z)' = -1/z^2$ với $z \neq 0$.

## Một hàm không có đạo hàm phức

Hàm $z \mapsto \bar z$ trơn nhất mà một hàm hai biến thực có thể trơn: nó là ánh xạ tuyến tính $(x, y) \mapsto (x, -y)$. Nhưng nó không có đạo hàm phức.

::: proposition prop:hol-conjugate-nowhere (Phép liên hợp không có đạo hàm phức)
Hàm $f(z) = \bar z$ không khả vi phức tại bất kỳ điểm nào.
:::

::: proof
Tỉ sai phân là $(\overline{a + h} - \bar a)/h = \bar h / h$. Với $h$ thực nó bằng $1$, và với $h$ thuần ảo nó bằng $-1$. Vậy nó không có giới hạn khi $h \to 0$.
:::

::: lean prop:hol-conjugate-nowhere
:::

Cùng phép thử đó cho thấy $\operatorname{Re} z$, $\operatorname{Im} z$ và $|z|$ không có đạo hàm phức ở đâu cả: theo hướng thực và hướng ảo, các tỉ sai phân có các giới hạn khác nhau. Lý do mang tính hình học. @fig:hol-conjugate cho thấy một hình vuông nhỏ và ảnh của nó qua $z \mapsto \bar z$. Ảnh là một hình vuông bị phản xạ, và các đỉnh của nó chạy theo chiều ngược lại. Một ánh xạ $z \mapsto cz$ quay và co giãn, và nó không bao giờ phản xạ.

::: figure fig:hol-conjugate {fig=n5-hol-conjugate width=0.35}
Một hình vuông phía trên trục thực với các đỉnh $1$ đến $4$ theo thứ tự ngược chiều kim đồng hồ, và ảnh của nó qua $z \mapsto \bar z$. Các đỉnh của ảnh chạy theo chiều kim đồng hồ. Diện tích có dấu của hai hình vuông là $0.36$ và $-0.36$.
:::

::: pitfall
Giới hạn @eq:hol-difference-quotient phải tồn tại theo mọi cách tiến tới, không chỉ dọc các đường thẳng. Hàm $f(z) = z^5 / |z|^4$ với $z \neq 0$ và $f(0) = 0$ có $f(tv)/(tv) = v^4/|v|^4$ với $t \neq 0$ thực và $|v| = 1$. Giới hạn dọc đường thẳng qua $v$ tồn tại, nhưng nó phụ thuộc vào $v$: nó bằng $1$ với $v = 1$ và bằng $-1$ với $v = (1 + i)/\sqrt2$, vì khi đó $v^2 = i$. Vậy $f$ không khả vi phức tại $0$.
:::

::: check chk:hol-complex-derivative
1. Tính đạo hàm phức của $(z^2 + 1)^3$ và của $z/(z - i)$.
2. Chứng tỏ từ định nghĩa rằng $f(z) = z \bar z$ khả vi phức tại $0$.
3. Tại những điểm nào thì $\operatorname{Re} z$ khả vi phức?
:::
