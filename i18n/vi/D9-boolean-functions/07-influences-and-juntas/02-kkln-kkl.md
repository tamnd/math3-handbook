---
title: "Định lý Kahn-Kalai-Linial"
source: content/D9-boolean-functions/07-influences-and-juntas/02-kkln-kkl.md
source_hash: "c34d6031"
translator: agent
reviewed_by: ""
---

Trong mục này, $f$ là hàm Boole, với các giá trị trong $\{-1, 1\}$. Ta chứng minh rằng một tọa độ nào đó của $f$ có độ ảnh hưởng ít nhất cỡ $\operatorname{Var}(f) \ln n / n$. Chứng minh có ba phần. Một bổ đề chỉ ra rằng đạo hàm $D_i f$ có ít trọng lượng Fourier ở các bậc thấp khi $\operatorname{Inf}_i[f]$ nhỏ. Lấy tổng bổ đề này theo $i$, ta được một cận dưới cho $\operatorname{MaxInf}[f]$ theo $\mathbf{I}[f]$. Sau đó, so sánh với độ ảnh hưởng trung bình $\mathbf{I}[f]/n$ cho ta định lý.

## Một đạo hàm thường bằng không

Theo @def:infl-derivative, với một hàm Boole $f$, giá trị $D_i f(x) = \frac{1}{2}(f(x^{i \to 1}) - f(x^{i \to -1}))$ bằng $0$, $1$ hoặc $-1$. Nó khác $0$ khi và chỉ khi $i$ là một tọa độ then chốt đối với $f$ tại $x$. Vậy $D_i f$ bằng $0$ bên ngoài một tập có xác suất $\operatorname{Inf}_i[f]$, và $(D_i f)^2$ là hàm chỉ thị của tập này. @fig:kkln-derivative cho thấy hai ví dụ trên $9$ bit.

::: figure fig:kkln-derivative {fig=d9-kkln-derivative width=0.85}
Các giá trị của $D_1 f$ với $f = \mathrm{Maj}_9$ (bên trái) và với $f = \mathrm{Tribes}_{3, 3}$ (bên phải), tại $256$ cách chọn $x_2, \dots, x_9$. Mỗi ô vuông nhỏ là một cách chọn; ô tô đặc có $D_1 f = 1$, và ô trống có $D_1 f = 0$. Cả hai hàm đều là hàm tăng, nên giá trị $-1$ không xuất hiện. Có $70$ và $49$ ô tô đặc trong $256$ ô, nên $\operatorname{Inf}_1[\mathrm{Maj}_9] = 70/256$ và $\operatorname{Inf}_1[\mathrm{Tribes}_{3, 3}] = 49/256$.
:::

Chương 6 đã chỉ ra rằng các tập nhỏ nở ra dưới nhiễu (@prop:hypc-small-set). Theo ngôn ngữ của các hệ số, một hàm bằng $0$ bên ngoài một tập nhỏ mất phần lớn trọng lượng của nó dưới toán tử nhiễu $T_\rho$. Vì $T_\rho$ nhân hệ số tại $S$ với $\rho^{|S|}$ (@prop:nstb-noise-operator), phần lớn trọng lượng của một hàm như vậy phải nằm ở các bậc cao. Bổ đề sau phát biểu chính xác điều này cho $D_i f$.

::: lemma lem:kkln-derivative (Các bậc thấp của một đạo hàm) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ và $i \in [n]$. Khi đó

$$ \sum_{S \ni i} 3^{1 - |S|} \, \hat{f}(S)^2 \le \operatorname{Inf}_i[f]^{3/2} . $$ {#eq:kkln-derivative}

Do đó với mỗi $k \ge 1$, $\sum_{S \ni i, \, |S| \le k} \hat{f}(S)^2 \le 3^{k-1} \operatorname{Inf}_i[f]^{3/2}$.
:::

::: proof
Đặt $g = D_i f$ và $\rho = 1/\sqrt{3}$. Theo @eq:infl-derivative, $g = \sum_{S \ni i} \hat{f}(S) \, \chi_{S \setminus \{i\}}$, và các tập $S \setminus \{i\}$ đôi một khác nhau. Theo @eq:nstb-noise-operator, $T_\rho g = \sum_{S \ni i} \rho^{|S| - 1} \hat{f}(S) \, \chi_{S \setminus \{i\}}$. Đẳng thức Parseval (@thm:wcub-parseval) cho

$$ \lVert T_\rho g \rVert_2^2 = \sum_{S \ni i} 3^{1 - |S|} \, \hat{f}(S)^2 . $$

Vì $\rho = 1/\sqrt{3}$, phần 2 của @thm:hypc-two-four áp dụng được, và cho $\lVert T_\rho g \rVert_2 \le \lVert g \rVert_{4/3}$. Các giá trị của $g$ là $-1$, $0$ và $1$, nên $|g(x)|^{4/3} = g(x)^2$ tại mỗi điểm. Khi đó $\mathbb{E}|g|^{4/3} = \mathbb{E}[g^2] = \operatorname{Inf}_i[f]$ theo @def:infl-derivative, và $\lVert g \rVert_{4/3}^2 = \operatorname{Inf}_i[f]^{3/2}$. Đây là @eq:kkln-derivative. Với khẳng định thứ hai, mỗi $S$ với $|S| \le k$ có $3^{1 - |S|} \ge 3^{1 - k}$.
:::

Bổ đề cần các giá trị $-1$, $0$, $1$ của $D_i f$. Với hàm thực $f = \varepsilon x_1$, trong đó $0 < \varepsilon < 1$, vế trái của @eq:kkln-derivative là $\varepsilon^2$ và vế phải là $\varepsilon^3$. Chứng minh cũng cần chính $D_i f$ chứ không phải toán tử Laplace $L_i f = x_i D_i f$. Cùng các bước đó với $L_i f$ cho trọng số $3^{-|S|}$ thay cho $3^{1 - |S|}$, nên cận yếu hơn một thừa số $3$. Cả hai hàm đều có trung bình bình phương là $\operatorname{Inf}_i[f]$, nhưng $D_i f$ có bậc nhỏ hơn một đơn vị.

Ý nghĩa của bổ đề là như sau. Nếu $\operatorname{Inf}_i[f] = \delta$, thì trọng lượng của các tập $S \ni i$ với $|S| \le k$ không vượt quá $3^{k-1} \sqrt{\delta}$ lần $\delta$, tổng trọng lượng của các tập $S \ni i$. Với $\delta$ nhỏ và $k$ nhỏ, đây là một phần nhỏ của tổng. @fig:kkln-weights cho thấy các trọng lượng của bổ đề cho một tọa độ của hàm bộ lạc.

::: figure fig:kkln-weights {fig=d9-kkln-weights width=0.85}
Các cột nhạt cho thấy trọng lượng $\sum_{S \ni 1, \, |S| = k} \hat{f}(S)^2$ ở mỗi bậc $k$ với $f = \mathrm{Tribes}_{3, 5}$ trên $15$ bit. Các cột đậm cho thấy trọng lượng này nhân với $3^{1 - k}$, tức là trọng lượng của $T_\rho D_1 f$ ở bậc $k - 1$ với $\rho = 1/\sqrt{3}$. Tổng các cột nhạt là $\operatorname{Inf}_1[f] \approx 0.1465$. Tổng các cột đậm là $0.0426$, nhỏ hơn cận $\operatorname{Inf}_1[f]^{3/2} \approx 0.0561$ của @lem:kkln-derivative.
:::

## Một cận dưới từ tổng độ ảnh hưởng

Ta lấy tổng bổ đề theo mọi tọa độ. Điều này cho một cận dưới của độ ảnh hưởng lớn nhất theo $\mathbf{I}[f]$. Nhắc lại rằng $\operatorname{Var}(f) = 0$ khi và chỉ khi $f$ là hằng, vì độ đo đều gán cho mỗi điểm một trọng số dương.

::: proposition prop:kkln-edge (Các độ ảnh hưởng và tổng độ ảnh hưởng) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ không phải hằng, và đặt $I' = \mathbf{I}[f] / \operatorname{Var}(f)$. Khi đó $I' \ge 1$, và

$$ \operatorname{MaxInf}[f] \ge \frac{9}{I'^2} \, 9^{-I'} . $$ {#eq:kkln-edge}
:::

::: proof
Vì $f$ không phải hằng, $\operatorname{Var}(f) > 0$, và $I' \ge 1$ theo bất đẳng thức Poincaré (@thm:infl-poincare). Đặt $M = \operatorname{MaxInf}[f]$. Lấy tổng @eq:kkln-derivative theo $i \in [n]$. Một tập $S$ chứa $|S|$ tọa độ, nên số hạng của nó xuất hiện $|S|$ lần:

$$ \sum_{S \ne \emptyset} |S| \, 3^{1 - |S|} \, \hat{f}(S)^2 \le \sum_{i=1}^n \operatorname{Inf}_i[f]^{3/2} \le M^{1/2} \sum_{i=1}^n \operatorname{Inf}_i[f] = M^{1/2} \, \mathbf{I}[f] . $$

Ở vế trái, $|S| \ge 1$. Theo @prop:wcub-mean-variance, các số $p_S = \hat{f}(S)^2 / \operatorname{Var}(f)$ với $S \ne \emptyset$ là phân phối của một tập ngẫu nhiên khác rỗng $\boldsymbol{S}$. Theo @prop:infl-fourier, $\mathbb{E}|\boldsymbol{S}| = \mathbf{I}[f] / \operatorname{Var}(f) = I'$, vì tập rỗng góp $0$ vào $\mathbf{I}[f]$. Hàm $t \mapsto 3^{-t}$ là hàm lồi, nên bất đẳng thức Jensen (@thm:jensen) cho $\mathbb{E}[3^{-|\boldsymbol{S}|}] \ge 3^{-I'}$. Do đó

$$ \sum_{S \ne \emptyset} |S| \, 3^{1 - |S|} \, \hat{f}(S)^2 \ge 3 \operatorname{Var}(f) \, \mathbb{E}\big[3^{-|\boldsymbol{S}|}\big] \ge 3 \operatorname{Var}(f) \, 3^{-I'} . $$

Hai cận cho $3 \operatorname{Var}(f) \, 3^{-I'} \le M^{1/2} \, \mathbf{I}[f]$, tức là $M^{1/2} \ge 3 \cdot 3^{-I'} / I'$. Bình phương hai vế.
:::

Cận này đạt dấu bằng với hàm độc tài $f = x_1$. Ở đó $I' = 1$, và @eq:kkln-edge cho $\operatorname{MaxInf}[f] \ge 9 \cdot 9^{-1} = 1$. Với $I'$ lớn hơn, cận giảm nhanh. Bảng sau cho giá trị của cận với hàm đa số của $9$ bit và với ba hàm bộ lạc, trong đó $s = s_w$. Các số lấy từ `examples/D9/kkl`.

| $f$ | $n$ | $\operatorname{MaxInf}[f]$ | $\operatorname{Var}(f)$ | $I'$ | cận @eq:kkln-edge |
| --- | --- | --- | --- | --- | --- |
| $x_1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\mathrm{Maj}_9$ | $9$ | $0.2734$ | $1$ | $2.4609$ | $0.00666$ |
| $\mathrm{Tribes}_{3, 5}$ | $15$ | $0.1465$ | $0.9993$ | $2.1996$ | $0.0148$ |
| $\mathrm{Tribes}_{4, 10}$ | $40$ | $0.0699$ | $0.9976$ | $2.8038$ | $0.00242$ |
| $\mathrm{Tribes}_{5, 21}$ | $105$ | $0.0331$ | $0.9993$ | $3.4803$ | $0.000355$ |

Với những hàm của ít bit này, cận nằm rất xa dưới giá trị thật. Sức mạnh của nó là nó không phụ thuộc vào $n$. Nếu $\mathbf{I}[f] \le K$ và $f$ cân bằng, thì một tọa độ nào đó có độ ảnh hưởng ít nhất là $9 K^{-2} 9^{-K}$, kể cả khi $n$ bằng một triệu. Bất đẳng thức đẳng chu theo cạnh của Chương 2 (@thm:infl-edge-isoperimetry) chặn dưới $\mathbf{I}[f]$ theo độ đo của một tập. @prop:kkln-edge chặn dưới nó theo độ ảnh hưởng lớn nhất: nếu mọi độ ảnh hưởng đều không vượt quá $\delta$, thì $9^{I'} I'^2 \ge 9 / \delta$.

## Định lý

Chứng minh của định lý so sánh hai cận dưới của $\operatorname{MaxInf}[f]$: độ ảnh hưởng trung bình $\mathbf{I}[f]/n$, và cận của @prop:kkln-edge. Cận thứ nhất tốt khi $\mathbf{I}[f]$ lớn, và cận thứ hai tốt khi tổng độ ảnh hưởng nhỏ.

::: theorem thm:kkln-kkl (Kahn, Kalai và Linial) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$. Khi đó có một tọa độ $i$ với

$$ \operatorname{Inf}_i[f] \ge \frac{\operatorname{Var}(f) \, \ln n}{n \ln 81} . $$ {#eq:kkln-kkl}
:::

Đây là **định lý Kahn-Kalai-Linial** [@kahnkalailinial1988]. Hằng số là $1/\ln 81 \approx 0.2276$.

Kế hoạch chứng minh có bốn bước.

1. Đặt $a = 1/\ln 81$ và $I' = \mathbf{I}[f]/\operatorname{Var}(f)$.
2. Nếu $I' \ge a \ln n$, độ ảnh hưởng trung bình đủ lớn.
3. Nếu $I' < a \ln n$, thì $n > 81$, và @prop:kkln-edge cho một độ ảnh hưởng ít nhất là $9/(a^2 (\ln n)^2 \sqrt{n})$.
4. Bất đẳng thức $9 \sqrt{n} \ge a^3 (\ln n)^3$ chỉ ra rằng số này ít nhất là $a \ln n/n$.

::: proof
Nếu $f$ là hằng, thì $\operatorname{Var}(f) = 0$ và @eq:kkln-kkl chỉ nói $\operatorname{Inf}_i[f] \ge 0$. Cho $f$ không phải hằng, khi đó $\operatorname{Var}(f) > 0$ và $I' \ge 1$ theo @prop:kkln-edge. Đặt $a = 1/\ln 81$ và $M = \operatorname{MaxInf}[f]$.

Trường hợp 1: $I' \ge a \ln n$. Độ ảnh hưởng lớn nhất ít nhất bằng trung bình, nên $M \ge \mathbf{I}[f]/n = I' \operatorname{Var}(f)/n \ge a \operatorname{Var}(f) \ln n / n$.

Trường hợp 2: $I' < a \ln n$. Vì $I' \ge 1$, ta có $\ln n > 1/a = \ln 81$, nên $n > 81$. Hàm $t \mapsto 9 \, t^{-2} \, 9^{-t}$ giảm trên $t > 0$. Vậy @prop:kkln-edge cho $M \ge 9 \, (a \ln n)^{-2} \, 9^{-a \ln n}$. Ở đây $a \ln 9 = \ln 9 / \ln 81 = \frac{1}{2}$, nên $9^{-a \ln n} = e^{-(\ln n)/2} = n^{-1/2}$, và

$$ M \ge \frac{9}{a^2 (\ln n)^2 \sqrt{n}} . $$

Vì $\operatorname{Var}(f) \le 1$, chỉ cần chỉ ra rằng số này ít nhất là $a \ln n / n$, tức là $9 \sqrt{n} \ge a^3 (\ln n)^3$. Đặt $L = \ln n$. Hàm $L^3 e^{-L/2}$ có đạo hàm $(3 L^2 - \frac{1}{2} L^3) e^{-L/2}$, nên trên $L > 0$ giá trị lớn nhất của nó đạt tại $L = 6$, và giá trị này là $216 e^{-3} \approx 10.754$. Với $a^3 \approx 0.011784$, ta được $a^3 L^3 / \sqrt{n} = a^3 L^3 e^{-L/2} \le 0.127 < 9$.
:::

Chứng minh còn dư chỗ trong trường hợp 2. Ở đó chỉ cần $9^{a \ln n} = n^{a \ln 9}$ không vượt quá $n / (a \ln n)^3$ nhân với một hằng số. Nếu $a \ln 9 < 1$, điều này đúng với mọi $n$ đủ lớn. Vậy với $n$ lớn, chứng minh cho mỗi hằng số nhỏ hơn $1 / \ln 9 \approx 0.455$ thay cho $1/\ln 81$. Một chứng minh tinh tế hơn cho nhiều hơn. Theo [@odonnell2014, Exercise 9.30 (c)], mỗi hàm Boole $f$ có $\operatorname{MaxInf}[f] \ge \frac{1}{2} \operatorname{Var}(f) \ln n / n \cdot (1 - o(1))$ khi $n \to \infty$. Phần ghi chú của chương đó nói rằng hằng số $\frac{1}{2}$ này là hằng số tốt nhất đã biết, và nó xuất hiện lần đầu trong bài báo của Falik và Samorodnitsky [@faliksamorodnitsky2007].

Không thể cải thiện cỡ $\ln n / n$. Theo các phần 2 và 4 của @prop:infl-tribes, các hàm bộ lạc với $s = s_w$ có $\operatorname{Var}(f) \to 1$ và $\operatorname{Inf}_i[f] = \frac{\ln n}{n} (1 + o(1))$ khi $w \to \infty$. Vậy không có cận $c \operatorname{Var}(f) \ln n / n$ nào với $c > 1$ đúng với mọi $n$. Do đó với $n$ lớn, hằng số tốt nhất nằm giữa $\frac{1}{2}$ và $1$. Với $n$ nhỏ, định lý này yếu. Với $n < 81$, thừa số $\ln n / \ln 81$ nhỏ hơn $1$, và cận Poincaré $\operatorname{Var}(f)/n$ tốt hơn. Với $n = 7090$ và một hàm cân bằng $f$, @eq:kkln-kkl cho $0.000285$, gấp đôi cận Poincaré $1/n$.

## Các hàm bắc cầu

Trong một số hàm, mọi tọa độ đóng vai trò như nhau. Cho $\pi$ là một hoán vị của $[n]$, và viết $x \circ \pi$ cho điểm có các tọa độ $(x \circ \pi)_k = x_{\pi(k)}$. Một hàm $f$ trên $\{-1, 1\}^n$ là một **hàm bắc cầu** nếu với mọi $i, j \in [n]$ có một hoán vị $\pi$ với $\pi(j) = i$ và $f(x \circ \pi) = f(x)$ với mọi $x$. Nhóm các hoán vị tác động lên các tọa độ, và mỗi hoán vị $\pi$ như vậy giữ nguyên $f$.

Mọi độ ảnh hưởng của một hàm bắc cầu $f$ đều bằng nhau. Cho $\pi$ như ở trên và $y = x \circ \pi$. Điểm $x^{\oplus i} \circ \pi$ là $y$ với tọa độ $\pi^{-1}(i) = j$ đã đổi, nên $f(x^{\oplus i}) = f(x^{\oplus i} \circ \pi) = f(y^{\oplus j})$. Nếu $x$ có phân phối đều thì $y$ có phân phối đều, nên $\operatorname{Inf}_i[f] = \Pr[f(y) \ne f(y^{\oplus j})] = \operatorname{Inf}_j[f]$.

::: corollary cor:kkln-transitive (Các hàm bắc cầu) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ là hàm bắc cầu. Khi đó mỗi tọa độ có $\operatorname{Inf}_i[f] \ge \operatorname{Var}(f) \ln n / (n \ln 81)$, và

$$ \mathbf{I}[f] \ge \frac{\operatorname{Var}(f) \, \ln n}{\ln 81} . $$
:::

::: proof
Mọi độ ảnh hưởng đều bằng nhau, nên mỗi độ ảnh hưởng bằng $\operatorname{MaxInf}[f]$, và @thm:kkln-kkl cho khẳng định thứ nhất. Khi đó $\mathbf{I}[f] = n \operatorname{MaxInf}[f]$.
:::

Các ví dụ chính là các tính chất của đồ thị. Cho $n = \binom{N}{2}$ bit là các cặp đỉnh của $[N]$, với $x_e = -1$ khi cạnh $e$ nằm trong đồ thị. Một tính chất của đồ thị đóng với phép đẳng cấu, như trong @def:gnp-monotone, cho một hàm Boole $f$, với $f = -1$ trên các đồ thị có tính chất đó. Với hai cạnh $\{a, b\}$ và $\{c, d\}$, một hoán vị $\sigma$ của các đỉnh với $\sigma(c) = a$ và $\sigma(d) = b$ ánh xạ $\{c, d\}$ thành $\{a, b\}$, và nó ánh xạ mỗi đồ thị thành một đồ thị đẳng cấu với nó. Vậy $f$ là hàm bắc cầu, và tổng độ ảnh hưởng của nó ít nhất là $\operatorname{Var}(f) \ln n / \ln 81$. Chương 8 chứng minh một dạng của cận này cho các bit lệch, và rút ra từ đó các ngưỡng sắc của các tính chất của đồ thị.

Lấy tính chất “không có đỉnh nào cô lập” với $N = 6$, nên $n = 15$. Trong $2^{15} = 32768$ đồ thị, có $27449$ đồ thị không có đỉnh cô lập. Một chương trình tìm được $\operatorname{Inf}_e[f] = 1577/16384 \approx 0.0963$ với mỗi cạnh $e$, $\operatorname{Var}(f) \approx 0.5439$ và $\mathbf{I}[f] \approx 1.4438$. Hệ quả cho $\mathbf{I}[f] \ge 0.5439 \cdot \ln 15 / \ln 81 \approx 0.3352$. Ở đây $n < 81$, và cận Poincaré $\mathbf{I}[f] \ge \operatorname{Var}(f)$ tốt hơn. Với $N = 1000$ có $n = 499500$ bit, và thừa số $\ln n / \ln 81 \approx 2.99$ lớn hơn $1$.

::: check chk:kkln-kkl

1. @prop:kkln-edge cho gì với hàm chẵn lẻ $x_1 x_2$, và độ ảnh hưởng lớn nhất thật sự là bao nhiêu?
2. Trong chứng minh của @thm:kkln-kkl, điều kiện $n > 81$ đến từ đâu?
3. Tại sao @lem:kkln-derivative không đúng với hàm $\frac{1}{2} x_1$?
4. Một hàm bắc cầu cân bằng $f$ có $n = 10^6$ bit. @cor:kkln-transitive cho cận dưới nào của $\mathbf{I}[f]$?
:::
