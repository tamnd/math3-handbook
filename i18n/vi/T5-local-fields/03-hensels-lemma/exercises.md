---
title: "Bài tập"
source: content/T5-local-fields/03-hensels-lemma/exercises.md
source_hash: "77fab421"
translator: agent
reviewed_by: ""
---

::: exercise exr:lhen-root-minus-one {level=1}
Hãy tìm bốn chữ số đầu của cả hai căn bậc hai của $-1$ trong $\mathbb{Q}_{13}$.
:::

::: exercise exr:lhen-cubes-seven {level=1}
Những số nào trong các số $2, 6, 7, 8$ là lập phương trong $\mathbb{Q}_7$?
:::

::: exercise exr:lhen-factor-three {level=1}
Hãy phân tích $x^3 - x + 6$ modulo $3$, và tìm các nhân tử được nâng lên $\mathbb{Z}_3[x]$ modulo $27$.
:::

::: exercise exr:lhen-no-simple-root {level=1}
Hãy tìm một đa thức bất khả quy $f(x) \in \mathbb{Q}[x]$ có hệ số cao nhất 1 và các hệ số trong $\mathbb{Z}$, có một nghiệm trong $\mathbb{Z}_2$ nhưng không có nghiệm đơn modulo $2$.
:::

::: exercise exr:lhen-artin-schreier {level=2}
Cho $a \in \mathbb{Z}_2$. Hãy chứng tỏ rằng $x^2 + x + a$ có một nghiệm trong $\mathbb{Q}_2$ khi và chỉ khi $a$ chẵn. Khi đó biệt thức nói gì về các bình phương trong số các phần tử khả nghịch của $\mathbb{Z}_2$?
:::

::: exercise exr:lhen-not-integral {level=2}
Cho $f(x) = x^n + a_{n - 1}x^{n - 1} + \dots + a_0$ bất khả quy trên $\mathbb{Q}_p$ với $a_0 \notin \mathbb{Z}_p$. Hãy chứng tỏ rằng $\lvert a_i \rvert < \lvert a_0 \rvert$ với $1 \leq i \leq n - 1$. Kết quả này mạnh hơn @cor:lhen-ends. Hãy cho một ví dụ bậc $3$ với $a_1, a_2 \notin \mathbb{Z}_p$.
:::

::: exercise exr:lhen-quartic-every-prime {level=2}
Hãy chứng tỏ rằng $x^4 + 1$ bất khả quy trên $\mathbb{Q}$, và nó là tích của hai đa thức bậc $2$ modulo mọi số nguyên tố. Hãy dùng kết quả sau: một trong các số $-1, 2, -2$ là bình phương modulo $p$.
:::

::: exercise exr:lhen-hyperbola {level=2}
Hãy tìm số nghiệm của $xy - p$ modulo $p^n$ với mọi $n \geq 1$. Với những nghiệm nào modulo $p$, cách đếm của @prop:lhen-smooth không đúng?
:::

::: exercise exr:lhen-roots-power-series {level=2}
Hãy tìm mọi căn của đơn vị trong $\mathbb{F}_q((t))$, với cấp bất kỳ.
:::

::: exercise exr:lhen-accuracy {level=2}
Cho $K$ là trường đầy đủ với $2 \neq 0$ trong $K$. Cho $u, a \in \mathcal{O}$ và $f(x) = x^2 - u$ với $f(a) \neq 0$ và $t = \lvert f(a) \rvert/\lvert f'(a) \rvert^2 < 1$.

1. Hãy chứng tỏ rằng dãy Newton của @prop:lhen-newton thỏa mãn $\lvert \xi - a_n \rvert = \lvert 2a \rvert\,t^{2^n}$ với mọi $n$. Vậy không thể cải thiện cận ở đó.
2. Bắt đầu từ $a = 3$, cần bao nhiêu bước để được $\sqrt2 \in \mathbb{Q}_7$ với $100$ chữ số đúng?
:::

::: exercise exr:lhen-selmer-small {level=2}
Hãy chứng tỏ rằng phương trình $3x^3 + 4y^3 + 5z^3 = 0$ của Selmer có một nghiệm khác $(0, 0, 0)$ trong $\mathbb{Q}_2$, $\mathbb{Q}_3$ và $\mathbb{Q}_5$. Hãy tìm các nghiệm có một tọa độ bằng $0$.
:::

::: exercise exr:lhen-selmer-large {level=3}
Hãy chứng tỏ rằng phương trình của @exr:lhen-selmer-small có một nghiệm khác $(0, 0, 0)$ trong $\mathbb{Q}_p$ với mỗi số nguyên tố $p > 5$. Trước hết hãy xét $p \equiv 2 \pmod 3$. Với $p \equiv 1 \pmod 3$, gọi $C_0$ là nhóm các lập phương trong $\mathbb{F}_p^\times$, gọi $C_1, C_2$ là các lớp kề khác của nó, và đếm các $v \in C_i$ với $v + 1 \in C_j$.
:::

::: exercise exr:lhen-factor-digits {level=3}
Cho $K$ là trường đầy đủ, và cho $f = gh$ và $f^* = g^*h^*$ là các tích của các đa thức có hệ số cao nhất 1 trong $\mathcal{O}[x]$. Giả sử $\bar g = \bar g^*$ và $\bar h = \bar h^*$ nguyên tố cùng nhau. Hãy chứng tỏ rằng
$$ \max(\lVert g - g^* \rVert, \lVert h - h^* \rVert) = \lVert f - f^* \rVert . $$
Vậy các chữ số của $f$ modulo $\pi^m$ xác định bao nhiêu chữ số của hai nhân tử, nếu nhóm giá trị rời rạc?
:::

::: exercise exr:lhen-liouville {level=3}
Cho $\xi = \sum_{n \geq 1} p^{n!} \in \mathbb{Z}_p$. Hãy chứng tỏ rằng $\xi$ không phải là nghiệm của bất kỳ $f(x) \in \mathbb{Z}[x]$ khác không nào. Hãy so sánh độ lớn thực và độ lớn $p$-adic của các số nguyên $f(s_N)$, trong đó $s_N$ là tổng riêng tới $N$.
:::

::: exercise exr:lhen-algebraic-series {level=3}
Gọi $A$ là vành gồm mọi chuỗi trong $\mathbb{Q}[[t]]$ đại số trên $\mathbb{Q}(t)$.

1. Hãy chứng tỏ rằng $A$ là một vành định giá rời rạc và là vành Hensel, với trường thặng dư $\mathbb{Q}$.
2. Hãy chứng tỏ rằng $\sqrt{1 + t}$ nằm trong $A$, còn $e(t) = \sum_n t^n/n!$ thì không.
3. Hãy suy ra rằng $A$ không đầy đủ. Hãy cho một chứng minh thứ hai của điều này bằng cách đếm.
:::

::: exercise exr:lhen-near-polynomials {level=3}
Cho $f(x) \in \mathbb{Q}_p[x]$ là đa thức bậc $n$ có hệ số cao nhất 1 và không có nghiệm bội trong một bao đóng đại số. Hãy chứng tỏ rằng có $\varepsilon > 0$ sao cho mỗi $g(x) \in \mathbb{Q}_p[x]$ bậc $n$ có hệ số cao nhất 1 với $\lVert f - g \rVert < \varepsilon$ có cùng số nghiệm trong $\mathbb{Q}_p$ với $f(x)$. Hãy dùng phương pháp Newton ở gần các nghiệm và tính compact ở xa các nghiệm. Hãy chứng tỏ rằng điều kiện về nghiệm bội là cần thiết.
:::

::: exercise exr:lhen-no-compactness {level=3}
Đặt $\mathcal{O} = \mathbb{Q}[[t]]$, và gọi $C_m$ là tập tất cả $a \in \mathcal{O}$ có hạng tử tự do là một số nguyên $n \geq m$.

1. Hãy chứng tỏ rằng $C_1 \supseteq C_2 \supseteq \cdots$ là các tập đóng khác rỗng có giao rỗng. Bước nào trong chứng minh của @prop:lhen-compactness không đúng với $\mathcal{O}$?
2. Cho $f(x) \in \mathcal{O}[x]$ là một đa thức khác không của một ẩn và không có nghiệm bội trong một bao đóng đại số. Giả sử nó có một nghiệm modulo $t^m$ với mỗi $m$. Hãy chứng tỏ rằng nó vẫn có một nghiệm trong $\mathcal{O}$.
:::

::: exercise exr:lhen-two-absolute-values {level=4 source=schmidt1933}
Cho $K$ là một trường với hai giá trị tuyệt đối phi Archimedes không tầm thường $\lvert x \rvert_1$ và $\lvert x \rvert_2$ có tính chất Hensel và không tương đương. Hãy chứng tỏ rằng $K$ đóng tách được. Hãy lấy một đa thức tách được bất khả quy $g(x)$ bậc $n \geq 2$ và một tích $h(x)$ của $n$ nhân tử khác nhau $x - c_i$. Hãy tìm một đa thức gần $g(x)$ theo giá trị tuyệt đối thứ nhất và gần $h(x)$ theo giá trị tuyệt đối thứ hai. Từ đó suy ra điều gì về các giá trị tuyệt đối mà đối với chúng $\mathbb{Q}_p$ đầy đủ?
:::

::: exercise exr:lhen-compute-degree-twelve {level=2 compute=true}
Hãy phân tích trên $\mathbb{Z}$ đa thức
$$ x^{12} + 2x^{10} + 3x^9 + x^8 + 15x^7 - x^6 + 9x^5 + 20x^4 + 16x^3 + 4x^2 + 5x + 30 . $$
Hãy dùng một số nguyên tố sao cho rút gọn không có nhân tử bội. Bạn tìm được bao nhiêu nhân tử modulo $p$, bạn cần bao nhiêu chữ số theo @lem:lhen-coefficient-bound, và bạn kiểm tra bao nhiêu tích?
:::

::: exercise exr:lhen-lean-simple-root {level=2 lean=true}
Trong Lean với Mathlib, cho `f : Polynomial ℤ_[p]` và `a : ℤ_[p]` với `‖f.eval a‖ < 1` và `‖f.derivative.eval a‖ = 1`. Hãy chứng minh rằng có một `z : ℤ_[p]` với `f.eval z = 0` và `‖z - a‖ < 1`. Hãy dùng `hensels_lemma`.
:::

::: lean exr:lhen-lean-simple-root
:::

## Thảo luận

- Hãy dùng một ví dụ để giải thích vì sao một nghiệm modulo $8$ có thể không có giá trị gì, và bạn kiểm tra điều gì trước khi tin vào nó.
- Trên $\mathbb{R}$, dãy Newton có thể đi ra xa nghiệm. Tính chất nào của giá trị tuyệt đối không cho phép điều này trên $\mathbb{Z}_p$?
- Một người bạn nói rằng tính đầy đủ và bổ đề Hensel là cùng một điều. Bạn trả lời thế nào?
- Dự án: hãy viết một chương trình tìm các nghiệm của một đa thức modulo $2, 4, 8, \dots$ và vẽ cây của các lớp. Hãy thử với $x^2 - 17$, $x^2 - 5$ và đa thức bậc ba của @sec:lhen-opening. Làm thế nào để thấy các nghiệm trong cây?
