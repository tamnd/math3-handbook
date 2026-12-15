---
title: Bài tập
source: content/N1-calculus/01-real-numbers/exercises.md
source_hash: "7b16580c"
translator: agent
reviewed_by: ""
---

::: exercise exr:reals-abs-inequalities {level=1}
Viết tập các số thực $x$ thỏa mỗi bất đẳng thức dưới dạng một khoảng hoặc hợp của các khoảng.

1. $\lvert x + 1 \rvert < 3$.
2. $\lvert 3x - 2 \rvert \ge 4$.
3. $\lvert x \rvert < \lvert x - 4 \rvert$.
4. $\lvert x - 1 \rvert + \lvert x + 2 \rvert \le 5$.
:::

::: exercise exr:reals-sup-inf-sets {level=1}
Tìm cận trên đúng và cận dưới đúng của mỗi tập, nếu chúng tồn tại, và cho biết chúng có phải là phần tử lớn nhất hay phần tử nhỏ nhất không.

1. $\{ 1/n : n = 1, 2, 3, \dots \}$.
2. $\{ (n - 1)/(n + 1) : n = 1, 2, 3, \dots \}$.
3. $\{ x \in \mathbb{R} : x^2 < 3x \}$.
4. $\{ (-1)^n (1 - 1/n) : n = 1, 2, 3, \dots \}$.
5. $\{ x \in \mathbb{Q} : x^3 < 8 \}$.
:::

::: exercise exr:reals-order-axioms {level=1}
Chứng minh mỗi mệnh đề từ các tiên đề của @def:reals-ordered-field và các quy tắc của @prop:reals-order-rules. Nêu tên quy tắc bạn dùng ở mỗi bước.

1. Nếu $0 < x < 1$ thì $0 < x^2 < x$.
2. Nếu $x < y$ thì $x < (x + y)/2 < y$.
3. Nếu $x \ge 0$, $y \ge 0$ và $x^2 < y^2$ thì $x < y$.
:::

::: exercise exr:reals-floor {level=1}
1. Tính $\lfloor 3.99 \rfloor$, $\lfloor -3.01 \rfloor$, $\lfloor 100/7 \rfloor$ và $\lfloor -100/7 \rfloor$.
2. Chứng minh rằng $\lfloor x + n \rfloor = \lfloor x \rfloor + n$ với mỗi số thực $x$ và mỗi số nguyên $n$.
3. Tìm các số thực $x$ và $y$ với $\lfloor x + y \rfloor \neq \lfloor x \rfloor + \lfloor y \rfloor$.
:::

::: exercise exr:reals-sup-sum {level=2}
Với các tập số thực khác rỗng $A$ và $B$, đặt $A + B = \{ a + b : a \in A, b \in B \}$. Chứng minh rằng nếu $A$ và $B$ bị chặn trên thì $\sup (A + B) = \sup A + \sup B$.
:::

::: exercise exr:reals-irrationals-dense {level=2}
Chứng minh rằng các số vô tỉ trù mật trong $\mathbb{R}$: với mọi số thực $x < y$ có một số vô tỉ $z$ với $x < z < y$. Dùng @thm:reals-rationals-dense cho các số $x/\sqrt{2}$ và $y/\sqrt{2}$.
:::

::: exercise exr:reals-reverse-triangle {level=2}
Chứng minh rằng $\bigl\lvert \lvert x \rvert - \lvert y \rvert \bigr\rvert \le \lvert x - y \rvert$ với mọi số thực $x$ và $y$. Cho một ví dụ trong đó bất đẳng thức là ngặt, và nói bằng lời khi nào dấu bằng xảy ra.
:::

::: exercise exr:reals-sup-scaled {level=2}
Cho $A$ là một tập số thực khác rỗng bị chặn và $c$ là một số thực. Đặt $cA = \{ ca : a \in A \}$. Chứng minh rằng $\sup (cA) = c \sup A$ khi $c > 0$, và $\sup (cA) = c \inf A$ khi $c < 0$.
:::

::: exercise exr:reals-epsilon-room {level=2}
1. Cho $x$ và $y$ là các số thực, và giả sử $x \le y + \varepsilon$ với mọi $\varepsilon > 0$. Chứng minh rằng $x \le y$.
2. Suy ra rằng nếu $\lvert x - y \rvert < \varepsilon$ với mọi $\varepsilon > 0$ thì $x = y$.
3. Mệnh đề thứ nhất có đúng trong $\mathbb{Q}$ không, với $x$, $y$ và $\varepsilon$ hữu tỉ?
:::

::: exercise exr:reals-complex-not-ordered {level=2}
Chứng minh rằng trường $\mathbb{C}$ các số phức không có thứ tự nào thỏa các quy tắc O1 đến O4. Dùng phần 3 của @prop:reals-order-rules cho số $i$.
:::

::: exercise exr:reals-interval-uncountable {level=2}
Cho $a < b$. Chứng minh rằng các khoảng $[a, b]$ và $(a, b)$ không đếm được. Dùng ánh xạ $t \mapsto a + (b - a)t$ và @thm:reals-uncountable.
:::

::: exercise exr:reals-sqrt-digits {level=2 compute=true}
1. Dùng hàm Go `SqrtBisect` của @sec:real-roots, hoặc một chương trình của riêng bạn với các số hữu tỉ chính xác, để tính $\sqrt{2}$ đến 30 chữ số thập phân. Theo cận $(b - a)/2^k$, bạn cần bao nhiêu bước bắt đầu từ $[1, 2]$?
2. Đổi phép thử $m^2 < x$ thành $m^3 < x$ và tính căn bậc ba của 2 đến 20 chữ số.
3. In ra số chữ số của mẫu số của đầu mút trái sau 10, 50 và 100 bước. Nó tăng như thế nào?
:::

::: exercise exr:reals-bisection-proof {level=3}
Cho $x > 0$, và cho $[a_k, b_k]$ là các khoảng của @alg:reals-bisection-sqrt, bắt đầu từ $a_0 = 0$ và $b_0 = 1 + x$. Gọi $y$ là điểm chung mà @prop:reals-nested-intervals cho. Chứng minh rằng $y^2 = x$, không dùng @thm:reals-nth-root. Trước hết hãy chặn $b_k^2 - a_k^2$.
:::

::: exercise exr:reals-nested-implies-complete {level=3}
Cho $F$ là một trường sắp thứ tự có tính chất Archimedes: với mỗi $x \in F$ có một số tự nhiên $n$ với $n > x$. Giả sử trong $F$ mọi dãy khoảng đóng bị chặn lồng nhau đều có một điểm chung. Chứng minh rằng $F$ đầy đủ. Bắt đầu từ một tập khác rỗng $A$ bị chặn trên, và chia đôi một khoảng $[a, b]$ trong đó $a$ không phải là cận trên của $A$ còn $b$ là một cận trên.
:::

::: exercise exr:reals-rational-functions {level=3}
Cho $F$ là trường các phân thức $p(t)/q(t)$ của các đa thức thực, với $q \neq 0$. Gọi $p/q$ là dương khi hệ số cao nhất của $p$ và của $q$ cùng dấu, và đặt $f < g$ khi $g - f$ dương.

1. Chứng minh rằng định nghĩa này đúng đắn: dấu không thay đổi khi bạn thay $p/q$ bằng $(rp)/(rq)$.
2. Chứng minh rằng thứ tự này thỏa O1 đến O4.
3. Chứng minh rằng $t > n$ với mọi số tự nhiên $n$, và $\{1, 2, 3, \dots\}$ không có cận trên nhỏ nhất trong $F$.
:::

::: exercise exr:reals-diagonal {level=3}
Hãy chứng minh @thm:reals-uncountable lần thứ hai bằng chữ số thập phân. Từ một danh sách $x_1, x_2, \dots$ các số trong $[0, 1)$, định nghĩa $y = 0.d_1 d_2 d_3 \dots$ với $d_n = 5$ nếu chữ số thập phân thứ $n$ của $x_n$ khác 5, và $d_n = 4$ nếu nó bằng 5. Chứng minh rằng $y$ không có trong danh sách. Chứng minh dùng điều kiện $y$ không có chữ số 0 hay 9 ở đâu?
:::

::: exercise exr:reals-unique-outline {level=3}
Cho $F$ và $G$ là các trường sắp thứ tự và $\phi : F \to G$ là một ánh xạ với $\phi(x + y) = \phi(x) + \phi(y)$, $\phi(xy) = \phi(x)\phi(y)$ và $\phi(1) = 1$.

1. Chứng minh rằng $\phi(0) = 0$, $\phi(-x) = -\phi(x)$, và $\phi(x^{-1}) = \phi(x)^{-1}$ với $x \neq 0$.
2. Chứng minh rằng $\phi(m/n) = m/n$ với mọi số nguyên $m$ và $n \ge 1$, trong đó $m/n$ bên trái là phần tử của $F$ còn $m/n$ bên phải là phần tử của $G$.
3. Giả sử $F = G = \mathbb{R}$. Chứng minh rằng $\phi$ bảo toàn thứ tự, dùng sự kiện $x \ge 0$ khi và chỉ khi $x$ là một bình phương, rồi chứng minh $\phi(x) = x$ với mọi $x$.
:::

::: exercise exr:reals-dedekind {level=4 source=rudin1976}
Thực hiện cách dựng $\mathbb{R}$ bằng lát cắt Dedekind của @sec:constructions-of-r. Định nghĩa thứ tự, tổng và tích của các lát cắt. Chứng minh rằng các lát cắt lập thành một trường sắp thứ tự thỏa tiên đề đầy đủ, và ánh xạ $r \mapsto r^*$ bảo toàn tổng, tích và thứ tự. Phụ lục của Rudin cho chương đầu tiên của ông là một tài liệu hướng dẫn [@rudin1976, Chapter 1, appendix].
:::

## Cùng trao đổi

- Thảo luận với một người bạn vì sao tiên đề đầy đủ nói về tập hợp chứ không nói về các số. Mệnh đề nào về một số riêng lẻ có thể thay thế nó, nếu có?
- Giải thích cho một người bạn vì sao $0.999\dots = 1$, bằng các khoảng lồng nhau và không dùng phép tính trên số thập phân vô hạn.
- Thảo luận xem máy tính có thể lưu trữ một số thực hay không. `SqrtBisect` lưu trữ cái gì, và nó cho bạn biết gì về $\sqrt{2}$?
- Dạy cho ai đó chứng minh rằng giữa hai số thực bất kỳ có một số hữu tỉ. Để họ vẽ lưới bước $1/n$ với $x = 0.3$ và $y = 0.35$.
- Một dự án nhỏ: đọc bài viết của Dedekind về tính liên tục [@dedekind1872]. Gần cuối bài, ông nói rằng trước khi có lát cắt, chưa ai chứng minh được $\sqrt{2} \cdot \sqrt{3} = \sqrt{6}$. Viết nửa trang về điều mà ông thấy còn thiếu, và chứng minh đẳng thức này bằng @thm:reals-nth-root.
