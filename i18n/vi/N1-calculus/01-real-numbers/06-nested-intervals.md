---
title: Khoảng và các khoảng lồng nhau
source: content/N1-calculus/01-real-numbers/06-nested-intervals.md
source_hash: "0481366a"
translator: agent
reviewed_by: ""
---

Phương pháp chia đôi nhốt $\sqrt{2}$ trong những khoảng ngày càng ngắn, mỗi khoảng nằm trong khoảng trước nó. Khai triển thập phân cũng làm như vậy với các khoảng độ dài $1$, $0.1$, $0.01$, v.v. Mục này chứng minh rằng một dãy khoảng như thế luôn tiến dần tới một số thực, và tới đúng một số khi độ dài co về 0.

## Khoảng

::: definition def:reals-interval (Khoảng)
Cho $a \le b$ là các số thực. Các **khoảng** bị chặn có hai đầu mút $a$ và $b$ là các tập
$$ \begin{gathered} [a, b] = \{ x : a \le x \le b \}, \quad (a, b) = \{ x : a < x < b \}, \\[4pt] [a, b) = \{ x : a \le x < b \}, \quad (a, b] = \{ x : a < x \le b \} . \end{gathered} $$
Khoảng thứ nhất là khoảng đóng, khoảng thứ hai là khoảng mở, và độ dài của mỗi khoảng là $b - a$. Các khoảng không bị chặn là các tia
$$ [a, \infty) = \{ x : x \ge a \}, \quad (a, \infty) = \{ x : x > a \}, \quad (-\infty, b] = \{ x : x \le b \}, \quad (-\infty, b) = \{ x : x < b \}, $$
và $(-\infty, \infty) = \mathbb{R}$.
:::

::: lean def:reals-interval
:::

Ký hiệu $\infty$ không phải là một số thực. Trong $[a, \infty)$, nó chỉ nói rằng tập không có đầu mút phải. Dấu ngoặc vuông nói rằng đầu mút thuộc tập, còn dấu ngoặc tròn nói rằng nó không thuộc tập. Theo @eq:reals-abs-interval, khoảng mở $(c - r, c + r)$ là tập các $x$ với $\lvert x - c \rvert < r$, và khoảng đóng $[c - r, c + r]$ là tập các $x$ với $\lvert x - c \rvert \le r$.

Cận trên đúng của $[a, b)$ là $b$, và $b$ không thuộc tập; cận trên đúng của $[a, b]$ là $b$, và nó là phần tử lớn nhất. Khoảng $(a, a) = \varnothing$ là tập rỗng, và $[a, a] = \{a\}$ là một điểm.

## Các khoảng lồng nhau

Một dãy các khoảng $I_1 \supseteq I_2 \supseteq I_3 \supseteq \dots$, mỗi khoảng nằm trong khoảng trước nó, được gọi là lồng nhau.

::: proposition prop:reals-nested-intervals (Tính chất khoảng lồng nhau)
Cho $I_n = [a_n, b_n]$, với $n = 1, 2, 3, \dots$, là các khoảng đóng bị chặn với $I_1 \supseteq I_2 \supseteq I_3 \supseteq \dots$. Khi đó giao của tất cả các $I_n$ khác rỗng. Giao đó là khoảng $[\sup_n a_n, \inf_n b_n]$. Nếu với mỗi $\varepsilon > 0$ có một $I_n$ có độ dài nhỏ hơn $\varepsilon$ thì giao đó gồm đúng một điểm.
:::

::: proof
Lồng nhau nghĩa là $a_1 \le a_2 \le a_3 \le \dots$ và $b_1 \ge b_2 \ge b_3 \ge \dots$, với $a_n \le b_n$. Trước hết, mỗi đầu mút trái nằm dưới mỗi đầu mút phải: với $n$ và $m$, gọi $k$ là số lớn hơn trong hai số, khi đó $a_n \le a_k \le b_k \le b_m$.

Vậy tập $\{a_n\}$ khác rỗng và mỗi $b_m$ là một cận trên của nó. Theo tính đầy đủ, nó có cận trên đúng $s$, và $s \le b_m$ với mỗi $m$, vì $s$ là cận trên nhỏ nhất. Ngoài ra $a_n \le s$ với mỗi $n$. Vậy $a_n \le s \le b_n$, và $s$ nằm trong mọi $I_n$.

Tương tự, $t = \inf_m b_m$ nằm trong mọi $I_n$, và $s \le t$ vì $s$ là một cận dưới của $\{b_m\}$. Một điểm $x$ nằm trong mọi $I_n$ khi $a_n \le x \le b_n$ với mọi $n$, tức là khi $x$ là một cận trên của các $a_n$ và là một cận dưới của các $b_n$, tức là khi $s \le x \le t$.

Bây giờ giả sử độ dài các khoảng có thể nhỏ hơn mọi $\varepsilon > 0$. Nếu $s < t$, lấy $\varepsilon = t - s$: có một $I_n$ với $b_n - a_n < t - s$, nhưng $I_n$ chứa cả $s$ và $t$, nên $b_n - a_n \ge t - s$. Đây là một mâu thuẫn, nên $s = t$ và giao là $\{s\}$.
:::

::: lean prop:reals-nested-intervals
:::

Cả ba điều kiện đều cần thiết. @fig:reals-nested-intervals cho thấy điều gì hỏng khi thiếu chúng.

::: figure fig:reals-nested-intervals {fig=n1-nested-intervals width=1}
Các khoảng lồng nhau. (a) Các khoảng đóng $I_1 \supseteq I_2 \supseteq \dots$; các đầu mút trái leo lên, các đầu mút phải đi xuống, và điểm $s = \sup a_n$ nằm trong tất cả các khoảng. (b) Các khoảng mở $(0, 1/n)$ cũng lồng nhau, nhưng không điểm nào nằm trong tất cả chúng: chúng tiến dần tới 0, và 0 không nằm trong khoảng nào.
:::

::: example ex:reals-nested-fail (Khi giao là tập rỗng)
1. Khoảng mở: $(0, 1)$, $(0, \tfrac12)$, $(0, \tfrac13)$, v.v. lồng nhau. Một điểm $x$ nằm trong tất cả các khoảng này thỏa $x > 0$ và $x < 1/n$ với mọi $n$, điều mà @cor:reals-one-over-n không cho phép. Vậy giao là tập rỗng.
2. Khoảng không bị chặn: $[1, \infty) \supseteq [2, \infty) \supseteq [3, \infty) \supseteq \dots$ có giao rỗng, theo @thm:reals-archimedean.
3. Khoảng hữu tỉ: các khoảng chia đôi của @alg:reals-bisection-sqrt, xét trong $\mathbb{Q}$, là các khoảng đóng bị chặn lồng nhau của $\mathbb{Q}$. Điểm chung duy nhất của chúng trong $\mathbb{R}$ là $\sqrt{2}$, nên trong $\mathbb{Q}$ chúng không có điểm chung. Tính chất này không đúng trong $\mathbb{Q}$ vì cận trên đúng trong chứng minh có thể không tồn tại ở đó.
:::

Mục 3 cho thấy tính chất khoảng lồng nhau là một dạng của tính đầy đủ. @exr:reals-nested-implies-complete chứng minh chiều ngược lại: một trường sắp thứ tự có tính chất Archimedes và có tính chất khoảng lồng nhau thì đầy đủ. Với tính chất này, phương pháp chia đôi cho một chứng minh thứ hai của @thm:reals-nth-root khi $n = 2$. Các khoảng chia đôi cho $\sqrt{x}$ lồng nhau, và độ dài $(b - a)/2^k$ của chúng trở nên nhỏ hơn mọi $\varepsilon$, nên chúng gặp nhau tại một điểm $y$. @exr:reals-bisection-proof chỉ ra rằng $y^2 = x$.

## Khai triển thập phân

Một khai triển thập phân là một dãy các khoảng lồng nhau có độ dài $10^{-k}$. Lấy $x = \sqrt{2}$. Phần nguyên của nó là 1, nên $x \in [1, 2]$. Chữ số thập phân đầu tiên của nó là chữ số $d$ lớn nhất với $1 + d/10 \le x$, tức là 4, nên $x \in [1.4, 1.5]$. Chữ số tiếp theo là 1, nên $x \in [1.41, 1.42]$, v.v.

Tổng quát, với $x \ge 0$, đặt $D_k = \lfloor 10^k x \rfloor / 10^k$, số $x$ cắt bỏ sau $k$ chữ số thập phân. Khi đó
$$ D_k \le x < D_k + 10^{-k} , $$
và các khoảng $[D_k, D_k + 10^{-k}]$ lồng nhau, vì cắt sau $k + 1$ chữ số thập phân vẫn giữ nguyên $k$ chữ số đầu. Độ dài của chúng co về 0, nên $x$ là điểm chung duy nhất của chúng. Chữ số thập phân thứ $k$ là $d_k = 10^k (D_k - D_{k-1})$, một chữ số từ 0 đến 9, và ta viết $x = d_0 . d_1 d_2 d_3 \dots$, trong đó $d_0 = \lfloor x \rfloor$.

Ngược lại, mỗi dãy chữ số $d_0 . d_1 d_2 \dots$ là khai triển thập phân của một số thực: các khoảng $[D_k, D_k + 10^{-k}]$ với $D_k = d_0 . d_1 \dots d_k$ lồng nhau, vì $D_{k+1} + 10^{-(k+1)} \le D_k + 10^{-k}$ (chữ số $d_{k+1}$ không vượt quá 9). Vậy theo @prop:reals-nested-intervals, chúng gặp nhau tại một điểm. Hai dãy chữ số có thể cho cùng một điểm: các khoảng ứng với $0.999\dots$ là $[0.9, 1]$, $[0.99, 1]$, $[0.999, 1]$, v.v., và điểm chung duy nhất của chúng là 1. Vậy $0.999\dots = 1$, và quy tắc cắt bỏ ở trên chọn khai triển $1.000\dots$.

::: example ex:reals-decimal-intervals (Các chữ số thập phân của 1/7)
Với $x = 1/7$, các số cắt bỏ đầu tiên là $D_1 = 0.1$, $D_2 = 0.14$, $D_3 = 0.142$, $D_4 = 0.1428$, vì $10^4/7 = 1428.57\dots$. Các chữ số lặp lại với chu kỳ 6: $1/7 = 0.142857\,142857\dots$. F1, Chương 11 chỉ ra rằng các chữ số thập phân của mỗi số hữu tỉ đến một lúc nào đó sẽ lặp lại. Vậy một khai triển thập phân không bao giờ lặp lại là một số vô tỉ. Một ví dụ là $0.101001000100001\dots$, với mỗi khối có thêm một chữ số 0.
:::

::: check chk:nested-intervals
1. Viết các tập $\{x : \lvert x - 3 \rvert \le 0.5\}$ và $\{x : x^2 < 4\}$ dưới dạng khoảng.
2. Giao của các khoảng $[-1/n, 1/n]$ với $n = 1, 2, 3, \dots$ là gì?
3. Tìm ba khoảng thập phân lồng nhau đầu tiên của $x = 2/3$.
:::
