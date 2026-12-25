---
title: "Thuật toán Berlekamp-Massey"
source: content/D5-coding-theory/08-berlekamp-welch/06-bwd-massey.md
source_hash: "961c543a"
translator: agent
reviewed_by: ""
---

Các phương trình @eq:bwd-recurrence mô tả một [[linear-feedback-shift-register|thanh ghi dịch phản hồi tuyến tính]] sinh ra các hội chứng. Mục này tìm một thanh ghi ngắn nhất cho một dãy hữu hạn bất kỳ.

## Độ phức tạp tuyến tính

Cho $F$ là một trường và $s_0, \dots, s_{M-1} \in F$. Cho $L \ge 0$ và cho $C(x) = 1 + c_1 x + \dots + c_L x^L$ là một đa thức trên $F$. Ta nói thanh ghi độ dài $L$ với đa thức kết nối $C$ sinh ra dãy đó nếu
$$ s_j + c_1 s_{j-1} + \dots + c_L s_{j-L} = 0 \qquad (L \le j < M) . $$ {#eq:bwd-register}
Trạng thái đầu là $L$ số hạng đầu tiên, và chúng được chọn tự do. Số $c_L$ có thể bằng 0, nên bậc của $C$ có thể nhỏ hơn $L$.

::: definition def:bwd-linear-complexity (Độ phức tạp tuyến tính)
**Độ phức tạp tuyến tính** của một dãy hữu hạn $s_0, \dots, s_{M-1}$ là số $L \ge 0$ nhỏ nhất sao cho có một thanh ghi độ dài $L$ sinh ra dãy đó.
:::

::: lean def:bwd-linear-complexity
:::

Vậy $0 \le L \le M$. Chỉ dãy toàn số không mới có $L = 0$. Dãy $0, 0, 0, 1$ có $L = 4$: với $L \le 3$, phương trình ứng với $j = 3$ sẽ nói rằng $1 = 0$.

Hệ thức truy hồi @eq:ffc-recurrence của một thanh ghi với đa thức phản hồi $f$ bậc $m$ có dạng này với $c_l = f_{m-l}$. Vậy $C(x) = x^m f(1/x)$ là đa thức đảo ngược. Với $f = x^4 + x + 1$, đa thức này là $C = 1 + x^3 + x^4$ (@fig:bwd-lfsr).

::: figure fig:bwd-lfsr {fig=d5-bwd-lfsr width=0.9}
Thanh ghi ngắn nhất cho dãy $100010011010111 \dots$ của $x^4 + x + 1$. Ở đây $L = 4$ và $C = 1 + x^3 + x^4$: mỗi số hạng là tổng của hai số hạng đứng trước nó 3 và 4 vị trí.
:::

Với một dãy tuần hoàn, Mục 5.5 đòi hệ thức truy hồi đúng tại mọi số nguyên $j$. Chứng minh sau đây nối hai khái niệm này với nhau.

::: proof
(Định lý Blahut, @prop:ffc-blahut.) Cho $v \in F^n$ có các chữ cái khác không $v_{i_1}, \dots, v_{i_w}$, và đặt $X_l = \alpha^{i_l}$. Phép biến đổi là $V_j = \sum_l v_{i_l} X_l^j$ với mọi số nguyên $j$. Với mọi $C(x) = 1 + c_1 x + \dots + c_L x^L$, ta có
$$ V_j + c_1 V_{j-1} + \dots + c_L V_{j-L} = \sum_{l=1}^{w} v_{i_l} \, C(X_l^{-1}) \, X_l^j . $$ {#eq:bwd-blahut}
Với $C = \prod_l (1 - X_l x)$, vế phải bằng 0 với mọi $j$, nên độ phức tạp không vượt quá $w$. Ngược lại, giả sử vế trái bằng 0 với $w$ giá trị liên tiếp của $j$. Ma trận của các $X_l^j$ với các $j$ này là một ma trận Vandermonde nhân với một ma trận đường chéo khả nghịch. Vậy $v_{i_l} C(X_l^{-1}) = 0$ với mọi $l$, và $C$ có $w$ không điểm phân biệt $X_l^{-1}$. Vì $C \ne 0$, ta được $L \ge w$.
:::

Nửa thứ hai chỉ cần $w$ phương trình liên tiếp. Vậy một đoạn gồm $M \ge 2w$ số hạng liên tiếp của $V$ cũng có độ phức tạp tuyến tính $w$: với $L < w$, @eq:bwd-register cho $M - L > w$ phương trình liên tiếp.

## Độ phức tạp tăng như thế nào

::: proposition prop:bwd-massey-length (Một thanh ghi thất bại) {lean="none: môđun không có lý thuyết về độ phức tạp tuyến tính của một dãy hữu hạn; chứng minh với hai thanh ghi dài"}
Giả sử một thanh ghi độ dài $L$ sinh ra $s_0, \dots, s_{M-1}$ nhưng không sinh ra $s_0, \dots, s_M$. Khi đó mọi thanh ghi sinh ra $s_0, \dots, s_M$ đều có độ dài ít nhất là $M + 1 - L$.
:::

::: proof
Thanh ghi thứ nhất thất bại tại $j = M$, nên $L \le M$. Gọi $C$ là đa thức của nó. Giả sử một thanh ghi độ dài $L' \le M - L$ với các hệ số $c'_l$ sinh ra $s_0, \dots, s_M$. Ta dùng thanh ghi thứ hai tại $j = M$, thanh ghi thứ nhất tại $j = M - l \ge L$, rồi lại dùng thanh ghi thứ hai tại $j = M - m \ge L'$:
$$ s_M = -\sum_{l=1}^{L'} c'_l s_{M-l} = \sum_{l=1}^{L'} \sum_{m=1}^{L} c'_l c_m s_{M-l-m} = -\sum_{m=1}^{L} c_m s_{M-m} . $$
Vậy thanh ghi thứ nhất không thất bại tại $M$, mâu thuẫn.
:::

::: proposition prop:bwd-lc-determined (Tính duy nhất) {lean="none: dựa trên prop:bwd-massey-length"}
1. Cho $s_0, \dots, s_{M-1}$ có độ phức tạp tuyến tính $L$ với $2L \le M$. Khi đó chỉ có một thanh ghi độ dài $L$ sinh ra dãy này.
2. Nếu hai dãy cùng độ dài có độ phức tạp tuyến tính không vượt quá $L$ và trùng nhau ở $2L$ số hạng đầu tiên thì chúng bằng nhau.
:::

::: proof
Với phần 1, giả sử $C \ne C'$ cùng ứng với các thanh ghi độ dài $L$. Trừ các phương trình của chúng cho nhau. Nếu $l$ là chỉ số nhỏ nhất có $c_l \ne c'_l$ thì ta có thể chia cho $c_l - c'_l$. Điều này cho một thanh ghi độ dài $L - l < L$ sinh ra $s_0, \dots, s_{M-1-l}$. Nó không sinh ra toàn bộ dãy, nên nó thất bại lần đầu tại một chỉ số $M' \ge M - l$ nào đó. Theo @prop:bwd-massey-length, $L \ge M' + 1 - (L - l) \ge M + 1 - L$. Vậy $2L > M$, mâu thuẫn.

Với phần 2, giả sử các dãy $u$ và $v$ khác nhau lần đầu tại chỉ số $M \ge 2L$. Một thanh ghi độ dài $L$ sinh ra $u$. Nó sinh ra $v_0, \dots, v_{M-1}$ nhưng thất bại tại $v_M$. Vậy $v$ có độ phức tạp ít nhất là $M + 1 - L > L$, mâu thuẫn.
:::

Với $2L > M$, thanh ghi không duy nhất. Dãy $1, 1, 0$ trên $\mathbb{F}_2$ có $L = 2$. Cả $C = 1$ và $C = 1 + x + x^2$ đều dùng được.

## Thuật toán

**Thuật toán Berlekamp-Massey** đọc lần lượt từng số hạng và sửa thanh ghi khi nó thất bại. Số $d$ ở dòng 4 đo mức thất bại, và ta gọi nó là độ lệch.

::: algorithm alg:bwd-massey (Berlekamp và Massey)
1. đầu vào: $s_0, \dots, s_{M-1}$
2. $C \leftarrow 1$, $L \leftarrow 0$, $B \leftarrow 1$, $b \leftarrow 1$, $m \leftarrow 1$
3. với $j = 0, \dots, M - 1$:
4. | $d \leftarrow s_j + c_1 s_{j-1} + \dots + c_L s_{j-L}$
5. | nếu $d = 0$: $m \leftarrow m + 1$
6. | ngược lại, nếu $2L > j$: $C \leftarrow C - (d/b) x^m B$ và $m \leftarrow m + 1$
7. | ngược lại: $(C, B) \leftarrow (C - (d/b) x^m B, \, C)$, $L \leftarrow j + 1 - L$, $b \leftarrow d$, $m \leftarrow 1$
8. đầu ra: $L$ và $C$
:::

::: theorem thm:bwd-massey (Berlekamp và Massey) {lean="none: dựa trên prop:bwd-massey-length"}
1. Sau mỗi bước $j$ của @alg:bwd-massey, thanh ghi độ dài $L$ với đa thức $C$ là một thanh ghi ngắn nhất cho $s_0, \dots, s_j$.
2. Nếu $s$ là dãy các hội chứng $S_1, \dots, S_{2t}$ của một từ có $w \le t$ lỗi thì đầu ra là $L = w$ và $C = \Lambda$.
:::

::: proof
Chừng nào mọi số hạng còn bằng 0, các giá trị $C = 1$ và $L = 0$ là đúng. Gọi $s_j$ là số hạng khác không đầu tiên. Khi đó $d = s_j$, $m = j + 1$, và dòng 7 cho $L = j + 1$ và $C = 1 - s_j x^{j+1}$. Thanh ghi này không có phương trình nào phải thỏa mãn. Nó ngắn nhất theo @prop:bwd-massey-length, vì thanh ghi độ dài 0 thất bại tại $j$.

Bây giờ xét một bước $j$ về sau, và giả sử $C$, $L$ đúng ngay trước bước đó. Gọi $j' < j$ là bước của lần thay đổi $L$ gần nhất. Khi đó $B$ là đa thức ngay trước bước đó. Nó ứng với một thanh ghi có độ dài $L_B$ nào đó, sinh ra $s_0, \dots, s_{j'-1}$ và thất bại tại $j'$ với độ lệch $b$. Hơn nữa, $L = j' + 1 - L_B$ và $m = j - j'$. Nếu $d = 0$ thì thanh ghi cũng sinh ra $s_j$, và nó vẫn ngắn nhất. Cho $d \ne 0$. Đa thức mới là $C - (d/b) x^{j-j'} B$. Ta dùng nó với độ dài $\max(L, \, j - j' + L_B) = \max(L, \, j + 1 - L)$. Tổng @eq:bwd-register của nó tại một chỉ số $i$ bằng tổng của $C$ tại $i$ trừ đi $d/b$ lần tổng của $B$ tại $i - (j - j')$. Với $i < j$, cả hai tổng đều bằng 0. Với $i = j$, chúng là $d$ và $(d/b) \cdot b$, và hiệu của chúng bằng 0. Vậy thanh ghi mới sinh ra $s_0, \dots, s_j$. Không có thanh ghi nào ngắn hơn làm được điều đó, theo @prop:bwd-massey-length và vì $L$ là độ phức tạp trước bước này. Với $2L > j$, giá trị lớn nhất là $L$, và dòng 6 là đúng. Với $2L \le j$, giá trị đó là $j + 1 - L > L$. Khi đó dòng 7 lưu $C$, $L$, $d$ và $j$ cũ làm $B$, $L_B$, $b$ và $j'$ mới.

Với phần 2, các hội chứng là các giá trị $V_1, \dots, V_{2t}$ của phép biến đổi của $e$, và $2t \ge 2w$. Theo nhận xét sau @eq:bwd-blahut, độ phức tạp tuyến tính của chúng là $w$. Thanh ghi độ dài $w$ với đa thức $\Lambda$ sinh ra chúng theo @eq:bwd-recurrence. Theo @prop:bwd-lc-determined, đó là thanh ghi duy nhất như vậy.
:::

Bước $j$ cần nhiều nhất $2L + 2 \le 2j + 2$ phép nhân và một phép nghịch đảo. Vậy thuật toán cần $O(M^2)$ phép toán, và $O(t^2)$ phép toán với các hội chứng.

::: example ex:bwd-massey (Ví dụ xuyên suốt)
Với $1, 1, 2, 2$ trên $\mathbb{F}_7$, các bước là

| $j$ | $s_j$ | $d$ | $L$ | $C$ |
| --- | --- | --- | --- | --- |
| 0 | 1 | 1 | 1 | $1 + 6x$ |
| 1 | 1 | 0 | 1 | $1 + 6x$ |
| 2 | 2 | 1 | 2 | $1 + 6x + 6x^2$ |
| 3 | 2 | 6 | 2 | $1 + 5x^2$ |

Dòng cuối cho $L = 2$ và $C = \Lambda$.
:::

Khi độ phức tạp thay đổi ở bước $j$, giá trị mới là $j + 1 - L$. Vậy giá trị cũ và giá trị mới có trung bình $(j + 1)/2$, và đồ thị của $L$ là một bậc thang quanh đường thẳng $M/2$ (@fig:bwd-massey). Trong @exr:bwd-count, bạn đếm số dãy có một giá trị $L$ cho trước.

::: figure fig:bwd-massey {fig=d5-bwd-massey width=0.95}
Độ phức tạp tuyến tính $L$ của $M$ chữ số nhị phân đầu tiên của $\pi - 3$, với $M = 1, \dots, 30$. Đường nét đứt là $M/2$.
:::

Bộ giải mã cũng có thể kết thúc mà không cần tìm không điểm và không cần công thức Forney. Hệ thức truy hồi với đa thức $\Lambda$ kéo dài $S_1, \dots, S_{2t}$ thành mọi giá trị $e(\alpha^j)$. Sau đó phép biến đổi ngược (@thm:ffc-fourier-inverse) cho ta $e$ (@exr:bwd-transform).

## So sánh bốn bộ giải mã

Hàm `TestDecoders` gửi 1000 từ mã ngẫu nhiên của $\operatorname{RS}_{256}[255, 223]$, mỗi từ có 16 lỗi ngẫu nhiên. Cả bốn bộ giải mã lần nào cũng trả về đúng từ đã gửi. @fig:bwd-counts đếm khối lượng công việc.

::: figure fig:bwd-counts {fig=d5-bwd-counts width=0.9}
Số phép nhân và phép nghịch đảo trong $\mathbb{F}_q$ cho một từ của $\operatorname{RS}_q[n, n - 2t]$ với $t = q/16$ lỗi, với $q = 16, 32, \dots, 256$ và $n = q - 1$. Đường trên cùng là bộ giải mã Berlekamp-Welch. Đường ở giữa là toàn bộ bộ giải mã dùng hội chứng; ba phiên bản của nó chênh nhau chưa tới 6 phần trăm. Các đường dưới chỉ đếm phần tìm đa thức định vị.
:::

Với $n = 255$, bộ giải mã Berlekamp-Welch cần khoảng $5.75$ triệu phép toán. Một bộ giải mã dùng hội chứng cần khoảng $23\,000$ phép toán, phần lớn trong số đó dành cho các hội chứng. Đa thức định vị tốn 1768 phép toán nếu dùng ma trận, 1104 nếu dùng thuật toán Euclid và 577 nếu dùng thanh ghi dịch. Với 16 lỗi, ma trận đầu tiên đã khả nghịch, đây là trường hợp tốt nhất cho @alg:bwd-pgz. Đây là các số đếm của một chương trình, cho một từ ở mỗi độ dài.

::: check chk:bwd-massey
1. Tìm độ phức tạp tuyến tính của $1, 1, 1, 1$ và của $1, 0, 0, 0$ trên $\mathbb{F}_2$, cùng với một thanh ghi ngắn nhất.
2. Một dãy gồm 20 số hạng có $L = 7$, và số hạng tiếp theo làm thanh ghi thất bại. Độ phức tạp mới là bao nhiêu?
3. Cho $w \le t$. Thuật toán cần bao nhiêu hội chứng thì mới chắc chắn có $C = \Lambda$?
:::
