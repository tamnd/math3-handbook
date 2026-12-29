---
title: "Mô hình"
source: content/D15-randomized-algorithms/06-streaming-sketches/02-skch-model.md
source_hash: "85466266"
translator: agent
reviewed_by: ""
---

Trong cả chương, ta viết $[n] = \{1, \dots, n\}$ cho tập các phần tử có thể có.

::: definition def:skch-stream (Luồng và vectơ tần số) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Một luồng dữ liệu trên $[n]$ là một dãy hữu hạn $\sigma = (a_1, \dots, a_N)$ với $a_j \in [n]$. Độ dài của nó là $N$. Vectơ tần số của $\sigma$ là $f = (f_1, \dots, f_n)$, trong đó $f_i = |\{j : a_j = i\}|$ là số lần xuất hiện của $i$.

Tổng quát hơn, một luồng cập nhật là một dãy các cặp $(a_j, c_j)$ với $a_j \in [n]$ và $c_j \in \mathbb{Z}$. Vectơ tần số của nó có $f_i = \sum_{j : a_j = i} c_j$. Trong mô hình máy tính tiền (cash register), mọi $c_j$ đều dương. Trong mô hình cửa xoay (turnstile), các $c_j$ có thể âm.
:::

Một luồng đơn giản là mô hình máy tính tiền với mọi $c_j = 1$. Một thuật toán luồng dữ liệu đọc các phần tử một lần, theo thứ tự của chúng, và giữ một trạng thái giữa các lần đọc. Ta làm cho từ “bộ nhớ” có nghĩa chính xác như sau. Một thuật toán luồng dữ liệu tất định trên $[n]$ được cho bởi một tập $Q$ các trạng thái, một trạng thái bắt đầu $q_0 \in Q$, một ánh xạ bước $\tau \colon Q \times [n] \to Q$ và một ánh xạ đầu ra $\mathrm{out} \colon Q \to \mathbb{R}$. Trên luồng $(a_1, \dots, a_N)$, nó tính $q_j = \tau(q_{j - 1}, a_j)$ với $j = 1, \dots, N$ và cho đầu ra $\mathrm{out}(q_N)$. Nó dùng $s$ bit bộ nhớ nếu $|Q| \le 2^s$. Bản thân chương trình không được tính. Một thuật toán luồng dữ liệu ngẫu nhiên hóa rút một hạt giống ngẫu nhiên trước phần tử đầu tiên, và mỗi ánh xạ có thể phụ thuộc vào hạt giống đó. Đây là **mô hình luồng dữ liệu**.

Máy tính là máy RAM theo từ của D12, Chương 1, với một đồng xu cân đối có chi phí đơn vị. Mọi thuật toán ngẫu nhiên hóa của chương này đều là thuật toán Monte Carlo: chúng luôn dừng, và câu trả lời của chúng là tốt với một xác suất được nêu rõ.

::: definition def:skch-frequency-moment (Các mômen tần số) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Cho $f$ là vectơ tần số của một luồng. Với $k \ge 1$, **mômen tần số** thứ $k$ là $F_k = \sum_{i=1}^{n} f_i^k$. Mômen $F_0$ là số các chỉ số $i$ với $f_i \ne 0$, và $F_\infty = \max_i |f_i|$.
:::

Với một luồng đơn giản, $F_0$ là số phần tử phân biệt và $F_1 = N$ là độ dài. Ta cũng viết $\lVert f \rVert_1 = \sum_i |f_i|$ và $\lVert f \rVert_2 = \sqrt{F_2}$. Một ước lượng $y$ của một số $F > 0$ nằm trong phạm vi thừa số $1.1$ nếu $F/1.1 \le y \le 1.1F$, và tương tự với các thừa số khác. Nó nằm trong phạm vi $1 \pm \varepsilon$ nếu $|y - F| \le \varepsilon F$.

Một bộ đếm cộng $1$ cho mỗi phần tử tính $F_1$ chính xác trong $\lceil \log_2(N + 1) \rceil$ bit. Mệnh đề sau cho thấy $F_0$ thì khác. Chứng minh của nó dùng entropy nhị phân $H(\alpha) = -\alpha\log_2\alpha - (1 - \alpha)\log_2(1 - \alpha)$, và $H(1/4) = 0.811278$ tới sáu chữ số.

::: proposition prop:skch-deterministic-lower (Thuật toán tất định cho số phần tử phân biệt) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Cho $n \ge 2$, và đặt $L = \lfloor n/2 \rfloor$.

1. Một thuật toán luồng dữ liệu tất định trên $[n]$ cho đầu ra đúng bằng $F_0$ trên mọi luồng dùng ít nhất $n$ bit.
2. Một thuật toán luồng dữ liệu tất định trên $[n]$ cho đầu ra $F_0$ trong phạm vi thừa số $1.1$ trên mọi luồng khác rỗng dùng ít nhất $(1 - H(1/4))L \ge 0.188L$ bit.
:::

::: proof
Hai luồng dẫn tới cùng một trạng thái thì nhận cùng một đầu ra sau mọi phần nối tiếp chung, vì khi đó các trạng thái về sau bằng nhau.

Phần 1. Với mỗi tập $S \subseteq [n]$, cho $\sigma_S$ là luồng gồm các phần tử của $S$ theo thứ tự tăng dần. Giả sử $\sigma_S$ và $\sigma_T$ dẫn tới cùng một trạng thái với $S \ne T$ nào đó, và giả sử $i \in S \setminus T$ (nếu không, hãy đổi chỗ hai tên). Với phần nối tiếp rỗng, các đầu ra là $|S|$ và $|T|$, nên $|S| = |T|$. Với phần nối tiếp $(i)$, các đầu ra là $F_0 = |S|$ và $F_0 = |T| + 1$, nên $|S| = |T| + 1$. Đây là một mâu thuẫn. Vậy $2^n$ luồng $\sigma_S$ dẫn tới $2^n$ trạng thái khác nhau, và $2^s \ge |Q| \ge 2^n$.

Phần 2. Bước 1: một bộ mã. Đặt $r = \lfloor L/4 \rfloor$. Hình cầu bán kính $r$ quanh một từ của $\{0, 1\}^L$ có $V = \sum_{j \le r} \binom{L}{j}$ từ theo khoảng cách Hamming. Chọn các từ $x^{(1)}, x^{(2)}, \dots$ lần lượt từng từ một, mỗi từ cách mọi từ đã chọn trước đó ít nhất $r + 1$. Việc này làm được chừng nào các hình cầu quanh các từ đã chọn chưa phủ hết $\{0, 1\}^L$. Vậy nó cho một tập $C$ các từ có khoảng cách từng đôi ít nhất $r + 1$ và $|C| \ge 2^L/V$.

Bước 2: kích thước của hình cầu. Đặt $\alpha = 1/4$, nên $r \le \alpha L$. Với $j \le \alpha L$, ta có $\alpha^j(1 - \alpha)^{L - j} = (1 - \alpha)^L (\frac{\alpha}{1 - \alpha})^j \ge \alpha^{\alpha L}(1 - \alpha)^{(1 - \alpha)L}$, vì $\frac{\alpha}{1 - \alpha} \le 1$. Theo định lý nhị thức,
$$
\begin{aligned}
    1 &= \sum_{j=0}^{L} \binom{L}{j}\alpha^j(1 - \alpha)^{L - j}
    \ge V\alpha^{\alpha L}(1 - \alpha)^{(1 - \alpha)L} \\
    &= V \cdot 2^{-H(\alpha)L} .
    \end{aligned}
$$
Vậy $V \le 2^{H(1/4)L}$ và $|C| \ge 2^{(1 - H(1/4))L}$.

Bước 3: các luồng. Với $x \in C$, đặt $S_x = \{2j - 1 + x_j : 1 \le j \le L\}$, một tập gồm $L$ phần tử của $[2L] \subseteq [n]$, và cho $\sigma_x$ liệt kê $S_x$ theo thứ tự tăng dần. Với $x \ne y$ trong $C$, các tập $S_x$ và $S_y$ khác nhau ở các vị trí $j$ có $x_j \ne y_j$. Vậy $|S_x \cup S_y| = L + \mathrm{dist}(x, y) \ge L + r + 1$.

Bước 4: mâu thuẫn. Giả sử $\sigma_x$ và $\sigma_y$ dẫn tới cùng một trạng thái với $x \ne y$ nào đó. Nối tiếp cả hai bằng $\sigma_x$. Luồng $\sigma_x\sigma_x$ có $F_0 = L$, và $\sigma_y\sigma_x$ có $F_0 \ge L + r + 1 > \frac{5}{4}L$. Đầu ra chung $z$ thỏa mãn $z \le 1.1L$ và $z \ge (L + r + 1)/1.1 > 1.136L$. Điều này không thể xảy ra, nên các từ của $C$ dẫn tới các trạng thái khác nhau. Do đó $2^s \ge |C|$, và $s \ge (1 - H(1/4))L$, trong đó $1 - H(1/4) = 0.188722$ tới sáu chữ số.
:::

Cả hai phần đều là khẳng định về mọi luồng. Một thuật toán ngẫu nhiên hóa chỉ cần tốt với xác suất cao trên mỗi luồng cố định, và các mục sau cho thấy rằng điều này làm thay đổi câu trả lời. Alon, Matias và Szegedy chứng minh phần 2 ở dạng “sai số tương đối $0.1$” với một họ các tập có cỡ $n/4$ [@alonmatiasszegedy1999, Proposition 3.7]. @exr:skch-equality-reduction cho một dạng yếu hơn của phần 1 từ cận cho tính bằng nhau ở Chương 4.

::: check chk:skch-model

1. Một luồng cập nhật là $(3, 2), (1, 5), (3, -1)$ trên $[3]$. Hãy nêu $f$, $F_0$ và $F_2$. Đây là mô hình nào?
2. Trong phần 1, vì sao luồng $\sigma_S$ phải dùng các phần tử của $S$ theo một thứ tự cố định?
3. Với $L = 8$, $r$ và $V$ là bao nhiêu, và cận $2^L/V$ là bao nhiêu?
:::
