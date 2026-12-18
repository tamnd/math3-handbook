---
title: Một độ dài cần làm gì
source: content/N6-measure/01-riemann-not-enough/04-riem-length.md
source_hash: "704f03cc"
translator: agent
reviewed_by: ""
---

@sec:riem-slicing kết thúc bằng một đòi hỏi: một độ dài cho các tập như $\{f > t\}$ khi $f$ là một giới hạn. Mục này viết đòi hỏi đó thành ba quy tắc.

## Một ví dụ tính toán

Lấy các khoảng mở $I_n = \left(\frac{1}{n+1}, \frac{1}{n}\right)$ với $n = 1, 2, 3, \dots$, tức là $I_1 = (\frac12, 1)$, $I_2 = (\frac13, \frac12)$, $I_3 = (\frac14, \frac13)$, và gọi $U$ là hợp của chúng. $U$ là $(0, 1)$ bỏ đi các điểm $\frac12, \frac13, \dots$, nên nó phải có độ dài $1$. Độ dài của các mảnh rời nhau cộng lại cũng cho đúng số đó:
$$ \sum_{n=1}^{N} \left( \frac{1}{n} - \frac{1}{n+1} \right) = 1 - \frac{1}{N+1} \longrightarrow 1 . $$
Các tổng riêng là độ dài của các hợp hữu hạn $I_1 \cup \dots \cup I_N$. Để có độ dài của $U$ ta cần một quy tắc cho vô hạn mảnh cùng một lúc.

## Ba quy tắc

Ta tìm một hàm $m$ gán cho mọi tập con $A \subseteq \mathbb{R}$ một số $m(A) \in [0, \infty]$, với ba tính chất.

1. (L1) Nó mở rộng độ dài: $m(I) = b - a$ với mọi khoảng $I$ có hai đầu mút $a \le b$.
2. (L2) Nó không phụ thuộc vị trí: $m(A + x) = m(A)$ với mọi $A$ và mọi $x \in \mathbb{R}$, trong đó $A + x = \{a + x : a \in A\}$.
3. (L3) Nó cộng được theo dãy: $m\left(\bigcup_n A_n\right) = \sum_n m(A_n)$ với mọi dãy các tập rời nhau $A_1, A_2, \dots$.

Các quy tắc L2 và L3 có những tên gọi mà cuốn sách này dùng cho mọi độ đo.

::: definition def:riem-translation-invariant (Tính bất biến tịnh tiến và tính cộng tính đếm được)
Cho $\mathcal{A}$ là một họ các tập con của $\mathbb{R}$, và cho $m \colon \mathcal{A} \to [0, \infty]$.

1. Hàm $m$ là **bất biến tịnh tiến** nếu $A + x \in \mathcal{A}$ và $m(A + x) = m(A)$ với mọi $A \in \mathcal{A}$ và $x \in \mathbb{R}$.
2. Hàm $m$ là **cộng tính đếm được** nếu $m\left(\bigcup_{n=1}^\infty A_n\right) = \sum_{n=1}^\infty m(A_n)$ mỗi khi $A_1, A_2, \dots$ là các tập rời nhau trong $\mathcal{A}$ có hợp nằm trong $\mathcal{A}$.
:::

Quy tắc cho hữu hạn tập rời nhau được gọi là tính cộng tính hữu hạn. Nó suy ra từ L3 khi $m(\emptyset) = 0$: lấy $A_n = \emptyset$ với mọi $n$ sau tập cuối cùng. Và $m(\emptyset) = 0$ suy ra từ L1, vì $\emptyset = (0, 0)$ là một khoảng có hai đầu mút bằng nhau.

## Các quy tắc cho ta gì

Các quy tắc quyết định nhiều độ dài trước khi ta biết chúng có thể cùng đúng hay không.

::: proposition prop:riem-wish-consequences (Hệ quả của ba quy tắc)
Cho $m$ xác định trên mọi tập con của $\mathbb{R}$ và thỏa mãn L1 và L3. Khi đó:

1. nếu $A \subseteq B$ thì $m(A) \le m(B)$;
2. mọi tập đếm được $A$ có $m(A) = 0$;
3. nếu $A_1 \subseteq A_2 \subseteq \dots$, thì $m\left(\bigcup_n A_n\right) = \lim_{n \to \infty} m(A_n)$.
:::

::: proof
Với 1, $B$ là hợp rời của $A$ và $B \setminus A$, nên $m(B) = m(A) + m(B \setminus A) \ge m(A)$ theo tính cộng tính hữu hạn. Với 2, một điểm $\{x\} = [x, x]$ là một khoảng có độ dài $0$, và một tập đếm được là hợp rời của đếm được điểm, nên L3 cho $m(A) = 0$. Với 3, đặt $B_1 = A_1$ và $B_n = A_n \setminus A_{n-1}$ với $n \ge 2$. Các tập $B_n$ rời nhau, $B_1 \cup \dots \cup B_n = A_n$, và hợp của chúng là $\bigcup_n A_n$. Theo L3 và tính cộng tính hữu hạn,
$$ m\left(\bigcup_n A_n\right) = \sum_{n=1}^\infty m(B_n) = \lim_{N \to \infty} \sum_{n=1}^{N} m(B_n) = \lim_{N \to \infty} m(A_N) . $$
:::

Phần 2 cho $m(\mathbb{Q} \cap [0, 1]) = 0$, như trong @prop:riem-rationals-null. Phần 3 là ví dụ tính toán ở dạng tổng quát. Với nó, các lát cắt của một giới hạn hành xử tốt: nếu $f_n$ tăng tới $f$, thì các tập $\{f_n > t\}$ tăng tới $\{f > t\}$ theo @eq:riem-union-of-slices, nên
$$ m(\{ f > t \}) = \lim_{n \to \infty} m(\{ f_n > t \}) \qquad \text{với mọi } t . $$
Khi đó mỗi lớp của @eq:riem-layer-cake ứng với $f_n$ dần tới lớp ứng với $f$. Đây là cơ chế của định lý hội tụ đơn điệu, mà Chương 6 chứng minh.

Riêng tính cộng tính hữu hạn chỉ cho $\mathbb{Q} \cap [0, 1]$ các cận $0$ và $1$, và chỉ cho các lát cắt của một giới hạn bất đẳng thức $m(\{f > t\}) \ge \lim_n m(\{f_n > t\})$.

::: check chk:riem-length
1. Dùng ba quy tắc để tìm $m([0, 1] \setminus \mathbb{Q})$ và $m(\mathbb{Q})$.
2. Cho $A_n = [0, 1 - \frac{1}{n}]$. Kiểm tra phần 3 của @prop:riem-wish-consequences với các tập này.
3. Từ L1 và L3, chứng minh rằng $m$ của tập mở $\bigcup_{n \ge 1} (n, n + 2^{-n})$ bằng $1$.
:::
