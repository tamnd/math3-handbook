---
title: "Bài tập"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/exercises.md
source_hash: "1312f036"
translator: agent
reviewed_by: ""
---

Các chuẩn là chuẩn Euclid nếu không nói gì khác, và $n, N \ge 1$.

::: exercise exr:lipf-constants {level=1}
Tìm $\operatorname{Lip}(f)$ với $f(x) = \sin x$ trên $\mathbb{R}$, với $f(x) = |x|^2$ trên hình cầu đơn vị đóng của $\mathbb{R}^n$, và với $f(x) = \max(x_1, \dots, x_n)$ trên $\mathbb{R}^n$.
:::

::: exercise exr:lipf-opening-constant {level=1}
Cho $g$ là hàm của @ex:lipf-slopes. Với $u = \sin^2 \theta$, chứng minh $|\nabla g|^2 = 1 - 6u + 13u^2 - 8u^3$ ở ngoài điểm $0$. Tìm $\operatorname{Lip}(g)$.
:::

::: exercise exr:lipf-tent {level=1}
Cho $l > 0$ và cho $f = 0$ trên $A = \{0, l\} \subset \mathbb{R}$. Tìm $F^+$ và $F^-$ với $L = 1$, và tìm giá trị lớn nhất của $\int_0^l F(x) \, dx$ trong số các mở rộng $F$ có hằng số $1$.
:::

::: exercise exr:lipf-square {level=1}
Cho $Q = [-1, 1]^2$. Khoảng cách đến $F$ không khả vi ở đâu khi $F = Q$, và ở đâu khi $F = \partial Q$?
:::

::: exercise exr:lipf-chain {level=2}
Cho $u \colon \mathbb{R}^n \to \mathbb{R}$ và $h \colon \mathbb{R} \to \mathbb{R}$ Lipschitz.

1. Cho $Z \subset \mathbb{R}$ có độ đo $0$. Chứng minh rằng $Du(x) = 0$ tại hầu hết mọi điểm $x$ của $u^{-1}(Z)$. Hãy bắt đầu với $n = 1$ và @thm:cvar-lipschitz-null.
2. Chứng minh $D(h \circ u)(x) = h'(u(x)) \, Du(x)$ tại hầu hết mọi $x$. Vế phải bằng $0$ ở nơi $Du(x) = 0$, kể cả khi $h'(u(x))$ không tồn tại.
:::

::: exercise exr:lipf-limits {level=2}
Cho các ánh xạ $f_j \colon \mathbb{R}^n \to \mathbb{R}^N$ có hằng số $L$, và cho $f_j(x) \to f(x)$ với mọi $x$. Chứng minh rằng $f$ có hằng số $L$ và sự hội tụ là đều trên các tập compact. Có nhất thiết $Df_j$ hội tụ tới $Df$ hầu khắp nơi không?
:::

::: exercise exr:lipf-modulus {level=2}
Cho $\omega \colon [0, \infty) \to [0, \infty)$ không giảm, với $\omega(0) = 0$ và $\omega(s + t) \le \omega(s) + \omega(t)$. Cho $A \ne \varnothing$ là một tập con của một không gian mêtric $X$, và cho $|f(a) - f(b)| \le \omega(d(a, b))$ với $a, b \in A$. Hãy mở rộng $f$ lên $X$ với cùng bất đẳng thức đó. Dùng $\omega(t) = t^2$ và $X = \mathbb{R}$, chứng minh rằng không thể bỏ điều kiện về $\omega(s + t)$.
:::

::: exercise exr:lipf-maxnorm {level=2}
Trang bị chuẩn cực đại cho mặt phẳng của các điểm $x$. Cho $A$ gồm $(-1, 1)$, $(1, -1)$ và $(1, 1)$, và cho $f$ đưa $A$ lên các đỉnh của một tam giác đều cạnh $2$ trong mặt phẳng Euclid. Chứng minh rằng $f$ có hằng số $1$, nhưng không có mở rộng nào lên $A \cup \{0\}$ có hằng số $1$. Hằng số nhỏ nhất có thể là bao nhiêu?
:::

::: exercise exr:lipf-level {level=2}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}^N$ Lipschitz và $c \in \mathbb{R}^N$. Chứng minh $Df = 0$ tại hầu hết mọi điểm của $\{f = c\}$. Từ đó suy ra điều gì cho hai ánh xạ Lipschitz trên tập mà ở đó chúng bằng nhau?
:::

::: exercise exr:lipf-monotone {level=2}
Cho $f \colon [a, b] \to \mathbb{R}$ không giảm. Dùng @thm:ldiff-vitali-lemma, chứng minh rằng các tỉ sai phân của $f$ bị chặn ở gần hầu hết mọi điểm. Kết luận rằng $f$ khả vi hầu khắp nơi.
:::

::: exercise exr:lipf-convex {level=2}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ là một hàm lồi. Chứng minh rằng $f$ bị chặn trong mỗi hình cầu, rằng nó Lipschitz trên mỗi hình cầu, và rằng nó khả vi hầu khắp nơi.
:::

::: exercise exr:lipf-touching {level=2}
Chứng minh rằng một hình lập phương Whitney $Q$ của một tập mở trong $\mathbb{R}^n$ có điểm chung với không quá $6^n - 4^n$ hình lập phương Whitney khác. Trong mặt phẳng, số này là bao nhiêu?
:::

::: exercise exr:lipf-random {level=2 compute=true}
Cho $f(x)$ là khoảng cách từ $x$ đến đường tròn có tâm $(\frac12, \frac12)$ và bán kính $\frac14$. Lấy $k = 10, 40, 160, 640$ điểm ngẫu nhiên của hình vuông đơn vị làm dữ liệu. Với $L = 1$, hãy tính các giá trị lớn nhất của $F^+ - F^-$ và của $|\frac12 (F^+ + F^-) - f|$ trên một lưới $101 \times 101$ điểm, và tính hằng số của dữ liệu. Hãy so sánh với cận $F^+(x) - F^-(x) \le 2L \, d(x, A)$, mà bạn chứng minh trước.
:::

::: exercise exr:lipf-dense-poles {level=3}
Cho $\varphi$ là hàm của @ex:lipf-poles với $n = 2$, và cho $q_1, q_2, \dots$ là các điểm của $\mathbb{Q}^2$. Chứng minh rằng $\varphi \in W^{1,2}(\mathbb{R}^2)$ và $\sum_j 2^{-j} \varphi(x - q_j)$ hội tụ trong $W^{1,2}(\mathbb{R}^2)$. Chứng minh rằng không hàm nào bằng tổng này hầu khắp nơi lại bị chặn ở gần một điểm nào.
:::

::: exercise exr:lipf-sequence {level=3}
Cho $a_1 > a_2 > \dots$ tiến tới $0$, và cho $c_1, c_2, \dots$ là các số thực.

1. Xét các hệ số góc $s_j = \frac{c_j - c_{j+1}}{a_j - a_{j+1}}$. Chứng minh rằng có $g \in C^1(\mathbb{R})$ thỏa mãn $g(a_j) = c_j$ với mọi $j$ khi và chỉ khi các số $c_j$ và các hệ số góc này đều hội tụ.
2. Cho các $a_j$ là các số $2^{-i} + 8^{-i}$ với giá trị $8^{-i}$ và các số $2^{-i}$ với giá trị $0$, $i \ge 1$. Chứng minh $\frac{c_j}{a_j} \to 0$. Có một hàm $g$ như trong phần 1 không?
:::

::: exercise exr:lipf-mixed {level=3}
Dựng một hàm Lipschitz $f \colon \mathbb{R} \to \mathbb{R}$ sao cho mỗi tập trong hai tập $\{f' = 1\}$ và $\{f' = -1\}$ giao mọi khoảng mở theo một tập có độ đo dương.
:::

::: exercise exr:lipf-lean {level=3 lean=true}
Trong Lean với Mathlib, cho `A` là một tập khác rỗng trong một không gian giả mêtric `X`, và cho `f` có hằng số `L ≥ 0` trên `A`. Cho `F x` là cận dưới lớn nhất của các số `f a + L * dist x a`, `a ∈ A`. Chứng minh rằng `F = f` trên `A`, rằng `F` có hằng số `L`, và rằng `F` là mở rộng lớn nhất có hằng số này.
:::

::: exercise exr:lipf-c11 {level=4 source=stein1970}
Cho $F \subseteq \mathbb{R}^n$ là một tập đóng khác rỗng, và cho $f \colon F \to \mathbb{R}$, $L \colon F \to \mathbb{R}^n$ và $M \ge 0$ thỏa mãn
$$ |f(b) - f(a) - L(a) \cdot (b - a)| \le M|b - a|^2 , \qquad |L(b) - L(a)| \le M|b - a| \qquad \text{với mọi } a, b \in F . $$ {#eq:lipf-c11}
Chứng minh rằng có $g \in C^1(\mathbb{R}^n)$ với $g = f$ và $\nabla g = L$ trên $F$ sao cho $\nabla g$ có hằng số $C M$, trong đó $C$ chỉ phụ thuộc vào $n$. Chứng minh thêm rằng các điều kiện này là cần đối với một hàm $g$ như vậy, sai khác một hằng số.
:::

## Cùng trao đổi

1. Một người bạn nói: “Hầu hết mọi điểm đều tốt, nên các điểm xấu không quan trọng.” Hãy đưa ra một câu trả lời từ đường thẳng và một câu trả lời từ các độ đo.
2. Bạn biết một hàm tại $100$ điểm. Bạn dùng mở rộng nào của chương này, và để làm gì?
3. Bạn thấy chứng minh nào của định lý Rademacher dễ nhớ hơn, và vì sao?

Dự án: cho một ánh xạ từ mười điểm của mặt phẳng vào mặt phẳng. Hãy mở rộng nó lên một lưới mịn bằng @alg:lipf-ball-step, và vẽ ảnh của lưới. Thứ tự của các điểm có ảnh hưởng không?
