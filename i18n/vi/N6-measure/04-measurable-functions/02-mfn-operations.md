---
title: Các phép toán và giới hạn
source: content/N6-measure/04-measurable-functions/02-mfn-operations.md
source_hash: "b754b0ff"
translator: agent
reviewed_by: ""
---

Tích phân Riemann của Chương 1 bị lạc lối dưới các giới hạn từng điểm. Các hàm $x^n$ trên $[0, 1]$ liên tục, nhưng giới hạn của chúng bằng $0$ trên $[0, 1)$ và bằng $1$ tại điểm $1$, và không liên tục. Các hàm đo được không gặp vấn đề này. Mục này chỉ ra rằng mọi phép toán thông thường, và mọi giới hạn từng điểm, đều giữ cho một hàm đo được.

## Đường thẳng thực mở rộng

Cận trên đúng của các số thực có thể bằng $\infty$. Chẳng hạn $\sup_n n x$ bằng $\infty$ tại mỗi $x > 0$. Vì vậy ta cho phép các giá trị $\pm\infty$.

::: definition def:mfn-extended-reals (Đường thẳng thực mở rộng)
**Đường thẳng thực mở rộng** là $\overline{\mathbb{R}} = [-\infty, \infty] = \mathbb{R} \cup \{-\infty, \infty\}$, được sắp thứ tự bởi $-\infty < x < \infty$ với mỗi số thực $x$. Một tập $B \subseteq \overline{\mathbb{R}}$ là một tập Borel khi $B \cap \mathbb{R}$ là một tập Borel của $\mathbb{R}$. Một hàm $f : X \to \overline{\mathbb{R}}$ trên một không gian đo được là đo được khi $f^{-1}(B)$ đo được với mọi $B$ như vậy.
:::

Mọi tập con của $\overline{\mathbb{R}}$ đều có cận trên đúng và cận dưới đúng trong $\overline{\mathbb{R}}$, đó là lý do ta dùng nó. Về số học, ta đặt $x + \infty = \infty$ với $x > -\infty$, và $x \cdot \infty = \infty$ với $x > 0$. Ta cũng đặt $0 \cdot \infty = 0$. Quy tắc cuối này là quy tắc đúng cho tích phân: một hàm bằng $\infty$ trên một tập không, hoặc bằng $0$ trên một tập có độ đo vô hạn, đóng góp $0$. Tổng $\infty + (-\infty)$ không có giá trị.

Phép thử của @prop:mfn-test-sets đúng với $f : X \to \overline{\mathbb{R}}$: $f$ đo được khi và chỉ khi $\{f > t\}$ đo được với mỗi số thực $t$. Thật vậy, các điểm $\pm\infty$ đến từ các tập $\{f = \infty\} = \bigcap_n \{f > n\}$ và $\{f = -\infty\} = \bigcap_n \{f > -n\}^c$.

## Tổng, tích, giá trị lớn nhất

Trước hết là một trường hợp cụ thể của mẹo chính. Cho $f(x) = x$ và $g(x) = 1 - x$ trên $\mathbb{R}$, sao cho $f + g = 1$. Lấy độ cao $t = 0.5$. Một điểm $x$ có $f(x) + g(x) > 0.5$. Chọn một số hữu tỉ $q$ nằm giữa $0.5 - g(x)$ và $f(x)$, điều này làm được vì $f(x) > 0.5 - g(x)$. Khi đó $x$ nằm trong $\{f > q\} \cap \{g > 0.5 - q\}$. Vậy tập $\{f + g > t\}$ là một hợp đếm được của các giao của những tập mà ta đã biết là đo được.

::: theorem thm:mfn-operations (Các phép toán trên hàm đo được)
Cho $f, g : X \to \mathbb{R}$ đo được và $c \in \mathbb{R}$. Khi đó $f + g$, $c f$, $f g$, $\max(f, g)$, $\min(f, g)$ và $|f|$ đo được, và $f / g$ cũng vậy khi $g$ không có không điểm.
:::

::: proof
Với tổng, lập luận của trường hợp cụ thể cho ta, với mỗi số thực $t$,
$$ \{f + g > t\} = \bigcup_{q \in \mathbb{Q}} \big(\{f > q\} \cap \{g > t - q\}\big) . $$
Nếu $x$ nằm trong vế phải thì $f(x) + g(x) > q + t - q = t$. Ngược lại, nếu $f(x) + g(x) > t$, một số hữu tỉ $q$ với $t - g(x) < q < f(x)$ đặt $x$ vào vế phải. Vế phải là một hợp đếm được của các tập đo được.

Các hàm $c f$, $|f|$ và $f^2$ có dạng $g \circ f$ với $g$ liên tục, nên chúng đo được theo @prop:mfn-composition. Khi đó $f g = \frac14 \big((f + g)^2 - (f - g)^2\big)$ đo được. Với giá trị lớn nhất, $\{\max(f, g) > t\} = \{f > t\} \cup \{g > t\}$, và $\min(f, g) = -\max(-f, -g)$. Cuối cùng, $1/g$ là hợp của $g$ với ánh xạ liên tục $y \mapsto 1/y$ trên $\mathbb{R} \setminus \{0\}$, nên $f/g = f \cdot (1/g)$ đo được.
:::

Đặc biệt phần dương $f^+ = \max(f, 0)$ và phần âm $f^- = \max(-f, 0)$ đo được, và $f = f^+ - f^-$, $|f| = f^+ + f^-$. Chương 5 định nghĩa tích phân của $f$ thông qua hai phần này.

## Giới hạn

Bây giờ lấy một dãy $f_1, f_2, \dots$ các hàm $X \to \overline{\mathbb{R}}$. Cận trên đúng, cận dưới đúng, lim sup và lim inf của chúng được lấy tại từng điểm. Chẳng hạn $(\limsup_n f_n)(x) = \limsup_n f_n(x)$, như trong @def:limsup.

::: theorem thm:mfn-limits (Giới hạn của các hàm đo được)
Cho $f_1, f_2, \dots : X \to \overline{\mathbb{R}}$ đo được. Khi đó $\sup_n f_n$, $\inf_n f_n$, $\limsup_n f_n$ và $\liminf_n f_n$ đo được. Nếu $f_n(x) \to f(x)$ với mỗi $x$ thì $f$ đo được.
:::

::: proof
Cận trên đúng lớn hơn $t$ tại $x$ khi và chỉ khi có một $f_n(x)$ lớn hơn $t$, nên
$$ \Big\{\sup_n f_n > t\Big\} = \bigcup_n \{f_n > t\} , $$
một hợp đếm được của các tập đo được. Khi đó $\inf_n f_n = -\sup_n (-f_n)$ đo được. Tiếp theo $\limsup_n f_n = \inf_n g_n$ với $g_n = \sup_{k \ge n} f_k$, và mỗi $g_n$ đo được theo bước đầu tiên. Tương tự, $\liminf_n f_n = \sup_n \inf_{k \ge n} f_k$ đo được. Nếu $f_n \to f$ tại mỗi điểm thì $f = \limsup_n f_n$.
:::

@fig:mfn-envelopes cho thấy hai hàm $\limsup f_n$ và $\liminf f_n$ của một dãy không hội tụ.

::: figure fig:mfn-envelopes {fig=n6-mfn-envelopes width=0.8}
Các hàm $f_n(x) = (-1)^n (1 + 1/n) \sin(\pi x)$ trên $[0, 1]$ với $n = 1, \dots, 6$, vẽ bằng nét mảnh. Các số hạng chẵn giảm về $\sin(\pi x)$, tức là lim sup, và các số hạng lẻ tăng về $-\sin(\pi x)$, tức là lim inf. Dãy chỉ hội tụ tại $0$ và $1$.
:::

Vậy lớp các hàm đo được đóng với phép lấy giới hạn từng điểm. Giới hạn của $x^n$ trên $[0, 1]$ là hàm chỉ thị của $\{1\}$, một hàm đo được Borel. Giới hạn của các hàm liên tục có thể kỳ quặc hơn nhiều, và nó vẫn đo được. Tập mà trên đó một dãy hội tụ cũng đo được (@exr:mfn-convergence-set).

Định lý dùng đến tính đếm được của dãy. Cận trên đúng của không đếm được các hàm đo được không nhất thiết đo được: với một tập $E \subseteq \mathbb{R}$ không phải là tập Borel, $\mathbf{1}_E = \sup_{a \in E} \mathbf{1}_{\{a\}}$.

::: check chk:mfn-operations
1. Cho $f_n(x) = n x$ trên $\mathbb{R}$. Tìm $\sup_n f_n$ và $\inf_n f_n$ như các hàm vào $\overline{\mathbb{R}}$.
2. Chứng minh rằng $f^+ = \frac12 (|f| + f)$, và đưa ra một chứng minh thứ hai rằng $f^+$ đo được.
3. Cho $f$ đo được. Hàm $x \mapsto \lfloor f(x) \rfloor$ có đo được không?
:::
