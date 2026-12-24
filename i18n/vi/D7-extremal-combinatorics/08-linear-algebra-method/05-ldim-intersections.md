---
title: "Ít kích thước giao"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/05-ldim-intersections.md
source_hash: "aee1536f"
translator: agent
reviewed_by: ""
---

## Hai định lý với một chứng minh

Trong @thm:ldim-fisher, giao của hai tập chỉ có một kích thước. Bây giờ ta cho phép $s$ kích thước, và mọi thành viên có cùng kích thước $k$. @thm:sset-ekr của Chương 6 thuộc loại này: ở đó kích thước 0 bị cấm, và mọi kích thước $1, \dots, k - 1$ được phép. Số $s$ cho biết gì về họ, nếu ta không biết gì thêm?

::: theorem thm:ldim-ray-chaudhuri-wilson (Ray-Chaudhuri-Wilson)
Cho $0 \le k \le n$, cho $L \subseteq \{0, 1, \dots, k - 1\}$ là một tập gồm $s$ số nguyên, và cho $\mathcal{F}$ là một họ các tập con $k$ phần tử của $[n]$ sao cho $\lvert A \cap B \rvert \in L$ với mọi $A \ne B$ trong $\mathcal{F}$. Khi đó $\lvert \mathcal{F} \rvert \le \binom{n}{s}$.
:::

Đây là **định lý Ray-Chaudhuri-Wilson** [@raychaudhuri1975]. Với $L = \{0, \dots, k - 1\}$ ta có $s = k$, và họ gồm mọi tập $k$ phần tử đạt được cận. Định lý tiếp theo thay các số nguyên bằng các lớp của chúng modulo một số nguyên tố. Đó là **định lý Frankl-Wilson** [@franklwilson1981].

::: theorem thm:ldim-frankl-wilson (Frankl-Wilson)
Cho $p$ là một số nguyên tố, cho $0 \le k \le n$, và cho $L$ là một tập gồm $s$ lớp thặng dư modulo $p$ sao cho $s \le k$ và lớp của $k$ không thuộc $L$. Cho $\mathcal{F}$ là một họ các tập con $k$ phần tử của $[n]$ sao cho lớp của $\lvert A \cap B \rvert$ thuộc $L$ với mọi $A \ne B$ trong $\mathcal{F}$. Khi đó $\lvert \mathcal{F} \rvert \le \binom{n}{s}$.
:::

Trong định lý thứ hai, số các kích thước được phép có thể lớn, mặc dù $s \le p - 1$ nhỏ. Với $p = 3$ và $k = 8$, các kích thước $0, 1, 3, 4, 6, 7$ được phép, và cận là $\binom{n}{2}$.

Công cụ cho cả hai định lý là một ma trận đếm các quan hệ bao hàm. Cho $\mathcal{F}$ là một họ các tập con $k$ phần tử của $[n]$. Với $0 \le i \le k$, *ma trận bao hàm* $N_i$ có một hàng cho mỗi $I \in \binom{[n]}{i}$ và một cột cho mỗi $A \in \mathcal{F}$. Phần tử tương ứng bằng 1 nếu $I \subseteq A$, và bằng 0 nếu không. Vậy $N_0$ là một hàng gồm các số 1, và $N_1$ có các cột là vectơ liên thuộc của các thành viên. Mọi phần tử đều là số nguyên, và ta tính mọi hạng trên trường $\mathbb{Q}$.

::: lemma lem:ldim-inclusion (Hai tính chất của ma trận bao hàm)
Cho $\mathcal{F}$ là một họ các tập con $k$ phần tử của $[n]$.

1. Với $0 \le i \le k$, phần tử của $N_i^{\mathsf T} N_i$ tại $(A, B)$ là $\binom{\lvert A \cap B \rvert}{i}$.
2. Với $0 \le i \le s \le k$, mỗi hàng của $N_i$ là một tổ hợp tuyến tính của các hàng của $N_s$, trên $\mathbb{Q}$.
:::

::: proof
Phần tử tại $(A, B)$ trong phần 1 là số các tập $i$ phần tử $I$ với $I \subseteq A$ và $I \subseteq B$. Đó là các tập con $i$ phần tử của $A \cap B$.

Để chứng minh phần 2, hãy cố định một tập $i$ phần tử $I$, và cộng các hàng của $N_s$ ứng với các tập $s$ phần tử $S \supseteq I$. Phần tử của tổng tại $A$ là số các tập $s$ phần tử $S$ với $I \subseteq S \subseteq A$. Nếu $I \not\subseteq A$ thì số này bằng 0. Nếu $I \subseteq A$ thì đó là số cách chọn $s - i$ phần tử còn lại của $S$ trong $A \setminus I$, tức là $\binom{k-i}{s-i}$. Vậy tổng này bằng $\binom{k-i}{s-i}$ lần hàng $I$ của $N_i$. Vì $i \le s \le k$, số này ít nhất là 1, và ta có thể chia cho nó trong $\mathbb{Q}$.
:::

::: proof {of=thm:ldim-ray-chaudhuri-wilson}
Đặt $f(x) = \prod_{l \in L} (x - l)$. Đây là một đa thức bậc $s$ với hệ số nguyên. Ta viết nó thành một tổ hợp của các hệ số nhị thức,

$$ f(x) = \sum_{i=0}^{s} a_i \binom{x}{i} \quad \text{với các số nguyên } a_0, \dots, a_s . $$ {#eq:ldim-binomial-basis}

Điều này làm được, bằng quy nạp theo số nhân tử. Tích rỗng là $\binom{x}{0}$, và $(x - l) \binom{x}{i} = (i + 1) \binom{x}{i+1} + (i - l) \binom{x}{i}$.

Ta định nghĩa $M = \sum_{i=0}^{s} a_i N_i^{\mathsf T} N_i$. Đây là một ma trận vuông nguyên có một hàng và một cột cho mỗi thành viên của $\mathcal{F}$. Theo @lem:ldim-inclusion và @eq:ldim-binomial-basis, phần tử của nó tại $(A, B)$ là $f(\lvert A \cap B \rvert)$. Với $A \ne B$, phần tử này bằng 0, vì $\lvert A \cap B \rvert \in L$. Với $A = B$, phần tử này là $f(k)$, và $f(k) \ne 0$ vì $k \notin L$. Vậy $M$ là một bội khác không của ma trận đơn vị, và hạng của nó là $\lvert \mathcal{F} \rvert$.

Mỗi hàng của $M$ là một tổ hợp của các hàng của $N_0, \dots, N_s$. Ở đây $s \le k$, vì $L$ có $s$ phần tử trong $\{0, \dots, k - 1\}$. Theo @lem:ldim-inclusion, mọi hàng này nằm trong không gian hàng của $N_s$ trên $\mathbb{Q}$. Vậy $\lvert \mathcal{F} \rvert = \operatorname{rank} M \le \operatorname{rank} N_s \le \binom{n}{s}$.
:::

::: proof {of=thm:ldim-frankl-wilson}
Với mỗi lớp trong $L$, hãy chọn đại diện $l \in \{0, \dots, p - 1\}$, và định nghĩa $f$, các số nguyên $a_i$ và ma trận nguyên $M$ như trong chứng minh trước. Phần tử của $M$ tại $(A, B)$ vẫn là $f(\lvert A \cap B \rvert)$. Với $A \ne B$, có một nhân tử chia hết cho $p$, nên phần tử này chia hết cho $p$. Với $A = B$, phần tử này là $f(k) = \prod_l (k - l)$. Không nhân tử nào chia hết cho $p$, và $p$ là số nguyên tố, nên $f(k)$ không chia hết cho $p$.

Vậy modulo $p$, ma trận $M$ là một bội khác không của ma trận đơn vị, và $\det M$ không chia hết cho $p$. Khi đó $\det M \ne 0$ trong tập các số nguyên, và $M$ có hạng $\lvert \mathcal{F} \rvert$ trên $\mathbb{Q}$. Bước cuối giống như trước, vì $s \le k$ là giả thiết: không gian hàng của $M$ trên $\mathbb{Q}$ nằm trong không gian hàng của $N_s$, nên $\lvert \mathcal{F} \rvert \le \binom{n}{s}$.
:::

Chứng minh thứ hai dùng hai trường. Số nguyên tố $p$ cho thấy định thức khác 0. Hạng được tính trên $\mathbb{Q}$, nơi ta có thể chia cho $\binom{k-i}{s-i}$. Số này có thể chia hết cho $p$, nên bước thứ hai có thể không còn đúng trên $\mathbb{F}_p$.

::: pitfall pit:ldim-rank-mod-p (Đừng tính hạng modulo $p$)
Cho $\mathcal{F}$ là họ gồm cả 10 bộ ba trong $[5]$. Ma trận $N_2$ có 10 hàng và 10 cột. Trên $\mathbb{Q}$, hạng của nó là 10, nhưng trên $\mathbb{F}_2$, hạng của nó chỉ là 6. Điều kiện $s \le k$ cũng cần thiết. Với $k = 1$, $p = 5$ và $L = \{0, 2\}$, hai tập $\{1\}$ và $\{2\}$ trong $[2]$ được phép. Ta có $s = 2$ và $\binom{2}{2} = 1$, nên cận sẽ sai.
:::

@fig:ldim-intersections cho thấy các ma trận của chứng minh cho cùng họ bộ ba này.

::: figure fig:ldim-intersections {fig=d7-ldim-intersections width=1}
Họ gồm cả 10 bộ ba trong $[5]$ với $L = \{1, 2\}$. Bên trái: ma trận bao hàm $N_2$. Các hàng của nó là 10 cặp và các cột là 10 bộ ba, và một ô được tô là một số 1. Ở giữa: $N_2^{\mathsf T} N_2$, có các phần tử bằng 3 trên đường chéo, bằng 1 với hai bộ ba có 2 phần tử chung, và bằng 0 với hai bộ ba có 1 phần tử chung. Bên phải: tổ hợp $M = 2 N_2^{\mathsf T} N_2 - 2 N_1^{\mathsf T} N_1 + 2 N_0^{\mathsf T} N_0$ là hai lần ma trận đơn vị, nên định thức của nó là $2^{10} \ne 0$.
:::

::: example ex:ldim-triples (Mọi bộ ba trong $[5]$)
Hai bộ ba khác nhau trong $[5]$ có 1 hoặc 2 phần tử chung, nên $L = \{1, 2\}$ và $s = 2$. Cận là $\binom{5}{2} = 10$, và cận này đạt được. Ở đây $f(x) = (x - 1)(x - 2) = 2 \binom{x}{2} - 2 \binom{x}{1} + 2 \binom{x}{0}$. Với $x = 3$, giá trị là $6 - 6 + 2 = 2$, với $x = 2$ là $2 - 4 + 2 = 0$, và với $x = 1$ là $0 - 2 + 2 = 0$. Đó là các số trong phần bên phải của @fig:ldim-intersections.
:::

## Các cận nói gì

Với $n$ lớn, cận của @thm:ldim-ray-chaudhuri-wilson có cấp $n^s$, và không phụ thuộc vào $k$. Một họ đơn giản cho thấy cấp này có thể là đúng. Với $L = \{0, 1\}$ và $k = 3$, xét các bộ ba đôi một có không quá một điểm chung. Mỗi bộ ba dùng 3 cặp, và không cặp nào được dùng hai lần. Vậy có không quá $\frac13 \binom{n}{2}$ bộ ba, và có những hệ bộ ba có kích thước này với vô hạn giá trị $n$. Cận $\binom{n}{2}$ có cấp đúng và có một hằng số lớn gấp 3 lần. Với các tập $L$ khác, cấp đúng có thể nhỏ hơn $n^s$.

Dấu bằng xảy ra trong một trường hợp đặc biệt với $n = 23$ và $k = 7$. Có 253 tập 7 phần tử trong $[23]$ sao cho hai tập bất kỳ trong số đó có 1 hoặc 3 phần tử chung, và $253 = \binom{23}{2}$. Đó là hệ Steiner với các tham số $(4, 7, 23)$. Ta phát biểu điều này mà không chứng minh [@witt1938; @raychaudhuri1975].

Các cận này so với Chương 6 thì thế nào? Với $n \ge 2k$, @thm:sset-ekr cho $\binom{n-1}{k-1}$ đối với các họ có $L = \{1, \dots, k - 1\}$. Định lý của mục này cho $\binom{n}{k-1}$, và số này lớn gấp $\frac{n}{n-k+1}$ lần. Vậy với cả đoạn các kích thước, định lý cũ tốt hơn. Sức mạnh của các cận mới là chúng dùng được cho mọi tập $L$, và một số nguyên tố có thể gom nhiều kích thước vào ít lớp.

Các thành viên cũng có thể có kích thước khác nhau. Khi đó cận là $\sum_{i \le s} \binom{n}{i}$, và @exr:ldim-nonuniform chứng minh điều này bằng đa thức thay vì ma trận. Với một môđun không phải là số nguyên tố, tích $\prod_l (k - l)$ có thể chia hết cho môđun mặc dù không nhân tử nào chia hết cho nó. Chứng minh không còn đúng ở chỗ này, và cận cũng sai: xem @exr:ldim-mod-six.

::: check chk:ldim-intersections
1. @thm:ldim-ray-chaudhuri-wilson và @thm:ldim-fisher nói gì về các tập 4 phần tử trong $[n]$ mà hai tập bất kỳ có đúng 2 phần tử chung?
2. Cho $p = 2$ và cho $k$ lẻ. Tập $L = \{0\}$ cho luật nào về các giao, và cận là bao nhiêu?
3. Với $L = \{0, 2\}$, hãy viết $f(x) = x(x - 2)$ dưới dạng @eq:ldim-binomial-basis.
:::
