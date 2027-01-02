---
title: "Lại công thức độ dài móc"
source: content/D6-algebraic-combinatorics/01-partitions-tableaux/06-ptab-hook-formula.md
source_hash: "52963310"
translator: agent
reviewed_by: ""
---

Định lý của Hillman và Grassl đếm các cách điền có nhiều số bằng nhau. Các bảng Young chuẩn có các số khác nhau. Mục này chỉ ra rằng với các tổng lớn, các số bằng nhau không quan trọng, và từ đó nhận được công thức độ dài móc. Cùng lập luận đó đo một khối trong $\mathbb{R}^n$.

## Từ không ngặt đến ngặt

Cho $\lambda \vdash n$. Một phân hoạch phẳng ngược có $n$ số khác nhau là một bảng Young chuẩn cùng với một tập $n$ số. Bảng Young cho biết số nhỏ nhất đứng ở đâu, số nhỏ thứ hai đứng ở đâu, và cứ thế. Nếu hầu hết các cách điền lớn đều có các số khác nhau, thì chuỗi của @thm:ptab-hillman-grassl sẽ gần bằng $f^\lambda$ nhân với chuỗi của các tập số. Ta làm cho điều này chính xác bằng một giới hạn $q \to 1$.

::: theorem thm:ptab-hook-volume (Độ dài móc, bảng Young và thể tích) {lean="none: Mathlib không có công thức độ dài móc"}
Cho $n \geq 0$ và $\lambda \vdash n$.

1. Số các bảng Young chuẩn có hình dạng $\lambda$ là $f^\lambda = \dfrac{n!}{\prod_{c \in \lambda} h(c)}$.
2. Với $n \geq 1$, gọi $V_\lambda \subseteq [0, 1]^n$ là tập mọi cách điền các ô của $\lambda$ bằng các số thực từ $0$ đến $1$, không giảm dọc theo các hàng và không giảm xuống dưới theo các cột. Thể tích của $V_\lambda$ là $\prod_{c \in \lambda} \dfrac{1}{h(c)}$.
:::

Kế hoạch của chứng minh có bốn bước:

1. Tách chuỗi của mọi phân hoạch phẳng ngược thành phần $S(q)$ có $n$ số khác nhau và phần còn lại $R(q)$.
2. Tính $S(q)$: nó là $f^\lambda$ nhân với một tích chỉ phụ thuộc vào $n$.
3. Chặn $R(q)$ bằng các cách điền có hai số bằng nhau ở hai ô cố định.
4. Nhân với $(1 - q)^n$ và cho $q$ dần đến 1 từ bên dưới. Phần còn lại dần đến 0.

::: proof
*Phần 1.* Với $n = 0$ và $n = 1$, cả hai vế đều bằng 1. Cho $n \geq 2$. Ta viết

$$
\prod_{c \in \lambda} \frac{1}{1 - q^{h(c)}} = \sum_\pi q^{\lvert \pi \rvert} = S(q) + R(q) ,
$$ {#eq:ptab-split}

trong đó $S(q)$ là tổng theo các $\pi$ có $n$ số khác nhau, còn $R(q)$ là tổng theo các $\pi$ còn lại. Mọi hệ số đều $\geq 0$. Với một số thực $q$ thỏa mãn $0 < q < 1$, tích ở vế trái là một tích các chuỗi hình học hội tụ. Vậy cả ba chuỗi đều hội tụ với các $q$ như vậy, và ta có thể xem chúng như các hàm số.

*Phần ngặt.* Giả sử $\pi$ có các số khác nhau $a_1 < a_2 < \cdots < a_n$. Viết $k$ vào ô chứa số $a_k$. Ta được một bảng Young chuẩn, vì các số của $\pi$ tăng ngặt dọc theo các hàng và các cột. Ngược lại, một bảng Young chuẩn và các số $0 \leq a_1 < \cdots < a_n$ cho một $\pi$ như vậy. Các số $b_k = a_k - (k - 1)$ thỏa mãn $0 \leq b_1 \leq \cdots \leq b_n$, và mọi dãy như vậy đều xuất hiện. Tổng các $a_k$ bằng tổng các $b_k$ cộng với $0 + 1 + \cdots + (n - 1)$. Các dãy $b$ là các phân hoạch phẳng ngược có hình dạng $(n)$, với hàm sinh $\prod_{i=1}^n \frac{1}{1 - q^i}$. Vậy

$$
S(q) = f^\lambda \, q^{n(n-1)/2} \prod_{i=1}^n \frac{1}{1 - q^i} .
$$ {#eq:ptab-strict}

*Phần còn lại.* Một cách điền $\pi$ trong $R(q)$ có hai số bằng nhau ở hai ô khác nhau. Cố định hai ô, và đếm mọi cách điền các ô của $\lambda$ bằng các số nguyên $\geq 0$, không đòi hỏi điều kiện thứ tự nào, có hai số bằng nhau ở hai ô này. Hàm sinh của chúng là $\frac{1}{(1 - q)^{n-2}(1 - q^2)}$, vì giá trị chung được tính hai lần. Có $\binom{n}{2}$ cặp ô. Vậy với $0 < q < 1$

$$
0 \leq R(q) \leq \binom{n}{2} \frac{1}{(1 - q)^{n-2} (1 - q^2)} .
$$ {#eq:ptab-rest}

*Giới hạn.* Nhân với $(1 - q)^n$. Với mỗi $h \geq 1$

$$ \frac{1 - q}{1 - q^h} = \frac{1}{1 + q + \cdots + q^{h-1}} \longrightarrow \frac{1}{h} \qquad (q \to 1) . $$

Vậy vế trái của @eq:ptab-split dần đến $\prod_c \frac{1}{h(c)}$. Theo @eq:ptab-strict, $(1 - q)^n S(q)$ dần đến $f^\lambda \cdot \frac{1}{1 \cdot 2 \cdots n} = \frac{f^\lambda}{n!}$. Theo @eq:ptab-rest

$$ 0 \leq (1 - q)^n R(q) \leq \binom{n}{2} \frac{(1 - q)^2}{1 - q^2} = \binom{n}{2} \frac{1 - q}{1 + q} \longrightarrow 0 . $$

Do đó $\prod_c \frac{1}{h(c)} = \frac{f^\lambda}{n!}$.

*Phần 2.* Ta dùng thể tích như trong A1: một ma trận thực $A$ nhân các thể tích với $\lvert \det A \rvert$ (@thm:det-volume). Cho $i \neq j$, và xét ánh xạ tuyến tính của $\mathbb{R}^n$ thay tọa độ $x_j$ bằng $x_i$. Định thức của nó là 0, và nó giữ cố định các điểm của hình lập phương có $x_i = x_j$. Vậy các điểm này có thể tích 0, và mọi điểm của hình lập phương có hai tọa độ bằng nhau cũng vậy. Các điểm còn lại của hình lập phương chia thành $n!$ lớp, mỗi lớp ứng với một thứ tự của các tọa độ theo độ lớn. Một hoán vị các tọa độ mang một lớp thành một lớp khác, và định thức của nó là $\pm 1$. Vậy mỗi lớp có thể tích $\frac{1}{n!}$. Một điểm có các tọa độ khác nhau nằm trong $V_\lambda$ khi và chỉ khi thứ tự của các tọa độ của nó cho một bảng Young chuẩn có hình dạng $\lambda$. Vậy $V_\lambda$ có thể tích $\frac{f^\lambda}{n!}$, và phần 1 cho tích.
:::

Đây là một chứng minh thứ hai của @thm:ytab-hook-length, và nó không dùng gì từ chứng minh thứ nhất. Nó cũng trả lời câu hỏi của @sec:ptab-opening. Số $\frac{1}{h(c)}$ không phải là xác suất của một biến cố tại ô $c$. Nó đến từ một tọa độ riêng của ô đó. Trong bảng $m_\pi$ của một cách điền, các số nguyên $m_\pi(c)$ là tự do, và số nguyên tại $c$ tốn $h(c)$ đơn vị cỡ cho mỗi bước. Trong giới hạn, mỗi ô cho thừa số $\frac{1}{h(c)}$, và các thừa số của các tọa độ tự do nhân với nhau.

::: example ex:ptab-staircase (Hình bậc thang cỡ 10) {lean="none: một ví dụ tính cụ thể"}
Các độ dài móc của $(4, 3, 2, 1)$ là $7, 5, 3, 1$ và $5, 3, 1$ và $3, 1$ và $1$. Tích của chúng là $105 \cdot 15 \cdot 3 = 4725$. Vậy

$$ f^{(4, 3, 2, 1)} = \frac{10!}{4725} = \frac{3628800}{4725} = 768 . $$

Một cách điền hình dạng này bằng các số ngẫu nhiên từ $[0, 1]$ đúng thứ tự với xác suất $\frac{1}{4725}$.
:::

@fig:ptab-simplex cho thấy hình dạng nhỏ nhất có hai bảng Young chuẩn.

::: figure fig:ptab-simplex {fig=d6-ptab-simplex width=0.8}
Khối $V_{(2, 1)}$ trong hình lập phương đơn vị. Các tọa độ là $x$ ở ô $(1, 1)$, $y$ ở ô $(1, 2)$ và $z$ ở ô $(2, 1)$, với $x \leq y$ và $x \leq z$. Khối này là một hình chóp có đáy là hình vuông $x = 0$ và đỉnh là $(1, 1, 1)$. Mặt phẳng $y = z$ cắt nó thành hai đơn hình, mỗi đơn hình ứng với một bảng Young chuẩn.
:::

Với hình dạng này, các độ dài móc là $3, 1, 1$, và thể tích là $\frac{1}{3}$. Đây là thể tích của một hình chóp có đáy diện tích 1 và chiều cao 1. Hai đơn hình $x < y < z$ và $x < z < y$ mỗi đơn hình có thể tích $\frac{1}{6}$.

::: check chk:ptab-hook-formula
1. Tính $f^{(4, 2)}$ và $f^{(3, 3)}$ bằng công thức.
2. Với $\lambda = (1, 1)$, viết ra $S(q)$ và $R(q)$, và kiểm tra rằng $S(q) + R(q) = \frac{1}{(1 - q)(1 - q^2)}$.
3. Chọn ngẫu nhiên ba số $x, y, z$ từ $[0, 1]$. Xác suất để $x$ là số nhỏ nhất là bao nhiêu? Khối nào của mục này có thể tích này?
:::
