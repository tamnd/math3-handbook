---
title: "Ngũ giác trong đồ thị không chứa tam giác"
source: content/D7-extremal-combinatorics/10-flag-algebras/06-flga-pentagons.md
source_hash: "1f3c55d6"
translator: agent
reviewed_by: ""
---

## Câu hỏi của Erdős

Một đồ thị hai phía không có tam giác và không có ngũ giác. Do đó số ngũ giác trong một đồ thị không chứa tam giác đo xem đồ thị đó khác xa một đồ thị hai phía đến mức nào. Số này có thể lớn đến đâu? Đồ thị thổi phồng $C_5(t)$ của ngũ giác có $n = 5t$ đỉnh và không có tam giác (@prop:tur-blowup). Nếu chọn một đỉnh trong mỗi phần, ta được một ngũ giác, và cách này cho $t^5 = (n/5)^5$ ngũ giác. Năm 1984, Erdős nêu giả thuyết rằng trong các đồ thị không chứa tam giác có cùng số đỉnh, không đồ thị nào có nhiều ngũ giác hơn.

::: theorem thm:flga-pentagons (Grzesik; Hatami, Hladký, Král, Norine và Razborov)
Cho $n \ge 1$. Mọi đồ thị không chứa tam giác có $n$ đỉnh có không quá $(n/5)^5$ ngũ giác. Nếu $n$ chia hết cho 5, thì đồ thị thổi phồng $C_5(n/5)$ đạt được số này.
:::

Hai chứng minh năm 2012 và năm 2013 là độc lập với nhau [@grzesik2012; @hatami2013]. Cả hai đều dùng các cờ với $m = 5$. Chứng chỉ dưới đây là một chứng chỉ khác, được làm cho cuốn sách này theo kế hoạch ở @sec:flga-semidefinite.

Một đồ thị con đẳng cấu với $C_5$ trong một đồ thị không chứa tam giác luôn là một đồ thị con cảm sinh, vì một dây cung của ngũ giác tạo ra một tam giác. Do đó số ngũ giác trong $G$ là $p(C_5; G) \binom n5$. Theo @eq:flga-pentagon-density, các đồ thị thổi phồng có mật độ giới hạn $\frac{24}{625}$, và mục đích đầu tiên của ta là chứng minh cận trên này cho mọi giới hạn.

## Danh sách đồ thị và các cờ

Từ đây trở đi, $\mathcal{G}$ là lớp các đồ thị không chứa tam giác. Lớp này có 14 đồ thị trên năm đỉnh. Ta đánh số các đồ thị đó là $L_1, \dots, L_{14}$ như trong @fig:flga-pentagon. Mười đồ thị trong số đó là đồ thị con cảm sinh của một đồ thị thổi phồng của ngũ giác, còn bốn đồ thị thì không (@exr:flga-ten-of-fourteen).

::: figure fig:flga-pentagon {fig=d7-flga-pentagon width=1}
(a) Đồ thị thổi phồng của ngũ giác với các phần có 3 đỉnh. Hai phần được nối với nhau bằng một dải thì có đủ cả 9 cạnh giữa chúng. (b) Mười bốn đồ thị không chứa tam giác trên năm đỉnh, kèm theo số của chúng. Mười đồ thị được tô đặc có mặt trong các đồ thị thổi phồng của ngũ giác. Bốn đồ thị vẽ bằng các hình tròn rỗng, $L_4$, $L_6$, $L_7$ và $L_{11}$, không có mặt.
:::

Ta dùng ba kiểu.

- Kiểu $1$ có một đỉnh gốc $r$, với các cờ cỡ 3. Khi không có tam giác, các cờ này là $\alpha_0, \dots, \alpha_4$ trong @ex:flga-one-root.
- Kiểu $E$ có ba đỉnh gốc và không có cạnh, với các cờ cỡ 4. Với $N \subseteq \{1, 2, 3\}$, gọi $E_N$ là cờ trong đó đỉnh mới kề với các đỉnh gốc thuộc $N$. Có 8 cờ như vậy.
- Kiểu $A$ có ba đỉnh gốc và cạnh $12$, với các cờ cỡ 4. Cờ $A_N$ được định nghĩa theo cùng cách đó. Đỉnh mới không thể kề với cả hai đỉnh gốc 1 và 2, nên $N$ là một trong các tập $\emptyset, 1, 2, 3, 13, 23$. (Ta viết $13$ cho $\{1, 3\}$.)

Trong cả ba trường hợp, ta có $2 \ell - k = 5$. Bảy tổ hợp là

$$ \begin{aligned} f_1 &= 5 \alpha_4 - 7 \alpha_1 - 20 \alpha_2 + 4 \alpha_0 , \\ f_2 &= \alpha_4 - 3 \alpha_1 + 2 \alpha_2 , \\ f_3 &= \alpha_1 - 2 \alpha_2 , \\ g &= E_1 + E_2 + E_3 - E_{12} - E_{13} - E_{23} , \\ h_1 &= A_1 - A_2 + 3 A_{13} - 3 A_{23} , \\ h_2 &= A_{13} - A_{23} , \\ h_3 &= A_{13} + A_{23} - 2 A_\emptyset + 4 A_3 . \end{aligned} $$ {#eq:flga-seven}

Các tổ hợp này xuất phát từ các phương trình của @prop:flga-sharp. Lấy một đỉnh gốc trong một đồ thị thổi phồng của $C_5$, trong giới hạn. Hai đỉnh ngẫu nhiên rơi vào hai phần ngẫu nhiên, và phép đếm trên 25 cặp phần cho các giá trị $\frac{7}{25}, \frac{4}{25}, \frac{2}{25}, \frac{4}{25}, \frac{8}{25}$ của $\alpha_0, \dots, \alpha_4$. Giá trị của $f_1$ là $\frac{1}{25}(40 - 28 - 40 + 28) = 0$. Tương tự, tổ hợp $f_2$ cho $8 - 12 + 4 = 0$ và tổ hợp $f_3$ cho $4 - 4 = 0$. Chứng minh không cần đến những tính toán này. Chứng minh chỉ cần bổ đề tiếp theo.

::: lemma lem:flga-pentagon-certificate (Chứng chỉ)
Trong đại số cờ $\mathcal{A}^\emptyset$ của các đồ thị không chứa tam giác, ta có
$$ 625\, C_5 + \tfrac32 [\![ f_1^2 ]\!]_1 + \tfrac{45}{2} [\![ f_2^2 ]\!]_1 + 27 [\![ f_3^2 ]\!]_1 + 196 [\![ g^2 ]\!]_E + 444 [\![ h_1^2 ]\!]_A + 474 [\![ h_2^2 ]\!]_A + 138 [\![ h_3^2 ]\!]_A + s = 24 , $$ {#eq:flga-pentagon-identity}
trong đó $s = \frac{82}{5} L_4 + \frac{22}{5} L_6 + 48 L_7 + \frac{123}{5} L_{11}$.
:::

::: proof
Ta viết mọi số hạng bằng 14 đồ thị đó, rồi so sánh các hệ số. Theo @eq:flga-unit-sum, vế phải là $24\, (L_1 + \dots + L_{14})$. Trung bình của bảy bình phương được cho trong bảng. Để tránh phân số, mỗi số trong bảng bằng 30 lần hệ số. Các đỉnh là $0, \dots, 4$, và cột thứ hai cho biết các cạnh.

| | Cạnh | $f_1^2$ | $f_2^2$ | $f_3^2$ | $g^2$ | $h_1^2$ | $h_2^2$ | $h_3^2$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| $L_1$ | không có | 480 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| $L_2$ | 01 | $-624$ | 0 | 0 | 0 | 0 | 0 | 12 | 0 |
| $L_3$ | 01, 02 | $-524$ | 36 | 4 | 3 | 0 | 0 | 0 | 0 |
| $L_4$ | 01, 23 | 1536 | $-40$ | $-8$ | 12 | 0 | 0 | $-24$ | 492 |
| $L_5$ | 01, 02, 03 | $-408$ | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| $L_6$ | 01, 02, 13 | 1256 | 8 | 4 | $-3$ | $-1$ | 0 | $-4$ | 132 |
| $L_7$ | 01, 02, 34 | 580 | $-4$ | $-12$ | $-6$ | 0 | 0 | 0 | 1440 |
| $L_8$ | 01, 02, 03, 04 | 480 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| $L_9$ | 01, 02, 03, 14 | 28 | $-28$ | $-8$ | $-3$ | 6 | 0 | $-4$ | 0 |
| $L_{10}$ | 01, 02, 13, 23 | 1072 | $-32$ | 16 | 6 | $-4$ | 0 | 0 | 0 |
| $L_{11}$ | 01, 02, 13, 24 | 252 | 28 | $-2$ | 3 | $-6$ | 0 | 8 | 738 |
| $L_{12}$ | 01, 02, 03, 14, 24 | $-636$ | $-12$ | 0 | 0 | 3 | 1 | 1 | 0 |
| $L_{13}$ | 01, 02, 13, 24, 34 | 740 | 100 | 10 | 0 | $-45$ | $-5$ | 5 | 0 |
| $L_{14}$ | 01, 02, 03, 14, 24, 34 | 300 | 12 | 0 | 0 | 0 | 0 | 0 | 0 |

Nhân @eq:flga-pentagon-identity với 60. Gọi $a_1, a_2, a_3, b, c_1, c_2, c_3, S$ là các số trong một hàng, theo thứ tự này. Khẳng định cho hàng đó là
$$ 3 a_1 + 45 a_2 + 54 a_3 + 392\, b + 888\, c_1 + 948\, c_2 + 276\, c_3 + 2 S = 1440 , $$ {#eq:flga-row}
và với $L_{13} = C_5$, ta cộng thêm số hạng $60 \cdot 625 = 37\,500$ vào vế trái. Với hàng $L_9$, ta được $84 - 1260 - 432 - 1176 + 5328 - 1104 = 1440$. Với hàng $L_{13}$, ta được $37\,500 + 2220 + 4500 + 540 - 39\,960 - 4740 + 1380 = 1440$. Mười hai hàng còn lại là mười hai tổng cùng loại.

Còn phải nói cách tìm các số trong bảng. Giả sử $L$ có các đỉnh $0, \dots, 4$, và cho $f = \sum_F a_F F$ là một trong các tổ hợp. Theo @def:flga-average và @eq:flga-product, hệ số của $L$ trong $[\![ f^2 ]\!]$ là giá trị trung bình sau. Chọn các đỉnh gốc ngẫu nhiên, và chia ngẫu nhiên các đỉnh còn lại thành hai tập $S_1, S_2$ có cùng số phần tử. Nếu các đỉnh gốc không sinh ra kiểu đó, giá trị là 0. Nếu các đỉnh gốc sinh ra kiểu đó, thì $S_1$ và $S_2$ cho hai cờ $F$ và $F'$, và giá trị là $a_F a_{F'}$.

Với kiểu $1$, có 5 cách chọn đỉnh gốc và 3 cách chia bốn đỉnh còn lại thành hai cặp, vì thứ tự của hai cặp không làm thay đổi giá trị. Do đó số trong bảng bằng 2 lần tổng của 15 giá trị. Với $E$ và $A$, có 60 cách chọn có thứ tự các đỉnh gốc, và một cách chia thành hai đỉnh riêng lẻ. Số trong bảng bằng $\frac12$ lần tổng của 60 giá trị. Ví dụ tiếp theo làm việc này với ngũ giác, và @sec:flga-computing đưa ra một chương trình cho mọi hàng.
:::

::: example ex:flga-row-pentagon (Hàng của ngũ giác)
Cho $L = L_{13}$ là ngũ giác, và gọi $r$ là đỉnh gốc. Theo thứ tự vòng quanh, các đỉnh là $r, u, x, y, w$, nên $u$ và $w$ là các đỉnh kề của $r$. Ba cách chia là như sau.

- Cách chia thành $\{u, w\}$ và $\{x, y\}$: các cờ là $\alpha_3$ và $\alpha_2$.
- Cách chia thành $\{u, x\}$ và $\{w, y\}$: cả hai cờ đều là $\alpha_4$.
- Cách chia thành $\{u, y\}$ và $\{w, x\}$: cả hai cờ đều là $\alpha_1$.

Với $f_1$, các hệ số của $\alpha_1, \alpha_2, \alpha_3, \alpha_4$ là $-7, -20, 0, 5$. Do đó các giá trị là $0, 25, 49$. Cả năm đỉnh gốc có vai trò như nhau, và số trong bảng là $2 \cdot 5 \cdot 74 = 740$. Với $f_2$, các giá trị là $0, 1, 9$, và với $f_3$, các giá trị là $0, 0, 1$. Các số trong bảng là 100 và 10.

Không có ba đỉnh nào của một ngũ giác mà giữa chúng không có cạnh, nên số trong bảng ứng với $g$ là 0. Với kiểu $A$, các đỉnh gốc 1 và 2 là hai đầu mút của một cạnh, và đỉnh gốc 3 là đỉnh đối diện với cạnh này. Có $5 \cdot 2 = 10$ cách chọn tốt trong 60 cách. Hai đỉnh còn lại gồm một đỉnh kề của mỗi đầu mút, và cả hai đều kề với đỉnh gốc 3. Do đó các cờ là $A_{13}$ và $A_{23}$. Các giá trị ứng với $h_1, h_2, h_3$ là $3 \cdot (-3) = -9$, $-1$ và $1$, và các số trong bảng bằng $\frac12 \cdot 10$ lần các giá trị này: $-45, -5, 5$.
:::

## Chứng minh với mọi $n$

::: proof {of=thm:flga-pentagons}
Kế hoạch: bổ đề cho cận $\frac{24}{625}$ với mọi giới hạn. Nếu một đồ thị có nhiều hơn $(n/5)^5$ ngũ giác, thì các đồ thị thổi phồng của nó vẫn giữ quá nhiều ngũ giác trong giới hạn.

*Bước 1: các giới hạn.* Cho $\varphi$ là giới hạn của một dãy đồ thị không chứa tam giác. Theo @thm:flga-cauchy-schwarz, trung bình của bảy bình phương trong @eq:flga-pentagon-identity có giá trị lớn hơn hoặc bằng 0. Ta cũng có $\varphi(s) \ge 0$, vì mọi hệ số của $s$ đều dương. Do đó $625\, \varphi(C_5) \le 24$.

*Bước 2: các đồ thị thổi phồng.* Cho $G$ là một đồ thị không chứa tam giác có $n \ge 1$ đỉnh và có $c$ ngũ giác. Với $t \ge 1$, đồ thị thổi phồng $G(t)$ có $nt$ đỉnh. Đồ thị này không có tam giác, vì ba đỉnh đôi một kề nhau sẽ nằm trong ba phần đôi một kề nhau. Mỗi ngũ giác của $G$ cho $t^5$ ngũ giác của $G(t)$, với một đỉnh lấy từ mỗi phần trong năm phần. Các ngũ giác khác nhau của $G$ cho các ngũ giác khác nhau. Do đó
$$ p(C_5; G(t)) \ge \frac{c\, t^5}{\binom{nt}{5}} \ge \frac{120\, c\, t^5}{(nt)^5} = \frac{120\, c}{n^5} \qquad \text{với } nt \ge 5 . $$
Theo @prop:flga-limit-homomorphism, một dãy con của $G(1), G(2), \dots$ có giới hạn $\varphi$. Bước 1 cho $\frac{120 c}{n^5} \le \varphi(C_5) \le \frac{24}{625}$. Do đó
$$ c \le \frac{24}{625} \cdot \frac{n^5}{120} = \frac{n^5}{5^5} . $$

*Dấu bằng.* Với $n = 5t$, đồ thị $C_5(t)$ không chứa tam giác theo @prop:tur-blowup, và có ít nhất $t^5 = (n/5)^5$ ngũ giác, mỗi ngũ giác ứng với một cách chọn một đỉnh trong mỗi phần. Theo cận trên, đồ thị này không có ngũ giác nào khác.
:::

Chứng chỉ không nói gì về một đồ thị có 7 đỉnh, vì khi đó sai số trong @eq:flga-certificate-bound lớn hơn 1 rất nhiều. Phép thổi phồng biến một đồ thị nhỏ thành một dãy các đồ thị lớn, và sai số biến mất. Xem thêm @exr:flga-blowup-trick.

Nếu $n$ không chia hết cho 5, thì cận không phải là số nguyên, nên không đạt được. Với $n = 7$, cận là $5.37\dots$, và với $n = 8$, cận là $10.48\dots$. Ứng viên tự nhiên là một đồ thị thổi phồng của ngũ giác có các phần bằng nhau đến mức có thể. Với $n = 7$, đồ thị đó có $2 \cdot 2 = 4$ ngũ giác, và với $n = 8$, đồ thị đó có $2^3 = 8$ ngũ giác. Chu trình độ dài 8 cùng với bốn đường chéo dài nhất của nó cũng có 8 ngũ giác và không có tam giác, và đồ thị này không phải là một đồ thị thổi phồng của ngũ giác. Việc duyệt qua mọi đồ thị không chứa tam giác có 8 đỉnh cho thấy không đồ thị nào có nhiều hơn 8 ngũ giác. Với $n$ chia hết cho 5, chỉ có $C_5(n/5)$ đạt được cận [@hatami2013]. Với mọi $n \ge 9$, các đồ thị duy nhất có số ngũ giác lớn nhất là các đồ thị thổi phồng của ngũ giác có các phần bằng nhau đến mức có thể [@lidickypfender2018]. Cả hai kết quả này được phát biểu mà không chứng minh.

::: check chk:flga-pentagons
1. Kiểm tra hàng $L_{12}$ của bảng bằng @eq:flga-row.
2. Chỉ có bốn trong 14 đồ thị xuất hiện trong $s$. Tại sao trong một chứng chỉ có cận $\frac{24}{625}$, các hệ số của mười đồ thị còn lại phải bằng 0?
3. Tại sao chứng minh ở Bước 2 cần $nt \ge 5$?
:::
