---
title: "Mã số học"
source: content/P5-information-theory/05-source-coding/07-srcd-arithmetic.md
source_hash: "739e0619"
translator: agent
reviewed_by: ""
---

Ta muốn mã hóa cả một văn bản $x^n = x_1 x_2 \ldots x_n$ như một chữ cái của bảng chữ cái $\mathcal{X}^n$. Các từ có độ dài $n$ được xếp theo thứ tự từ điển: thứ tự của hai từ do vị trí đầu tiên mà chúng khác nhau quyết định. Đoạn của văn bản là một khoảng có độ dài $p(x^n)$. Ta tìm khoảng này theo từng chữ cái.

Với mỗi quá khứ $x^{i-1}$, một mô hình cho một phân phối $p(\cdot \mid x^{i-1})$ của chữ cái tiếp theo. Theo @eq:entr-word, khi đó $p(x^n) = \prod_i p(x_i \mid x^{i-1})$ là một phân phối trên $\mathcal{X}^n$. Mô hình có thể là phân phối thật của một nguồn hoặc một phỏng đoán bất kỳ, chẳng hạn một xích Markov. Bắt đầu với khoảng $[0, 1)$. Ở mỗi bước, cắt khoảng của $x^{i-1}$ thành các đoạn cho các chữ cái, theo thứ tự của bảng chữ cái và tỉ lệ với các số $p(a \mid x^{i-1})$. Giữ lại đoạn của chữ cái $x_i$. Khoảng của $x^i$ là $I(x^i) = [F(x^i), F(x^i) + p(x^i))$ với
$$ F(x^i) = F(x^{i-1}) + p(x^{i-1}) \sum_{a < x_i} p(a \mid x^{i-1}) , \qquad p(x^i) = p(x^{i-1}) \, p(x_i \mid x^{i-1}) , $$ {#eq:srcd-refine}
và với $F(x^0) = 0$, $p(x^0) = 1$. Bổ đề tiếp theo cho mỗi khoảng một từ.

::: lemma lem:srcd-dyadic (Một từ bên trong một khoảng) {lean="none: chưa có trong Mathlib ở dạng này"}
Cho $[s, s + \delta) \subseteq [0, 1)$ với $\delta > 0$, và đặt $\ell = \lceil \log \frac1\delta \rceil + 1$. Đặt $z = 2^{-\ell} \lceil 2^\ell s \rceil$, tức là bội đầu tiên của $2^{-\ell}$ tại $s$ hoặc sau $s$. Khi đó $[z, z + 2^{-\ell}) \subseteq [s, s + \delta)$. Khoảng này là khoảng $J(u)$ của một từ $u$ gồm $\ell$ bit.
:::

::: proof
Ta có $s \le z < s + 2^{-\ell}$ và $2 \cdot 2^{-\ell} \le \delta$. Vậy $z + 2^{-\ell} < s + 2 \cdot 2^{-\ell} \le s + \delta \le 1$. Do đó $2^\ell z$ là một số nguyên từ 0 đến $2^\ell - 1$, và $u$ là số này, viết bằng $\ell$ bit.
:::

::: theorem thm:srcd-arithmetic (Mã số học) {lean="none: chưa có trong Mathlib"}
Cho $p(x^n)$ là phân phối của một mô hình trên $\mathcal{X}^n$. Với mỗi văn bản có $p(x^n) > 0$, gọi $c(x^n)$ là từ của @lem:srcd-dyadic cho khoảng $I(x^n)$ của văn bản. Khi đó $c(x^n)$ có
$$ \ell(x^n) = \Big\lceil \log \frac1{p(x^n)} \Big\rceil + 1 < \log \frac1{p(x^n)} + 2 $$
bit. Với $n$ cố định, các từ này lập thành một mã tiền tố. Nếu $X^n$ có phân phối của mô hình, thì độ dài trung bình nhỏ hơn $H(X^n) + 2$.
:::

::: proof
Các khoảng $I(x^n)$ của các văn bản khác nhau có độ dài $n$ không có điểm chung: tại vị trí đầu tiên mà hai văn bản khác nhau, @eq:srcd-refine giữ lại hai đoạn khác nhau. Theo @lem:srcd-dyadic, mỗi $J(c(x^n))$ nằm bên trong $I(x^n)$. Theo @lem:srcd-intervals, không từ nào là đoạn đầu của một từ khác. Trung bình của $\log \frac1{p(X^n)}$ là $H(X^n)$.
:::

Một mã loại này là một **mã số học**. Nếu phân phối thật là $q$ và mô hình có phân phối $p$, thì độ dài trung bình nằm giữa $H + D(q \,\Vert\, p)$ và $H + D(q \,\Vert\, p) + 2$, trong đó $H$ là entropy của $q$ trên $\mathcal{X}^n$. (Mỗi văn bản xuất hiện phải có xác suất dương trong mô hình.) Vậy một phân phối trên các văn bản và một mã cho các văn bản gần như là cùng một thứ. Một phân phối cho một mã cần nhiều hơn $\log(1/p(x^n))$ không quá 2 bit. Ngược lại, từ một mã giải mã được duy nhất, ta được các số $2^{-\ell(x^n)}$ có tổng không vượt quá 1. Mục 6.3 dùng điều này để chọn một mô hình cho một nguồn chưa biết.

::: example ex:srcd-abac (Từ abac)
Cho các chữ cái độc lập và có các xác suất $p(a) = 0.6$, $p(b) = 0.3$, $p(c) = 0.1$. Các khoảng cho văn bản $abac$ là

| Văn bản đến lúc này | Khoảng | Độ rộng |
| --- | --- | --- |
| $a$ | $[0, 0.6)$ | 0.6 |
| $ab$ | $[0.36, 0.54)$ | 0.18 |
| $aba$ | $[0.36, 0.468)$ | 0.108 |
| $abac$ | $[0.4572, 0.468)$ | 0.0108 |

Ta có $\log(1/0.0108) = 6.53$, nên $\ell = 8$. Bây giờ $2^8 \cdot 0.4572 = 117.04$, và số nguyên tiếp theo là 118. Số này có các bit 01110110, và đây là từ mã. Khoảng của từ mã là $[0.4609, 0.4648)$. @fig:srcd-arithmetic cho thấy bốn bước.
:::

::: figure fig:srcd-arithmetic {fig=p5-srcd-arithmetic width=1.0}
Bốn lần chia nhỏ cho văn bản $abac$. Mỗi hàng cho thấy khoảng của văn bản đến lúc này, kéo giãn ra hết chiều rộng, và ba đoạn của khoảng. Đoạn tô màu là khoảng của hàng tiếp theo. Thanh ở dưới hàng cuối cùng là khoảng của từ mã 01110110.
:::

## Cách đọc lại văn bản

Bên đọc biết mô hình, số $n$ và các bit. Gọi $t$ là số có các chữ số là từ mã, rồi đến hữu hạn chữ số khác, chẳng hạn của văn bản tiếp theo trong tệp. Khi đó $t \in J(c(x^n)) \subseteq I(x^n)$. Các khoảng của các đoạn đầu của văn bản chứa $I(x^n)$, nên $t \in I(x^i)$ với mỗi $i \le n$. Bên đọc đi theo cùng các bước ấy. Nếu bên đọc biết $x^{i-1}$, thì bên đọc cắt $I(x^{i-1})$ thành cùng các đoạn đó và tìm đoạn chứa $t$. Đoạn này là đoạn của $x_i$, vì các đoạn không có điểm chung.

Các từ của những văn bản có độ dài khác nhau có thể là đoạn đầu của nhau. Chẳng hạn, văn bản $a$ và văn bản $aa$ có các khoảng với cùng đầu mút trái. Với phân phối của @ex:srcd-abac, chúng có các từ 00 và 000. Vậy bên đọc phải biết $n$. Ta có thể viết $n$ ở trước văn bản, hoặc thêm vào bảng chữ cái một chữ cái đặc biệt đánh dấu chỗ kết thúc.

## Khối lượng công việc

Với mỗi chữ cái, bên viết cần tổng $\sum_{a < x_i} p(a \mid x^{i-1})$, rồi hai phép nhân và một phép cộng, theo @eq:srcd-refine. Nếu mô hình cho sẵn các tổng, thì có $2n$ phép nhân và $n$ phép cộng cho cả văn bản. Hãy so sánh với danh sách gồm $\lvert \mathcal{X} \rvert^n$ từ của mã Huffman. Bên đọc còn phải tìm đúng đoạn, với nhiều nhất $\lceil \log \lvert \mathcal{X} \rvert \rceil$ phép so sánh nếu các tổng được cho theo thứ tự.

Nhưng phép đếm này che giấu một điều: các số trở nên dài. Trong ví dụ, độ rộng sau bốn chữ cái cần bốn chữ số thập phân. Nếu mọi xác suất là bội của $2^{-w}$, thì $F(x^i)$ và $p(x^i)$ cần tới $iw$ bit. Một phép tính trên các số như vậy tốn thời gian tăng theo $i$, và cả văn bản tốn thời gian tăng như $n^2$. Mục tiếp theo chỉ giữ $w$ bit của độ rộng mà vẫn hầu như không mất gì.

::: check chk:srcd-arithmetic
1. Tìm khoảng và từ mã của văn bản $ca$ với phân phối của @ex:srcd-abac.
2. Một mô hình cho một chữ cái xác suất 0 sau một quá khứ nào đó, nhưng chữ cái ấy xuất hiện. Khi đó việc mã hóa gặp vấn đề gì?
3. Giả sử mọi chữ cái có xác suất $\frac12$ và bảng chữ cái là $\{0, 1\}$. Từ mã của $x^n$ là gì?
:::
