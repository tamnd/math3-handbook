---
title: "Phương trình vi phân tuyến tính ở vô cùng"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/07-asxp-ode.md
source_hash: "58cf7a99"
translator: agent
reviewed_by: ""
---

## Một chuỗi thỏa mãn phương trình

Xét $w'' = q(x) w$ với $x$ lớn, trong đó $q$ tiến tới 1 hoặc $-1$. Nếu $q$ là hằng số thì các nghiệm là $e^{\pm x}$ hoặc $e^{\pm ix}$. Nếu $q$ có khai triển theo các lũy thừa của $\frac1x$, ta thử cùng các hàm đó với một phép hiệu chỉnh. Ta xét hai trường hợp cùng một lúc. Cho $\kappa$ là một trong các số $1, -1, i, -i$, và cho
$$ q(x) \sim \kappa^2 + \sum_{j=1}^{\infty} q_j x^{-j} , \qquad w = e^{\kappa x} \, x^\rho \sum_{k=0}^{\infty} a_k x^{-k} , \qquad a_0 = 1 . $$ {#eq:asxp-ansatz}
Với $w = e^{\kappa x} u$, phương trình $w'' = q w$ trở thành $u'' + 2\kappa u' = (q - \kappa^2) u$. Ta thay chuỗi của $u$ vào phương trình này và so sánh các hệ số của $x^{\rho - k - 1}$ với $k \ge 0$:
$$ 2\kappa (\rho - k) \, a_k + (\rho - k + 1)(\rho - k) \, a_{k-1} = \sum_{j=1}^{k+1} q_j a_{k+1-j} \qquad (a_{-1} = 0) . $$ {#eq:asxp-compare}
Với $k = 0$, hệ thức này nói rằng $2\kappa\rho = q_1$. Với giá trị này của $\rho$, các số hạng chứa $a_k$ cho $-2\kappa k a_k$, nên với $k \ge 1$
$$ \rho = \frac{q_1}{2\kappa} , \qquad a_k = \frac{1}{2\kappa k} \Big( (\rho - k + 1)(\rho - k) \, a_{k-1} - \sum_{j=2}^{k+1} q_j a_{k+1-j} \Big) . $$ {#eq:asxp-ode-recurrence}

Mọi hệ số đều được xác định. Thừa số $(\rho - k + 1)(\rho - k)$ tăng như $k^2$, và ta chỉ chia cho $k$. Vì vậy $a_k$ thường tăng như $\frac{k!}{(2\kappa)^k}$, và chuỗi phân kỳ. Henri Poincaré đã chỉ ra rằng chuỗi vẫn mô tả các nghiệm, và đó là khởi đầu của lý thuyết này [@poincare1886].

Phép hiệu chỉnh đầu tiên là lũy thừa $x^\rho$, và nó đến từ $q_1$. Phép hiệu chỉnh này không nhỏ.

::: pitfall pit:asxp-power (Hệ số của 1/x làm thay đổi độ lớn)
Các nghiệm của $w'' = (1 + \frac2x) w$ không có dáng điệu như $e^{\pm x}$. Ở đây $\rho = \pm 1$, và các nghiệm có dáng điệu như $x e^x$ và $\frac{e^{-x}}{x}$. Thật ra $w = x e^x$ là một nghiệm chính xác. Một số hạng $\frac{q_2}{x^2}$ trong $q$ chỉ làm thay đổi các hệ số về sau.
:::

Các tổng riêng của chuỗi thỏa mãn phương trình với một sai số nhỏ.

::: lemma lem:asxp-partial-sums (Các tổng riêng trong phương trình) {lean="none: Mathlib không có khai triển tiệm cận"}
Cho $q$ là một hàm có khai triển trong @eq:asxp-ansatz khi $x \to \infty$, và cho $\rho$ và $a_k$ như trong @eq:asxp-ode-recurrence. Với $N \ge 1$, đặt $W_N(x) = e^{\kappa x} x^\rho \sum_{k=0}^{N-1} a_k x^{-k}$. Khi đó $W_N'' - q W_N = e^{\kappa x} x^\rho g_N(x)$ với $g_N(x) = O(x^{-N-1})$ khi $x \to \infty$.
:::

::: proof
Ta có $q(x) - \kappa^2 = \sum_{j=1}^{N} q_j x^{-j} + O(x^{-N-1})$. Ta thay biểu thức này và $W_N$ vào phương trình. Sai khác một lượng $e^{\kappa x} x^\rho \, O(x^{-N-1})$, biểu thức $W_N'' - q W_N$ khi đó là một tổng hữu hạn các số hạng $e^{\kappa x} x^{\rho - k - 1}$ với hệ số hằng. Với $k < N$, hệ số là hiệu của hai vế của @eq:asxp-compare, và hiệu này bằng 0. Các số hạng với $k \ge N$ là $e^{\kappa x} x^\rho \, O(x^{-N-1})$.
:::

## Các nghiệm có khai triển này

::: theorem thm:asxp-irregular (Nghiệm ở vô cùng, trường hợp hàm mũ) {lean="none: Mathlib không có khai triển tiệm cận của nghiệm"}
Cho $x_0 > 0$, cho $q \colon [x_0, \infty) \to \mathbb{R}$ liên tục, và giả sử $q(x) \sim 1 + \sum_{k \ge 1} q_k x^{-k}$ khi $x \to \infty$. Khi đó $w'' = q w$ có các nghiệm thực $w_+$ và $w_-$ trên $[x_0, \infty)$ sao cho
$$ w_\pm(x) \sim e^{\pm x} x^{\pm q_1/2} \sum_{k=0}^{\infty} a_k^\pm x^{-k} , \qquad a_0^\pm = 1 , \qquad (x \to \infty) , $$ {#eq:asxp-irregular}
trong đó $a_k^\pm$ lấy từ @eq:asxp-ode-recurrence với $\kappa = \pm 1$. Nghiệm $w_-$ là duy nhất. Tất cả các nghiệm có khai triển của $w_+$ là các hàm $w_+ + \alpha w_-$ với $\alpha \in \mathbb{R}$.
:::

Kế hoạch như sau. Ta viết $w = W_N + \varepsilon$ với $N$ lớn. Phương trình cho $\varepsilon$ là $\varepsilon'' - \varepsilon = (q - 1) \varepsilon - G$ với một hàm nhỏ $G$. Ta giải vế trái bằng một tích phân, và được một phương trình tích phân cho $\varepsilon$. Đối với $w_-$, tích phân bắt đầu ở vô cùng. Đối với $w_+$, một phần bắt đầu ở vô cùng và phần kia bắt đầu tại một điểm hữu hạn. Phương trình cho một phép co nếu $N$ lớn. Cuối cùng ta chỉ ra rằng các nghiệm ứng với các $N$ khác nhau khớp với nhau.

::: proof
Có $Q > 0$ và $X_0 \ge \max(1, x_0)$ sao cho $|q(x) - 1| \le \frac Qx$ với $x \ge X_0$. Theo @thm:lvar-global, áp dụng cho hệ đối với $(w, w')$, mỗi nghiệm trên một khoảng $[X, \infty)$ mở rộng được lên $[x_0, \infty)$. Vậy ta có thể làm việc với $x$ lớn.

*Nghiệm $w_-$.* Lấy $\kappa = -1$, $\rho = -\frac{q_1}{2}$ và $N \ge \max(1, \rho + Q)$. Đặt $G = W_N'' - q W_N = e^{-x} x^\rho g_N$ như trong @lem:asxp-partial-sums. Hàm $w = W_N + \varepsilon$ là một nghiệm khi và chỉ khi $\varepsilon'' - \varepsilon = P$ với $P = (q - 1) \varepsilon - G$. Nếu $P(t) e^{t}$ khả tích thì $\varepsilon(x) = \int_x^\infty \sinh(t - x) P(t) \, dt$ thỏa mãn $\varepsilon'' - \varepsilon = P$. Điều này suy ra bằng cách lấy đạo hàm. Với $\varepsilon = e^{-x} h$, công thức trở thành
$$ h(x) = \int_x^\infty \frac{1 - e^{-2(t - x)}}{2} \, \Big( (q(t) - 1) h(t) - t^\rho g_N(t) \Big) dt . $$ {#eq:asxp-volterra}
Gọi $B$ là không gian các hàm liên tục $h$ trên $[X_0, \infty)$ với $\lVert h \rVert = \sup x^{N - \rho} |h(x)| < \infty$. Không gian này đầy đủ. Thừa số đứng trước dấu ngoặc nằm trong $[0, \frac12]$. Vậy phần của vế phải chứa $h$ không vượt quá
$$ \frac12 \int_x^\infty \frac Qt \, \lVert h \rVert \, t^{\rho - N} \, dt = \frac{Q}{2 (N - \rho)} \, \lVert h \rVert \, x^{\rho - N} , $$
và $\frac{Q}{2(N - \rho)} \le \frac12$. Phần chứa $g_N$ là $O(x^{\rho - N})$, nên phần này thuộc $B$. Do đó vế phải của @eq:asxp-volterra là một phép co của $B$ với hệ số $\frac12$, và phép co này có một điểm bất động $h$. Điểm bất động cho một nghiệm thỏa mãn
$$ w(x) = e^{-x} x^\rho \Big( \sum_{k=0}^{N-1} a_k^- x^{-k} + O(x^{-N}) \Big) . $$ {#eq:asxp-one-n}

*Nghiệm $w_+$.* Lấy $\kappa = 1$, $\rho = \frac{q_1}{2}$ và $N \ge \max(1, \rho + 2Q)$, và đặt $m = N + 1 - \rho$. Ta lại có $\varepsilon'' - \varepsilon = P$ với $P = (q - 1) \varepsilon - G$, nhưng bây giờ $G = e^x x^\rho g_N$ tăng. Ta lấy $X \ge \max(X_0, m)$ và
$$ \varepsilon(x) = - \frac12 \int_x^\infty e^{x - t} P(t) \, dt - \frac12 \int_X^x e^{t - x} P(t) \, dt . $$
Lấy đạo hàm hai lần, ta thấy $\varepsilon'' - \varepsilon = P$. Với $\varepsilon = e^x h$ và $P = e^t p$, tức là $p = (q - 1) h - t^\rho g_N$, ta được
$$ h(x) = - \frac12 \int_x^\infty p(t) \, dt - \frac12 \int_X^x e^{-2(x - t)} p(t) \, dt . $$ {#eq:asxp-two-sided}
Giả sử $|p(t)| \le A t^{-m}$ với $t \ge X$. Số hạng thứ nhất không vượt quá $\frac{A}{2 (N - \rho)} \, x^{\rho - N}$. Hàm $t^{-m} e^t$ tăng với $t \ge m$, nên trong tích phân thứ hai ta có $t^{-m} e^{t} \le x^{-m} e^x$. Do đó số hạng thứ hai không vượt quá $\frac A2 \, x^{-m} e^{-x} \int_X^x e^t \, dt \le \frac A2 \, x^{-m}$. Vì $x \ge m \ge N - \rho$, cận này không vượt quá $\frac{A}{2 (N - \rho)} \, x^{\rho - N}$. Cộng lại, ta được
$$ |h(x)| \le \frac{A}{N - \rho} \, x^{\rho - N} . $$
Trong không gian $B$ trên $[X, \infty)$, phần của $p$ chứa $h$ có $A = Q \lVert h \rVert$. Vậy vế phải của @eq:asxp-two-sided là một phép co với hệ số $\frac{Q}{N - \rho} \le \frac12$. Điểm bất động của phép co này cho một nghiệm có dạng @eq:asxp-one-n, với $e^x$, $\rho = \frac{q_1}2$ và $a_k^+$.

*Tất cả các $N$ cùng một lúc.* Với mỗi $N$ lớn, bây giờ ta có hai nghiệm $w_-^{(N)}$ và $w_+^{(N)}$. Cố định một số lớn $M$, và đặt $w_\pm = w_\pm^{(M)}$. Thương $w_+ / w_-$ tiến tới vô cùng, nên hai nghiệm độc lập tuyến tính. Theo @thm:lvar-dimension, mọi nghiệm đều có dạng $w = \alpha w_- + \beta w_+$.

- Cho $w$ là một nghiệm với $w \, e^{x} x^{q_1/2} \to 1$. Khi đó $\beta = 0$, vì $w_+ e^x x^{q_1/2}$ không bị chặn, và do đó $\alpha = 1$. Vậy $w = w_-$. Nói riêng, $w_-$ là duy nhất, và $w_-^{(N)} = w_-$ với mọi $N$ lớn. Vậy @eq:asxp-one-n đúng đối với $w_-$ và mọi $N$ lớn. Với $N$ nhỏ hơn, hệ thức cũng đúng, vì các số hạng thêm vào là $O(x^{-N})$.
- Cho $w$ là một nghiệm với $w \, e^{-x} x^{-q_1/2} \to 1$. Khi đó $\beta = 1$, nên $w = w_+ + \alpha w_-$. Điều này đúng với $w = w_+^{(N)}$ và mỗi $N$ lớn. Bây giờ $w_- e^{-x} x^{-q_1/2}$ là $O(x^{-K})$ với mọi $K$. Vậy $w_+$ và $w_+^{(N)}$ có cùng khai triển với sai số $O(x^{-N})$, và $w_+$ có khai triển đó với mọi $N$. Điều này cũng đúng với $w_+ + \alpha w_-$ ứng với $\alpha$ bất kỳ.
:::

Nghiệm $w_-$ được gọi là *nghiệm lặn* (recessive). Ta biết nghiệm này ngay khi biết số hạng đầu tiên của nó. Nghiệm $w_+$ là *nghiệm trội* (dominant), và không khai triển nào cho ta biết nghiệm này chứa bao nhiêu phần của $w_-$. Điều đó có một hệ quả đối với việc tính toán. Nếu bạn giải phương trình bằng phương pháp số từ trái sang phải, một sai số làm tròn thêm vào một bội nhỏ của $w_+$, và chẳng bao lâu bội này che lấp $w_-$. Nghiệm giảm về 0 phải được tính từ phải sang trái, hoặc tính từ khai triển của nó.

## Các nghiệm dao động

::: corollary cor:asxp-oscillating (Nghiệm ở vô cùng, trường hợp dao động) {lean="none: Mathlib không có khai triển tiệm cận của nghiệm"}
Cho $x_0 > 0$, cho $q \colon [x_0, \infty) \to \mathbb{R}$ liên tục, và giả sử $q(x) \sim -1 + \sum_{k \ge 1} q_k x^{-k}$ khi $x \to \infty$. Khi đó $w'' = q w$ có đúng một nghiệm phức $w_+$ và đúng một nghiệm phức $w_-$ trên $[x_0, \infty)$ sao cho
$$ w_\pm(x) \sim e^{\pm ix} x^{\mp i q_1/2} \sum_{k=0}^{\infty} a_k^\pm x^{-k} , \qquad a_0^\pm = 1 , \qquad (x \to \infty) , $$ {#eq:asxp-oscillating}
trong đó $a_k^\pm$ lấy từ @eq:asxp-ode-recurrence với $\kappa = \pm i$. Hơn nữa, $w_- = \overline{w_+}$.
:::

::: proof
Lấy $\kappa = \pm i$. Khi đó $\rho = \frac{q_1}{2\kappa} = \mp \frac{i q_1}{2}$ và $|e^{\kappa x} x^\rho| = 1$. Giả sử $|q(x) + 1| \le \frac Qx$ với $x \ge X_0 \ge 1$, và lấy $N \ge \max(1, 2Q)$. Với $w = W_N + \varepsilon$, phương trình là $\varepsilon'' + \varepsilon = P$ với $P = (q + 1) \varepsilon - G$ và $G = O(x^{-N-1})$. Ta giải phương trình tích phân $\varepsilon(x) = \int_x^\infty \sin(t - x) P(t) \, dt$ trong không gian với chuẩn $\sup x^N |\varepsilon(x)|$. Phần chứa $\varepsilon$ không vượt quá $\int_x^\infty \frac Qt \lVert \varepsilon \rVert t^{-N} \, dt = \frac QN \lVert \varepsilon \rVert x^{-N}$. Vậy ta có một phép co với hệ số $\frac12$, và các nghiệm $w_\pm^{(N)}$ với sai số $O(x^{-N})$ sau $N$ số hạng.

Cố định một $N$ lớn và viết $w_\pm$ cho các nghiệm này. Đặt $\vartheta(x) = x - \frac{q_1}{2} \ln x$, nên $w_\pm = e^{\pm i\vartheta(x)} (1 + o(1))$. Giả sử $\alpha w_+ + \beta w_- = (\gamma + o(1)) \, e^{i \vartheta(x)}$ với các hằng số $\alpha, \beta, \gamma$. Khi đó $\alpha + \beta e^{-2i\vartheta(x)} \to \gamma$. Vì $\vartheta$ liên tục và tiến tới vô cùng, $e^{-2i\vartheta(x)}$ nhận các giá trị 1 và $-1$ với những $x$ lớn tùy ý. Vậy $\alpha + \beta = \gamma = \alpha - \beta$, và do đó $\beta = 0$ và $\alpha = \gamma$. Với $\gamma = 0$, ta thấy $w_+$ và $w_-$ độc lập tuyến tính. Vậy hai nghiệm này sinh ra không gian các nghiệm phức, có số chiều bằng 2 (áp dụng @thm:lvar-dimension cho phần thực và phần ảo). Với $\gamma = 1$, ta thấy $w_+$ là nghiệm duy nhất có số hạng đầu tiên của nó. Nói riêng, nghiệm này không phụ thuộc vào $N$, và có khai triển đó với mọi $N$. Liên hợp của $w_+$ là một nghiệm, vì $q$ thực, và nghiệm liên hợp này có số hạng đầu tiên của $w_-$. Vậy nó chính là $w_-$, và $w_-$ cũng duy nhất.
:::

Các nghiệm thực là các tổ hợp $A \cos(\vartheta(x) + \phi) + O(\frac1x)$ với $\vartheta(x) = x - \frac{q_1}{2} \ln x$. Nếu $q_1 \ne 0$ thì độ lệch pha so với $\cos x$ tăng không bị chặn, mặc dù $q \to -1$.

::: example ex:asxp-decaying (Một nghiệm giảm về 0)
Xét $w'' = \big( 1 - \frac{1}{4x^2} \big) w$ với $x > 0$. Ở đây $q_2 = -\frac14$, và mọi $q_j$ khác đều bằng 0. Với $\kappa = -1$, ta được $\rho = 0$ và
$$ a_k = - \frac{1}{2k} \Big( k(k - 1) + \frac14 \Big) a_{k-1} = - \frac{(k - \frac12)^2}{2k} \, a_{k-1} . $$
Do đó
$$ w_-(x) \sim e^{-x} \Big( 1 - \frac{1}{8x} + \frac{9}{128 x^2} - \frac{75}{1024 x^3} + \cdots \Big) . $$
Tại $x = 10$, thừa số chính xác là $e^{10} w_-(10) = 0.98813927$. Số hạng hiệu chỉnh thứ nhất cho $0.9875$, số hạng thứ hai cho $0.98820313$, và số hạng thứ ba cho $0.98812988$.

Làm sao ta biết thừa số chính xác? Đặt $g(x) = \int_1^\infty e^{-xu} (u^2 - 1)^{-1/2} \, du$ với $x > 0$. Ta được phép lấy đạo hàm dưới dấu tích phân (@lem:gmfn-parameter), và
$$ x g'' + g' - x g = \int_1^\infty e^{-xu} \, \frac{x (u^2 - 1) - u}{\sqrt{u^2 - 1}} \, du = 0 , $$
vì hàm dưới dấu tích phân là đạo hàm của $- e^{-xu} \sqrt{u^2 - 1}$, và hàm này bằng 0 tại $u = 1$ và ở vô cùng.

Vậy $w = \sqrt x \, g$ thỏa mãn $w'' = \frac{1}{\sqrt x} (x g'' + g') - \frac{g}{4 x^{3/2}} = (1 - \frac{1}{4x^2}) w$. Với $u = 1 + 2s$, ta tìm được $g(x) = e^{-x} I(2x)$ với tích phân $I$ của @ex:asxp-watson. Theo @eq:asxp-sqrt-integral, $\sqrt{\frac{2x}{\pi}} \, g(x) \, e^{x} \to 1$. Tính duy nhất trong @thm:asxp-irregular cho
$$ w_-(x) = \sqrt{\frac{2x}{\pi}} \, e^{-x} \, I(2x) . $$
Bây giờ @eq:asxp-sqrt-integral tại $2x$ là cùng một chuỗi, đúng như phải thế. Hàm $g$ là một hàm Bessel, và Chương 9 sẽ trở lại với hàm này.
:::

::: check chk:asxp-ode
1. Tìm $\rho$, $a_1$ và $a_2$ cho nghiệm giảm về 0 của $w'' = (1 + \frac2x) w$.
2. Cho $w'' = (1 + \frac{2}{x^2}) w$. Chỉ ra rằng chuỗi ứng với $\kappa = -1$ kết thúc sau hai số hạng, và viết ra $w_-$.
3. Vì sao $w_+$ trong @thm:asxp-irregular không thể duy nhất, mặc dù mọi hệ số của nó đều duy nhất?
:::
