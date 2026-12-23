---
title: "Lôgarit của số chiều"
source: content/P8-high-dimensional-probability/07-matrix-concentration/07-mci-logarithm.md
source_hash: "5b639fe2"
translator: agent
reviewed_by: ""
---

Theo @thm:mci-khinchin, chuẩn của $S = \sum_i \varepsilon_i A_i$ có kỳ vọng không vượt quá $\sigma \sqrt{2 \log(2n)}$. Kỳ vọng này cũng ít nhất là $\sigma/\sqrt3$ (@exr:mci-lower). Vậy chỉ còn lôgarit là chưa rõ, và câu trả lời phụ thuộc vào các ma trận $A_i$.

::: example ex:mci-gaussian-diagonal (Một ma trận đường chéo)
Đặt $D = \sum_{i \le n} g_i e_i e_i^{\mathsf T}$ với các biến $N(0, 1)$ độc lập $g_i$. Khi đó $\sigma = 1$ và $\lVert D \rVert = \max_i \lvert g_i \rvert$. Theo @prop:sgv-gaussian-maximum, thương của $\mathbb{E} \lVert D \rVert$ và $\sqrt{2 \log n}$ có giới hạn dưới ít nhất là $1$, và theo @thm:mci-khinchin, giới hạn bằng $1$. Ở đây lôgarit là cần thiết, với hằng số $\sqrt2$.
:::

::: example ex:mci-gaussian-full (Một ma trận đầy)
Cho $G$ là một ma trận đối xứng $n \times n$ mà các phần tử nằm trên đường chéo và phía trên đường chéo độc lập và có phân phối $N(0, 1)$. Khi đó $G = \sum_{i \le j} g_{ij} A_{ij}$, trong đó $A_{ij}$ có phần tử $1$ tại các vị trí $(i, j)$ và $(j, i)$. Bình phương $A_{ij}^2$ là $e_i e_i^{\mathsf T} + e_j e_j^{\mathsf T}$ với $i \ne j$, nên $\sum A_{ij}^2 = nI$ và $\sigma = \sqrt n$. Cận là $\sqrt{2n \log(2n)}$. Nhưng phần của $G$ gồm đường chéo và các phần tử phía trên, cũng như phần phía dưới đường chéo, là các ma trận có các phần tử độc lập và có kỳ vọng $0$, trong đó có những phần tử bằng $0$. Vậy @thm:rmn-upper cùng với @exr:rmn-mean-norm cho $\mathbb{E} \lVert G \rVert \le C \sqrt n = C \sigma$, không có lôgarit.
:::

@fig:mci-diagonal vẽ cả hai ma trận. Trong họ đường chéo, mỗi giá trị riêng là một cơ hội độc lập để có một giá trị lớn. Trong họ đầy, các ma trận $A_{ij}$ không có chung một cơ sở gồm các vectơ riêng, và một hướng tốt cho một ma trận thì vô ích đối với hầu hết các ma trận khác.

::: figure fig:mci-diagonal {fig=p8-mci-diagonal width=0.85}
Trung bình của $\lVert S \rVert / \sigma$ theo $n$ trên một trục có thang lôgarit, từ $200$ lần lấy mẫu cho mỗi điểm. Các chấm: ma trận đường chéo $D$. Các ô vuông: ma trận đầy $G$. Đường nét đứt là cận $\sqrt{2 \log(2n)}$.
:::

Một định lý năm 2023 đo hiệu ứng này. Đặt $S = \sum_i g_i A_i$ với các biến $N(0, 1)$ độc lập, và gọi $v^2$ là giá trị lớn nhất của $\sum_i (\operatorname{tr} A_i R)^2$ trên các ma trận $R$ với $\lVert R \rVert_F = 1$. Bandeira, Boedihardjo và van Handel chứng minh rằng
$$ \mathbb{E} \lVert S \rVert \le 2\sigma + C v^{1/2} \sigma^{1/2} (\log n)^{3/4} $$ {#eq:mci-free}
[@bandeira2023]. Với $D$, ta có $v = \sigma = 1$, và số hạng thứ hai lớn. Với $G$, ta có $v = \sqrt2$ và $\sigma = \sqrt n$, và số hạng thứ hai có cỡ nhỏ hơn $2 \sqrt n$. Chứng minh so sánh $S$ với một toán tử trên một không gian vô hạn chiều, và chúng tôi không trình bày chứng minh đó.

Số chiều cũng không phải là con số thích hợp khi phương sai tập trung vào ít hướng. Với một ma trận nửa xác định dương $V \ne 0$, số
$$ r(V) = \frac{\operatorname{tr} V}{\lVert V \rVert} $$ {#eq:mci-effective-rank}
là **hạng hữu hiệu** của $V$. Số này nằm giữa $1$ và hạng của $V$. Nếu các giá trị riêng là $1, \frac14, \frac19, \ldots, \frac1{n^2}$ thì số này nhỏ hơn $\pi^2/6 < 1.65$ với mọi $n$.

::: theorem thm:mci-intrinsic (Bất đẳng thức Bernstein với hạng hữu hiệu) {lean="none: dựa trên định lý Lieb về tính lõm"}
Cho $X_1, \ldots, X_N$ và $S$ như trong @thm:mci-bernstein, nhưng cho phép cả $\sum_i \mathbb{E} X_i^2 = 0$. Cho $V \ne 0$ là một ma trận với $\sum_i \mathbb{E} X_i^2 \preceq V$, và bây giờ đặt $\sigma^2 = \lVert V \rVert$. Khi đó với mọi $t \ge \sigma + \frac M3$
$$ \mathbb{P}\big( \lVert S \rVert \ge t \big) \le 8 \, r(V) \exp\Big( - \frac{t^2}{2(\sigma^2 + Mt/3)} \Big) . $$ {#eq:mci-intrinsic}
:::

Nhân tử $n$ đến từ vết của $e^{gV}$, trong đó mỗi giá trị riêng nhỏ của $V$ góp thêm gần $1$. Chứng minh trừ đi các số $1$ này trước khi áp dụng bất đẳng thức Markov.

::: proof
Nếu $M = 0$ thì $S = 0$ và không có gì phải chứng minh. Chứng minh của @eq:mci-bernstein-moment cũng đúng với $V$ này, theo @prop:mci-trace-monotone. Lấy $\lambda = t/(\sigma^2 + Mt/3)$ và $g$ như trong chứng minh của @thm:mci-bernstein. Khi đó $g \sigma^2 = \lambda t/2$. Đặt $\psi(x) = e^{\lambda x} - \lambda x - 1$. Hàm này không âm, và tăng với $x \ge 0$. Nếu $\lambda_{\max}(S) \ge t$ thì $\psi(t) \le \psi(\lambda_{\max}(S)) \le \operatorname{tr} \psi(S)$. Vì $\mathbb{E} S = 0$, @eq:mci-bernstein-moment cho
$$ \mathbb{P}\big( \lambda_{\max}(S) \ge t \big) \le \frac{\mathbb{E} \operatorname{tr} \psi(S)}{\psi(t)} = \frac{\mathbb{E} \operatorname{tr} e^{\lambda S} - n}{\psi(t)} \le \frac{\operatorname{tr}(e^{gV} - I)}{\psi(t)} . $$
Hàm $e^{gx} - 1$ lồi và bằng $0$ tại $x = 0$. Vậy trên $[0, \sigma^2]$, hàm này không vượt quá $\frac{x}{\sigma^2} (e^{g\sigma^2} - 1)$. Tổng lấy theo các giá trị riêng của $V$ không vượt quá $r(V) e^{g \sigma^2}$.

Đặt $a = \lambda t > 0$. Các số hạng đầu của chuỗi cho $e^a - a - 1 \ge \frac{a^2}{2} + \frac{a^3}{6} + \frac{a^4}{24} + \frac{a^5}{120}$. Hiệu của vế phải và $\frac13 a^2 (1 + a)$ là $\frac{a^2}{120} (20 - 20a + 5a^2 + a^3) > 0$, vì $20 - 20a + 5a^2 = 5(a - 2)^2 \ge 0$. Vậy $\frac{e^a}{\psi(t)} = 1 + \frac{1 + a}{e^a - a - 1} \le 1 + \frac{3}{a^2}$. Từ $t \ge \sigma + \frac M3$, ta được $t(t - \frac M3) \ge \sigma^2$, tức là $a = t^2/(\sigma^2 + Mt/3) \ge 1$. Vậy xác suất không vượt quá $4 r(V) e^{-a + g\sigma^2} = 4 r(V) e^{-a/2}$. Các ma trận $-X_i$ cho nửa còn lại.
:::

Chương 11 dùng hạng hữu hiệu cho ma trận hiệp phương sai của một phân phối chỉ có phương sai lớn theo một số ít hướng.

::: check chk:mci-logarithm
1. Hãy tính $r(V)$ với $V = I$, với một phép chiếu có hạng $k$, và với $V = \operatorname{diag}(1, \frac12, \frac14, \frac18)$.
2. Trong ma trận đầy $G$, hãy thay mọi phần tử ngoài đường chéo bằng $0$. Khi đó $\sigma$ và cỡ của $\mathbb{E} \lVert G \rVert$ thay đổi như thế nào?
3. Hãy so sánh @eq:mci-bernstein với @eq:mci-intrinsic trong hai trường hợp $V = \sum_i \mathbb{E} X_i^2$ và $V = \sigma^2 I$.
:::
