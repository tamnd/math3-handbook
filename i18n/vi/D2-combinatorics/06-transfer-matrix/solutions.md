---
title: Lời giải
source: content/D2-combinatorics/06-transfer-matrix/solutions.md
source_hash: "264f8c67"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tfm-rational
1. $n^2 (-1)^n$ là một tựa đa thức chu kỳ 2, và $\lfloor n/3 \rfloor$ là một tựa đa thức chu kỳ 3, bằng $(n - i)/3$ khi $n \equiv i \pmod 3$. Dãy $2^n$ không phải là tựa đa thức, vì nó tăng nhanh hơn mọi đa thức.
2. Với $j$ đồng xu 5, $j = 0, 1, 2$, phần còn lại $12 - 5j$ được trả theo $7$, $4$ và $2$ cách, nên $c(12) = 13$, và $16^2/20 = 12.8$ gần 13 nhất.
3. $p_3(9) = 12$, số nguyên gần $144/12$ nhất. Các phân hoạch là $9$, $8 + 1$, $7 + 2$, $6 + 3$, $5 + 4$, $7 + 1 + 1$, $6 + 2 + 1$, $5 + 3 + 1$, $5 + 2 + 2$, $4 + 4 + 1$, $4 + 3 + 2$ và $3 + 3 + 3$.
:::

::: answer chk:tfm-walks
1. $\det(I - xA) = (1 - 2x)^2 - x^2 = 1 - 4x + 3x^2$, nên mỗi phần tử của $A^n$ thỏa mãn $a_n = 4a_{n-1} - 3a_{n-2}$.
2. Theo @prop:tfm-cramer-entries chuỗi là $(1 - 2x)/(1 - 4x + 3x^2)$, với các hệ số $1, 2, 5, 14$.
3. $q_1 = -\operatorname{tr} A$ và $q_2 = -\frac12 \bigl( \operatorname{tr}(A^2) + q_1 \operatorname{tr} A \bigr) = \frac12 \bigl( (\operatorname{tr} A)^2 - \operatorname{tr}(A^2) \bigr)$, chính là $\det A$.
:::

::: answer chk:tfm-method
1. Ma trận là $J - I$ cỡ 3, với 0 trên đường chéo và 1 ở các chỗ khác. Có $3 \cdot 2^3 = 24$ từ độ dài 4.
2. Theo @eq:tfm-cycle-colourings, $3^6 + 3 = 732$.
3. Các danh sách độ dài dãy liền là $1 + 3$, $3 + 1$ và $1 + 1 + 1 + 1$, mỗi danh sách với hai chữ cái đầu: 0111, 1000, 0001, 1110, 0101 và 1010.
:::

::: answer chk:tfm-tilings
1. Ba quân domino nằm ngang cho hành trình $0, 7, 0$. Một quân domino dựng đứng ở các hàng 0 và 1 của mỗi cột cùng một quân nằm ngang ở hàng 2 cho $0, 4, 0$. Một quân domino nằm ngang ở hàng 0 cùng một quân dựng đứng bên dưới nó ở mỗi cột cho $0, 1, 0$.
2. $t_8 = 4 \cdot 41 - 11 = 153$ và $t_{10} = 4 \cdot 153 - 41 = 571$.
3. Các thừa số với $k = 2$ có $\cos(\pi/2) = 0$, nên tích là $(1 + 2)(1 + 0) = 3 = F_4$.
:::

::: answer chk:tfm-automata
1. Chỉ độ dịch 3 là được, nên $c(x) = 1 + x^3$, và hàm sinh là $(1 + x^3)/(1 - 2x + x^3 - x^4)$, giống như với 0110.
2. Với 111, $8 + 4 + 2 = 14$ lần tung. Với 101, $c(x) = 1 + x^2$ và $8 + 2 = 10$ lần tung.
3. Với $A = 000$ và $B = 100$: $AA = 7$, $AB = 0$, $BB = 4$ và $BA = 3$, nên 100 xuất hiện trước với tỉ lệ cược $7 : 1$.
:::

::: answer chk:tfm-growth
1. Ma trận là $J - I$ cỡ 3, với trị riêng lớn nhất 2, và số đếm là $3 \cdot 2^{n-1}$.
2. Không. Đặt các trạng thái $(0, \text{lẻ})$ và $(1, \text{chẵn})$ ở một phía và hai trạng thái kia ở phía còn lại. Mỗi cạnh đi từ phía này sang phía kia, nên mỗi hành trình đóng có độ dài chẵn, và đường chéo của $A^n$ bằng 0 với $n$ lẻ.
3. Tốc độ tăng của 0101 lớn hơn, nên với $n$ lớn có nhiều từ tránh nó hơn. Với $n = 20$ các số đếm là 374.140 cho 0101 và 266.079 cho 0011.
:::

## Bài tập

::: solution exr:tfm-state-matrices
1. Với chữ cái cuối làm trạng thái, sau 0 chỉ có thể là 1, nên $A$ có các hàng $(0, 1)$ và $(1, 1)$. Các từ độ dài 3 là 010, 011, 101, 110 và 111, tất cả là năm từ.
2. Các hàng là $(1, 0, 1)$ cho $a$ và $(1, 1, 1)$ cho $b$ và $c$. Bắt đầu từ vectơ toàn số một, $A$ cho $(2, 3, 3)$ rồi $(5, 8, 8)$, nên có 21 từ. Trong 27 từ, 3 từ có $ab$ ở đầu và 3 từ có nó ở cuối, và không từ nào có cả hai, nên lại được $27 - 6 = 21$.
:::

::: solution exr:tfm-pay-twenty
1. Với $j$ đồng xu 5, phần còn lại $20 - 5j$ được trả bằng các đồng xu 1 và 2 theo $\lfloor (20 - 5j)/2 \rfloor + 1$ cách, tức là $11, 8, 6, 3, 1$. Tổng là 29.
2. $24^2/20 = 28.8$, và số nguyên gần nhất là 29.
:::

::: solution exr:tfm-domino-two-six
1. $F_7 = 13$ theo @prop:tfm-domino-2n.
2. Một phép lát là một danh sách các quân domino dựng đứng và các cặp quân nằm ngang, có độ rộng 1 và 2 với tổng 6. Với hai phần tử độ rộng 1 thì có hai phần tử độ rộng 2, theo $\binom{4}{2} = 6$ thứ tự.
3. Hành trình là $0, 3, 0, 0, 0, 0, 0$.
:::

::: solution exr:tfm-no-three-ones
1. Một số 0 dẫn đến trạng thái 0, và một số 1 dẫn từ $j$ đến $j + 1$ với $j < 2$. Vậy $A$ có các hàng $(1, 1, 0)$, $(1, 0, 1)$ và $(1, 0, 0)$.
2. Gọi $f_j$ đếm các từ có thể theo sau trạng thái $j$. Khi đó $f_2 = 1 + x f_0$ và $f_j = 1 + x f_0 + x f_{j+1}$ với $j < 2$. Thế $f_2$ vào $f_1$ và $f_1$ vào $f_0$ để được $f_0 (1 - x - x^2 - x^3) = 1 + x + x^2$. Các số là $1, 2, 4, 7, 13, 24, 44, 81$.
:::

::: solution exr:tfm-cyclic-words
1. Một từ vòng là một hành trình đóng $a_1, a_2, \dots, a_n, a_1$ độ dài $n$ trong đồ thị của @fig:tfm-state-graph, với điểm xuất phát được đánh dấu $a_1$, và điều kiện của nó là mỗi bước trong $n$ bước là một cạnh.
2. Ở đây $Q(x) = 1 - x - x^2$, và $-xQ'(x)/Q(x) = (x + 2x^2)/(1 - x - x^2)$. Các hệ số của nó thỏa mãn $L_n = L_{n-1} + L_{n-2}$ với $L_1 = 1$ và $L_2 = 3$. Các trị riêng của $A$ là $\varphi$ và $-1/\varphi$, nên $\operatorname{tr}(A^n) = \varphi^n + (-1/\varphi)^n$.
:::

::: solution exr:tfm-multiples-of-three
1. Một chữ số mới $a$ biến số $v$ thành $2v + a$, nên $\delta(r, a) = 2r + a \bmod 3$. Trạng thái đầu là 0, và 0 là trạng thái chấp nhận duy nhất.
2. Ma trận có các hàng $(1, 1, 0)$, $(1, 0, 1)$ và $(0, 1, 1)$. Nó đối xứng với tổng mỗi hàng bằng 2, vết của nó là 2 và định thức của nó là $-2$, nên các trị riêng của nó là $2$, $1$ và $-1$. Vậy $(A^n)_{00} = 2^n/3 + c + d(-1)^n$, và $n = 0, 1$ cho $c = 1/2$ và $d = 1/6$. Đây là $(2^n + 2)/3$ với $n$ chẵn và $(2^n + 1)/3$ với $n$ lẻ.
:::

::: solution exr:tfm-short-patterns
1. $c_{010}(x) = 1 + x^2$ và $c_{011}(x) = 1$.
2. Theo @eq:tfm-pattern-avoid, $(1 + x^2)/(1 - 2x + x^2 - x^3)$ với các hệ số $1, 2, 4, 7, 12, 21, 37, 65$, và $1/(1 - 2x + x^3)$ với $1, 2, 4, 7, 12, 20, 33, 54$.
3. $1 - 2x + x^3 = (1 - x)(1 - x - x^2)$, nên các hệ số là các tổng $F_1 + F_2 + \dots + F_{n+1}$, bằng $F_{n+3} - 1$.
:::

::: solution exr:tfm-path-walks
1. $\det(I - xA) = 1 - 2x^2$. Phần tử $(1, 3)$ bằng $(-1)^{4}$ nhân với định thức của $I - xA$ bỏ đi hàng 3 và cột 1, định thức này bằng $x^2$. Vậy chuỗi là $x^2/(1 - 2x^2)$.
2. Có $2^{n/2 - 1}$ hành trình với $n \ge 2$ chẵn và không có hành trình nào trong trường hợp còn lại.
:::

::: solution exr:tfm-kasteleyn-small
1. Với $3 \times 4$ tích bằng 11, và với $4 \times 4$ tích bằng 36.
2. `Domino` cho 11, 36 và 6728 với bảng $6 \times 6$, giống như @eq:tfm-kasteleyn.
:::

::: hint exr:tfm-converse
Áp dụng $y \, d/dy$ cho $1/(1 - y)$ $j$ lần. Với số dư $i$, các giá trị $f(Nm + i)$ là một đa thức theo $m$ bậc nhiều nhất $d$, nên $\sum_m f(Nm + i) x^{Nm + i} = x^i R_i(x^N)/(1 - x^N)^{d+1}$ với $\deg R_i \le d$. Cộng lại trên các $i < N$.
:::

::: hint exr:tfm-domino-three-formula
Đặt $y = x^2$ và tách $(1 - y)/\bigl( (1 - \alpha y)(1 - \beta y) \bigr)$ với $\alpha = 2 + \sqrt 3$ và $\beta = 2 - \sqrt 3$ thành phân thức đơn giản. Hệ số của $1/(1 - \alpha y)$ là $(\alpha - 1)/(\alpha - \beta) = (3 + \sqrt 3)/6$. Số hạng thứ hai nhỏ hơn $1/2$ với mọi $k$.
:::

::: hint exr:tfm-waiting-bounds
Thời gian chờ là $\sum_{c_i = 1} 2^{k - i}$ với $c_0 = 1$. Cận dưới cần một mẫu không chồng lên chính nó, như $0 \cdots 01$, và cận trên cần $c_1 = 1$, để mẫu có chu kỳ 1. Với độ dài 3 các thời gian là 8, 10 và 14, và 12 sẽ cần $c(x) = 1 + x$.
:::

::: hint exr:tfm-frobenius
Lấy $i \equiv n b^{-1}$ modulo $b$ cho phần 1. Với phần 3, $ab - a - b = (b - 1)a - b$ có $j = -1$. Với $n > ab - a - b$, giá trị $n - ia$ với $i \le b - 1$ lớn hơn $-b$ và là một bội của $b$.
:::

::: hint exr:tfm-penney-replies
Tỉ lệ cược là $7 : 1$ chống lại 000 và 111, $3 : 1$ chống lại 001 và 110, và $2 : 1$ chống lại bốn mẫu còn lại. Mỗi mẫu bị nước đáp của nó thắng, nên không mẫu nào thắng mọi mẫu khác.
:::

::: hint exr:tfm-overlaps
Phần 1 đúng vì @eq:tfm-pattern-avoid chỉ phụ thuộc vào $c_w$. Với phần 2, mẫu số $Q(x)$ có $Q(1/2) = 2^{-k}$ và $Q'(1/2) \approx -2c_w(1/2)$, nên nghiệm của nó gần $1/2$ dịch lại gần $1/2$ hơn khi $c_w(1/2)$ tăng. Guibas và Odlyzko chứng tỏ rằng nghiệm này là nghiệm nhỏ nhất và kiểm soát sai số.
:::

::: hint exr:tfm-kasteleyn-entropy
Tổng có $n^2$ số hạng tại các điểm $(j\pi/(2n + 1), k\pi/(2n + 1))$, một lưới bước khoảng $\pi/(2n)$ trong hình vuông $[0, \pi/2]^2$. Với phần 2, $T_4 = 12\,988\,816$ cho $T_4^{1/64} \approx 1.292$, nhỏ hơn $e^{G/\pi} \approx 1.3385$, vì các ô gần mép có ít lựa chọn hơn.
:::

::: hint exr:tfm-cospectral
Dùng $\operatorname{tr}(A^n) = \sum \lambda^n$ trên các trị riêng. Cả hai đa thức đặc trưng đều là $\lambda^3 (\lambda^2 - 4)$. Số hành trình độ dài 2 là $\sum_v \deg(v)^2$, bằng 20 với hình sao và 16 với đồ thị kia.
:::
