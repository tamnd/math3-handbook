---
title: "Một phần tử của nhóm cách 1 bao xa?"
source: content/G17-geometric-group-theory/01-cayley-graphs/01-wmet-opening.md
source_hash: "a3e495bb"
translator: agent
reviewed_by: ""
---

Trong các số nguyên với các bước $\pm 1$, số $n$ cách $0$ đúng $|n|$ bước. Với các bước $\pm 2$ và $\pm 3$ bạn có thể đi nhanh hơn, nhưng nhanh hơn bao nhiêu?

::: example ex:wmet-two-three (Các bước có độ dài 2 và 3)
Gọi $\ell(n)$ là số ít nhất các bước $\pm 2$, $\pm 3$ để đi từ $0$ đến $n$. Khi đó $\ell(0) = 0$, $\ell(1) = 2$, $\ell(-n) = \ell(n)$, và $\ell(n) = \lceil n/3 \rceil$ với $n \ge 2$. Một tổng gồm $k$ bước không quá $3k$, nên $\ell(n) \ge k$ với $k = \lceil n/3 \rceil$. Với chiều kia, $n$ là $3k$, $3k - 1$ hoặc $3k - 2$. Lấy $k$ bước $3$, và không thay bước nào, thay một bước hoặc thay hai bước trong số đó bằng các bước $2$. Trong trường hợp cuối, việc này cần $k \ge 2$, và điều đó đúng vì $n \ge 2$. Với $n = 1$, một bước là không đủ, và $1 = 3 - 2$.
:::

Vậy với mọi $n$, hai khoảng cách từ $0$ thỏa $\frac13 |n| \le \ell(n) \le 2 |n|$. Các phần tử sinh chỉ làm khoảng cách thay đổi sai khác một nhân tử hằng số. @prop:wmet-change-generators chứng minh điều này cho mỗi nhóm.

## Hai cách tăng trưởng

Bạn có thể đến được bao nhiêu phần tử của nhóm trong $n$ bước? Với $\mathbb{Z}$ và bước $1$, có $2n + 1$ phần tử, và với các bước $2$ và $3$, có $6n + 1$ phần tử khi $n \ge 2$. Với hai phần tử sinh, câu trả lời phụ thuộc vào nhóm (@fig:wmet-balls).

::: figure fig:wmet-balls {fig=g17-wmet-balls width=0.95}
Các hình cầu bán kính $3$ quanh $1$ trong hai đồ thị Cayley, với các cạnh từ $g$ đến $gs$. (a) Nhóm $\mathbb{Z}^2$ với các phần tử sinh $(1, 0)$, sang phải, và $(0, 1)$, lên trên. Hình cầu có $25$ phần tử. (b) Nhóm tự do $F_2$ với các phần tử sinh $a$, sang phải, và $b$, lên trên. Hình cầu có $53$ phần tử. Chấm lớn là $1$, và độ đậm nhạt của một chấm cho biết khoảng cách từ nó đến $1$.
:::

::: example ex:wmet-first-balls (Các hình cầu của mặt phẳng và của nhóm tự do)
Trong $\mathbb{Z}^2$ với các phần tử sinh $(1, 0)$ và $(0, 1)$, điểm $(p, q)$ cách $0$ đúng $|p| + |q|$ bước. Với $k \ge 1$, có $4k$ điểm thỏa $|p| + |q| = k$ (@exr:wmet-plane-sphere). Vậy số điểm cách $0$ không quá $n$ bước là $1 + 4(1 + 2 + \dots + n) = 2n^2 + 2n + 1$.

Trong $F_2$, các phần tử cách $1$ đúng $k$ bước là các từ rút gọn có độ dài $k$. Có $4 \cdot 3^{k-1}$ từ như vậy với $k \ge 1$, vì chữ cái đầu có $4$ cách chọn và mỗi chữ cái sau có $3$ cách chọn. Vậy số phần tử cách $1$ không quá $n$ bước là $1 + 4(1 + 3 + \dots + 3^{n-1}) = 2 \cdot 3^n - 1$.
:::

Với $n = 10$, hai số đó là $221$ và $118\,097$. Theo @prop:wmet-change-generators, không tập phần tử sinh hữu hạn nào khác của $\mathbb{Z}^2$ biến đa thức này thành một hàm mũ. Chương 3 nghiên cứu sự tăng trưởng của các hình cầu, và Chương 2 hỏi những sự kiện nào khác còn lại khi bạn nhìn từ xa.

::: check chk:wmet-opening
1. Hãy tìm một cách đi ngắn nhất từ $0$ đến $10$ với các bước $\pm 2$ và $\pm 3$.
2. Có bao nhiêu phần tử của $F_2$ cách $1$ đúng $4$ bước?
3. Với các bước $\pm 1$ và $\pm 5$, bạn cần bao nhiêu bước để đi từ $0$ đến $13$?
:::
