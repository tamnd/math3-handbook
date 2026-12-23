---
title: "Các quả cầu lấp đầy không gian"
source: content/D5-coding-theory/03-hamming-golay/01-hgol-opening.md
source_hash: "f7199d76"
translator: agent
reviewed_by: ""
---

Một mã sửa được $t$ lỗi có các quả cầu bán kính $t$ quanh các từ mã rời nhau (@thm:chan-correct-detect). Thường thì có nhiều từ không nằm trong quả cầu nào. Các quả cầu có thể lấp đầy toàn bộ không gian không?

::: definition def:hgol-perfect (Mã hoàn hảo)
Cho $A$ là một bảng chữ cái có $q$ chữ cái và cho $0 \le t \le n$. Một mã khối $C \subseteq A^n$ là một **mã hoàn hảo** bán kính $t$ khi mọi từ của $A^n$ nằm trong quả cầu $B(c, t)$ của đúng một từ mã $c$.
:::

::: lean def:hgol-perfect
:::

Mã $[7, 4, 3]$ của A1 có tính chất này với $t = 1$. Mười sáu quả cầu của nó không giao nhau, vì $d = 3$. Mỗi quả cầu có $1 + 7 = 8$ từ, và $16 \cdot 8 = 128 = 2^7$, nên không từ nào bị bỏ sót (@fig:hgol-tiling).

::: figure fig:hgol-tiling {fig=d5-hgol-tiling width=1}
Toàn bộ 128 từ của $\mathbb{F}_2^7$, vẽ thành 16 ngôi sao, mỗi ngôi sao có 8 điểm. Tâm của mỗi ngôi sao là một từ mã của mã $[7, 4]$, in ở bên dưới nó, và 7 điểm xung quanh là các từ ở khoảng cách 1.
:::

Phép đếm này đúng trong trường hợp tổng quát. Cho $C$ có $M \ge 2$ từ mã và khoảng cách tối thiểu $d$.

Nếu $d \ge 2t + 1$ thì các quả cầu bán kính $t$ rời nhau, và chúng chứa $M \, V_q(n, t)$ từ. Vậy $C$ hoàn hảo với bán kính $t$ khi và chỉ khi
$$ M \, V_q(n, t) = q^n . $$ {#eq:hgol-perfect-count}

Ngược lại, nếu $C$ hoàn hảo với bán kính $t$ thì $d = 2t + 1$. Trước hết, cho $c \ne c'$ là hai từ mã với $d(c, c') \le 2t$. Biến $c$ thành $c'$, mỗi lần đổi một chữ cái. Sau $\min(t, d(c, c'))$ lần đổi, ta có một từ cách cả hai từ mã một khoảng không quá $t$, và từ đó nằm trong hai quả cầu. Điều này mâu thuẫn, nên $d \ge 2t + 1$. Nói riêng $t < n$, nên có một từ $y$ có khoảng cách $t + 1$ tới $c$. Từ này nằm trong quả cầu của một từ mã khác $c'$, và $d(c, c') \le (t + 1) + t$. Vậy $d \le 2t + 1$.

Vậy khoảng cách tối thiểu của một mã hoàn hảo có ít nhất hai từ là một số lẻ.

## Các mã hoàn hảo tầm thường

Ba loại mã hoàn hảo không đòi hỏi công sức gì.

1. Toàn bộ không gian $A^n$, với $t = 0$.
2. Một mã chỉ có một từ, với $t = n$.
3. Mã lặp nhị phân có độ dài lẻ $n = 2t + 1$. Một từ có độ dài lẻ có nhiều chữ số 0 hơn chữ số 1, hoặc nhiều chữ số 1 hơn chữ số 0. Vậy đúng một trong hai từ $00 \dots 0$ và $11 \dots 1$ nằm trong khoảng cách $t$.

Chúng được gọi là các mã hoàn hảo tầm thường. Một mã lặp độ dài $n \ge 3$ trên một bảng chữ cái có $q \ge 3$ chữ cái thì không hoàn hảo. Với $n$ chẵn, khoảng cách $d = n$ của nó là số chẵn. Với $n = 3$, từ $012$ có khoảng cách ít nhất 2 tới mọi từ $aaa$, và @chk:hgol-opening xét các độ dài lẻ còn lại.

## Bộ giải mã của một mã hoàn hảo làm gì

Một mã hoàn hảo giải mã mỗi từ nhận được $y$ thành từ mã có quả cầu chứa $y$. Nó không bao giờ báo thất bại. Nếu xảy ra không quá $t$ lỗi thì kết quả đúng. Nếu xảy ra nhiều hơn $t$ lỗi thì $y$ nằm ngoài quả cầu của từ đã gửi, nên kết quả luôn sai.

Với kênh nhị phân đối xứng, điều này cho một công thức chính xác thay cho một cận. Xác suất để kết quả sai là
$$ 1 - \sum_{i=0}^{t} \binom{n}{i} p^i (1 - p)^{n - i} . $$ {#eq:hgol-fail}
Tại $p = 0.01$, mã $[7, 4]$ thất bại với xác suất $0.0020$. Bốn bit gửi đi không qua mã hóa đến nơi với một lỗi với xác suất $1 - 0.99^4 = 0.039$.

::: pitfall pit:hgol-perfect-best (Hoàn hảo là chuyện đếm)
Chữ “hoàn hảo” nói rằng các quả cầu lấp đầy không gian. Nó không nói rằng mã đó là mã tốt nhất cho một kênh. Mã Hamming độ dài 127 là mã hoàn hảo, nhưng tại $p = 0.01$ nó thất bại với xác suất $0.36$. Phần lớn các mã tốt trong tập này không hoàn hảo.
:::

Theo @eq:hgol-perfect-count, số $V_q(n, t)$ phải chia hết $q^n$. Với $q = 2$ và $t = 1$, điều này nói rằng $n + 1$ là một lũy thừa của 2. Mục tiếp theo chỉ ra rằng với mọi $n \ge 3$ như vậy đều có một mã.

::: check chk:hgol-opening
1. Một mã hoàn hảo nhị phân với $t = 1$ có thể có độ dài 6 không? Có thể có độ dài 31 không, và khi đó nó có bao nhiêu từ?
2. Một mã hoàn hảo có 2 từ và độ dài 9 trên một bảng chữ cái nhị phân. Tìm $t$ và $d$.
3. Cho $n = 2t + 1 \ge 3$ và $q \ge 3$. Tìm một từ của $\{0, \dots, q - 1\}^n$ có khoảng cách lớn hơn $t$ tới mọi từ $aa \dots a$.
:::
