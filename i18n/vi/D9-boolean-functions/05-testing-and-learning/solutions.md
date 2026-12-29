---
title: "Lời giải"
source: content/D9-boolean-functions/05-testing-and-learning/solutions.md
source_hash: "dee4d317"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tlrn-opening

1. $xy = (-1, 1, -1)$. Khi đó $\chi_{\{1, 2\}}$ có giá trị $-1$ tại $x$, $1$ tại $y$ và $-1$ tại $xy$, và tích của chúng là $1$. Vậy hàm này qua phép thử.
2. $(-\chi_S(x))(-\chi_S(y))(-\chi_S(xy)) = -\chi_S(x) \chi_S(y) \chi_S(x) \chi_S(y) = -1$ với mọi cặp.
3. $2^{100} \approx 1.3 \cdot 10^{30}$ ô. Phép thử đọc $3$ ô trong số đó.
:::

::: answer chk:tlrn-blr

1. $x_1 x_2$ có một hệ số duy nhất là $1$, nên xác suất chấp nhận là $\frac{1}{2} + \frac{1}{2} = 1$. $-x_1$ có một hệ số duy nhất là $-1$, nên xác suất chấp nhận là $0$.
2. Lấy $\delta = 0.1$. Khi đó $f$ là $0.1$-gần một hàm chẵn lẻ nào đó.
3. $f$ khác $x_1$ tại một trong $4$ điểm, nên $\operatorname{dist}(f, x_1) = \frac{1}{4}$. Phép thay đổi này cộng thêm $\pm 2$ lần hàm chỉ thị của một điểm, và các hệ số của hàm chỉ thị đó là $\pm \frac{1}{4}$. Vậy cả bốn hệ số của $f$ đều là $\pm \frac{1}{2}$, với $\hat{f}(\{1\}) = 1 - 2 \cdot \frac{1}{4} = \frac{1}{2}$. Hệ số lớn nhất là $\frac{1}{2}$, và theo @prop:tlrn-distance, khoảng cách tới các hàm chẵn lẻ là $\frac{1}{4}$.
:::

::: answer chk:tlrn-correction

1. Theo @prop:tlrn-self-correction, ít nhất là $1 - 2 \cdot 0.1 = 0.8$.
2. Với $\delta = \frac{1}{4}$, cận $1 - 2\delta$ bằng $\frac{1}{2}$. Khi đó một phiếu có thể không tốt hơn một lần tung đồng xu cân đối, và đa số của các phiếu có thể không có gì để khuếch đại.
3. Theo đẳng thức Parseval, $k$ hệ số như vậy cho $0.09 k \le 1$. Vậy $k \le 11$.
:::

::: answer chk:tlrn-dictators

1. Phép thử BLR chấp nhận mọi hàm chẵn lẻ với xác suất $1$. Hằng số $\chi_\emptyset$ và hàm chẵn lẻ $\chi_{[n]}$ với $n \ge 2$ qua phép thử, và chúng có khoảng cách $\frac{1}{2}$ tới mọi hàm độc tài.
2. Với $\delta = 0.05 < \frac{1}{8}$, @thm:tlrn-dictator cho một hàm độc tài $x_i$ với $\operatorname{dist}(f, x_i) \le 0.05$.
3. Theo @prop:tlrn-noise-test, $\frac{1}{2} + \frac{1}{2} \cdot \frac{1}{8} = \frac{9}{16}$.
:::

::: answer chk:tlrn-concentration

1. @prop:tlrn-influence cho bậc $3 / 0.1 = 30$. Nhưng một hàm trên $20$ bit không có tập nào có kích thước lớn hơn $20$, nên dù sao nó cũng là $0.1$-tập trung đến bậc $20$. Ở đây cận này không cho điều gì mới.
2. Nếu một chỉ số xuất hiện hai lần, tích chứa $x_i^2 = 1$. Khi đó $2^\ell$ tích này không phải là các đặc trưng của $2^\ell$ tập phân biệt, và các hệ số có thể cộng dồn hoặc triệt tiêu nhau.
3. Không. Trọng lượng Fourier của nó ở các bậc lớn hơn $n - 1$ là $\hat{f}([n])^2 = 1 > \varepsilon$.
:::

::: answer chk:tlrn-low-degree

1. $\frac{2}{0.0025} \ln 200 = 800 \ln 200 \approx 4238.7$, nên cần $4239$ ví dụ.
2. Sai số bình phương trung bình chứa tổng của $N$ bình phương sai số của các ước lượng. Với $\gamma^2 = \varepsilon / N$, tổng này nhỏ hơn $\varepsilon$ với mọi $N$.
3. Có: $(f - g)(x)^2 = (-1 - 0)^2 = 1$. Đây là một điểm sai, vì $\operatorname{sgn} 0 = 1 \ne -1$.
:::

::: answer chk:tlrn-classes

1. $\mathbf{I}[f] \le \sqrt{49} = 7$, theo @cor:tlrn-monotone.
2. $\mathbf{I}[f] \le 2 \cdot 3 \cdot \frac{1}{4} = \frac{3}{2}$, theo @prop:tlrn-dnf-influence.
3. Không. Một thay đổi của $x_4$ chỉ thay đổi số hạng thứ hai và số hạng thứ ba. Số hạng thứ nhất vẫn “đúng”, nên công thức vẫn “đúng”.
:::

::: answer chk:tlrn-goldreich-levin

1. $W_{\{1\} \mid 1}[x_1] = \sum_{T \subseteq \{2, \dots, n\}} \hat{f}(\{1\} \cup T)^2 = \hat{f}(\{1\})^2 = 1$.
2. Trên $G$, mọi ước lượng cách giá trị thật của nó không quá $\frac{\theta^2}{4}$. Vậy một tiền tố được giữ có trọng lượng Fourier lớn hơn $\frac{\theta^2}{2} - \frac{\theta^2}{4} = \frac{\theta^2}{4}$. Theo @lem:tlrn-prefix, phần 4, các trọng lượng Fourier ở một mức có tổng bằng $1$. Vậy có ít hơn $4/\theta^2$ tiền tố được giữ.
3. $m = \lceil 32 \ln 1600 \rceil = \lceil 236.09 \rceil = 237$.
:::

::: answer chk:tlrn-one-norm

1. Các hệ số của $\mathrm{Maj}_3$ là $\frac{1}{2}$ tại ba tập một phần tử và $-\frac{1}{2}$ tại $\{1, 2, 3\}$. Vậy $\lVert \hat{f} \rVert_1 = 2$.
2. Theo @lem:tlrn-small-coefficients, nhiều nhất là $0.01 \cdot 3 = 0.03$.
3. Ước lượng là một trung bình của $f(x) \chi_S(x) = \chi_{T \mathbin{\triangle} S}(x)$. Đây là một dấu có phân phối đều chỉ khi $T \mathbin{\triangle} S \ne \emptyset$, tức là $S \ne T$. Điều kiện $\lvert S \rvert \le d < k = \lvert T \rvert$ bảo đảm điều này.
:::

## Bài tập

::: solution exr:tlrn-and-two
$\mathrm{AND}_2 = 1 - \frac{1}{2}(1 - x_1)(1 - x_2) = \frac{1}{2} + \frac{1}{2} x_1 + \frac{1}{2} x_2 - \frac{1}{2} x_1 x_2$. Vậy $\sum_S \hat{f}(S)^3 = \frac{3}{8} - \frac{1}{8} = \frac{1}{4}$, và xác suất chấp nhận là $\frac{1}{2} + \frac{1}{8} = \frac{5}{8}$, như với $\mathrm{Maj}_3$. Các số nguyên $c_S = 4 \hat{f}(S)$ là $2, 2, 2, -2$. Công thức của @exr:tlrn-lean-two-bits cho $8A = 64 + 8 + 8 + 8 - 8 = 80$, nên $A = 10$ trong $16$ cặp qua phép thử. Theo @prop:tlrn-distance, $\operatorname{dist}(f, \chi_S) = \frac{1}{2}(1 - \hat{f}(S))$. Vậy $\chi_\emptyset$, $x_1$ và $x_2$ có khoảng cách $\frac{1}{4}$, và $x_1 x_2$ có khoảng cách $\frac{3}{4}$. Phép thử Go `TestBLRExamples` kiểm tra giá trị $\frac{5}{8}$.
:::

::: solution exr:tlrn-two-parities
$\chi_S \chi_T = \chi_{S \Delta T}$ với $S \Delta T \ne \emptyset$, nên $\mathbb{E}[\chi_S \chi_T] = 0$. Hai hàm bằng nhau tại những điểm mà tích bằng $1$, tức là tại một nửa số điểm. Với khẳng định thứ hai, giả sử $f$ là $\delta$-gần cả $\chi_S$ lẫn $\chi_T$ với $S \ne T$. Theo bất đẳng thức tam giác cho khoảng cách, $\frac{1}{2} = \operatorname{dist}(\chi_S, \chi_T) \le 2\delta$, nên $\delta \ge \frac{1}{4}$.
:::

::: solution exr:tlrn-acceptance-one
Mỗi cặp $(x, y)$ có xác suất $4^{-n} > 0$. Vậy $f(x) f(y) f(xy) = 1$ với mọi cặp. Nhân với $f(xy)$ và dùng $f(xy)^2 = 1$: khi đó $f(xy) = f(x) f(y)$. Theo @prop:wcub-homomorphisms, $f = \chi_S$ với một $S$ nào đó.

Bằng công thức: $\sum_S \hat{f}(S)^3 = 1$. Ngoài ra $\sum_S \hat{f}(S)^3 \le \max_S \lvert \hat{f}(S) \rvert \sum_S \hat{f}(S)^2 = \max_S \lvert \hat{f}(S) \rvert \le 1$. Vậy có một $\lvert \hat{f}(S) \rvert = 1$, và đẳng thức Parseval cho $f = \pm \chi_S$. Dấu là $+$, vì $-\chi_S$ có $\sum \hat{f}^3 = -1$.
:::

::: solution exr:tlrn-dictator-concentration
1. $x_i$ có toàn bộ trọng lượng Fourier của nó tại $\{i\}$. Vậy $W^{>d}[x_i] = 0$ với $d \ge 1$, và $W^{>0}[x_i] = 1 > \varepsilon$. Hàm này là $\varepsilon$-tập trung đến bậc $d$ khi và chỉ khi $d \ge 1$.
2. Theo cùng cách đó, hàm này là $\varepsilon$-tập trung đến bậc $d$ khi và chỉ khi $d \ge k$.
3. $\mathbf{I}[\chi_S] = k$, nên @prop:tlrn-influence cho bậc $k / \varepsilon$. Bậc này bằng $\frac{1}{\varepsilon}$ lần giá trị thật $k$, và nó lớn hơn $n$ khi $\varepsilon < k/n$.
:::

::: solution exr:tlrn-and-norm
$\mathrm{AND}_n = 1 - 2 \prod_i \frac{1 - x_i}{2} = 1 - 2^{1-n} \sum_S (-1)^{\lvert S \rvert} \chi_S$. Hệ số tại $\emptyset$ là $1 - 2^{1-n} \ge 0$, và mỗi hệ số trong $2^n - 1$ hệ số còn lại có giá trị tuyệt đối $2^{1-n}$. Vậy 1-chuẩn Fourier là $1 - 2^{1-n} + (2^n - 1) 2^{1-n} = 3 - 2^{2-n}$. Một cây quyết định hỏi lần lượt $x_1, x_2, \dots$ và dừng ở câu trả lời $1$ đầu tiên. Cây này có $n + 1$ lá, và $3 - 2^{2-n} < n + 1$ với $n \ge 1$. Vậy cận của @prop:tlrn-one-norm không chặt ở đây.
:::

::: solution exr:tlrn-always-rejected
Đó là các hàm $-\chi_S$, với mọi $S \subseteq [n]$. Các hàm này bị bác bỏ tại mọi cặp, như trong @chk:tlrn-opening. Ngược lại, theo @lem:tlrn-blr-acceptance, bị bác bỏ với xác suất $1$ có nghĩa là $\sum_S \hat{f}(S)^3 = -1$. Mà $\sum_S \hat{f}(S)^3 \ge -\max_S \lvert \hat{f}(S) \rvert \sum_S \hat{f}(S)^2 = -\max_S \lvert \hat{f}(S) \rvert$. Vậy có một $\lvert \hat{f}(S) \rvert = 1$, và $f = \pm \chi_S$. Dấu $+$ cho xác suất chấp nhận $1$, nên $f = -\chi_S$. Với $S = \emptyset$, đây là hằng số $-1$.
:::

::: solution exr:tlrn-random
1. Nếu $x = \mathbf{1}$, tích là $f(\mathbf{1}) f(y)^2 = f(\mathbf{1})$. Nếu $y = \mathbf{1}$, tích lại là $f(\mathbf{1})$, và nếu $x = y$, tích là $f(x)^2 f(\mathbf{1}) = f(\mathbf{1})$. Mỗi tích này có trung bình $0$. Trong trường hợp còn lại, ba điểm là phân biệt, và tích của ba dấu ngẫu nhiên cân đối độc lập có trung bình $0$. Vậy $\mathbb{E}[T] = 0$ và $\mathbb{E}[A] = \frac{1}{2}$.
2. $T^2 = 16^{-n} \sum_{x, y, x', y'} f(x) f(y) f(xy) f(x') f(y') f(x'y')$. Nhóm sáu thừa số theo điểm. Một điểm xuất hiện một số lẻ lần để lại một dấu ngẫu nhiên cân đối độc lập với phần còn lại, và trung bình bằng $0$. Trong trường hợp còn lại, tích bằng $1$.
3. Cho $R(x, y)$ là tập các điểm xuất hiện một số lẻ lần trong $x, y, xy$. Mọi điểm trong sáu điểm đều xuất hiện một số chẵn lần khi và chỉ khi $R(x, y) = R(x', y')$. Theo phần 1, $R(x, y) = \{\mathbf{1}\}$ với $3 \cdot 2^n - 2$ cặp có $x = \mathbf{1}$, hoặc $y = \mathbf{1} \ne x$, hoặc $x = y \ne \mathbf{1}$. Mỗi cặp trong $(2^n - 1)(2^n - 2)$ cặp còn lại cho một tập $\{a, b, ab\}$ gồm ba điểm phân biệt, và mỗi tập như vậy đến từ đúng $6$ cặp có thứ tự. Vậy $c_n = (3 \cdot 2^n - 2)^2 + 36 \cdot \frac{(2^n - 1)(2^n - 2)}{6}$. Khai triển ra, $c_n = 15 \cdot 4^n - 30 \cdot 2^n + 16 \le 15 \cdot 4^n$. Vì $\mathbb{E}[T] = 0$, $\operatorname{Var}(A) = \frac{1}{4} \mathbb{E}[T^2] \le \frac{15}{4} \cdot 4^{-n}$. Phép thử Go `TestRandomFunction` đếm $c_n$ với $n \le 5$ và tìm được $16, 136, 736, 3376, 14416$, đúng như công thức.
4. Theo bất đẳng thức Chebyshev, xác suất này nhiều nhất là $\frac{15}{4} \cdot 4^{-20} / 10^{-4} \approx 3.4 \cdot 10^{-8}$.
:::

::: solution exr:tlrn-repeat
Một hàm chẵn lẻ qua mọi lần chạy, nên bộ thử chấp nhận nó với xác suất $1$. Cho $f$ là $\varepsilon$-xa các hàm chẵn lẻ, tức là khoảng cách của nó tới chúng lớn hơn $\varepsilon$. Theo @thm:tlrn-blr, mỗi lần chạy bác bỏ với xác suất lớn hơn $\varepsilon$. Các lần chạy là độc lập, nên cả $k$ lần chạy đều chấp nhận với xác suất nhỏ hơn $(1 - \varepsilon)^k \le e^{-\varepsilon k} \le e^{-\ln 3} = \frac{1}{3}$. Ở đây ta đã dùng $1 - t \le e^{-t}$. Vậy $f$ bị bác bỏ với xác suất lớn hơn $\frac{2}{3}$.
:::

::: solution exr:tlrn-bent
1. Cả $4^k$ hệ số của $\mathrm{IP}_{2k}$ đều là $\pm 2^{-k}$, nên mọi hệ số đều có $\lvert \hat{f}(S) \rvert \ge \theta$, và $4^k = 1/\theta^2$.
2. Cho $\mathcal{L}$ là danh sách. Theo đẳng thức Parseval, $1 \ge \sum_{S \in \mathcal{L}} \hat{f}(S)^2 \ge \lvert \mathcal{L} \rvert \theta^2 = 1$. Vậy cả hai bất đẳng thức đều là đẳng thức: mỗi $S \in \mathcal{L}$ có $\hat{f}(S)^2 = \theta^2$, và các tập ngoài $\mathcal{L}$ không mang trọng lượng Fourier nào.
3. Theo phần 2, bốn hệ số là $\pm \frac{1}{2}$. Khi đó $4\hat{f}(\emptyset) = \sum_x f(x) = \pm 2$, nên $f$ có một hoặc ba giá trị $-1$. Ngược lại, $f = \pm(1 - 2 \cdot \mathbf{1}_{\{p\}})$ với một điểm $p$ có các hệ số $\pm \frac{1}{2}$. Vậy câu trả lời là $8$ hàm có một số lẻ giá trị $-1$.
:::

::: solution exr:tlrn-sign
1. Cho $f = x_1$, và cho $h = x_1$ tại những điểm có $x_1 = 1$ và $h = 0$ tại những điểm có $x_1 = -1$. Tại những điểm có $x_1 = -1$, $\operatorname{sgn} h = 1 \ne f$ và $(f - h)^2 = 1$. Tại các điểm khác, cả hai bằng $0$. Vậy cả hai vế bằng $\frac{1}{2}$.
2. Nếu $f(x) = 1$, thì $\Pr[H(x) = -1] = \frac{1 - h(x)}{2} = \frac{\lvert f(x) - h(x) \rvert}{2}$. Nếu $f(x) = -1$, thì $\Pr[H(x) = 1] = \frac{1 + h(x)}{2} = \frac{\lvert f(x) - h(x) \rvert}{2}$. Lấy trung bình theo $x$. Sau đó bất đẳng thức Cauchy-Schwarz cho $\mathbb{E}\lvert f - h \rvert \le \sqrt{\mathbb{E}[(f - h)^2]}$.
3. Viết $e = \mathbb{E}[(f - h)^2]$. Khi đó $\frac{1}{2} \sqrt{e} < e$ khi và chỉ khi $e > \frac{1}{4}$. Vậy các dấu ngẫu nhiên cho cận tốt hơn khi $e > \frac{1}{4}$, và dấu $\operatorname{sgn} h$ cho cận tốt hơn khi $e < \frac{1}{4}$.
:::

::: solution exr:tlrn-dnf-size
1. Một số hạng có $t > \log_2(s/\varepsilon)$ literal là “đúng” với xác suất $2^{-t} < \varepsilon / s$. Giá trị của $f$ và của $g$ chỉ khác nhau tại những điểm mà một số hạng bị bỏ là “đúng”. Có nhiều nhất $s$ số hạng bị bỏ, nên $\operatorname{dist}(f, g) \le s \cdot \frac{\varepsilon}{s} = \varepsilon$.
2. Với mỗi $S$, $\hat{f}(S) = \hat{g}(S) + \widehat{(f - g)}(S)$, và $(a + b)^2 \le 2a^2 + 2b^2$. Lấy tổng theo $\lvert S \rvert > d$ và dùng đẳng thức Parseval cho $f - g$. Vì $(f - g)^2$ bằng $4$ tại những điểm có $f \ne g$ và bằng $0$ tại các điểm khác, $W^{>d}[f] \le 2 W^{>d}[g] + 2 \mathbb{E}[(f - g)^2] = 2 W^{>d}[g] + 8 \operatorname{dist}(f, g)$.
3. Công thức của $g$ có độ rộng $w \le \log_2(s/\varepsilon)$. Theo @prop:tlrn-dnf-influence, $W^{>d}[g] \le \varepsilon$ với $d = 2 \log_2(s/\varepsilon) / \varepsilon \ge 2w/\varepsilon$. Nếu không còn số hạng nào, $g$ là hằng số và $W^{>d}[g] = 0$. Vậy $W^{>d}[f] \le 2\varepsilon + 8\varepsilon = 10\varepsilon$. Thay $\varepsilon$ bằng $\frac{\varepsilon}{10}$, ta có $f$ là $\varepsilon$-tập trung đến bậc $20 \log_2(10 s/\varepsilon)/\varepsilon$.
:::

::: solution exr:tlrn-majority-five
1. Mỗi hệ số của $\mathrm{Maj}_5$ tại một tập một phần tử là $\binom{4}{2} 2^{-4} = \frac{3}{8}$, nên $W^1[f] = 5 \cdot \frac{9}{64} = \frac{45}{64}$ và $W^{>1}[f] = \frac{19}{64} \approx 0.297$. Phần bậc 1 là $\frac{3}{8} \sum_{i \le 5} x_i$, và dấu của nó là đa số của năm phiếu.
2. Phép thử Go `TestMajorityFive` cho các ước lượng $0.383$, $0.411$, $0.362$, $0.362$ và $0.365$ tại $\{1\}, \dots, \{5\}$. Ước lượng lớn nhất tại $\{6\}, \dots, \{15\}$ có giá trị tuyệt đối $0.029$, và ước lượng tại $\emptyset$ là $-0.027$. Giả thuyết $\operatorname{sgn} g$ đúng tại cả $2^{15}$ điểm.
3. Định lý chỉ bảo đảm một khoảng cách nhỏ hơn $\frac{38}{64} \approx 0.59$. Nhưng tổng này là số lẻ, nên $\lvert \sum_{i \le 5} x_i \rvert \ge 1$, và phần bậc 1 của $f$ có giá trị tuyệt đối ít nhất là $\frac{3}{8}$ tại mỗi điểm. Chương trình tìm được $\sum_S \lvert a_S - \hat{f}(S) \rvert = 0.260$ trên $16$ tập. Vậy tại mỗi điểm, $g$ chênh lệch với phần bậc 1 ít hơn $\frac{3}{8}$, và hai hàm này có cùng dấu.
:::

::: solution exr:tlrn-halfspaces
1. Cho $y$ là bản sao có nhiễu của $x$. Nếu $f(x) \ne f(y)$, thì $h_j(x) \ne h_j(y)$ với một $j$ nào đó. Cận hợp cho khẳng định này.
2. Đặt $\delta = 2\varepsilon^2 / (27 k^2) \le \frac{1}{2}$. Theo @thm:nstb-peres, mỗi $h_j$ có $\operatorname{NS}_\delta[h_j] \le \sqrt{3\delta/2} = \varepsilon / (3k)$. Vậy $\operatorname{NS}_\delta[f] \le \frac{\varepsilon}{3}$. Theo @prop:tlrn-noise, $f$ là $2.3130 \cdot \frac{\varepsilon}{3}$-tập trung đến bậc $1/\delta = 27k^2/(2\varepsilon^2)$, và $2.3130 / 3 < 1$.
3. $k = 2$ và $\varepsilon = 0.1$ cho $\frac{27 \cdot 4}{0.02} = 5400$. Vậy thuật toán bậc thấp học các hàm như vậy trong thời gian $n^{O(k^2/\varepsilon^2)} \log(1/\eta)$.
:::

::: solution exr:tlrn-pairwise
1. Viết $f = \chi_S \cdot e$, trong đó $e(z) = -1$ với $z \in E$ và bằng $1$ trong trường hợp còn lại. Khi đó $f(x) f(y) f(xy) = \chi_S(x) \chi_S(y) \chi_S(xy) \, e(x) e(y) e(xy) = e(x) e(y) e(xy)$. Tích này bằng $-1$ khi và chỉ khi số điểm nằm trong $E$ trong ba điểm là số lẻ.
2. Với $x$ cố định, ánh xạ $y \mapsto xy$ là một song ánh của hình lập phương, nên $xy$ có phân phối đều và độc lập với $x$. Theo cùng cách đó, $xy$ độc lập với $y$, và $x$, $y$ độc lập do cách chọn.
3. Bất đẳng thức đúng trong bốn trường hợp: $0 \ge 0$, $1 \ge 1$, $0 \ge 2 - 2$ và $1 \ge 3 - 6$. Đặt $a = [x \in E]$, $b = [y \in E]$ và $c = [xy \in E]$ rồi lấy trung bình. Theo phần 2, $\mathbb{E}[ab] = \mathbb{E}[bc] = \mathbb{E}[ca] = \eta^2$. Vậy $\Pr[\text{bác bỏ}] \ge 3\eta - 6\eta^2$.
4. $3\eta - 6\eta^2 > \eta$ khi và chỉ khi $0 < \eta < \frac{1}{3}$. Trong khoảng này, $\eta \ge \operatorname{dist}(f, \{\chi_T\})$, nên cận mới tốt hơn @thm:tlrn-blr. Với $\mathrm{AND}_2$ và $S = \emptyset$, $\eta = \frac{1}{4}$, và cận $\frac{3}{8}$ bằng đúng xác suất bác bỏ. Phép thử Go `TestBLRSampled` thay đổi $\chi_{[10]}$ trên $20$ bit trên một tỉ lệ $\eta = 0.0501$ số điểm. Ở đó cận là $0.1352$, và xác suất bác bỏ chính xác là $0.1356$.
:::

::: solution exr:tlrn-constant
1. $\chi_{[k]}(y) \ne \chi_{[k]}(x)$ khi và chỉ khi số bit bị lật trong $k$ bit là số lẻ. Mỗi bit bị lật với xác suất $\delta$, một cách độc lập. Vậy $\Pr[\text{lẻ}] = \frac{1}{2}\big(1 - \mathbb{E}[\prod_i z_i]\big)$, trong đó $z_i = -1$ với xác suất $\delta$, và $\mathbb{E}[z_i] = 1 - 2\delta$.
2. Lấy $f = \chi_{[k]}$ và $\delta = \frac{1}{k}$. Khi đó $W^{\ge k}[f] = 1$, nên $1 \le \frac{C}{2}(1 - (1 - 2/k)^k)$. Mà $k \ln(1 - 2/k) \to -2$ khi $k \to \infty$, nên $(1 - 2/k)^k \to e^{-2}$, và $C \ge \frac{2}{1 - e^{-2}}$.
3. Với $\delta = 2/(2k - 1) \le \frac{1}{2}$, ta có $1/\delta = k - \frac{1}{2} < k$, nên $W^{>1/\delta}[f] = 1$. Như trong phần 2, $C \ge 2 / (1 - (1 - \frac{4}{2k - 1})^k)$, và $k \cdot \frac{4}{2k - 1} \to 2$ cho cùng giới hạn đó.
:::

::: solution exr:tlrn-one-way
1. Đặt $a_x = \Pr_r[P(g(x), r) = \chi_{S(x)}(r)] \in [0, 1]$ và $q = \Pr_x[x \text{ tốt}]$. Khi đó $\frac{1}{2} + \gamma \le \mathbb{E}[a_x] \le q + (1 - q)(\frac{1}{2} + \frac{\gamma}{2})$. Vậy $q (\frac{1}{2} - \frac{\gamma}{2}) \ge \frac{\gamma}{2}$, và $q \ge \frac{\gamma}{1 - \gamma} \ge \gamma$.
2. $\hat{F}(S(x)) = \mathbb{E}_r[F(r) \chi_{S(x)}(r)] = \Pr[F = \chi_{S(x)}] - \Pr[F \ne \chi_{S(x)}] = 2 a_x - 1 \ge \gamma$.
3. Mỗi câu hỏi $F(r)$ là một lần gọi $P(g(x), r)$. Chạy phép tìm kiếm của @thm:tlrn-goldreich-levin trên $F$ với $\theta = \gamma$ và xác suất thất bại $\eta$. Với mỗi $U$ trong danh sách, cho $x_U$ là điểm có $S(x_U) = U$, và đưa ra $x_U$ nếu $g(x_U) = g(x)$. Với $x$ tốt, theo phần 2 và định lý, $S(x)$ nằm trong danh sách với xác suất ít nhất là $1 - \eta$. Vậy xác suất thành công ít nhất là $\gamma(1 - \eta)$. Phép tìm kiếm gọi $P$ nhiều nhất $(16 n / \gamma^2) m$ lần, với $m = \lceil (32/\gamma^4) \ln(16 n / (\gamma^2 \eta)) \rceil$, và gọi $g$ nhiều nhất $4/\gamma^2$ lần.
4. Nếu một chương trình nhanh $P$ đoán được bit này với lợi thế $\gamma$, thì phần 3 sẽ tìm được nghịch ảnh qua $g$ với xác suất khoảng $\gamma$, trong thời gian đa thức theo $n$ và $1/\gamma$. Một ánh xạ một chiều $g$ không cho phép một chương trình tìm nghịch ảnh như vậy. Vậy mọi chương trình nhanh $P$ đều có lợi thế nhỏ. Khi đó bit này là khó đối với ánh xạ $(x, r) \mapsto (g(x), r)$, và ánh xạ này cũng là một chiều.
:::

::: solution exr:tlrn-amano
O'Donnell đưa ra chứng minh này dưới dạng một bài tập có các bước và cho biết chứng minh này là của Amano [@odonnell2014, Exercise 4.17].

Các cạnh nhạy có đúng một đầu trong $A$, như trong chứng minh của @prop:tlrn-dnf-influence. Vậy $\mathbf{I}[f] = 2 \cdot 2^{-n} \sum_{y \in A} \operatorname{piv}(y)$.

1. Một mệnh đề tuyển chỉ mất literal cuối cùng của nó ở bước của tọa độ của literal đó, khi nó là một mệnh đề tuyển một literal. Ở bước đó, thuật toán hoặc dừng, hoặc làm cho literal đó “đúng”. Vậy nếu không dừng, không mệnh đề tuyển nào trở thành rỗng. Ở cuối, mọi tọa độ đều đã được gán, nên mọi mệnh đề tuyển đều đã bị bỏ vì đã “đúng”.
2. Cố định $\pi$. Trước hết chạy thuật toán với $r = y$. Theo quy nạp trên các bước, các tọa độ đã gán bằng các tọa độ tương ứng của $y$. Thật vậy, một mệnh đề tuyển một literal ở bước $i$ đến từ một mệnh đề tuyển của $C$ mà các literal khác của nó là “sai” tại $y$. Vì $y \in A$, literal đó là “đúng” tại $y$. Vậy thuật toán không dừng, một giá trị bị ép là $y_i$, và một giá trị tự do là $r_i = y_i$. Bây giờ cho $r$ bất kỳ. Trạng thái trước một bước chỉ phụ thuộc vào các giá trị đã gán. Vậy lần chạy với $r$ trùng với lần chạy với $y$ chừng nào $r_i = y_i$ ở các bước tự do, và nó tách khỏi lần chạy đó ở bước tự do đầu tiên có $r_i \ne y_i$. Do đó $R(\pi, r) = y$ khi và chỉ khi $r$ bằng $y$ tại các tọa độ tự do của lần chạy với $y$. Điều này có xác suất $2^{-(\text{số tọa độ tự do})} = \prod_j 2^{F_j(\pi, y) - 1}$. Lấy trung bình theo $\pi$.
3. $2^n p(y) = \mathbb{E}_\pi[2^{\sum_j F_j(\pi, y)}]$, và $2^t \ge 2t$ với mọi số nguyên $t \ge 0$. Điều này đúng với $t = 0, 1, 2$, và $2^{t+1} = 2 \cdot 2^t \ge 4t \ge 2(t + 1)$ với $t \ge 1$.
4. Có một mệnh đề tuyển $K$ là “sai” tại $y^{\oplus j}$. Nó “đúng” tại $y$, nên literal “đúng” duy nhất của nó tại $y$ nằm trên tọa độ $j$. Giả sử trong $\pi$, $j$ đứng sau các tọa độ khác của $K$. Trong lần chạy với $y$, các literal kia bị gán “sai” trước, và $K$ không bị bỏ. Vậy ở bước $j$, mệnh đề tuyển $K$ chỉ còn literal trên $j$, và $j$ bị ép. $K$ có nhiều nhất $w$ tọa độ, nên thứ tự này có xác suất ít nhất là $1/w$.
5. Các kết quả $y$ khác nhau ứng với các biến cố rời nhau, nên $\sum_{y \in A} p(y) \le 1$. Theo phần 3 và phần 4, $1 \ge 2^{1-n} \sum_{y \in A} \operatorname{piv}(y) / w$. Vậy $\mathbf{I}[f] = 2^{1-n} \sum_{y \in A} \operatorname{piv}(y) \le w$. Hàm chẵn lẻ $\chi_{[w]}$ đạt cận này: nó có một DNF độ rộng $w$ với một số hạng cho mỗi điểm mà tại đó nó bằng $-1$, và tổng độ ảnh hưởng của nó là $w$. Phép thử Go `TestCNF` kiểm tra cận này trên $3000$ công thức CNF ngẫu nhiên trên nhiều nhất $7$ bit.
:::

::: solution exr:tlrn-lean-two-bits
Có $16$ cách chọn $(a, b, c, d)$. Với mỗi cách chọn, cả hai vế là các tổng trên các kiểu hữu hạn gồm các giá trị Boole, và đẳng thức của các số nguyên là quyết định được. Vậy `decide` tính được cả hai vế. Phép thử Go `TestLeanTwoBits` kiểm tra cùng đẳng thức này cho $16$ hàm.

```lean
import Mathlib.Tactic

def sgnB (b : Bool) : ℤ := if b then -1 else 1

def tab (a b c d : Bool) : Bool × Bool → Bool
  | (false, false) => a
  | (false, true) => b
  | (true, false) => c
  | (true, true) => d

def mulPt (x y : Bool × Bool) : Bool × Bool := (xor x.1 y.1, xor x.2 y.2)

def coef (f : Bool × Bool → Bool) (S : Bool × Bool) : ℤ :=
  ∑ x : Bool × Bool, sgnB (f x) * sgnB (S.1 && x.1) * sgnB (S.2 && x.2)

def acc (f : Bool × Bool → Bool) : ℕ :=
  (Finset.univ.filter (fun p : (Bool × Bool) × (Bool × Bool) =>
    sgnB (f p.1) * sgnB (f p.2) * sgnB (f (mulPt p.1 p.2)) = 1)).card

example : ∀ a b c d : Bool,
    8 * (acc (tab a b c d) : ℤ) = 64 + ∑ S : Bool × Bool, coef (tab a b c d) S ^ 3 := by
  decide
```
:::
