---
title: "Dao động tử điều hòa"
source: content/N8-fourier-analysis/11-uncertainty/03-uncp-oscillator.md
source_hash: "f12dac45"
translator: agent
reviewed_by: ""
---

Bất đẳng thức Heisenberg chặn một tích. Tổng $\lVert xf \rVert^2 + \lVert \xi \hat f \rVert^2$ cũng có một cận, và cận này là một bài toán trị riêng. Với $f \in \mathcal{S}(\mathbb{R})$ đặt
$$ A f = -f'' + 4\pi^2 x^2 f . $$ {#eq:uncp-oscillator}
Trong cơ học lượng tử toán tử này, sai khác các đơn vị, là năng lượng của một hạt gắn vào một lò xo, và nó được gọi là *dao động tử điều hòa*. Ta tìm các trị riêng của nó từ hai toán tử cấp một,
$$ C f = xf - \frac{1}{2\pi} f' , \qquad D f = xf + \frac{1}{2\pi} f' . $$ {#eq:uncp-ladder}
Chúng được gọi là toán tử *sinh* và toán tử *hủy*. Mục 6.4 đã dùng $C$ trên các hàm Hermite, với $C h_n = \frac{1}{\sqrt{2\pi}} h_{n+1}$, và @exr:plch-oscillator cho $D h_n = \frac{2n}{\sqrt{2\pi}} h_{n-1}$.

Vì $(xf)' = f + x f'$,
$$ C D f = x^2 f - \frac{1}{4\pi^2} f'' - \frac{1}{2\pi} f , \qquad D C f = x^2 f - \frac{1}{4\pi^2} f'' + \frac{1}{2\pi} f . $$ {#eq:uncp-commutator}
Vậy $DC - CD = \frac1\pi I$ và $A = 4\pi^2 CD + 2\pi I = 4\pi^2 DC - 2\pi I$.

::: proposition prop:uncp-oscillator (Dao động tử) {lean="none: Mathlib has no harmonic oscillator and no Hermite functions"}
Cho $A$ là toán tử @eq:uncp-oscillator trên $\mathcal{S}(\mathbb{R})$.

1. $A h_n = 2\pi (2n + 1) h_n$ với $n \ge 0$. Nếu $A f = \lambda f$ với $f \in \mathcal{S}(\mathbb{R})$ và $f \ne 0$, thì $\lambda = 2\pi(2n + 1)$ với một $n$ nào đó, và $f$ là một bội của $h_n$.
2. $\widehat{A f} = A \hat f$ với $f \in \mathcal{S}(\mathbb{R})$.
3. Với $f \in \mathcal{S}(\mathbb{R})$,
$$ \langle f, A f \rangle = 4\pi^2 \big( \lVert xf \rVert^2 + \lVert \xi \hat f \rVert^2 \big) \ge 2\pi \lVert f \rVert^2 , $$ {#eq:uncp-energy}
với dấu bằng khi và chỉ khi hàm là một bội của $h_0 = e^{-\pi x^2}$.
:::

::: proof
Phần 1. Vì $h_0' = -2\pi x h_0$, $D h_0 = 0$ và $A h_0 = 2\pi h_0$. Tiếp theo, $A C = 4\pi^2 C D C + 2\pi C = C (4\pi^2 D C + 2\pi I) = C (A + 4\pi I)$. Vậy nếu $A h_n = \lambda_n h_n$, thì $A C h_n = (\lambda_n + 4\pi) C h_n$. Vì $C h_n$ là một bội của $h_{n+1}$, quy nạp cho $\lambda_n = 2\pi(2n + 1)$.

Tích phân từng phần cho $\langle f, A g \rangle = \langle A f, g \rangle$ trên $\mathcal{S}(\mathbb{R})$. Do $\langle f, Af \rangle \ge 0$, một trị riêng $\lambda$ là thực. Nếu $A f = \lambda f$, thì $\lambda \langle h_n, f \rangle = \langle h_n, A f \rangle = \langle A h_n, f \rangle = \lambda_n \langle h_n, f \rangle$. Vậy $f \perp h_n$ với mỗi $n$ có $\lambda_n \ne \lambda$. Hệ các hàm Hermite là đầy đủ (@thm:plch-hermite-basis), nên $f \ne 0$ đòi hỏi $\lambda = \lambda_n$ với một $n$, và khi đó $f$ là một bội của $h_n$.

Phần 2. Theo @prop:ftr-derivative, biến đổi của $-f''$ là $4\pi^2 \xi^2 \hat f$, và biến đổi của $4\pi^2 x^2 f$ là $-\hat f''$. Hai số hạng đổi chỗ cho nhau.

Phần 3. Tích phân từng phần cho $\langle f, -f'' \rangle = \lVert f' \rVert^2 = 4\pi^2 \lVert \xi \hat f \rVert^2$. Theo cùng cách ấy $\langle f, C g \rangle = \langle D f, g \rangle$, nên
$$ \langle f, A f \rangle = 4\pi^2 \langle f, C D f \rangle + 2\pi \lVert f \rVert^2 = 4\pi^2 \lVert D f \rVert^2 + 2\pi \lVert f \rVert^2 . $$
Điều này cho bất đẳng thức. Dấu bằng có nghĩa là $D f = 0$, tức là $f' = -2\pi x f$, nên $f = c \, e^{-\pi x^2}$.
:::

Mỗi lần áp dụng $C$ nâng trị riêng lên $4\pi$, và mỗi lần áp dụng $D$ hạ nó xuống $4\pi$, cho đến khi $D h_0 = 0$ làm dừng việc đi xuống. @fig:uncp-oscillator cho thấy bốn mức đầu tiên. Phần 2 giải thích vì sao $h_n$ cũng là một hàm riêng của phép biến đổi Fourier. Phép biến đổi giao hoán với $A$, nên nó ánh xạ không gian riêng của $\lambda_n$, là một đường thẳng, vào chính nó.

::: figure fig:uncp-oscillator {fig=n8-uncp-oscillator width=0.75}
Parabol $4\pi^2 x^2$ và các mức $2\pi, 6\pi, 10\pi, 14\pi$ của dao động tử. Trên mức của $n$ là hàm Hermite chuẩn hóa $e_n$, được vẽ với mức ấy làm đường không.
:::

## Mức thấp nhất là cận của Heisenberg

Hai bất đẳng thức nói cùng một điều. Theo $2st \le s^2 + t^2$, @eq:uncp-heisenberg cho $\lVert xf \rVert^2 + \lVert \xi \hat f \rVert^2 \ge \frac{1}{2\pi} \lVert f \rVert^2$, và đây là @eq:uncp-energy.

Ngược lại, cho $f \in \mathcal{S}(\mathbb{R})$, $f \ne 0$, và $f_t(x) = f(tx)$ với $t > 0$. Phép đổi biến cho $\lVert f_t \rVert^2 = t^{-1} \lVert f \rVert^2$, $\lVert x f_t \rVert^2 = t^{-3} \lVert xf \rVert^2$ và $\lVert \xi \hat f_t \rVert^2 = t \, \lVert \xi \hat f \rVert^2$. Ta áp dụng @eq:uncp-energy cho $f_t$ và nhân với $t$:
$$ \frac{\lVert xf \rVert^2}{t^2} + t^2 \, \lVert \xi \hat f \rVert^2 \ge \frac{1}{2\pi} \lVert f \rVert^2 . $$ {#eq:uncp-dilated}
Với $t^2 = \lVert xf \rVert / \lVert \xi \hat f \rVert$ hai số hạng ở vế trái bằng nhau, và tổng của chúng là $2 \lVert xf \rVert \lVert \xi \hat f \rVert$. Đây là bất đẳng thức Heisenberg. Vậy hằng số $4\pi$ trong đó đến từ trị riêng nhỏ nhất $2\pi$ của dao động tử.

::: check chk:uncp-oscillator
1. $\langle f, A f \rangle$ là gì với $f = e_3$, hàm Hermite chuẩn hóa?
2. Tính $D C h_0$ từ @eq:uncp-commutator, không dùng đạo hàm.
3. Với những $f \in \mathcal{S}(\mathbb{R})$ nào thì $\lVert xf \rVert^2 + \lVert \xi \hat f \rVert^2 = \frac{1}{2\pi} \lVert f \rVert^2$?
:::
