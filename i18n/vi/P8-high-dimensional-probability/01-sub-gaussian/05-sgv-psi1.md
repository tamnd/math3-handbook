---
title: "Bình phương của một biến Gauss"
source: content/P8-high-dimensional-probability/01-sub-gaussian/05-sgv-psi1.md
source_hash: "e416bd00"
translator: agent
reviewed_by: ""
---

Bình phương độ dài của một vectơ Gauss là một tổng các bình phương. Nhưng bình phương của một biến Gauss chuẩn tắc $g$ không phải là dưới Gauss. Đuôi của nó là $\mathbb{P}(g^2 \ge t) = \mathbb{P}(|g| \ge \sqrt{t})$, giảm như $e^{-t/2}$. Hàm sinh mômen $(1 - 2\lambda)^{-1/2}$ của nó bằng vô cực khi $\lambda \ge \frac{1}{2}$. Vậy phát biểu (4) của @thm:sgv-equivalence không thể đúng với mọi $\lambda$. Điều gì có thể đúng khi $\lambda$ nhỏ?

## Chuẩn thứ hai

::: definition def:sgv-psi1 (Chuẩn dưới mũ) {lean="none: Mathlib không có chuẩn Orlicz"}
Cho $X$ là một biến ngẫu nhiên thực. **Chuẩn dưới mũ** của $X$ là
$$ \lVert X \rVert_{\psi_1} = \inf\Big\{ s > 0 : \mathbb{E}\exp\Big(\frac{|X|}{s}\Big) \le 2 \Big\} , $$
với giá trị $\infty$ nếu không có $s$ nào như vậy. Ta gọi $X$ là dưới mũ nếu $\lVert X \rVert_{\psi_1} < \infty$.
:::

Cũng như trước, cận dưới đúng đạt được khi nó dương và hữu hạn. Thay $e^{x^2}$ bằng $e^x$ trong chứng minh của @prop:sgv-norm, ta thấy rằng $\lVert \cdot \rVert_{\psi_1}$ là một chuẩn, $\lVert X - \mathbb{E}[X] \rVert_{\psi_1} \le 2\lVert X \rVert_{\psi_1}$, và $|X| \le M$ kéo theo $\lVert X \rVert_{\psi_1} \le M/\log 2$.

::: example ex:sgv-exponential (Phân phối mũ)
Cho $X$ có phân phối mũ với kỳ vọng 1. Với $s > 1$ ta được $\mathbb{E}[e^{X/s}] = \int_0^\infty e^{-x(1 - 1/s)}\,dx = \frac{s}{s - 1}$, và giá trị này bằng 2 khi $s = 2$. Vậy $\lVert X \rVert_{\psi_1} = 2$. Các mômen là $\mathbb{E}[X^p] = \Gamma(p + 1)$, nên $\lVert X \rVert_{L^p}$ tăng như $p/e$.
:::

::: proposition prop:sgv-psi1 (Bốn mô tả của một đuôi dưới mũ) {lean="none: Mathlib không có chuẩn Orlicz"}
Cho $X$ là một biến ngẫu nhiên. Với $K > 0$, xét các phát biểu

1. $\mathbb{P}(|X| \ge t) \le 2e^{-t/K}$ với mọi $t \ge 0$;
2. $\lVert X \rVert_{L^p} \le Kp$ với mọi số thực $p \ge 1$;
3. $\mathbb{E}\exp(|X|/K) \le 2$, tức là $\lVert X \rVert_{\psi_1} \le K$;
4. $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$ với mọi $\lambda$ thỏa mãn $|\lambda| \le \frac{1}{K}$.

Ở đây (3) kéo theo (1) với $K$, (1) kéo theo (2) với $2K$, (2) kéo theo (3) với $2eK$, và (1) kéo theo (3) với $3K$. Nếu $\mathbb{E}[X] = 0$ thì (3) kéo theo (4) với $K$. Nếu (4) đúng với $K$ thì $\mathbb{E}[X] = 0$ và (1) đúng với $\frac{5}{2}K$.
:::

Các bước giữa (1), (2) và (3) là các bước của @thm:sgv-equivalence với $t$ thay cho $t^2$. Bước từ (3) đến (4) có một chứng minh khác, và bất đẳng thức Bernstein dựa trên bước này.

::: proof
(3) kéo theo (4) nếu $\mathbb{E}[X] = 0$. Đặt $u = |X|/K$ và $\tau = |\lambda|K \le 1$. Trong chuỗi mũ, các lũy thừa $\tau^k$ với $k \ge 2$ không vượt quá $\tau^2$, nên
$$ e^{\lambda X} - 1 - \lambda X \le \sum_{k \ge 2} \frac{\tau^ku^k}{k!} \le \tau^2 \sum_{k \ge 2} \frac{u^k}{k!} \le \tau^2(e^u - 1) . $$
Lấy kỳ vọng hai vế. Số hạng $\lambda X$ có kỳ vọng 0, và $\mathbb{E}[e^u - 1] \le 1$ theo (3). Vậy $\mathbb{E}[e^{\lambda X}] \le 1 + \tau^2 \le e^{\tau^2} = e^{K^2\lambda^2}$.

Các bước khác nằm trong lời giải của @exr:sgv-psi1-proof.
:::

## Bình phương và tích

::: lemma lem:sgv-product (Bình phương và tích) {lean="none: Mathlib không có chuẩn Orlicz"}
Cho $X$ và $Y$ là các biến ngẫu nhiên trên cùng một không gian xác suất. Khi đó
$$ \lVert X^2 \rVert_{\psi_1} = \lVert X \rVert_{\psi_2}^2 , \qquad \lVert XY \rVert_{\psi_1} \le \lVert X \rVert_{\psi_2}\,\lVert Y \rVert_{\psi_2} , $$
nếu cả hai chuẩn ở vế phải hữu hạn.
:::

::: proof
Khẳng định thứ nhất chính là định nghĩa: $\mathbb{E}\exp(X^2/s^2) \le 2$ nói rằng $s$ chấp nhận được cho $\lVert X \rVert_{\psi_2}$, và cũng nói rằng $s^2$ chấp nhận được cho $\lVert X^2 \rVert_{\psi_1}$. Để chứng minh khẳng định thứ hai, gọi $a$ và $b$ là chuẩn của $X$ và của $Y$. Nếu một trong hai số bằng 0 thì $XY = 0$ hầu chắc chắn. Trong trường hợp còn lại, $\frac{|XY|}{ab} \le \frac{X^2}{2a^2} + \frac{Y^2}{2b^2}$, và bất đẳng thức Cauchy-Schwarz cho
$$ \mathbb{E}\exp\Big(\frac{|XY|}{ab}\Big) \le \mathbb{E}\Big[e^{X^2/(2a^2)}\,e^{Y^2/(2b^2)}\Big] \le \Big(\mathbb{E}\,e^{X^2/a^2}\Big)^{1/2}\Big(\mathbb{E}\,e^{Y^2/b^2}\Big)^{1/2} \le \sqrt{2}\,\sqrt{2} = 2 . $$
:::

Bổ đề không cần tính độc lập. Chẳng hạn, $\lVert g^2 \rVert_{\psi_1} = \frac{8}{3}$, và $\lVert g^2 - 1 \rVert_{\psi_1} \le \frac{16}{3}$ nhờ quy tâm.

Mọi biến dưới Gauss đều là dưới mũ, vì $\lVert X \rVert_{\psi_1} = \lVert X \cdot 1 \rVert_{\psi_1} \le \lVert X \rVert_{\psi_2}/\sqrt{\log 2}$. Điều ngược lại sai. Những biến như $g^3$ thậm chí không phải là dưới mũ.

::: check chk:sgv-psi1
1. Cho $X$ có phân phối mũ với kỳ vọng $\mu$. Hãy tìm $\lVert X \rVert_{\psi_1}$ và $\lVert \sqrt{X} \rVert_{\psi_2}$.
2. Cho $g$ và $g'$ là các biến Gauss chuẩn tắc độc lập. Hãy chặn $\lVert gg' \rVert_{\psi_1}$ và $\mathbb{P}(|gg'| \ge t)$.
:::
