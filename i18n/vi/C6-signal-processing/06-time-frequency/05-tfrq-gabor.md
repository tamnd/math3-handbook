---
title: "Khung gồm các cửa sổ đã dời"
source: content/C6-signal-processing/06-time-frequency/05-tfrq-gabor.md
source_hash: "dd2860f0"
translator: agent
reviewed_by: ""
---

Biến đổi liên tục dùng nguyên tử $g_{x, \xi}$ tại mọi điểm của mặt phẳng. Ta chỉ giữ lại các điểm của một dàn.

::: definition def:tfrq-gabor (Hệ Gabor)
Cho $g \in L^2(\mathbb{R})$ và $a, b > 0$. **Hệ Gabor** của $g$ với các bước $a$ và $b$ là họ
$$ g_{na, mb}(t) = e^{2\pi i m b t} \, g(t - na) , \qquad n, m \in \mathbb{Z} . $$ {#eq:tfrq-gabor}
Nếu nó là một khung của $L^2(\mathbb{R})$, nó là một **khung Gabor**.
:::

::: lean def:tfrq-gabor
:::

Có một nguyên tử cho mỗi ô có diện tích $ab$ trong mặt phẳng thời gian và tần số (@fig:tfrq-lattice). Với $ab < 1$ các nguyên tử nằm dày, và ta chờ đợi có sự dư thừa. Lựa chọn của chính Gabor là $ab = 1$.

::: figure fig:tfrq-lattice {fig=c6-tfrq-lattice width=0.95}
Dàn của một hệ Gabor với cửa sổ Gauss $g_\sigma$, $\sigma = \frac{1}{2\sqrt\pi}$, và hộp của mỗi nguyên tử. Bên trái: $ab = \frac12$, với các hộp chồng lên nhau. Ở giữa: $ab = 1$. Bên phải: $ab = 2$. Ở đây các nguyên tử không tạo thành một khung.
:::

Với các cửa sổ có giá bị chặn, ta tính được chính xác toán tử khung.

::: theorem thm:tfrq-painless (Cửa sổ có giá ngắn) {lean="none: the painless Gabor expansion needs the Fourier series of a function on an interval of length 1/b and Parseval on L^2 of the line, which Mathlib does not combine"}
Cho $a, b > 0$, cho $g$ bị chặn và đo được, và cho $g = 0$ ở ngoài một khoảng có độ dài $\frac1b$. Đặt $G(t) = \sum_{n \in \mathbb{Z}} |g(t - na)|^2$. Khi đó với mọi $f \in L^2(\mathbb{R})$
$$ \sum_{n, m \in \mathbb{Z}} |\langle g_{na, mb}, f \rangle|^2 = \frac1b \int_{\mathbb{R}} G(t) \, |f(t)|^2 \, dt . $$ {#eq:tfrq-painless}
Vậy hệ Gabor là một khung với các cận $A$, $B$ khi và chỉ khi $bA \le G \le bB$ hầu khắp nơi. Trong trường hợp này $\Phi^* \Phi$ là phép nhân với $\frac1b G$, và khung đối ngẫu là hệ Gabor của $\tilde g = b \, \frac gG$ với cùng các bước.
:::

::: proof
Cho $g = 0$ ở ngoài khoảng $J$ có độ dài $\frac1b$, và cố định $n$. Hàm $k_n(t) = \overline{g(t - na)} f(t)$ nằm trong $L^2(\mathbb{R})$ và bằng $0$ ở ngoài $J + na$. Theo @thm:hilb-trig-complete, sau một phép đổi biến, các hàm $\sqrt b \, e^{2\pi i m b t}$, $m \in \mathbb{Z}$, tạo thành một hệ trực chuẩn đầy đủ của $L^2(J + na)$. Vì $\langle g_{na, mb}, f \rangle = \int e^{-2\pi i m b t} k_n(t) \, dt$, đẳng thức Parseval (@thm:hilb-parseval) cho
$$ \sum_{m \in \mathbb{Z}} |\langle g_{na, mb}, f \rangle|^2 = \frac1b \int_{\mathbb{R}} |g(t - na)|^2 \, |f(t)|^2 \, dt . $$
Tổng theo $n$ là @eq:tfrq-painless.

Nếu $bA \le G \le bB$ hầu khắp nơi thì ta suy ra bất đẳng thức của khung. Ngược lại, cho hệ là một khung, và cho $E$ là một tập bị chặn mà trên đó $G < bA$. Với $f = \mathbf{1}_E$, bất đẳng thức của khung cho $\int_E (G - bA) \, dt \ge 0$, nên $E$ có độ đo $0$. Với cận trên ta làm tương tự.

Theo @eq:tfrq-painless, $\langle f, \Phi^* \Phi f \rangle = \langle f, \frac1b G f \rangle$ với mọi $f$. Trong một không gian Hilbert phức, hai toán tử bị chặn có tính chất này thì bằng nhau, theo đẳng thức phân cực. Vậy $(\Phi^* \Phi)^{-1}$ là phép nhân với $\frac bG$. Vì $G$ có chu kỳ $a$, phép nhân này biến $g_{na, mb}$ thành $e^{2\pi i m b t} \, b \, \frac{g(t - na)}{G(t - na)} = \tilde g_{na, mb}(t)$.
:::

Vậy một khung loại này là chặt đúng khi $G$ là hằng số. Đó là điều kiện cộng chồng @eq:tfrq-cola của @sec:tfrq-discrete với $v = w$. Nếu $\inf G > 0$, ta có thể làm cho điều này xảy ra: cửa sổ $g_0 = \sqrt{\frac bG} \, g$ có $\sum_n |g_0(t - na)|^2 = b$, nên hệ Gabor của nó là một khung chặt với $A = 1$.

::: example ex:tfrq-cosine-bump (Một khung chặt từ một bướu côsin)
Cho $g(t) = \cos \pi t$ với $|t| \le \frac12$ và $g(t) = 0$ trong trường hợp còn lại. Giá có độ dài $1$, nên ta lấy $b = 1$. Với $a = \frac12$, có hai cửa sổ đã dời chồng lên nhau tại hầu hết mọi vị trí, và
$$ G(t) = \cos^2 \pi t + \cos^2 \pi \big( t - \tfrac12 \big) = \cos^2 \pi t + \sin^2 \pi t = 1 \quad \text{với } 0 \le t \le \tfrac12 . $$
Vậy các hàm $e^{2\pi i m t} g(t - \frac n2)$ tạo thành một khung chặt với $A = 1$. Mỗi hàm có bình phương của chuẩn bằng $\int \cos^2 \pi t \, dt = \frac12$. Cửa sổ liên tục, $\hat g(\xi) = \frac{2 \cos \pi \xi}{\pi (1 - 4\xi^2)}$, và cả hai độ phân tán hữu hạn: $\Delta(g) = 0.1808$ và $\Delta(\hat g) = \frac12$. Tích $0.0904$ của chúng gần với cận $\frac{1}{4\pi} = 0.0796$. Cái giá phải trả là một sự dư thừa: $ab = \frac12$, nên có hai nguyên tử cho mỗi ô có diện tích $1$.
:::

::: proposition prop:tfrq-smooth-tight (Khung chặt trơn) {lean="none: the existence of a smooth window with compact support and a tight Gabor frame needs smooth partitions of unity for the sum of squares, which has no short proof from Mathlib"}
Cho $a, b > 0$ với $ab < 1$. Có một cửa sổ $g$ khả vi vô hạn, có giá compact, mà hệ Gabor của nó với các bước $a$, $b$ là một khung chặt.
:::

::: proof
Lấy một hàm khả vi vô hạn $h \ge 0$ dương đúng trên khoảng mở $(0, \frac1b)$ (@exr:tay-bump). Vì $\frac1b > a$, mỗi $t$ nằm trong một khoảng $(na, na + \frac1b)$ nào đó. Vậy $G(t) = \sum_n h(t - na)^2$ dương, và gần mỗi điểm nó là một tổng hữu hạn các hàm trơn. Nó liên tục và có chu kỳ $a$, nên $\inf G > 0$. Cửa sổ $g = h/\sqrt G$ trơn, và $\sum_n g(t - na)^2 = 1$. Theo @thm:tfrq-painless hệ Gabor của nó là một khung chặt với $A = \frac1b$.
:::

Một cửa sổ như vậy nằm trong $\mathcal{S}(\mathbb{R})$, nên cả hai độ phân tán của nó hữu hạn. Với $ab > 1$ không cửa sổ nào giúp được: không hệ Gabor nào có $ab > 1$ là một khung của $L^2(\mathbb{R})$. Với các cửa sổ của @thm:tfrq-painless ta thấy ngay điều này, vì các giá đã dời có độ dài $\frac1b < a$ để lại những khoảng trống mà ở đó $G = 0$. Với một cửa sổ tổng quát ta phát biểu điều này không kèm chứng minh; xem [@grochenig2001, Chapter 7]. Trường hợp ranh giới là $ab = 1$.

::: check chk:tfrq-gabor
1. Trong @thm:tfrq-painless, cho $g = \mathbf{1}_{[0, 1/b)}$ và $a = \frac{1}{3b}$. Tìm $G$ và các cận của khung.
2. Có bao nhiêu nguyên tử $g_{na, mb}$ có tâm trong một hộp $2$ s nhân $100$ Hz, với $a = 0.01$ s và $b = 50$ Hz? $ab$ lớn bao nhiêu?
3. Vì sao @thm:tfrq-painless không áp dụng được cho một cửa sổ Gauss?
:::
