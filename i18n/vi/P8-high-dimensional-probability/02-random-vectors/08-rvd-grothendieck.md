---
title: "Dấu của các biến Gauss"
source: content/P8-high-dimensional-probability/02-random-vectors/08-rvd-grothendieck.md
source_hash: "b864b2d4"
translator: agent
reviewed_by: ""
---

Cho $A = (a_{ij})$ là một ma trận thực $m \times n$. Ta tìm các dấu $s_i, t_j \in \{-1, 1\}$ làm cho $\sum a_{ij} s_i t_j$ lớn nhất có thể. Trong trường hợp tổng quát, người ta không biết phương pháp nhanh nào. Một bài toán dễ hơn thay mỗi dấu bằng một vectơ đơn vị: tìm giá trị lớn nhất của $\sum a_{ij} \langle u_i, v_j \rangle$ trên các vectơ đơn vị trong một không gian có số chiều tùy ý. Đây là một quy hoạch nửa xác định, và cuốn C4 giải các quy hoạch như vậy với độ chính xác tùy ý trong thời gian đa thức. Các dấu là các vectơ đơn vị trong $\mathbb{R}^1$, nên giá trị lớn nhất của bài toán này ít nhất bằng giá trị lớn nhất của bài toán về các dấu. Grothendieck chứng minh rằng tỉ số của hai giá trị lớn nhất này không vượt quá một hằng số, bất kể cỡ của ma trận. Chứng minh dùng một vectơ Gauss để biến các vectơ đơn vị thành các dấu.

## Kỳ vọng của một tích các dấu

Ta viết $\operatorname{sgn}(x) = 1$ khi $x \ge 0$ và $\operatorname{sgn}(x) = -1$ khi $x < 0$.

::: lemma lem:rvd-sign-identity (Đồng nhất thức về dấu) {lean="none: một liên kết mới, dự định cho chương này"}
Cho $u$ và $v$ là các vectơ đơn vị trong $\mathbb{R}^d$, với góc $\alpha = \arccos \langle u, v \rangle \in [0, \pi]$. Khi đó
$$ \mathbb{P}\big( \operatorname{sgn} \langle g, u \rangle \ne \operatorname{sgn} \langle g, v \rangle \big) = \frac{\alpha}{\pi} , \qquad \mathbb{E}\big[ \operatorname{sgn} \langle g, u \rangle \, \operatorname{sgn} \langle g, v \rangle \big] = \frac2\pi \arcsin \langle u, v \rangle . $$ {#eq:rvd-sign-identity}
:::

::: proof
Với $d = 1$ ta có $v = \pm u$, và cả hai công thức đều đúng. Cho $d \ge 2$. Chỉ hình chiếu của $g$ lên một mặt phẳng chứa $u$ và $v$ là quan trọng. Trong một cơ sở trực chuẩn của mặt phẳng này, hai tọa độ của hình chiếu độc lập và có phân phối $N(0, 1)$ (@prop:lind-gaussian-linear), nên hướng $\theta$ của nó có phân phối đều trên đường tròn đơn vị (@lem:rvd-direction). Dấu của $\langle \theta, u \rangle$ là âm trên một nửa đường tròn, và nửa đường tròn ứng với $v$ cũng là nửa đó, quay đi một góc $\alpha$. Các dấu khác nhau trên hai cung có độ dài $\alpha$, sai khác các điểm đầu mút. Vậy xác suất là $\frac{2\alpha}{2\pi} = \frac\alpha\pi$, như @fig:rvd-signs cho thấy. Kỳ vọng của tích là $1 - \frac{2\alpha}{\pi} = \frac2\pi \big( \frac\pi2 - \alpha \big)$, và $\frac\pi2 - \arccos s = \arcsin s$.
:::

::: figure fig:rvd-signs {fig=p8-rvd-signs width=0.62}
Hai đường thẳng trực giao với $u$ và với $v$ chia mặt phẳng thành bốn hình quạt. Trong các hình quạt tô màu, mỗi hình quạt có góc $\alpha$, dấu của $\langle g, u \rangle$ và của $\langle g, v \rangle$ khác nhau. Ở đây $\alpha = 50$ độ, nên các dấu khác nhau với xác suất $\frac{50}{180} = 0.278$.
:::

Nếu không có arcsin thì đồng nhất thức này giải ngay bài toán: các dấu của $\langle g, u_i \rangle$ và $\langle g, v_j \rangle$ sẽ cho kỳ vọng bằng $\frac2\pi$ nhân với giá trị của các vectơ. Chứng minh của Krivine khử arcsin. Trước hết, chứng minh này thay các vectơ bằng những vectơ đơn vị khác, có tích trong là sin của các bội của tích trong cũ.

## Bất đẳng thức Grothendieck

::: theorem thm:rvd-grothendieck (Bất đẳng thức Grothendieck) {lean="none: không có trong Mathlib, và chứng minh cần các tổng vô hạn của lũy thừa tensor"}
Cho $A = (a_{ij})$ là một ma trận thực $m \times n$ sao cho $\big\lvert \sum_{i,j} a_{ij} s_i t_j \big\rvert \le 1$ với mọi dấu $s_i, t_j \in \{-1, 1\}$. Khi đó với mọi vectơ đơn vị $u_1, \ldots, u_m, v_1, \ldots, v_n$ trong một không gian Hilbert thực
$$ \Big\lvert \sum_{i,j} a_{ij} \langle u_i, v_j \rangle \Big\rvert \le K , \qquad K = \frac{\pi}{2 \log(1 + \sqrt2)} = 1.7822\ldots $$ {#eq:rvd-grothendieck}
:::

Đây là **bất đẳng thức Grothendieck**. Hằng số $K$ không phụ thuộc vào $m$, vào $n$ hay vào không gian.

::: proof
*Bước 1: các vectơ mới.* Không gian sinh bởi $m + n$ vectơ đã cho có số chiều hữu hạn $d$, nên ta có thể giả sử chúng nằm trong $\mathbb{R}^d$. Với $x \in \mathbb{R}^d$ và $q \ge 1$, gọi $x^{\otimes q}$ là vectơ trong $\mathbb{R}^{d^q}$ có các tọa độ $x_{k_1} x_{k_2} \cdots x_{k_q}$ với $1 \le k_1, \ldots, k_q \le d$. Đây là tensor $x \otimes \cdots \otimes x$ (@def:tp-tensor-product). Tích của $q$ tổng bằng nhau cho
$$ \langle x^{\otimes q}, y^{\otimes q} \rangle = \sum_{k_1, \ldots, k_q} x_{k_1} y_{k_1} \cdots x_{k_q} y_{k_q} = \langle x, y \rangle^q . $$ {#eq:rvd-tensor-power}
Cho $c > 0$. Hàm sin có khai triển $\sin(c s) = \sum_{q \text{ lẻ}} (-1)^{(q-1)/2} \frac{c^q}{q!} s^q$. Ta định nghĩa hai vectơ có các phần, mỗi phần ứng với một số $q$ lẻ,
$$ \Phi(x) = \Big( \sqrt{\tfrac{c^q}{q!}} \; x^{\otimes q} \Big)_{q \text{ lẻ}} , \qquad \Psi(y) = \Big( (-1)^{(q-1)/2} \sqrt{\tfrac{c^q}{q!}} \; y^{\otimes q} \Big)_{q \text{ lẻ}} . $$
Đây là các dãy có tổng bình phương hữu hạn, nên chúng là phần tử của không gian Hilbert $\ell^2$, và theo @eq:rvd-tensor-power
$$ \langle \Phi(x), \Psi(y) \rangle = \sin( c \langle x, y \rangle ) , \qquad \lvert \Phi(x) \rvert^2 = \lvert \Psi(x) \rvert^2 = \sum_{q \text{ lẻ}} \frac{c^q}{q!} \lvert x \rvert^{2q} = \sinh c \quad \text{với } \lvert x \rvert = 1 . $$
Chọn $c$ với $\sinh c = 1$, tức là $c = \log(1 + \sqrt2)$. Khi đó $U_i = \Phi(u_i)$ và $V_j = \Psi(v_j)$ là các vectơ đơn vị với
$$ \langle U_i, V_j \rangle = \sin( c \langle u_i, v_j \rangle ) , \qquad \lvert c \langle u_i, v_j \rangle \rvert \le c < 1 < \tfrac\pi2 . $$ {#eq:rvd-krivine-vectors}

*Bước 2: các dấu ngẫu nhiên.* Các vectơ $U_i$ và $V_j$ sinh ra một không gian con của $\ell^2$ có số chiều không quá $m + n$. Nhờ một cơ sở trực chuẩn của không gian con này, ta chuyển chúng thành các vectơ đơn vị trong $\mathbb{R}^{m+n}$ với cùng các tích trong. Gọi $g$ là một vectơ Gauss chuẩn tắc ở đó, và đặt $s_i = \operatorname{sgn} \langle g, U_i \rangle$ và $t_j = \operatorname{sgn} \langle g, V_j \rangle$. Theo @lem:rvd-sign-identity và @eq:rvd-krivine-vectors, $\mathbb{E}[s_i t_j] = \frac2\pi \arcsin \sin( c \langle u_i, v_j \rangle ) = \frac{2c}{\pi} \langle u_i, v_j \rangle$.

*Bước 3: kỳ vọng.* Với mọi giá trị của $g$, $\lvert \sum a_{ij} s_i t_j \rvert \le 1$. Kỳ vọng thỏa mãn cùng một cận:
$$ 1 \ge \Big\lvert \mathbb{E} \sum_{i,j} a_{ij} s_i t_j \Big\rvert = \frac{2c}{\pi} \Big\lvert \sum_{i,j} a_{ij} \langle u_i, v_j \rangle \Big\rvert . $$
Vậy @eq:rvd-grothendieck đúng với $K = \frac{\pi}{2c}$.
:::

::: example ex:rvd-two-by-two (Tỉ số bằng căn bậc hai của 2)
Cho $A$ có các hàng $(1, 1)$ và $(1, -1)$. Với các dấu, $\sum a_{ij} s_i t_j = s_1 (t_1 + t_2) + s_2 (t_1 - t_2)$. Một trong hai biểu thức trong ngoặc bằng $0$ và biểu thức kia bằng $\pm 2$, nên giá trị lớn nhất là $2$. Với các vectơ đơn vị, $u_1$ và $u_2$ tốt nhất hướng theo $v_1 + v_2$ và $v_1 - v_2$, và giá trị là $\lvert v_1 + v_2 \rvert + \lvert v_1 - v_2 \rvert$. Hai bình phương có tổng $4$, nên giá trị này không vượt quá $\sqrt{2 \cdot 4} = 2 \sqrt2$, và có dấu bằng khi $v_1$ và $v_2$ trực giao. Tỉ số của hai giá trị lớn nhất là $\sqrt2$.
:::

Vậy hằng số tốt nhất trong bất đẳng thức Grothendieck ít nhất là $1.414$. Hằng số này nhỏ hơn số của Krivine [@braverman2013], và người ta chưa biết giá trị của nó.

## Lát cắt lớn nhất

Đồng nhất thức về dấu cũng cho một thuật toán trên đồ thị. Cho một đồ thị có các đỉnh $1, \ldots, N$ và các trọng số $w_{ij} \ge 0$ trên các cạnh. Giá trị của một lát cắt thành hai phần là tổng trọng số của các cạnh nối hai phần. Khi dùng dấu để chỉ các phần, lát cắt lớn nhất là
$$ M = \max_{s \in \{-1, 1\}^N} \sum_{\text{cạnh } ij} w_{ij} \, \frac{1 - s_i s_j}{2} , \qquad M \le M_v = \max_{\lvert u_i \rvert = 1} \sum_{\text{cạnh } ij} w_{ij} \, \frac{1 - \langle u_i, u_j \rangle}{2} . $$ {#eq:rvd-cut}
Giá trị lớn nhất trong công thức thứ hai lấy trên các vectơ đơn vị trong $\mathbb{R}^N$, và lại là một quy hoạch nửa xác định. Goemans và Williamson tính các vectơ như vậy rồi đặt $s_i = \operatorname{sgn} \langle g, u_i \rangle$.

::: proposition prop:rvd-rounding (Phép làm tròn của Goemans và Williamson) {lean="none: trước hết cần đồng nhất thức về dấu"}
Cho $u_1, \ldots, u_N$ là các vectơ đơn vị có giá trị $M_v$ trong @eq:rvd-cut. Giá trị của lát cắt ngẫu nhiên $s_i = \operatorname{sgn} \langle g, u_i \rangle$ có kỳ vọng ít nhất là $\beta M_v$, trong đó
$$ \beta = \min_{0 < \alpha \le \pi} \frac{2 \alpha}{\pi (1 - \cos \alpha)} = 0.8785\ldots $$ {#eq:rvd-cut-factor}
Vậy $\beta M_v \le M \le M_v$.
:::

::: proof
Theo @lem:rvd-sign-identity, một cạnh $ij$ bị cắt với xác suất $\alpha_{ij} / \pi$, trong đó $\alpha_{ij}$ là góc giữa $u_i$ và $u_j$. Theo định nghĩa của $\beta$, xác suất này ít nhất là $\beta \, \frac{1 - \cos \alpha_{ij}}{2}$, kể cả khi $\alpha_{ij} = 0$. Nhân với $w_{ij} \ge 0$ rồi lấy tổng theo các cạnh.

Đạo hàm của $F(\alpha) = \alpha / (1 - \cos \alpha)$ có cùng dấu với $k(\alpha) = 1 - \cos \alpha - \alpha \sin \alpha$. Ở đây $k(0) = 0$, $k(\pi) = 2$ và $k'(\alpha) = - \alpha \cos \alpha$. Vậy $k$ giảm trên $[0, \frac\pi2]$ và tăng trên $[\frac\pi2, \pi]$, và có đúng một không điểm $\alpha_0$ trong $(0, \pi)$. Tại đó $F$ đạt giá trị nhỏ nhất. Phương pháp chia đôi cho $\alpha_0 = 2.3311$ và $\beta = \frac2\pi F(\alpha_0) = 0.87857$, là điểm thấp nhất trong @fig:rvd-cut.
:::

::: figure fig:rvd-cut {fig=p8-rvd-cut width=0.85}
Nhân tử $\frac{2 \alpha}{\pi (1 - \cos \alpha)}$ với các góc từ $40$ đến $180$ độ. Giá trị nhỏ nhất $0.8786$ đạt được tại $133.6$ độ.
:::

Với chu trình có $5$ đỉnh, tỉ số là $0.8845$ (@exr:rvd-five-cycle). Ở đây một cận cho từng cạnh là đủ, vì các trọng số không âm. Trong bất đẳng thức Grothendieck, các $a_{ij}$ có cả hai dấu, nên chứng minh cần Bước 1.

::: check chk:rvd-grothendieck
1. @lem:rvd-sign-identity nói gì khi $u = v$ và khi $u = -v$?
2. Cho $A$ là ma trận đơn vị $n \times n$. Hãy so sánh giá trị lớn nhất trên các dấu với giá trị lớn nhất trên các vectơ đơn vị.
3. Chứng minh dùng $c < \frac\pi2$ ở đâu?
:::
