---
title: Các tập có độ đo không
source: content/N3-real-analysis/13-lebesgue/01-leb-measure-zero.md
source_hash: "3067cd14"
translator: agent
reviewed_by: ""
---

Một tập hữu hạn điểm có thể được phủ bởi các khoảng có tổng độ dài nhỏ tùy ý. Một số tập vô hạn cũng vậy, nếu ta cho các khoảng ngắn đi đủ nhanh. Mục này đặt tên cho các tập như thế, và chỉ ra rằng một khoảng có độ dài dương không thuộc loại này.

## Các phủ có tổng độ dài nhỏ

Ta viết $|I| = d - c$ cho độ dài của một khoảng $I$ có các đầu mút $c < d$.

::: definition def:leb-measure-zero (Độ đo không)
Một tập $A \subseteq \mathbb{R}$ có **độ đo không** nếu với mỗi $\varepsilon > 0$ có các khoảng mở $I_1, I_2, \dots$ với
$$ A \subseteq \bigcup_{k \ge 1} I_k \qquad \text{và} \qquad \sum_{k \ge 1} |I_k| < \varepsilon . $$
:::

::: lean def:leb-measure-zero
:::

Danh sách các khoảng có thể hữu hạn hoặc vô hạn. Một tập con của một tập có độ đo không cũng có độ đo không, vì cùng các khoảng đó phủ nó. Một điểm $c$ có độ đo không: khoảng $(c - \varepsilon/3, c + \varepsilon/3)$ phủ nó. Các khoảng đóng hoặc nửa mở cũng cho cùng một khái niệm (@exr:leb-interval-kinds).

::: proposition prop:leb-countable-union (Hợp đếm được)
Nếu mỗi tập $A_1, A_2, \dots$ có độ đo không, thì hợp $A = \bigcup_n A_n$ của chúng có độ đo không. Nói riêng, mọi tập đếm được đều có độ đo không.
:::

::: proof
Cho $\varepsilon > 0$. Với mỗi $n$, chọn các khoảng mở $I_{n, 1}, I_{n, 2}, \dots$ phủ $A_n$ với tổng độ dài nhỏ hơn $\varepsilon / 2^{n}$. Gộp lại, các khoảng này tạo thành một họ đếm được, vì $\mathbb{N} \times \mathbb{N}$ đếm được. Chúng phủ $A$, và tổng mọi độ dài của chúng nhỏ hơn $\sum_n \varepsilon / 2^n = \varepsilon$. Một tập đếm được là một hợp đếm được của các điểm, và mỗi điểm có độ đo không.
:::

::: lean prop:leb-countable-union
:::

Vậy tập các số hữu tỉ có độ đo không, mặc dù nó trù mật trong $\mathbb{R}$. Đây là phủ của @fig:leb-opening. Các tập không đếm được cũng có thể có độ đo không.

::: example ex:leb-cantor-null (Tập Cantor)
Tập Cantor $C$ là giao của các tập $C_n$, trong đó $C_n$ là hợp của $2^n$ khoảng đóng có độ dài $3^{-n}$ (@def:cpt-cantor-set). Vậy $C \subseteq C_n$, và $C_n$ có tổng độ dài $(2/3)^n$. Mở rộng mỗi khoảng trong $2^n$ khoảng thành một khoảng mở có độ dài gấp đôi. Các khoảng này phủ $C$ với tổng độ dài $2 (2/3)^n$, nhỏ hơn $\varepsilon$ khi $n$ lớn. Vậy $C$ có độ đo không, nhưng nó không đếm được (@thm:cpt-cantor-set).
:::

## Các khoảng không có độ đo không

Các phủ ở trên dùng đếm được khoảng. Với một khoảng $[a, b]$, tính compact rút mỗi phủ bởi các khoảng mở về một phủ hữu hạn, và các phủ hữu hạn không thể ngắn.

::: theorem thm:leb-interval-not-null (Phủ một khoảng)
Cho $a < b$. Nếu các khoảng mở $I_1, I_2, \dots$ phủ $[a, b]$, thì $\sum_k |I_k| \ge b - a$. Nói riêng, $[a, b]$ không có độ đo không.
:::

::: proof
Theo định lý Heine-Borel (@thm:cpt-heine-borel), khoảng $[a, b]$ compact, nên hữu hạn khoảng trong các $I_k$ phủ nó. Chỉ cần chứng minh bất đẳng thức cho các khoảng này. Ta chứng minh bằng quy nạp theo $m$ rằng $m$ khoảng mở phủ $[a, b]$ có tổng độ dài ít nhất $b - a$. Với $m = 1$, khoảng $(c, d)$ chứa $[a, b]$, nên $d - c > b - a$.

Cho $m \ge 2$. Có một khoảng $(c, d)$ của phủ chứa $a$, nên $c < a < d$. Nếu $d > b$, khoảng này có độ dài lớn hơn $b - a$. Nếu không thì $a < d \le b$, và các điểm của $[d, b]$ không nằm trong $(c, d)$. Vậy $m - 1$ khoảng còn lại phủ $[d, b]$, và theo giả thiết quy nạp, tổng độ dài của chúng ít nhất là $b - d$. Tổng cộng ít nhất là $(d - c) + (b - d) > b - a$.

Nếu $[a, b]$ có độ đo không, sẽ tồn tại một phủ có tổng độ dài nhỏ hơn $b - a$. Bất đẳng thức loại trừ điều đó.
:::

::: lean thm:leb-interval-not-null
:::

Một tập có độ đo không không chứa khoảng nào có độ dài dương, nên nó không có điểm trong. Điều ngược lại sai: tập các số vô tỉ trong $[0, 1]$ không có điểm trong, nhưng nó không có độ đo không. Nếu nó có, hợp của nó với các số hữu tỉ của $[0, 1]$ sẽ có độ đo không, mà hợp này là $[0, 1]$.

Chứng minh cần tính compact. Các số hữu tỉ của $[0, 1]$ có các phủ bởi đếm được khoảng với tổng độ dài nhỏ. Chúng không có các phủ như vậy bởi hữu hạn khoảng: hợp của hữu hạn khoảng đóng là một tập đóng, nên nếu nó chứa các số hữu tỉ của $[0, 1]$, nó chứa $[0, 1]$.

::: check chk:leb-measure-zero
1. Phủ tập $\{1, \frac12, \frac13, \dots\}$ bởi các khoảng có tổng độ dài nhỏ hơn $\varepsilon$, dùng hữu hạn khoảng.
2. Chứng minh rằng $\mathbb{Z}$ và tập các số $\sqrt{q}$ với $q > 0$ hữu tỉ có độ đo không.
3. Chứng minh rằng một tập $A$ có độ đo không đúng khi $A \cap [-n, n]$ có độ đo không với mọi $n$.
:::
