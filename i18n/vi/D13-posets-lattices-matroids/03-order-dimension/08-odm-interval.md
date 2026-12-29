---
title: "Thứ tự khoảng"
source: content/D13-posets-lattices-matroids/03-order-dimension/08-odm-interval.md
source_hash: "493e8dad"
translator: agent
reviewed_by: ""
---

Các bài nói tại một hội nghị cho một tập sắp thứ tự: một bài nói đứng trước một bài khác khi nó kết thúc trước khi bài kia bắt đầu. Mục này đặc trưng các tập sắp thứ tự như vậy bằng một tập sắp thứ tự con bị cấm, và kết thúc bằng các kết quả mà chương này chỉ phát biểu, không chứng minh.

Cho $P$ là một tập sắp thứ tự hữu hạn. Một *biểu diễn bằng đoạn* của $P$ gán cho mỗi phần tử $x$ một đoạn đóng $[\ell(x), r(x)]$ gồm các số thực, với $\ell(x) \le r(x)$, sao cho $x < y$ khi và chỉ khi $r(x) < \ell(y)$. Tập sắp thứ tự $P$ là một **thứ tự khoảng** khi nó có một biểu diễn như vậy. Khi đó $x \parallel y$ khi và chỉ khi hai đoạn có một điểm chung, nên hai phần tử có đoạn chung một đầu mút thì không so sánh được. Do đó đồ thị có một cạnh cho mỗi cặp không so sánh được của một thứ tự khoảng là một [[interval-graph|đồ thị khoảng]].

Gọi $2 + 2$ là tập sắp thứ tự có bốn phần tử, với $a < b$ và $c < d$, và không có quan hệ nào khác.

::: theorem thm:odm-fishburn (Định lý Fishburn) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Một tập sắp thứ tự hữu hạn là một thứ tự khoảng khi và chỉ khi nó không có tập sắp thứ tự con nào đẳng cấu với $2 + 2$.
:::

Kế hoạch chứng minh như sau. Một biểu diễn bằng đoạn của $2 + 2$ cho một vòng các bất đẳng thức ngặt. Ngược lại, khi không có $2 + 2$, các tập gồm các phần tử nằm ngặt dưới từng phần tử lập thành một xích theo quan hệ bao hàm, và các vị trí trong xích này cho các đoạn.

::: proof
*Một thứ tự khoảng không chứa $2 + 2$.* Giả sử $a < b$ và $c < d$, với $a \parallel d$ và $c \parallel b$, trong một thứ tự khoảng. Khi đó $r(a) < \ell(b)$ và $r(c) < \ell(d)$. Vì $b$ và $c$ không so sánh được, các đoạn của chúng giao nhau, nên $\ell(b) \le r(c)$. Tương tự, $\ell(d) \le r(a)$. Do đó
$$ r(a) < \ell(b) \le r(c) < \ell(d) \le r(a), $$
điều này không thể xảy ra.

*Khi không có $2 + 2$, tập sắp thứ tự là một thứ tự khoảng.* Tập sắp thứ tự rỗng là một thứ tự khoảng, nên cho $P$ khác rỗng. Với $x \in P$, gọi $D(x)$ là tập các phần tử nằm ngặt dưới $x$. Trước hết ta chỉ ra rằng với mọi $x$ và $y$, một trong hai tập $D(x)$ và $D(y)$ chứa tập kia. Giả sử điều này sai. Khi đó có các phần tử $a \in D(x) \setminus D(y)$ và $c \in D(y) \setminus D(x)$. Vậy $a < x$ và $c < y$, trong khi $a \not< y$ và $c \not< x$.

- Bốn phần tử này khác nhau. Chẳng hạn, nếu $a = y$ thì $c < y < x$, nên $c \in D(x)$; các trường hợp khác tương tự.
- $a \parallel y$: ta biết $a \not< y$, và nếu $y < a$ thì $c < y < a < x$. Tương tự, $c \parallel x$.
- $a \parallel c$: quan hệ $a < c$ sẽ cho $a < y$, và $c < a$ sẽ cho $c < x$.
- $x \parallel y$: quan hệ $x < y$ sẽ cho $a < y$, và $y < x$ sẽ cho $c < x$.

Vậy $\{a, x, c, y\}$ là một tập sắp thứ tự con đẳng cấu với $2 + 2$, trái với giả thiết.

Vậy các tập $D(x)$ khác nhau lập thành một xích $D_1 \subset D_2 \subset \dots \subset D_d$. Gọi $\ell(x)$ là chỉ số $i$ mà $D(x) = D_i$. Vì các tập $D_j$ tăng dần, các chỉ số $j$ mà $x \notin D_j$ lập thành một đoạn đầu $1, \dots, r(x)$ của $1, \dots, d$. Vì $x \notin D(x)$, ta được $\ell(x) \le r(x)$. Bây giờ $x < y$ khi và chỉ khi $x \in D(y) = D_{\ell(y)}$, tức là khi và chỉ khi $\ell(y) > r(x)$. Vậy các đoạn $[\ell(x), r(x)]$ biểu diễn $P$.
:::

::: example ex:odm-intervals (Các đoạn từ các tập dưới)
Cho $P$ có các phần tử $a, b, c, d, e$ và các quan hệ $a < c$, $a < d$, $a < e$, $b < d$, $b < e$ và $c < e$. Các tập $D(x)$ là $D(a) = D(b) = \varnothing$, $D(c) = \{a\}$, $D(d) = \{a, b\}$ và $D(e) = \{a, b, c\}$, và chúng lập thành một xích. Chứng minh cho các đoạn
$$ a : [1, 1], \quad b : [1, 2], \quad c : [2, 3], \quad d : [3, 4], \quad e : [4, 4] . $$
Chẳng hạn, $b < d$ vì $2 < 3$, và $c \parallel d$ vì đoạn của $c$ và đoạn của $d$ có chung điểm $3$. @fig:odm-intervals cho thấy tập sắp thứ tự và các đoạn.
:::

::: figure fig:odm-intervals {fig=d13-odm-intervals width=0.7}
Bên trái: tập sắp thứ tự của @ex:odm-intervals. Bên phải: các đoạn của nó, lấy từ chứng minh của @thm:odm-fishburn. Hai phần tử so sánh được khi và chỉ khi các đoạn của chúng rời nhau, và khi đó phần tử nhỏ hơn có đoạn nằm bên trái.
:::

Một thứ tự khoảng có thể có số chiều lớn. @exr:odm-interval-four chỉ ra rằng có những thứ tự khoảng có số chiều ít nhất là $4$.

Bảng tiếp theo phát biểu hai kết quả về số chiều mà chương này không chứng minh. *Tập sắp thứ tự liên thuộc* của một đồ thị $G$ có các phần tử là các đỉnh và các cạnh của $G$, trong đó $v < e$ khi đỉnh $v$ là một đầu mút của cạnh $e$.

| Kết quả | Phát biểu |
| --- | --- |
| Schnyder [@schnyder1989] | Một đồ thị hữu hạn là phẳng khi và chỉ khi tập sắp thứ tự liên thuộc của nó có số chiều nhiều nhất là $3$. |
| Yannakakis [@yannakakis1982] | Bài toán quyết định một tập sắp thứ tự hữu hạn cho trước có số chiều nhiều nhất là $3$ hay không là một bài toán NP-đầy đủ. |

Theo @prop:odm-product, $\dim (P \times Q) \le \dim P + \dim Q$. Năm 1982, Kelly và Trotter đưa ra giả thuyết rằng $\dim (P \times Q) \ge \dim P + \dim Q - 2$ với mọi tập sắp thứ tự hữu hạn $P$ và $Q$. Trong một bản thảo đăng ngày 25 tháng 9 năm 2026, Dong và Wang [@dongwang2026] tuyên bố có một phản ví dụ; vào ngày 29 tháng 12 năm 2026, tuyên bố này chưa được bình duyệt.

Chương tiếp theo chuyển sang dàn, tức là các tập sắp thứ tự trong đó mỗi cặp phần tử có một cận trên nhỏ nhất và một cận dưới lớn nhất.

::: check chk:odm-interval

1. Nêu các đoạn cho $2 + 1$, với $a < b$ và $c$ đứng riêng.
2. Vì sao $2 + 2$ không có biểu diễn bằng đoạn? Hãy chỉ ra bước tương ứng trong chứng minh.
3. Chứng minh cho các đoạn nào ứng với xích $x < y < z$?
:::
