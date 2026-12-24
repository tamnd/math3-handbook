---
title: "Một mẫu số cho hai số"
source: content/T8-diophantine-approximation/01-dirichlet/01-dgeo-opening.md
source_hash: "98df80ea"
translator: agent
reviewed_by: ""
---

Ta tìm một số nguyên dương $q$ sao cho $q\sqrt2$ và $q\sqrt3$ đều gần các số nguyên.

## Bảng các mẫu số tốt nhất

Với một số thực $x$, cho $\lVert x \rVert$ là khoảng cách từ $x$ đến số nguyên gần nhất. Sai số của mẫu số $q$ là
$$ E(q) = \max\bigl(\lVert q\sqrt2 \rVert, \lVert q\sqrt3 \rVert\bigr) . $$ {#eq:dgeo-error}
Ta gọi $q$ là một *mẫu số tốt nhất* nếu $E(q) < E(q')$ với mọi $q'$ thỏa mãn $1 \leq q' < q$. Phép tìm đến $5000$ cho mười mẫu số như vậy.

| $q$ | $1$ | $3$ | $7$ | $22$ | $34$ | $41$ | $1183$ | $1463$ | $2646$ | $4109$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $E(q)$ | $0.4142$ | $0.2426$ | $0.1244$ | $0.1127$ | $0.1103$ | $0.0172$ | $0.0161$ | $0.0097$ | $0.0091$ | $0.0035$ |

::: example ex:dgeo-41 (Các mẫu số $41$ và $4109$)
Ta có $41\sqrt2 = 57.9827\ldots$ và $41\sqrt3 = 71.0140\ldots$. Vậy $\frac{58}{41}$ và $\frac{71}{41}$ khác hai số đã cho một lượng nhỏ hơn $\frac{0.018}{41} < 0.0005$. Với $q = 4109$, các số nguyên gần nhất là $5811$ và $7117$.
:::

Với một số $\alpha$, các mẫu số tốt nhất đến từ liên phân số: mỗi [[best-approximation]] là một [[cf-convergent]] của $\alpha$ (T1, @thm:cfr-best-approximation). Các phân số hội tụ của $\sqrt2$ có các mẫu số $1, 2, 5, 12, 29, \dots$, và các phân số hội tụ của $\sqrt3$ có các mẫu số $1, 3, 4, 11, 15, 41, \dots$. Số $7$ không nằm trong dãy nào. Vậy hai liên phân số không cho ta bảng trên.

## Độ lớn của sai số

Sai số $E(q)$ có thể nhỏ đến mức nào? Các điểm $q(\sqrt2, \sqrt3)$ theo môđun $1$ với $q \leq Q$ là $Q$ điểm trong một hình vuông có diện tích $1$. Nếu chúng rải đều, thì sai số nhỏ nhất phải cỡ $1/\sqrt Q$. @fig:dgeo-error-plot vẽ tích $\sqrt q\,E(q)$.

::: figure fig:dgeo-error-plot {fig=t8-dgeo-error-plot width=0.95}
Tích $\sqrt q\,E(q)$ với $q \leq 5000$, ở những chỗ nó nhỏ hơn $2$, với trục lôgarit cho $q$. Các mẫu số tốt nhất được đánh dấu. Theo định lý Dirichlet, có vô hạn điểm nằm dưới đường thẳng ở độ cao $1$.
:::

T2 chứng minh cận trên này cho $n$ số (T2, @cor:geon-dirichlet), và T1 chứng minh nó cho một số (T1, @prop:cfr-dirichlet). Với mỗi số nguyên $N \geq 1$ có một $q \leq N^2$ thỏa mãn $E(q) < \frac1N$. Chương này trả lời ba câu hỏi.

1. Số mũ $\frac12$ có phải là số mũ tốt nhất cho hai số không? @sec:dgeo-transference chứng minh điều này.
2. Các số $\sqrt2$ và $\sqrt3$ cũng có những tổ hợp nhỏ: $5\sqrt2 + 4\sqrt3 = 14 - 0.00072\ldots$. Điều này có liên quan đến một mẫu số chung tốt không? Một định lý về hai dàn đối ngẫu trả lời là có.
3. Phép tìm ở trên thử từng $q$. Làm thế nào để tìm ra $4109$ mà không cần $4109$ lần thử? @sec:dgeo-lll chỉ cần vài chục bước.

## Từ ngữ và chữ cái của quyển này

Các quy ước sau có hiệu lực trong mọi chương.

- Với $x \in \mathbb{R}^n$, ta viết $|x|_\infty = \max|x_i|$ và $|x|_2 = (x_1^2 + \dots + x_n^2)^{1/2}$. Tích $x \cdot y$ là $x_1y_1 + \dots + x_ny_n$. Dấu $\lVert \cdot \rVert$ luôn chỉ khoảng cách từ một số thực đến số nguyên gần nhất.
- Một dàn $\Lambda$ trong $\mathbb{R}^n$ có hạng đầy đủ: nó là $B\mathbb{Z}^n$ với một ma trận khả nghịch $B$. Đối thể tích của nó là $\operatorname{covol}(\Lambda) = |\det B|$ (T2, @def:geon-covolume).
- Một *vật lồi* trong $\mathbb{R}^n$ là một tập $K$ compact, lồi, đối xứng qua $0$ và có một điểm trong. Thể tích của nó là $\operatorname{vol} K$. Số $V_n$ là thể tích của hình cầu đơn vị $|x|_2 \leq 1$, nên $V_1 = 2$, $V_2 = \pi$ và $V_3 = \frac{4\pi}{3}$ (N2, @thm:volume-ball).
- Hàm $\log$ là lôgarit tự nhiên.
- Trong chương này, $\alpha$ và $\beta$ là các số thực hoặc các điểm của $\mathbb{R}^n$, đại số hoặc không.

::: check chk:dgeo-opening
1. Tính $E(12)$. Vì sao $12$ không là mẫu số tốt nhất?
2. Các mẫu số tốt nhất của cặp $(\frac12, \frac13)$ là gì?
3. Chứng tỏ rằng $\lVert x + y \rVert \leq \lVert x \rVert + \lVert y \rVert$ và $\lVert kx \rVert \leq |k| \, \lVert x \rVert$ với mọi số nguyên $k$.
:::
