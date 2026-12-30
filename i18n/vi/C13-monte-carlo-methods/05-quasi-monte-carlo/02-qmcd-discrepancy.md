---
title: "Độ lệch"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/02-qmcd-discrepancy.md
source_hash: "3997023c"
translator: agent
reviewed_by: ""
---

Để so sánh các tập điểm, ta cần một con số cho biết một tập trải ra đều đến mức nào. Ý tưởng là đếm. Một hộp có một đỉnh tại $0$ và có thể tích $0.3$ nên chứa khoảng $30\%$ số điểm, và độ lệch đo khoảng cách giữa các số đếm và các thể tích.

Trong cả chương, $P = (x_0, \dots, x_{n-1})$ là một danh sách gồm $n$ điểm trong $[0, 1)^d$, và một điểm có thể xuất hiện nhiều lần. Quy tắc là $Q_n(f) = \frac{1}{n} \sum_{i < n} f(x_i)$, và tích phân là $\theta = \pi(f) = \int_{[0,1]^d} f(x) \, dx$, với $\pi$ là phân phối đều. Với $a \in [0, 1]^d$, ta viết $[0, a) = \prod_j [0, a_j)$, viết $\lvert a \rvert_\times = a_1 a_2 \cdots a_d$ cho thể tích của nó, và viết $A([0, a))$ cho số các chỉ số $i$ có $x_i \in [0, a)$. Ở đây $\log$ là lôgarit tự nhiên.

## Đếm các điểm trong hộp

::: definition def:qmcd-local-discrepancy (Độ lệch địa phương) {lean="none: a definition of this chapter; Mathlib has no discrepancy"}
*Độ lệch địa phương* của $P$ tại $a \in [0, 1]^d$ là

$$ \delta(a) = \frac{A([0, a))}{n} - a_1 a_2 \cdots a_d . $$
:::

Như vậy $\delta(a) = Q_n(\mathbb{1}_{[0, a)}) - \pi(\mathbb{1}_{[0, a)})$ là sai số của quy tắc trên hàm chỉ thị của một hộp. Trong @fig:qmcd-local-discrepancy, hộp $[0, 0.6) \times [0, 0.5)$ có thể tích $0.3$ và chứa 6 trong 12 điểm, nên $\delta(0.6, 0.5) = 0.2$.

::: figure fig:qmcd-local-discrepancy {fig=c13-qmcd-local-discrepancy width=0.5}
12 điểm Halton đầu tiên với các cơ số 2 và 3 (@sec:qmcd-halton) và hộp $[0, 0.6) \times [0, 0.5)$. Hộp có thể tích $0.3$ và chứa 6 điểm, nên độ lệch địa phương tại đó là $6/12 - 0.3 = 0.2$.
:::

::: definition def:qmcd-star-discrepancy (Độ lệch sao) {lean="none: a definition of this chapter; Mathlib has no discrepancy"}
Ta gọi $D^*_n = \sup_{a \in [0, 1]^d} \lvert \delta(a) \rvert$ là **độ lệch sao** của $P$.
:::

::: definition def:qmcd-l2-discrepancy (Độ lệch L²) {lean="none: a definition of this chapter; Mathlib has no discrepancy"}
Ta gọi $D_2 = \big( \int_{[0, 1]^d} \delta(a)^2 \, da \big)^{1/2}$ là **độ lệch L²** của $P$.
:::

Vì $\lvert \delta \rvert \le D^*_n$ ở mọi nơi, nên $D_2 \le D^*_n$. Chữ “sao” cho biết các hộp có một đỉnh tại $0$.

## Một chiều

Khi $d = 1$, các hộp là các khoảng $[0, a)$, và độ lệch sao có một công thức tường minh. Lấy $n$ trung điểm $(2i - 1)/(2n)$. Một khoảng $[0, a)$ với $a$ lớn hơn một trung điểm một chút chứa khoảng $na + 1/2$ điểm, nên $D^*_n = 1/(2n)$. Kết quả tiếp theo nói rằng mọi tập khác đều kém hơn, và phần kém hơn bằng khoảng cách lớn nhất của tập đó đến các trung điểm.

::: proposition prop:qmcd-one-dimension (Độ lệch sao trong một chiều) {lean="none: not in Mathlib"}
Cho $d = 1$, và cho $x_{(1)} \le x_{(2)} \le \dots \le x_{(n)}$ là các điểm theo thứ tự tăng. Khi đó

$$ D^*_n = \frac{1}{2n} + \max_{1 \le i \le n} \Big\lvert x_{(i)} - \frac{2i - 1}{2n} \Big\rvert . $$
:::

::: proof
Gọi $M$ là giá trị lớn nhất ở vế phải, để $\frac{2i-1}{2n} - M \le x_{(i)} \le \frac{2i-1}{2n} + M$ với mọi $i$.

Thứ nhất, $\lvert \delta(a) \rvert \le \frac{1}{2n} + M$ với mọi $a \in [0, 1]$. Đặt $k = A([0, a))$, khi đó $\delta(a) = k/n - a$. Các điểm nhỏ hơn $a$ là $x_{(1)}, \dots, x_{(k)}$, nên $x_{(k)} < a$ nếu $k \ge 1$, và $a \le x_{(k+1)}$ nếu $k < n$. Nếu $k \ge 1$ thì $a > x_{(k)} \ge \frac{2k-1}{2n} - M$, nên $\delta(a) < \frac{k}{n} - \frac{2k-1}{2n} + M = \frac{1}{2n} + M$. Nếu $k = 0$ thì $\delta(a) = -a \le 0$. Nếu $k < n$ thì $a \le x_{(k+1)} \le \frac{2k+1}{2n} + M$, nên $-\delta(a) \le \frac{1}{2n} + M$. Nếu $k = n$ thì $-\delta(a) = a - 1 \le 0$.

Thứ hai, cận này đạt được hoặc được tiến gần tùy ý. Cho $i$ là chỉ số đạt $M$. Nếu $x_{(i)} = \frac{2i-1}{2n} + M$, lấy $a = x_{(i)}$. Có nhiều nhất $i - 1$ điểm nhỏ hơn $a$, nên $\delta(a) \le \frac{i-1}{n} - \frac{2i-1}{2n} - M = -\frac{1}{2n} - M$. Nếu $x_{(i)} = \frac{2i-1}{2n} - M$, lấy $a$ trong $(x_{(i)}, 1]$. Có ít nhất $i$ điểm nhỏ hơn $a$, nên $\delta(a) \ge \frac{i}{n} - a$, và đại lượng này dần đến $\frac{i}{n} - x_{(i)} = \frac{1}{2n} + M$ khi $a$ giảm về $x_{(i)}$. Trong cả hai trường hợp, $D^*_n \ge \frac{1}{2n} + M$.
:::

Vậy trong một chiều, $D^*_n \ge 1/(2n)$ với mọi tập, và dấu bằng chỉ xảy ra với các trung điểm. Do đó một tập gồm $n$ điểm không bao giờ có độ lệch nhỏ hơn bậc $1/n$. Câu hỏi của chương là trong $d$ chiều, ta có thể đến gần $1/n$ đến mức nào.

## Độ lệch và sự hội tụ

Bây giờ ta hỏi $D^*_n \to 0$ có nghĩa gì với một dãy vô hạn $x_0, x_1, \dots$, khi $D^*_n$ là độ lệch của $n$ điểm đầu tiên của dãy. Một dãy trong $[0, 1)^d$ được gọi là phân bố đều nếu với mọi $a \in [0, 1]^d$, tỉ lệ các điểm thuộc $[0, a)$ trong $n$ điểm đầu tiên của dãy dần đến $a_1 \cdots a_d$.

::: proposition prop:qmcd-convergence (Độ lệch và sự hội tụ của quy tắc) {lean="none: not in Mathlib"}
Với một dãy $x_0, x_1, \dots$ trong $[0, 1)^d$, với $Q_n$ và $D^*_n$ lập từ $n$ điểm đầu tiên của dãy, ba mệnh đề sau là tương đương:

1. $D^*_n \to 0$;
2. $Q_n(f) \to \int_{[0, 1]^d} f$ với mọi hàm liên tục $f$ trên $[0, 1]^d$;
3. dãy phân bố đều: $\delta_n(a) \to 0$ với mọi $a \in [0, 1]^d$.
:::

::: proof
1 kéo theo 2. Mỗi hộp nửa mở $B = \prod_j [b_j, c_j)$ với $0 \le b_j \le c_j \le 1$ có $\mathbb{1}_B(x) = \prod_j (\mathbb{1}_{[0, c_j)}(x_j) - \mathbb{1}_{[0, b_j)}(x_j))$. Khai triển tích này: $\mathbb{1}_B$ là tổng có dấu của $2^d$ hàm chỉ thị của các hộp $[0, e)$. Cả $Q_n$ và tích phân đều tuyến tính, nên sai số của quy tắc trên $\mathbb{1}_B$ không quá $2^d D^*_n$. Bây giờ cho $f$ liên tục và $\varepsilon > 0$. Hình lập phương là compact, nên $f$ liên tục đều, và có một số $m$ sao cho $\lvert f(x) - f(y) \rvert \le \varepsilon$ khi mọi $\lvert x_j - y_j \rvert \le 1/m$. Chia $[0, 1)^d$ thành $m^d$ hộp $B_k = \prod_j [k_j/m, (k_j + 1)/m)$, và đặt $s = \sum_k f(k/m) \mathbb{1}_{B_k}$. Khi đó $\lvert f - s \rvert \le \varepsilon$ trên $[0, 1)^d$, và

$$ \lvert Q_n(f) - \pi(f) \rvert \le 2\varepsilon + \sum_k \lvert f(k/m) \rvert \, \lvert Q_n(\mathbb{1}_{B_k}) - \pi(\mathbb{1}_{B_k}) \rvert \le 2\varepsilon + m^d \lVert f \rVert_\infty 2^d D^*_n . $$

Vậy $\limsup_n \lvert Q_n(f) - \pi(f) \rvert \le 2\varepsilon$ với mọi $\varepsilon > 0$.

2 kéo theo 3. Cố định $a$ có mọi $a_j > 0$; nếu có $a_j = 0$ thì $\delta_n(a) = 0$. Với $0 < \eta < \min_j a_j$, cho $g^+_j$ bằng $1$ trên $[0, a_j]$, bằng $0$ trên $[a_j + \eta, 1]$ và tuyến tính ở giữa, và cho $g^-_j$ bằng $1$ trên $[0, a_j - \eta]$, bằng $0$ trên $[a_j, 1]$ và tuyến tính ở giữa. Các tích $g^\pm(x) = \prod_j g^\pm_j(x_j)$ là liên tục, và $g^- \le \mathbb{1}_{[0, a)} \le g^+$. Các tích phân một biến của $g^+_j$ và $g^-_j$ nằm trong $[0, 1]$ và chênh nhau không quá $2\eta$. Với các số $u_j, w_j$ trong $[0, 1]$, ta có $\lvert \prod u_j - \prod w_j \rvert \le \sum_j \lvert u_j - w_j \rvert$, nên $\pi(g^+) - \pi(g^-) \le 2d\eta$. Từ $Q_n(g^-) \le Q_n(\mathbb{1}_{[0, a)}) \le Q_n(g^+)$ và mệnh đề 2, giới hạn trên và giới hạn dưới của $A_n([0, a))/n$ cách $a_1 \cdots a_d$ không quá $2d\eta$.

3 kéo theo 1. Cố định $m$. Với $a \in [0, 1]^d$, cho $a^-$ và $a^+$ có các tọa độ $\lfloor m a_j \rfloor/m$ và $\lceil m a_j \rceil/m$. Khi đó $[0, a^-) \subseteq [0, a) \subseteq [0, a^+)$, và theo cùng bất đẳng thức về tích, thể tích của $[0, a^+)$ và của $[0, a^-)$ chênh nhau không quá $d/m$. Vậy $\delta_n(a) \le \delta_n(a^+) + d/m$ và $\delta_n(a) \ge \delta_n(a^-) - d/m$, và

$$ D^*_n \le \max_{g} \lvert \delta_n(g) \rvert + \frac{d}{m} , $$

trong đó $g$ chạy qua $(m + 1)^d$ điểm có mọi tọa độ thuộc $\{0, 1/m, \dots, 1\}$. Giá trị lớn nhất của một số hữu hạn dãy dần đến $0$ cũng dần đến $0$, nên $\limsup_n D^*_n \le d/m$ với mọi $m$.
:::

Năm 1916, Weyl chứng minh rằng với mọi số vô tỉ $\alpha$, dãy các phần lẻ $\{k\alpha\}$, $k = 0, 1, \dots$, phân bố đều trong $[0, 1)$ [@weyl1916]. Mệnh đề trên không cho tốc độ hội tụ. Phần còn lại của chương nói về tốc độ, và bất đẳng thức của @sec:qmcd-koksma biến một tốc độ của $D^*_n$ thành một tốc độ của sai số.

## Một công thức cho độ lệch L²

Cận trên đúng trong $D^*_n$ đạt được hoặc được tiến gần tại các đỉnh có tọa độ là tọa độ của các điểm hoặc bằng $1$, vì $A([0, a))$ chỉ thay đổi tại đó. Vì vậy một phép tính trực tiếp phải xét khoảng $n^d$ đỉnh, mỗi đỉnh với $n$ điểm. Công thức Warnock tính $D_2$ với $d n^2$ phép tính.

::: proposition prop:qmcd-l2-formula (Công thức Warnock) {lean="none: not in Mathlib"}
Với các điểm $x_i = (x_{i1}, \dots, x_{id})$,

$$ D_2^2 = \frac{1}{3^d} - \frac{2}{n} \sum_{i < n} \prod_{j \le d} \frac{1 - x_{ij}^2}{2} + \frac{1}{n^2} \sum_{i, k < n} \prod_{j \le d} \big( 1 - \max(x_{ij}, x_{kj}) \big) . $$
:::

::: proof
Viết $\delta(a) = \frac{1}{n} \sum_i \mathbb{1}\{x_i < a\} - \prod_j a_j$, trong đó $x_i < a$ nghĩa là $x_{ij} < a_j$ với mọi $j$, để $\mathbb{1}\{x_i < a\} = \prod_j \mathbb{1}\{x_{ij} < a_j\}$. Bình phương lên, rồi lấy tích phân từng số hạng. Mỗi số hạng là tích của các hàm, mỗi hàm chỉ phụ thuộc vào một tọa độ, nên theo định lý Tonelli (@thm:fub-tonelli), tích phân của nó là tích của các tích phân một biến:

$$ \begin{aligned} &\int_0^1 a^2 \, da = \frac{1}{3}, \qquad \int_0^1 \mathbb{1}\{x_{ij} < a\} \, a \, da = \frac{1 - x_{ij}^2}{2}, \\ &\int_0^1 \mathbb{1}\{x_{ij} < a\} \mathbb{1}\{x_{kj} < a\} \, da = 1 - \max(x_{ij}, x_{kj}) . \end{aligned} $$

Khi đó đẳng thức $(u - v)^2 = u^2 - 2uv + v^2$ cho ba tổng.
:::

Với 12 điểm Halton của @fig:qmcd-local-discrepancy, chương trình cho $D^*_{12} = 0.25$ bằng cách tìm trên các đỉnh, và $D_2 = 0.0917$ bằng công thức Warnock. Với một điểm $x$ khi $d = 1$, công thức cho $D_2^2 = \frac{1}{3} - x + x^2$, và giá trị này nhỏ nhất tại $x = 1/2$.

::: pitfall pit:qmcd-l2-small (Độ lệch L² nhỏ có thể che giấu một hộp xấu)
$D_2 \le D^*_n$, và bất đẳng thức này có thể còn xa dấu bằng. Một tập có thể có một hộp với độ lệch địa phương lớn nhưng gần hộp đó có ít thể tích, nên $D_2$ nhỏ còn $D^*_n$ thì không. Các cận của @sec:qmcd-koksma dùng $D^*_n$. Cận dưới của @sec:qmcd-lower dùng $D_2$, nên nó cũng là một cận dưới cho $D^*_n$.
:::

::: check chk:qmcd-discrepancy

1. Tìm $D^*_n$ của $n$ điểm $0, 1/n, \dots, (n-1)/n$ trong $[0, 1)$.
2. Vì sao chứng minh mệnh đề 1 kéo theo mệnh đề 2 cần các hộp $[b, c)$, mà không chỉ các hộp $[0, a)$?
3. Dùng công thức Warnock để tính $D_2$ của một điểm $x = 0$ trong $[0, 1)^d$.
:::
