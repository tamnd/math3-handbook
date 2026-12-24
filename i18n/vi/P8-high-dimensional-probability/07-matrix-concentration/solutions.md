---
title: "Lời giải"
source: content/P8-high-dimensional-probability/07-matrix-concentration/solutions.md
source_hash: "655b0fc0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mci-opening
1. $f(A) = Q \operatorname{diag}(\lambda_i^2) Q^{\mathsf T} = Q \operatorname{diag}(\lambda_i) Q^{\mathsf T} \, Q \operatorname{diag}(\lambda_i) Q^{\mathsf T} = AA$, vì $Q^{\mathsf T} Q = I$.
2. Với $\lambda < 0$, hàm $e^{\lambda x}$ giảm. Khi đó biến cố $\lambda_{\max}(S) \ge t$ là $e^{\lambda \lambda_{\max}(S)} \le e^{\lambda t}$, và bất đẳng thức Markov không nói gì về một biến cố như vậy.
3. Mọi giá trị riêng của $e^S$ phải bằng nhau, nên $S = cI$ với một số $c$.
:::

::: answer chk:mci-order
1. $A = \operatorname{diag}(1, 0)$ và $B = \operatorname{diag}(0, 1)$. Ma trận $B - A$ có các giá trị riêng $1$ và $-1$.
2. Bất đẳng thức thứ nhất đúng theo @prop:mci-trace-monotone, vì $x^3$ tăng trên $\mathbb{R}$. Bất đẳng thức thứ hai sai với $A = -I$ và $B = 0$. Bất đẳng thức này đúng nếu $A \succeq 0$.
3. Cả hai đều đúng với mọi ma trận đối xứng $A$, theo phần 3 của @lem:mci-order-rules, dùng $x \le \lVert A \rVert$ trên các giá trị riêng và $1 + x \le e^x$.
:::

::: answer chk:mci-golden-thompson
1. Có. Số này là vết của $e^{A/2} e^B e^{A/2}$, một ma trận xác định dương.
2. Với $U$ và $V$ đối xứng, chuyển vị của $UV - VU$ là $VU - UV$. Vậy $0 \le \lVert UV - VU \rVert_F^2 = \operatorname{tr}\big( (VU - UV)(UV - VU) \big) = 2 \operatorname{tr}(U^2 V^2) - 2 \operatorname{tr}\big( (UV)^2 \big)$.
3. Trong bước từ $k$ đến $k - 1$. Bước này viết $Z^{2q}$ thành $(Z^2)^{2r}$ với $r = q/2$, và quá trình này phải kết thúc tại $q = 1$.
:::

::: answer chk:mci-ahlswede-winter
1. Cả hai vế đều bằng $n$.
2. Các phần tử trên đường chéo của $\sum_i X_i$ là các tổng của những số độc lập. Vậy $\mathbb{E} \operatorname{tr} \exp(\sum_i X_i) = \sum_j \prod_i \mathbb{E} e^{(X_i)_{jj}} = \operatorname{tr} \exp\big( \sum_i \log \mathbb{E} e^{X_i} \big)$, và đây là một đẳng thức.
3. Nếu các phần tử này không khả tích thì ma trận $\mathbb{E} e^{X_i}$ không được xác định.
:::

::: answer chk:mci-lieb
1. $D(a \Vert b) = a \log \frac ab - a + b$. Hàm $\tau h + a - D(\tau \Vert a) = \tau h - \tau \log \frac{\tau}{a} + \tau$ của $\tau > 0$ có đạo hàm $h - \log \frac \tau a$. Vậy giá trị lớn nhất của hàm này đạt được tại $\tau = a e^h$, và bằng $a e^h = e^{h + \log a}$.
2. $f(A) = \operatorname{tr} A$, một hàm tuyến tính.
3. Không. Với $n = 1$, hàm này là $e^{h + a}$, lồi ngặt theo $a$. Lôgarit trong @thm:mci-lieb là cần thiết.
:::

::: answer chk:mci-bernstein
1. $\sigma^2 = N \lVert \mathbb{E} X_1^2 \rVert$. Sau khi chia cho $N$, cận là $\sqrt{2 \lVert \mathbb{E} X_1^2 \rVert \log(2n)/N} + \frac{M \log(2n)}{3N}$.
2. Với các $t$ này, số mũ ít nhất là $-\frac{t^2}{2\sigma^2} \ge -\log(2n)$, nên cận ít nhất là $1$.
3. Khi đó $\mu_+ = 0$. Biến cố $\lambda_{\max}(S) \ge 0$ có xác suất $1$, và cận bằng $n$.
:::

::: answer chk:mci-logarithm
1. $r(I) = n$. Với một phép chiếu có hạng $k \ge 1$, số này bằng $k$. Với ma trận thứ ba, số này là $1 + \frac12 + \frac14 + \frac18 = 1.875$.
2. Phần còn lại là ma trận $D$. Vậy $\sigma$ giảm từ $\sqrt n$ xuống $1$, và kỳ vọng của chuẩn giảm từ cỡ $\sqrt n$ xuống cỡ $\sqrt{\log n}$. Tỉ số giữa kỳ vọng của chuẩn và $\sigma$ tăng từ một hằng số lên $\sqrt{2 \log n}$.
3. Trong cả hai trường hợp $\lVert V \rVert = \sigma^2$, nên các số mũ bằng nhau. Với $\sigma^2 I$, nhân tử là $8n$, kém hơn $2n$. Với $\sum_i \mathbb{E} X_i^2$, nhân tử tốt hơn $2n$ nếu hạng hữu hiệu nhỏ hơn $n/4$, nhưng cận chỉ đúng với $t \ge \sigma + \frac M3$.
:::

::: answer chk:mci-uses
1. Các phần tử ngoài đường chéo của $A - \mathbb{E} A$ là $\pm \frac12$, nên $M = \frac12$ và $\sigma^2 = \frac{n-1}{4}$. Kỳ vọng là $\frac12 (J - I)$, trong đó $J$ có mọi phần tử bằng $1$, và chuẩn của kỳ vọng này là $\frac{n-1}{2}$.
2. $P$ là trung bình của $N$ ma trận độc lập có kỳ vọng $BC$. Sai số của một trung bình như vậy phụ thuộc vào phương sai của một số hạng và vào $N$, chứ không phụ thuộc vào số lượng các giá trị có thể có. Độ dài của $K$ số hạng đã nằm trong các xác suất $p_k$ và trong $\lVert B \rVert_F$ và $\lVert C \rVert_F$.
3. $Y = A$ và $\hat A = A$, nên sai số bằng $0$. Cận là số dương, vì chứng minh thay $\frac1q - 1$ bằng $\frac1q$.
:::

::: answer chk:mci-computing
1. Ở đây $\theta = 0$, $\tau = 1$ và $\phi = \frac \pi4$. Các vectơ $Re_1 = (1, -1)/\sqrt2$ và $Re_2 = (1, 1)/\sqrt2$ là các vectơ riêng, và $R^{\mathsf T} A R = \operatorname{diag}(1, 3)$.
2. Tổng các bình phương bằng $0$, nên vòng lặp không bắt đầu. Thuật toán trả về $\operatorname{diag}(f(a_{11}), \ldots, f(a_{nn}))$.
3. Hệ số $1 - \frac{2}{n(n-1)}$ bằng $0$. Vậy một phép quay là đủ.
:::

## Bài tập

::: solution exr:mci-signs
Mọi $A_i^2 = e_i e_i^{\mathsf T}$, nên $\sigma^2 = \lVert I \rVert = 1$. Ma trận $S$ là ma trận đường chéo với các phần tử $\pm 1$, nên $\lVert S \rVert = 1$. Cận thứ nhất là $\sqrt{2 \log(2n)}$. Trong cận thứ hai, $M = 1$, và cận này lớn hơn cận thứ nhất một lượng $\frac13 \log(2n)$. Cả hai cận đều có một lôgarit mà ví dụ này không cần.
:::

::: solution exr:mci-projection
Các giá trị riêng của $P$ là $1$, với bội $k$, và $0$, với bội $n - k$. Tại cả hai số này, $e^{sx} = 1 + (e^s - 1)x$, nên @eq:mci-function cho $e^{sP} = I + (e^s - 1)P$. Vết là $n - k + k e^s$. Tương tự, $\log(1 + ax) = x \log(1 + a)$ với $x \in \{0, 1\}$, nên $\log(I + aP) = \log(1 + a) \, P$.
:::

::: solution exr:mci-congruence
Có. Một ma trận nửa xác định dương là đối xứng, nên $CAC = CAC^{\mathsf T}$, và ta áp dụng được phần 1 của @lem:mci-order-rules. Chứng minh chỉ dùng tính đối xứng của $C$.
:::

::: solution exr:mci-number
Với $n = 100$, ta có $\log 200 = 5.298$. Cận là $\sqrt{10.597} + 1.766 = 3.255 + 1.766 = 5.021$. Với $n = 10^6$, cận là $5.387 + 4.836 = 10.223$. Số chiều tăng gấp $10^4$ lần, còn cận tăng gấp khoảng $2$ lần.
:::

::: solution exr:mci-trace-monotone
Cho $\alpha_1 \ge \cdots \ge \alpha_n$ và $\beta_1 \ge \cdots \ge \beta_n$ lần lượt là các giá trị riêng của $A$ và của $B$. Theo phần 2 của @lem:mci-order-rules, $\alpha_k \le \beta_k$ với mọi $k$. Vậy $\operatorname{tr} f(A) = \sum_k f(\alpha_k) \le \sum_k f(\beta_k) = \operatorname{tr} f(B)$.
:::

::: solution exr:mci-inverse
Đặt $z = A^{-1} x$. Khi đó $\langle x, y \rangle = \langle Az, y \rangle$, và
$$ 2 \langle x, y \rangle - \langle y, Ay \rangle = \langle z, Az \rangle - \langle y - z, A(y - z) \rangle \le \langle z, Az \rangle = \langle x, A^{-1} x \rangle , $$
với dấu bằng khi $y = z$. Nếu $A \preceq B$ thì $B$ xác định dương, và với mọi $y$, biểu thức ứng với $B$ không vượt quá biểu thức ứng với $A$. Vậy giá trị lớn nhất ứng với $B$ không vượt quá giá trị lớn nhất ứng với $A$, tức là $\langle x, B^{-1} x \rangle \le \langle x, A^{-1} x \rangle$.
:::

::: solution exr:mci-rectangular
Bình phương của $X^\ast$ là
$$ (X^\ast)^2 = \begin{bmatrix} XX^{\mathsf T} & 0 \\ 0 & X^{\mathsf T} X \end{bmatrix} , $$
nên $\lVert X^\ast \rVert = \lVert X \rVert$. Nếu $(u, v)$ là một vectơ riêng của $X^\ast$ ứng với giá trị riêng $\mu$ thì $(u, -v)$ là một vectơ riêng ứng với $-\mu$. Vậy các giá trị riêng nằm đối xứng quanh $0$, và $\lambda_{\max}(X^\ast) = \lVert X^\ast \rVert = \lVert X \rVert$.

Các ma trận $X_i^\ast$ độc lập, đối xứng và có cấp $m + n$. Chúng có kỳ vọng $0$ và có chuẩn không vượt quá $M$. Ma trận $\sum_i \mathbb{E} (X_i^\ast)^2$ có các khối chéo $\sum_i \mathbb{E} X_i X_i^{\mathsf T}$ và $\sum_i \mathbb{E} X_i^{\mathsf T} X_i$, nên chuẩn của ma trận này là $\sigma^2$. Tổng của các $X_i^\ast$ là $S^\ast$, và $\lVert S \rVert = \lambda_{\max}(S^\ast)$. Vậy @eq:mci-bernstein-one và cận cho $\mathbb{E} \lambda_{\max}$ trong @cor:mci-expectation, cả hai với số chiều $m + n$, cho điều phải chứng minh.
:::

::: solution exr:mci-expectation
1. Nếu $\sigma = 0$ thì $S = 0$ hầu chắc chắn. Giả sử $\sigma > 0$. Khi đó $M > 0$. Nếu $n = 1$ thì $\mathbb{E} \lambda_{\max}(S) = \mathbb{E} S = 0$, và đây chính là cận. Giả sử $n \ge 2$, và đặt $L = \log n > 0$. Bất đẳng thức Jensen (@prop:lsp-jensen) cho hàm lồi $e^{\lambda x}$ và @eq:mci-bernstein-moment cho
$$ e^{\lambda \mathbb{E} \lambda_{\max}(S)} \le \mathbb{E} e^{\lambda \lambda_{\max}(S)} \le \mathbb{E} \operatorname{tr} e^{\lambda S} \le n e^{g \sigma^2} . $$
Lấy lôgarit và chia cho $\lambda$. Với $\frac1\lambda = \frac M3 + \frac{\sigma}{\sqrt{2L}}$, ta có $\lambda < \frac3M$ và $1 - \frac{\lambda M}{3} = \frac{\lambda \sigma}{\sqrt{2L}}$. Vậy
$$ \frac L\lambda + \frac{\lambda \sigma^2}{2(1 - \lambda M/3)} = \frac{ML}{3} + \frac{\sigma \sqrt{2L}}{2} + \frac{\sigma \sqrt{2L}}{2} = \sigma \sqrt{2L} + \frac M3 L . $$

2. Cho $\tilde X_i$ là ma trận cấp $2n$ có các khối $X_i$ và $-X_i$ trên đường chéo. Các ma trận này độc lập và có kỳ vọng $0$, chuẩn của chúng không vượt quá $M$, và $\sum_i \mathbb{E} \tilde X_i^2$ có hai khối bằng nhau, nên $\sigma$ không đổi. Giá trị riêng lớn nhất của tổng các ma trận này là $\max(\lambda_{\max}(S), \lambda_{\max}(-S)) = \lVert S \rVert$. Bây giờ phần 1 với số chiều $2n$ chính là @eq:mci-expectation.
:::

::: solution exr:mci-commuting
1. Nếu $Ax = \alpha x$ thì $A(Bx) = BAx = \alpha Bx$. Vậy $B$ biến mỗi không gian riêng của $A$ thành một tập con của chính không gian riêng đó, và $B$ đối xứng trên không gian này. Theo định lý phổ (@thm:spectral-real), mỗi không gian riêng của $A$ có một cơ sở trực chuẩn gồm các vectơ riêng của $B$. Hợp của các cơ sở này là một cơ sở trực chuẩn $u_1, \ldots, u_n$ với $Au_i = \alpha_i u_i$ và $Bu_i = \beta_i u_i$. Cả $e^{A+B}$ và $e^A e^B$ đều biến $u_i$ thành $e^{\alpha_i + \beta_i} u_i$.
2. Bây giờ ma trận $e^A e^B$ đối xứng, nên $e^A e^B = (e^A e^B)^{\mathsf T} = e^B e^A$. Ma trận $A = \log e^A$ là một đa thức của $e^A$, và $B$ là một đa thức của $e^B$. Vậy $A$ và $B$ giao hoán.
:::

::: solution exr:mci-three
Viết $A = sa$, $B = sb$ và $C = sc$. Khi đó $a^2 = b^2 = c^2 = I$, và $a + b + c = 0$. Vậy $e^A = (\cosh s) I + (\sinh s) a$, và tương tự với $b$ và $c$. Cả ba ma trận $a$, $b$ và $c$ đều có vết $0$ và định thức $-1$. Các tích có vết $\operatorname{tr}(ab) = \operatorname{tr}(ac) = \operatorname{tr}(bc) = -1$, theo một phép tính các phần tử trên đường chéo.

Ma trận $abc$ trực giao và có định thức $-1$, nên đây là một phép phản xạ với các giá trị riêng $1$ và $-1$, và vết của nó bằng $0$. Tích của ba hàm mũ có vết
$$ 2 \cosh^3 s + \cosh s \sinh^2 s \, (-1 - 1 - 1) = \cosh s \, (2 \cosh^2 s - 3 \sinh^2 s) = \cosh s \, (2 - \sinh^2 s) . $$

Vì $A + B + C = 0$, vết kia bằng $2$. Đặt $y = \cosh s \ge 1$. Ta cần $\lvert y(3 - y^2) \rvert < 2$. Ta có $2 - y(3 - y^2) = (y - 1)^2 (y + 2) > 0$ với $y > 1$, và $2 + y(3 - y^2) = (2 - y)(y + 1)^2 > 0$ với $y < 2$. Vậy câu trả lời là $1 < \cosh s < 2$, tức là $0 < \lvert s \rvert < \log(2 + \sqrt3) = 1.317$. Giá trị $s = 1.146$ nằm trong khoảng này.
:::

::: solution exr:mci-variational
Đặt $P = e^{H + \log A}$. Khi đó $\log P = H + \log A$. Với mọi ma trận xác định dương $T$
$$ D(T \Vert P) = \operatorname{tr}(T \log T - TH - T \log A - T + P) . $$
Vậy
$$ \operatorname{tr}(TH) + \operatorname{tr} A - D(T \Vert A) = \operatorname{tr}(TH - T \log T + T \log A + T) = \operatorname{tr} P - D(T \Vert P) . $$
Theo @thm:mci-joint-convexity, số này không vượt quá $\operatorname{tr} P$, và dấu bằng chỉ xảy ra khi $T = P$.
:::

::: solution exr:mci-root
Trước hết, giả sử $B$ xác định dương. Theo phần 1 của @lem:mci-order-rules, $B^{-1/2} A B^{-1/2} \preceq I$. Với $K = A^{1/2} B^{-1/2}$, điều này nói rằng $K^{\mathsf T} K \preceq I$, nên $\lVert K \rVert \le 1$. Ma trận $D = B^{-1/4} A^{1/2} B^{-1/4}$ đối xứng, và $B^{1/4} D B^{-1/4} = A^{1/2} B^{-1/2} = K$. Vậy $D$ có cùng các giá trị riêng với $K$. Giá trị tuyệt đối của một giá trị riêng không vượt quá $\lVert K \rVert \le 1$, nên $D \preceq I$. Phần 1 của bổ đề với $C = B^{1/4}$ cho $A^{1/2} \preceq B^{1/2}$.

Trong trường hợp tổng quát, $A \preceq B + \eta I$ với $\eta > 0$, và ma trận $B + \eta I$ xác định dương. Vậy $A^{1/2} \preceq (B + \eta I)^{1/2}$. Vế phải có các vectơ riêng của $B$ và các giá trị riêng $\sqrt{\beta_i + \eta}$, nên tiến tới $B^{1/2}$ khi $\eta \to 0$. Thứ tự được giữ nguyên khi qua giới hạn, vì các dạng toàn phương hội tụ.
:::

::: solution exr:mci-coupons
1. Đặt $I_j$ bằng $1$ nếu phiếu $j$ không xuất hiện, và bằng $0$ nếu phiếu này xuất hiện. Khi đó $Z = \sum_j I_j$. Với $j \ne k$
$$ \mathbb{E} I_j I_k = \Big( 1 - \frac2n \Big)^N \le \Big( 1 - \frac1n \Big)^{2N} = \mathbb{E} I_j \, \mathbb{E} I_k . $$
Vậy các hiệp phương sai không vượt quá $0$, và $\operatorname{Var} Z \le \sum_j \operatorname{Var} I_j \le \mathbb{E} Z$. Với $n \ge 2$, ta có $\log(1 - \frac1n) \ge -\frac1n - \frac{1}{n^2}$. Vậy
$$ \mathbb{E} Z = n \Big( 1 - \frac1n \Big)^N \ge n \exp\Big( - (1 - \eta) \Big( 1 + \frac1n \Big) \log n \Big) = n^{\eta - (1 - \eta)/n} \to \infty . $$
Theo bất đẳng thức Chebyshev (@thm:chebyshev-inequality), $\mathbb{P}(Z = 0) \le \operatorname{Var} Z/(\mathbb{E} Z)^2 \le 1/\mathbb{E} Z \to 0$.

2. Tạm giả sử dòng thứ hai đúng khi thay $n$ bằng một hằng số $C$. Lấy $\delta = \frac12$ và $N = \lfloor \frac12 n \log n \rfloor$. Khi đó $\mu_-/M = N/n \to \infty$, và cơ số $e^{-1/2}/(1/2)^{1/2} = 0.858$ nhỏ hơn $1$. Vậy $\mathbb{P}(\lambda_{\min}(S) \le \frac{N}{2n}) \to 0$. Nhưng theo phần 1 với $\eta = \frac12$, xác suất để $\lambda_{\min}(S) = 0$ tiến tới $1$. Đây là một mâu thuẫn.
:::

::: solution exr:mci-khinchin
Cho $\lambda > 0$. Với các dấu, $\mathbb{E} e^{\lambda \varepsilon_i A_i} = \cosh(\lambda A_i) \preceq e^{\lambda^2 A_i^2/2}$ theo phần 3 của @lem:mci-order-rules, vì $\cosh x \le e^{x^2/2}$. Với $g_i$ có phân phối $N(0, 1)$, ta có $\mathbb{E} e^{\lambda g_i x} = e^{\lambda^2 x^2/2}$ với mọi giá trị riêng $x$ của $A_i$, nên $\mathbb{E} e^{\lambda g_i A_i} = e^{\lambda^2 A_i^2/2}$. Trong cả hai trường hợp, các phần tử khả tích, và theo @thm:mci-log-monotone, lôgarit của kỳ vọng $\preceq \frac{\lambda^2}{2} A_i^2$. Gọi $S$ là tổng. Khi đó @thm:mci-master và @prop:mci-trace-monotone cho
$$ \mathbb{E} \operatorname{tr} e^{\lambda S} \le \operatorname{tr} \exp\Big( \frac{\lambda^2}{2} \sum_i A_i^2 \Big) \le n e^{\lambda^2 \sigma^2/2} . $$

*Đuôi.* Với $t > 0$, lấy $\lambda = t/\sigma^2$ trong @prop:mci-laplace. Ta được $\mathbb{P}(\lambda_{\max}(S) \ge t) \le n e^{-t^2/(2\sigma^2)}$. Ma trận $-S$ có cùng phân phối với $S$, và cận hợp cho nhân tử $2n$. Với $t = 0$, cận là $2n \ge 1$.

*Kỳ vọng.* Thay $A_i$ bằng ma trận cấp $2n$ có các khối $A_i$ và $-A_i$ trên đường chéo. Phép thay này không làm thay đổi $\sigma$, và giá trị riêng lớn nhất của tổng mới là $\lVert S \rVert$. Như trong @exr:mci-expectation, bất đẳng thức Jensen cho $\mathbb{E} \lVert S \rVert \le \frac{\log(2n)}{\lambda} + \frac{\lambda \sigma^2}{2}$. Với $\lambda = \sqrt{2 \log(2n)}/\sigma$, vế phải là $\sigma \sqrt{2 \log(2n)}$.
:::

::: solution exr:mci-lower
Đặt $v_i = A_i x$ và $s = \sum_i \lvert v_i \rvert^2$. Khi đó $\lvert Sx \rvert^2 = \sum_{i,j} \varepsilon_i \varepsilon_j \langle v_i, v_j \rangle = s + 2 \sum_{i<j} \varepsilon_i \varepsilon_j \langle v_i, v_j \rangle$. Với $i < j$, mỗi tích $\varepsilon_i \varepsilon_j$ có kỳ vọng $0$ và bình phương $1$, và tích của hai tích ứng với hai cặp khác nhau có kỳ vọng $0$. Vậy $\mathbb{E} \lvert Sx \rvert^2 = s$ và
$$ \mathbb{E} \lvert Sx \rvert^4 = s^2 + 4 \sum_{i<j} \langle v_i, v_j \rangle^2 \le s^2 + 2 \sum_{i \ne j} \lvert v_i \rvert^2 \lvert v_j \rvert^2 \le 3s^2 . $$

Với một biến ngẫu nhiên $Y \ge 0$, bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ $\frac32$ và $3$ cho $\mathbb{E} Y^2 = \mathbb{E} Y^{2/3} Y^{4/3} \le (\mathbb{E} Y)^{2/3} (\mathbb{E} Y^4)^{1/3}$. Với $Y = \lvert Sx \rvert$, ta được $s \le (\mathbb{E} Y)^{2/3} (3s^2)^{1/3}$, nên $\mathbb{E} \lvert Sx \rvert \ge \sqrt{s/3}$. Lấy $x$ là một vectơ riêng đơn vị của $\sum_i A_i^2$ ứng với giá trị riêng lớn nhất $\sigma^2$. Khi đó $s = \sum_i \langle x, A_i^2 x \rangle = \sigma^2$, và $\mathbb{E} \lVert S \rVert \ge \mathbb{E} \lvert Sx \rvert \ge \sigma/\sqrt3$.
:::

::: solution exr:mci-schatten
1. Với $q = 1$, cả hai vế đều bằng $2 \operatorname{tr} A^2$. Giả sử $q \ge 3$. Dùng một tổng có các số hạng ở giữa triệt tiêu nhau, ta được $W^q - Z^q = \sum_{j=0}^{q-1} W^j (W - Z) Z^{q-1-j} = 2 \sum_j W^j A Z^{q-1-j}$. Cho $w_k$, $u_k$ là các giá trị riêng và các vectơ riêng trực chuẩn của $W$, và $z_l$, $v_l$ là các giá trị riêng và các vectơ riêng trực chuẩn của $Z$. Khi đó
$$ \operatorname{tr}(A W^j A Z^{q-1-j}) = \sum_{k,l} w_k^j \, z_l^{q-1-j} \, \langle u_k, A v_l \rangle^2 . $$
Theo bất đẳng thức giữa trung bình cộng và trung bình nhân có trọng số, $\lvert w \rvert^j \lvert z \rvert^{q-1-j} \le \frac{j}{q-1} \lvert w \rvert^{q-1} + \frac{q-1-j}{q-1} \lvert z \rvert^{q-1}$. Tổng theo $j$ của các trọng số thứ nhất là $\frac q2$, và tổng của các trọng số thứ hai cũng vậy. Vì $q - 1$ chẵn, ta có thể bỏ các dấu giá trị tuyệt đối, và
$$ \operatorname{tr}\big( A(W^q - Z^q) \big) \le 2 \cdot \frac q2 \sum_{k,l} (w_k^{q-1} + z_l^{q-1}) \langle u_k, A v_l \rangle^2 = q \operatorname{tr}\big( A^2 (W^{q-1} + Z^{q-1}) \big) . $$

2. Đặt $q = 2p - 1$. Khi đó $\operatorname{tr} S^{2p} = \sum_i \varepsilon_i \operatorname{tr}(A_i S^q)$. Cố định $i$ và mọi dấu khác, và gọi $W$ và $Z$ là các giá trị của $S$ lần lượt ứng với $\varepsilon_i = 1$ và $\varepsilon_i = -1$. Vậy $W - Z = 2A_i$, và theo phần 1, kỳ vọng theo $\varepsilon_i$ là
$$ \frac12 \operatorname{tr}\big( A_i (W^q - Z^q) \big) \le q \cdot \frac12 \operatorname{tr}\big( A_i^2 (W^{q-1} + Z^{q-1}) \big) , $$
và vế phải bằng $q$ lần kỳ vọng của $\operatorname{tr}(A_i^2 S^{q-1})$ theo $\varepsilon_i$. Lấy kỳ vọng theo các dấu khác, rồi cộng theo $i$.

3. Cho $V$ và $T$ là các ma trận nửa xác định dương, với các giá trị riêng lần lượt là $\nu_k$ và $\tau_l$ và với các vectơ riêng trực chuẩn lần lượt là $x_k$ và $y_l$. Các trọng số $c_{kl} = \langle x_k, y_l \rangle^2$ có tổng bằng $1$ khi lấy theo $k$ và cả khi lấy theo $l$. Với $p > 1$ và $p' = \frac{p}{p-1}$, @thm:lsp-holder trên tập hữu hạn các cặp $(k, l)$ với các trọng số này cho
$$ \operatorname{tr}(VT) = \sum_{k,l} c_{kl} \nu_k \tau_l \le \Big( \sum_{k,l} c_{kl} \nu_k^p \Big)^{1/p} \Big( \sum_{k,l} c_{kl} \tau_l^{p'} \Big)^{1/p'} = (\operatorname{tr} V^p)^{1/p} (\operatorname{tr} T^{p'})^{1/p'} . $$
Với $p = 1$, phần 2 chính là điều phải chứng minh. Với $p > 1$, lấy $T = S^{2p-2}$. Khi đó $T^{p'} = S^{2p}$. Đặt $m = \mathbb{E} \operatorname{tr} S^{2p}$. Dùng bất đẳng thức Jensen cho hàm lõm $x^{1/p'}$, từ phần 2 ta được $m \le (2p - 1) (\operatorname{tr} V^p)^{1/p} m^{1/p'}$. Nếu $m > 0$, ta chia cho $m^{1/p'}$ và nâng lên lũy thừa $p$. Nếu $m = 0$ thì không có gì phải chứng minh.

4. Vì $\lVert S \rVert^{2p} \le \operatorname{tr} S^{2p}$ và $\operatorname{tr} V^p \le n \sigma^{2p}$, ta được $\mathbb{E} \lVert S \rVert \le m^{1/(2p)} \le \sqrt{2p - 1} \; n^{1/(2p)} \sigma$. Với $p = \max(1, \lceil \log n \rceil)$, ta có $n^{1/(2p)} \le \sqrt e$ và $2p - 1 \le 1 + 2 \log n$. Vậy $\mathbb{E} \lVert S \rVert \le \sqrt{e(1 + 2 \log n)} \, \sigma$.

Buchholz chứng minh rằng có thể thay $(2p - 1)^p$ bằng $(2p - 1)!! = 1 \cdot 3 \cdots (2p - 1)$, cho các biến Gauss [@buchholz2001] và cho các dấu [@buchholz2005]. Không có hằng số nhỏ hơn nào đúng với mọi $N$. Lấy $n = 1$ và $A_i = N^{-1/2}$. Khi $N \to \infty$, vế trái tiến tới mômen bậc $2p$ của một biến $N(0, 1)$, và mômen này bằng $(2p - 1)!!$.
:::

::: solution exr:mci-families
Bài kiểm tra của gói chương trình lấy mẫu $100$ lần. Với họ Toeplitz, $\sigma = 3.317, 4.796, 6.856$, và với họ đầy, $\sigma = \sqrt n$.

| $n$ | đường chéo | Toeplitz | đầy | cận $\sqrt{2 \log(2n)}$ |
| --- | --- | --- | --- | --- |
| $8$ | $1$ | $1.56$ | $1.63$ | $2.35$ |
| $16$ | $1$ | $1.67$ | $1.78$ | $2.63$ |
| $32$ | $1$ | $1.80$ | $1.85$ | $2.88$ |

Với họ đường chéo, chuẩn bằng $\sigma$ trong mọi lần lấy mẫu. Vậy họ này không cần lôgarit với các dấu, dù cần lôgarit với các biến Gauss (@ex:mci-gaussian-diagonal). Với họ đầy, tỉ số bị chặn, theo chứng minh của @ex:mci-gaussian-full với các dấu. Các số của họ Toeplitz gần với các số của họ đầy, và chúng không cho biết tỉ số của họ Toeplitz có bị chặn khi $n$ lớn hay không. Tỉ số này không bị chặn. Kỳ vọng của chuẩn có cỡ $\sqrt{n \log n}$ theo một định lý của Mark Meckes [@meckes2007], còn $\sigma \le \sqrt{2n}$.
:::

::: solution exr:mci-lean-congruence
Thứ tự có nghĩa là $B - A$ nửa xác định dương. Mathlib có phép tương đẳng với $C$ ở bên trái và chuyển vị liên hợp của $C$ ở bên phải. Đối với một ma trận thực đối xứng, chuyển vị liên hợp này lại là $C$.

```lean
open scoped MatrixOrder

example {n : Type*} [Fintype n] (A B C : Matrix n n ℝ) (hC : C.IsSymm) (h : A ≤ B) :
    C * A * C ≤ C * B * C := by
  rw [Matrix.le_iff] at h ⊢
  have h1 := h.mul_mul_conjTranspose_same C
  rw [Matrix.conjTranspose_eq_transpose_of_trivial, hC.eq] at h1
  rwa [Matrix.mul_sub, Matrix.sub_mul] at h1
```
:::
