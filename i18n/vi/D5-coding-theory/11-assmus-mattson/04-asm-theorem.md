---
title: "Định lý Assmus-Mattson"
source: content/D5-coding-theory/11-assmus-mattson/04-asm-theorem.md
source_hash: "689df067"
translator: agent
reviewed_by: ""
---

Cho $C$ là một mã $[n, k, d]_q$ với $k \ge 1$, và cho $T$ là một tập gồm $t$ vị trí. Khi nào thì số từ mã trọng số $w$ khác không tại mọi vị trí của $T$ là như nhau với mọi $T$?

## Hai mã cho mỗi tập

Ta mở rộng hai phép toán của Mục 3.3 cho tập $T$. Gọi $C^T$ là mã đục lỗ: mọi từ mã của $C$ sau khi xóa các chữ cái tại $T$. Gọi $D_T$ là mã đối ngẫu rút ngắn: mọi từ của $C^{\perp}$ bằng 0 trên $T$, sau khi xóa các số 0 này. Cả hai mã đều có độ dài $n - t$ (@fig:asm-shorten).

::: figure fig:asm-shorten {fig=d5-asm-shorten width=1}
Mã $[7, 4, 3]$ và mã đối ngẫu của nó với $T = \{1, 2\}$. Bên trái: 16 từ mã. Bỏ các cột xám đi, chúng tạo thành $C^T$. Bên phải: 8 từ của mã đối ngẫu. Hai từ bằng 0 trên $T$ tạo thành $D_T$ sau khi xóa, và các hàng còn lại có màu xám.
:::

Với $x \in \mathbb{F}_q^{n-t}$, gọi $x_0$ là từ độ dài $n$ có các chữ cái của $x$ bên ngoài $T$ và bằng 0 trên $T$. Tích vô hướng của $x$ với từ đục lỗ của $c$ là $x_0 \cdot c$. Tích này bằng 0 với mọi $c \in C$ khi và chỉ khi $x_0 \in C^{\perp}$, tức là khi $x \in D_T$. Vậy
$$ (C^T)^{\perp} = D_T . $$ {#eq:asm-puncture-dual}

## Định lý

::: theorem thm:asm-assmus-mattson (Định lý Assmus-Mattson) {lean="none: needs the identities of MacWilliams for shortened codes and the solution of a Vandermonde system; the proof is long"}
Cho $C$ là một mã $[n, k, d]_q$ với $k \ge 1$, và cho $1 \le t < d$. Gọi $s$ là số các trọng số khác không khác nhau của $C^{\perp}$ không vượt quá $n - t$. Giả sử $s \le d - t$.

1. Với mỗi $w \ge 1$, số từ mã của $C$ có trọng số $w$ khác không tại mọi vị trí của $T$ là như nhau với mọi tập $T$ gồm $t$ vị trí.
2. Với $1 \le w \le n - t$, điều tương tự đúng cho các từ trọng số $w$ của $C^{\perp}$.

Cho $q = 2$. Khi đó giá của các từ trọng số $w$ tạo thành một $t$-thiết kế với mỗi trọng số khác không $w$ của $C$, và với mỗi trọng số $w$ của $C^{\perp}$ có $t \le w \le n - t$.
:::

**Định lý Assmus-Mattson** [@assmusmattson1969] chỉ cần $d$ và danh sách các trọng số của $C^{\perp}$. Chứng minh tìm các trọng số của $D_T$ trước, rồi đến các trọng số của $C^T$.

::: proof
*Bước 1: kích thước và khoảng cách.* Cho $T$ là một tập gồm $t$ vị trí. Một từ mã bằng 0 bên ngoài $T$ có trọng số không quá $t < d$, nên nó bằng 0. Vậy phép đục lỗ trên $T$ là đơn ánh trên $C$, và $C^T$ có $q^k$ từ. Mỗi từ khác không của $C^T$ có trọng số ít nhất $d - t$, vì có nhiều nhất $t$ chữ cái khác không bị xóa. Theo @eq:asm-puncture-dual và @thm:lcod-dual-dimension, ta có $|D_T| = q^{n-t-k}$.

*Bước 2: các trọng số của $D_T$.* Gọi $w_1, \dots, w_s$ là các trọng số khác không của $C^{\perp}$ không vượt quá $n - t$, và gọi $x_i$ là số từ của $D_T$ có trọng số $w_i$. Các trọng số khác không còn lại không xuất hiện trong $D_T$, vì mã này có độ dài $n - t$. Áp dụng @prop:macw-pless cho mã $D_T$ với $r = 0, \dots, s - 1$. Mã đối ngẫu $C^T$ của nó không có từ nào trọng số $1, \dots, d - t - 1$, và $r \le s - 1 \le d - t - 1$. Vậy ở vế phải chỉ còn lại số hạng $j = 0$. Từ 0 đóng góp 1 vào vế trái khi $r = 0$ và không đóng góp gì khi $r \ge 1$. Ta được
$$ \sum_{i=1}^{s} \binom{w_i}{r} x_i = q^{n-t-k-r} \binom{n - t}{r} (q - 1)^r - \binom{0}{r} \qquad (0 \le r \le s - 1) . $$ {#eq:asm-system}
Đây là $s$ phương trình tuyến tính với $s$ ẩn. Đa thức $\binom{X}{r}$ có bậc $r$ và hệ số cao nhất $1/r!$. Vậy các phép biến đổi hàng biến ma trận $\bigl( \binom{w_i}{r} \bigr)$ thành $\bigl( w_i^r / r! \bigr)$. Theo @prop:rsb-vandermonde, định thức của nó là $\prod_{i<j} (w_j - w_i) / \prod_r r!$, và số này khác 0. Vậy hệ phương trình có đúng một nghiệm. Tập $T$ không xuất hiện trong các phương trình, nên $x_1, \dots, x_s$ là như nhau với mọi $T$.

*Bước 3: các từ của $C^{\perp}$.* Lấy $w = w_i$. Với mỗi từ của $C^{\perp}$ có trọng số $w$, ghi lại tập các vị trí bằng 0 của nó. Ta được một danh sách các tập con $(n - w)$ phần tử với $n - w \ge t$, trong đó một tập có thể xuất hiện nhiều lần. Theo Bước 2, mỗi tập con $t$ phần tử $T$ nằm trong đúng $x_i$ phần tử của danh sách. Vậy @prop:asm-avoid áp dụng được cho danh sách này, với $\lambda = x_i$. Mệnh đề đó nói rằng số phần tử không chứa điểm nào của $T$ là như nhau với mọi $T$. Các phần tử này ứng với các từ khác không tại mọi vị trí của $T$. Điều này chứng minh phần 2. Nếu $w$ không phải là một trọng số của $C^{\perp}$ thì số đó bằng 0.

*Bước 4: các từ của $C$.* Theo Bước 2, phân bố trọng số của $D_T$ là như nhau với mọi $T$. Theo @thm:macw-identity, nó xác định phân bố trọng số của $C^T$. Vậy số $B_m$ các từ của $C^T$ có trọng số $m$ không phụ thuộc vào $T$.

Ta chứng minh phần 1 bằng quy nạp theo $w$. Với $1 \le w < d$, không có từ nào. Cho $w \ge d$, và giả sử phần 1 đúng với mọi trọng số nhỏ hơn. Một từ mã $c$ trở thành một từ trọng số $w - t$ trong $C^T$ khi và chỉ khi nó thuộc một trong các loại sau. Với một $j$ nào đó thỏa $0 \le j \le t$, nó có trọng số $w - t + j$ và có đúng $j$ chữ cái khác không trong $T$. Gọi $N_j(T)$ là số các từ mã như vậy. Khi đó
$$ B_{w-t} = N_t(T) + \sum_{j=0}^{t-1} N_j(T) , $$ {#eq:asm-induction}
và $N_t(T)$ là số trong phần 1. Với $j < t$, trọng số $w' = w - t + j$ nhỏ hơn $w$, và $w' \ge 1$. Nếu có các từ trọng số $w'$ thì $w' \ge d > t$. Theo giả thiết quy nạp, giá của chúng tạo thành một danh sách các tập con $w'$ phần tử. Trong danh sách này, mọi tập con $t$ phần tử đều nằm trong cùng một số phần tử. Cho $I \subseteq T$ có $j$ phần tử. Theo @prop:asm-avoid, số giá chứa $I$ và không giao $T \setminus I$ chỉ phụ thuộc vào $j$ và $w'$. Tổng trên tất cả $\binom{t}{j}$ tập $I$ là $N_j(T)$. Vậy $N_j(T)$ không phụ thuộc vào $T$, và theo @eq:asm-induction, $N_t(T)$ cũng vậy.

*Trường hợp $q = 2$.* Lúc này các từ khác nhau có giá khác nhau. Một từ trọng số $w \ge t$ khác không trên một tập con $t$ phần tử nào đó, nên số chung trong phần 1 hoặc phần 2 ít nhất là 1. Với các trọng số $w \ge 1$ của $C$, ta có $w \ge d > t$. Vậy các giá tạo thành một $t$-thiết kế.
:::

::: example ex:asm-hamming-am (Các mã Hamming độ dài 7 và 8)
Mã đối ngẫu của mã $[7, 4, 3]$ chỉ có một trọng số khác không là 4. Với $t = 2$ ta được $s = 1 = d - t$, nên các từ trọng số 3, 4 và 7 cho các 2-thiết kế, như trong Mục 11.3. Trong @fig:asm-shorten, hệ @eq:asm-system là một phương trình duy nhất $x_1 = 2^{7-2-4} - 1 = 1$.

Mã mở rộng $[8, 4, 4]$ tự đối ngẫu với các trọng số 4 và 8. Với $t = 3$, chỉ có trọng số 4 không vượt quá $8 - 3$, nên lại có $s = 1 = d - t$. 14 từ trọng số 4 cho một 3-thiết kế với $\lambda = 14 \binom{4}{3} / \binom{8}{3} = 1$. Đây là một hệ Steiner $S(3, 4, 8)$.
:::

::: algorithm alg:asm-theorem (Số t lớn nhất của định lý)
1. đầu vào: phân bố trọng số của một mã $C$ với tham số $[n, k, d]_q$ và $k \ge 1$
2. tính phân bố trọng số $(A'_i)$ của $C^{\perp}$ bằng @alg:macw-transform
3. với $t = d - 1, d - 2, \dots, 1$: gọi $s$ là số các $w$ với $1 \le w \le n - t$ và $A'_w > 0$; nếu $s \le d - t$ thì xuất $t$ và dừng
4. đầu ra: 0
:::

## Mã trên các trường lớn hơn

Với $q > 2$, định lý đếm các từ, còn một thiết kế đếm các giá. Hai số đếm này khớp nhau sai khác một thừa số nếu các từ có cùng giá là bội của nhau.

::: proposition prop:asm-qary (Thiết kế từ các mã trên trường lớn hơn) {lean="none: rests on thm:asm-assmus-mattson"}
Cho $C$, $d$, $t$ và $s \le d - t$ như trong @thm:asm-assmus-mattson. Gọi $v_0$ là số nguyên $w \le n$ lớn nhất thỏa
$$ w - \Bigl\lfloor \frac{w + q - 2}{q - 1} \Bigr\rfloor < d . $$ {#eq:asm-v0}
Khi đó giá của các từ trọng số $w$ của $C$ tạo thành một $t$-thiết kế với mỗi trọng số $w$ của $C$ có $d \le w \le v_0$. Điều tương tự đúng cho $C^{\perp}$ và mỗi trọng số $w$ của nó có $t \le w \le n - t$ thỏa @eq:asm-v0 khi thay $d$ bằng khoảng cách tối thiểu của $C^{\perp}$.
:::

::: proof
Số $m(w) = \lfloor (w + q - 2)/(q - 1) \rfloor$ là $w/(q - 1)$ làm tròn lên. Khi $w$ tăng 1 thì $m(w)$ tăng nhiều nhất 1. Vậy $w - m(w)$ không bao giờ giảm, và mọi $w \le v_0$ đều thỏa @eq:asm-v0.

Cho $c$ và $c'$ là các từ mã có cùng một giá kích thước $w$, với $d \le w \le v_0$. Có $w$ thương $c_i/c'_i$ trên giá, và chúng nhận nhiều nhất $q - 1$ giá trị. Vậy có một giá trị $a$ xuất hiện ít nhất $m(w)$ lần. Từ mã $c - ac'$ bằng 0 tại các vị trí này và bên ngoài giá. Vậy trọng số của nó không quá $w - m(w) < d$, và $c = ac'$. Do đó mỗi giá kích thước $w$ thuộc về đúng $q - 1$ từ. Chia số trong phần 1 của định lý cho $q - 1$. Kết quả là cùng một số $\lambda$ với mọi $T$, và $\lambda \ge 1$ như trước. Chứng minh cho $C^{\perp}$ cũng như vậy.
:::

Với $q = 2$, vế trái của @eq:asm-v0 bằng 0, nên $v_0 = n$.

::: check chk:asm-theorem
1. Mã thặng dư bậc hai mở rộng độ dài 48 tự đối ngẫu với $d = 12$. Các trọng số khác không của nó là $12, 16, 20, 24, 28, 32, 36$ và 48. Số $t$ lớn nhất của @alg:asm-theorem là bao nhiêu?
2. Chứng minh dùng $s \le d - t$ ở đâu?
3. Với mã $[12, 6, 6]_3$, hãy tính $v_0$.
:::
