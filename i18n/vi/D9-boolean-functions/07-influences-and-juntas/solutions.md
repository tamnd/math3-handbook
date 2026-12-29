---
title: "Lời giải"
source: content/D9-boolean-functions/07-influences-and-juntas/solutions.md
source_hash: "512a5592"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kkln-opening

1. Độ ảnh hưởng xấp xỉ $0.000978$. Chia cho $1/n = 0.000141$, ta được khoảng $6.9$. Chia cho $\ln n / n \approx 0.00125$, ta được khoảng $0.78$.
2. Bit $5$ làm thay đổi $f$ đúng khi các bit $4, 6, 7, \dots, n$ đều bằng $-1$. Đó là $n - 4$ bit, nên xác suất là $2^{4 - n}$. Bản thân bit $5$ không bị cố định, vì cả hai giá trị của nó đều xuất hiện trong cặp $x$, $x^{\oplus 5}$.
3. Một quy tắc công bằng có $\operatorname{Var}(f) = 1$. Bất đẳng thức Poincaré cho $\operatorname{MaxInf}[f] \ge 1/100 = 0.01$. Cận kia cho $\ln 100 / (100 \ln 81) \approx 0.0104795$. Cận này lớn hơn một chút, vì $\ln 100 > \ln 81$.
:::

::: answer chk:kkln-kkl

1. Với $x_1 x_2$, $\operatorname{Var}(f) = 1$ và $\mathbf{I}[f] = 2$, nên $I' = 2$ và cận là $\frac{9}{4} \cdot 9^{-2} = \frac{1}{36} \approx 0.0278$. Độ ảnh hưởng lớn nhất thật sự là $1$.
2. Từ trường hợp 2. Ở đó $1 \le I' < a \ln n$ với $a = 1/\ln 81$, nên $\ln n > \ln 81$. Với $n \le 81$, chỉ trường hợp 1 có thể xảy ra.
3. Ở đây $D_1 f = \frac{1}{2}$ tại mỗi điểm, nên $\operatorname{Inf}_1[f] = \frac{1}{4}$. Vế trái của @eq:kkln-derivative là $\hat{f}(\{1\})^2 = \frac{1}{4}$, và vế phải là $(\frac{1}{4})^{3/2} = \frac{1}{8}$. Chứng minh không đúng ở bước $|g|^{4/3} = g^2$, vì $g$ nhận giá trị $\frac{1}{2}$.
4. Với $\operatorname{Var}(f) = 1$, $\mathbf{I}[f] \ge \ln(10^6)/\ln 81 \approx 3.1439$.
:::

::: answer chk:kkln-talagrand

1. Ở đây $\hat{f}(\{1\}) = \hat{f}(\{2\}) = 1$, nên $\operatorname{Var}(f) = 2$. Mỗi $D_i f$ là hằng số $1$, nên $\lVert D_i f \rVert_2 = \lVert D_i f \rVert_1 = 1$ và lôgarit bằng $0$. Vế phải là $2 + 2 = 4$. Với mỗi tọa độ, khẳng định chính xác hơn là $1 \le 2$.
2. Tại $\rho = 0$ ta có $p = 1$ và $\theta = 1$, và tại $\rho = 1$ ta có $p = 2$ và $\theta = 0$. Trong cả hai trường hợp, một trong các số mũ của bất đẳng thức Hölder không hữu hạn. Hàm dưới dấu tích phân bị chặn trên $[0, 1]$, nên hai điểm không làm thay đổi tích phân.
3. Vế phải là $n \cdot 4 \delta / \ln(e^2/\delta) = 4 \mathbf{I}[f] / \ln(e^2/\delta)$. Vậy $\mathbf{I}[f] \ge \frac{1}{4} \operatorname{Var}(f) \ln(e^2/\delta)$, và số này lớn khi $\delta$ nhỏ.
:::

::: answer chk:kkln-noise

1. Với $f = x_1$, $W^{[1, 1]}[f] = 1$ và $\operatorname{Inf}_1[f] = 1$. Với $k = 1$, thừa số $\rho^{2 - 2k}$ bằng $1$, và vế phải là $1^{2/(1 + \rho^2)} = 1$. Vậy dòng thứ nhất là một đẳng thức với mỗi $\rho$.
2. Cận của chứng minh là $u^{1 - k} n_m^{(u - a)/(1 + u)}$, và nó dần tới $0$ chỉ khi $n_m \to \infty$. Không có điều kiện này thì khẳng định sai: dãy hằng $f_m = x_1$ trên $n_m = 1$ bit có $\sum_i \operatorname{Inf}_i^2 = 1 = n_m^{-a}$ với mỗi $a$, và dãy này không nhạy với nhiễu.
3. Không. Mỗi $\mathrm{Maj}_n$ là hàm tăng, và cả $n$ độ ảnh hưởng của nó bằng nhau, nên $\sum_i \operatorname{Inf}_i^2 = \mathbf{I}[\mathrm{Maj}_n]^2/n$. Theo phần 3 của @thm:infl-majority, $\mathbf{I}[\mathrm{Maj}_n]^2 / (2n/\pi) \to 1$, nên tổng này dần tới $2/\pi$ chứ không dần tới $0$. Phần 2 của @prop:kkln-noise áp dụng được.
:::

::: answer chk:kkln-juntas

1. Không. Một $2$-junta có một tọa độ với độ ảnh hưởng $0$, còn cả ba độ ảnh hưởng của $\mathrm{Maj}_3$ đều bằng $\frac{1}{2}$. Với $J = \{1\}$, $h = \frac{1}{2} x_1$ và $g = x_1$. Hàm này khác $f$ khi $x_2 = x_3 = -x_1$, nên khoảng cách là $\frac{1}{4}$. Theo tính đối xứng, mỗi $x_i$ cho $\frac{1}{4}$, và mỗi hằng số cho $\frac{1}{2}$.
2. Cố định các tọa độ trong $J$. Khi đó $g'$ là một hằng số, và trung bình của $f g'$ theo các tọa độ trong $\bar{J}$ bằng $g'$ nhân với trung bình của $f$, tức là $g' h$. Sau đó lấy trung bình theo $J$, theo @prop:wcub-averaging.
3. Với $J = \emptyset$, $h$ là hằng số $\mathbb{E}[f]$, $g$ là hằng số $\operatorname{sgn} \mathbb{E}[f]$, và khoảng cách là $\frac{1}{2} - \frac{1}{2} |\mathbb{E}[f]|$. Ở đây $W = \operatorname{Var}(f) = 1 - \mathbb{E}[f]^2$, nên $\frac{1}{2}(1 - \sqrt{1 - W}) = \frac{1}{2}(1 - |\mathbb{E}[f]|)$. Bất đẳng thức ở giữa của @eq:kkln-best-junta là một đẳng thức.
:::

::: answer chk:kkln-friedgut

1. Một tập như vậy xuất hiện trong các tổng của cả hai tọa độ bên ngoài $J$. Nó được đếm hai lần, và điều đó chỉ làm cho cận trên lớn hơn. Mỗi tập $S \not\subseteq J$ xuất hiện ít nhất một lần, và chứng minh chỉ cần điều đó.
2. Ở đây $I/\varepsilon = 2$, nên $k = 1$, $\tau = \frac{1}{4} \cdot 9^0 / 1 = \frac{1}{4}$ và $|J| \le 1 \cdot 9^0 / \frac{1}{4} = 4$. Vậy $f$ là $\frac{1}{2}$-gần một hàm của không quá $4$ bit.
3. Bước 1 và Bước 2 chặn trọng lượng bên ngoài $J$ bởi $2 \varepsilon$. Cận trên của @eq:kkln-best-junta biến một trọng lượng $W$ thành một khoảng cách không quá $\frac{1}{2} W$, nên khoảng cách không quá $\varepsilon$. Một cận $\operatorname{dist} \le W$ chỉ cho $2 \varepsilon$.
:::

::: answer chk:kkln-sharp

1. Hàm này bỏ đi các bit $13$, $14$ và $15$, tức là bộ lạc cuối cùng. Nó sai khi bộ lạc này có tất cả các bit bằng $-1$ và không có bộ lạc nào khác như vậy, với xác suất $\frac{1}{8} (\frac{7}{8})^4 = 2401/32768$. Nếu nó cũng thấy $x_{13}$, hoặc $x_{13}$ và $x_{14}$, thì trong trường hợp xấu nhất nó biết rằng các bit đã thấy của bộ lạc này bằng $-1$. Nếu cả $x_{13}$ và $x_{14}$ đều bằng $-1$, thì giá trị của $f$ là $-1$ hoặc $1$ với xác suất $\frac{1}{2}$ mỗi giá trị, tức là một trường hợp hòa. Nếu ít bit hơn bằng $-1$, thì giá trị $1$ có khả năng xảy ra cao hơn. Vậy lựa chọn tốt nhất và khoảng cách không đổi cho đến khi thấy cả $15$ bit.
2. Nếu một bộ lạc khác có tất cả các bit bằng $-1$, thì $f = -1$ với cả hai giá trị của $x_{b_T}$. Khi đó phép đổi $x_{b_T}$ không làm thay đổi $f$, và phép ghép cặp không cho sai số nào.
3. Với $k = 1$, $\tau = \varepsilon^2 / I^2$, và $f$ là $\varepsilon$-gần một junta của không quá $I^3 / \varepsilon^2$ bit. @thm:hypc-fkn cần $W^1[f] \ge 1 - \varepsilon$, và điều này cũng cho $\hat{f}(\emptyset)^2 \le \varepsilon$. Định lý đó cho một bit và khoảng cách $14 \varepsilon$. @prop:kkln-tail cho phép có trọng lượng ở bậc $0$, như với một hàm gần một hằng số, và nó cho nhiều bit hơn nhưng với khoảng cách $\varepsilon$.
:::

::: answer chk:kkln-known

1. Theo @eq:dsen-mean-sensitivity, $\mathbb{E}[s(f, x)] = \mathbf{I}[f]$. Theo @thm:cauchy-schwarz-expectation cho $\sqrt{s}$ và $1$, $\mathbb{E}\sqrt{s} \le \sqrt{\mathbb{E}[s]} = \sqrt{\mathbf{I}[f]}$. Vậy bất đẳng thức cho $\sqrt{\mathbf{I}[f]} \ge C \operatorname{Var}(f) (\ln(1 + 1/\sum_i \operatorname{Inf}_i^2))^{1/2}$, và bình phương hai vế cho cận cần tìm.
2. Với $p$ nhỏ nhất, tức là $p = \frac{1}{2} + \varepsilon$. Các giá trị của $s(f, x)$ là các số nguyên $\ge 0$. Với $p \le p'$, $s^p \le s^{p'}$ khi $s \ge 1$, và cả hai bằng $0$ khi $s = 0$. Vậy $\mathbb{E}[s^{p'}] \le K$ kéo theo $\mathbb{E}[s^p] \le K$.
3. Khẳng định rằng có ba bản thảo trên arXiv bàn về giả thuyết của Aaronson và Ambainis. Các bài báo mới hoặc các ý kiến phản biện có thể làm thay đổi khẳng định này.
:::

## Bài tập

::: solution exr:kkln-thousand
Một hàm cân bằng $f$ có $\operatorname{Var}(f) = 1$. Theo @thm:infl-poincare, $1 \le \mathbf{I}[f] \le n \operatorname{MaxInf}[f]$, nên $\operatorname{MaxInf}[f] \ge 0.001$. @thm:kkln-kkl cho $\ln 1000 / (1000 \ln 81) \approx 0.0015719$, gấp khoảng $1.57$ lần cận Poincaré. Giá trị $\frac{1}{2} \ln 1000 / 1000 \approx 0.0034539$ gấp khoảng $3.5$ lần cận Poincaré. Nhưng cận của @sec:kkln-kkl có thừa số $1 - o(1)$, nên nó không cho một con số chính xác nào với $n = 1000$.
:::

::: solution exr:kkln-transitive-check
Cho $e = \{1, j\}$. Phép đổi $x_e$ làm thay đổi $f$ đúng khi $N - 2$ cạnh còn lại tại đỉnh $1$ đều vắng mặt. Vậy $\operatorname{Inf}_e[f] = 2^{2 - N}$. Một cạnh $e$ không chứa $1$ không bao giờ làm thay đổi $f$, nên $\operatorname{Inf}_e[f] = 0$. Vì $N \ge 3$, cả hai loại cạnh đều có, ví dụ $\{1, 2\}$ và $\{2, 3\}$. Theo @sec:kkln-kkl, mọi độ ảnh hưởng của một hàm bắc cầu đều bằng nhau, nên $f$ không phải là hàm bắc cầu.

Với $\mathrm{Maj}_n$, mỗi hoán vị $\pi$ có $\mathrm{Maj}_n(x \circ \pi) = \mathrm{Maj}_n(x)$, vì số tọa độ bằng $-1$ không thay đổi. Lấy $\pi$ là phép chuyển vị của $i$ và $j$, hoặc phép đồng nhất nếu $i = j$.

Với $\mathrm{Tribes}_{w, s}$, cho $i$ ở vị trí $p$ của bộ lạc $A$ và $j$ ở vị trí $r$ của bộ lạc $B$. Cho $\pi$ ánh xạ bộ lạc $B$ lên bộ lạc $A$ theo từng vị trí, và ánh xạ $A$ lên $B$ theo cùng cách đó. Sau đó cho nó đổi chỗ hai vị trí $r$ và $p$ bên trong $A$. Khi đó $\pi(j) = i$, và $\pi$ ánh xạ mỗi bộ lạc lên một bộ lạc. Vậy bộ lạc $T$ có tất cả các bit bằng $-1$ trong $x \circ \pi$ đúng khi bộ lạc $\pi(T)$ có tất cả các bit bằng $-1$ trong $x$, và $f(x \circ \pi) = f(x)$.

Hàm của @sec:kkln-juntas có các độ ảnh hưởng $\frac{1}{4}$, $\frac{3}{4}$, $\frac{1}{4}$, $\frac{1}{4}$. Chúng không bằng nhau, nên hàm này không phải là hàm bắc cầu.
:::

::: solution exr:kkln-edge-dictator
Ở đây $I' = 1$, nên @prop:kkln-edge cho $\operatorname{MaxInf}[f] \ge 9 \cdot 9^{-1} = 1$. Vậy có một $\operatorname{Inf}_i[f] = 1$, và $\mathbf{I}[f] \ge 1$. Nhưng $\mathbf{I}[f] = \operatorname{Var}(f) \le 1$, nên $\mathbf{I}[f] = 1$ và các độ ảnh hưởng khác bằng $0$. Theo cách kiểm tra thứ nhất của @sec:kkln-juntas, $f$ chỉ phụ thuộc vào $x_i$, nên $f(x) = u(x_i)$ với một hàm $u$ nào đó của một bit. Vì $\operatorname{Inf}_i[f] = 1$, $u(1) \ne u(-1)$, và do đó $f = x_i$ hoặc $f = -x_i$. Với $I' = 2$, cận là $\frac{9}{4} \cdot 9^{-2} = \frac{1}{36} \approx 0.0278$.
:::

::: solution exr:kkln-maj3-junta
Ở đây $f = \frac{1}{2}(x_1 + x_2 + x_3 - x_1 x_2 x_3)$. Theo @eq:kkln-mean, $h$ giữ lại các số hạng với $S \subseteq J$.

Với $J = \{1\}$, $h = \frac{1}{2} x_1$ và $g = x_1$. Khi đó $\mathbb{E}|h| = \frac{1}{2}$ và $\operatorname{dist}(f, g) = \frac{1}{2} - \frac{1}{4} = \frac{1}{4}$. Trọng lượng bên ngoài $J$ là $W = 1 - \frac{1}{4} = \frac{3}{4}$. Các cận là $0.1875 \le \frac{1}{2}(1 - \frac{1}{2}) = 0.25 \le 0.25 \le 0.375$. Bất đẳng thức thứ hai là một đẳng thức, vì $|h| = \frac{1}{2}$ là hằng số, nên $\mathbb{E}|h| = \sqrt{\mathbb{E}[h^2]}$.

Với $J = \{1, 2\}$, $h = \frac{1}{2}(x_1 + x_2)$. Hàm này bằng $x_1$ khi $x_1 = x_2$ và bằng $0$ trong các trường hợp khác. Vậy $g = x_1$ khi $x_1 = x_2$, và $g = 1$ khi $x_1 \ne x_2$, theo quy ước $\operatorname{sgn} 0 = 1$. Khi đó $\mathbb{E}|h| = \frac{1}{2}$ và $\operatorname{dist}(f, g) = \frac{1}{4}$, như trước. Trọng lượng bên ngoài $J$ là $W = \frac{1}{4} + \frac{1}{4} = \frac{1}{2}$, từ $\{3\}$ và $\{1, 2, 3\}$. Các cận là $0.125 \le \frac{1}{2}(1 - \sqrt{1/2}) \approx 0.1464 \le 0.25 \le 0.25$. Bất đẳng thức cuối cùng là một đẳng thức, vì $h$ chỉ nhận các giá trị $-1$, $0$, $1$, và khi đó $|h| = h^2$.
:::

::: solution exr:kkln-junta-influence
Cho $f$ chỉ phụ thuộc vào $J$ với $|J| \le k$. Phép đổi một bit $i \notin J$ không làm thay đổi $f$, nên $\operatorname{Inf}_i[f] = 0$. Mỗi độ ảnh hưởng là một xác suất, nên $\operatorname{Inf}_i[f] \le 1$. Do đó $\mathbf{I}[f] = \sum_{i \in J} \operatorname{Inf}_i[f] \le |J| \le k$.

Nếu $f = \pm \chi_J$ với $|J| = k$, thì mỗi phép đổi một bit trong $J$ làm đổi dấu của $f$, nên $\mathbf{I}[f] = k$. Ngược lại, cho $\mathbf{I}[f] = k$. Khi đó $|J| = k$ và $\operatorname{Inf}_i[f] = 1$ với mỗi $i \in J$, nên mỗi phép đổi một bit $i \in J$ làm thay đổi $f$ tại mọi điểm. Cho $c = f(1, \dots, 1)$. Đi từ $(1, \dots, 1)$ đến $x$ bằng cách đổi từng bit một, tại các bit có $x_i = -1$. Các phép đổi bit trong $J$ làm đổi dấu của $f$, và các phép đổi khác không làm thay đổi $f$. Vậy $f(x) = c \, (-1)^{|\{i \in J : x_i = -1\}|} = c \, \chi_J(x)$. Với $k = 0$, điều này nói rằng $f$ là một hằng số $\pm 1$.
:::

::: solution exr:kkln-friedgut-numbers
Ở đây $I/\varepsilon = 6$, nên $k = 6 - 1 = 5$. Khi đó $\tau = \frac{1}{4} \cdot 9^{-4} / 9 = 1/236196 \approx 4.23 \cdot 10^{-6}$, và $|J| \le 3 \cdot 236196 = 708588$. Cận $27^6 = 387420489$ xấp xỉ $3.87 \cdot 10^8$. Tỉ số là $546.75$. Vậy dạng đơn giản $27^{I/\varepsilon}$ mất một thừa số lớn, nhưng cả hai cận đều không phụ thuộc vào $n$.
:::

::: solution exr:kkln-bounded
Ở đây $\hat{f}(\{i\}) = 1/n$ với mỗi $i$, và các hệ số khác bằng $0$. Vậy $\operatorname{Var}(f) = n \cdot n^{-2} = 1/n$. Ngoài ra $D_i f = 1/n$ tại mỗi điểm, nên $\operatorname{Inf}_i[f] = \mathbb{E}[(D_i f)^2] = 1/n^2$. Cận của @eq:kkln-kkl là $\ln n / (n^2 \ln 81)$. Cận này lớn hơn $1/n^2$ khi và chỉ khi $\ln n > \ln 81$, tức là khi $n \ge 82$.

Chứng minh của @thm:kkln-kkl dùng @prop:kkln-edge, và mệnh đề này dựa trên @lem:kkln-derivative. Bổ đề cần $|g|^{4/3} = g^2$ với $g = D_i f$, và đẳng thức này chỉ đúng với các giá trị $-1$, $0$ và $1$. Với hàm $f$ này, bổ đề không đúng khi $n \ge 2$: vế trái của nó là $1/n^2$ và vế phải là $1/n^3$.

@thm:kkln-talagrand đúng với các hàm thực. Ở đây $\lVert D_i f \rVert_2 = \lVert D_i f \rVert_1 = 1/n$, nên mỗi lôgarit bằng $0$, và vế phải là $n \cdot 2/n^2 = 2/n$. Cận $1/n \le 2/n$ đúng, nhưng nó yếu hơn bất đẳng thức Poincaré, mà ở đây là đẳng thức $\operatorname{Var}(f) = \mathbf{I}[f] = 1/n$. Bất đẳng thức Talagrand chỉ cho cận tốt hơn khi $D_i f$ nhỏ trong $L^1$ so với trong $L^2$.
:::

::: solution exr:kkln-graph-property
Theo @sec:kkln-kkl, $f$ là hàm bắc cầu trên $n = \binom{N}{2}$ bit của nó. Hàm này cân bằng, nên $\operatorname{Var}(f) = 1$, và @cor:kkln-transitive cho $\mathbf{I}[f] \ge \ln \binom{N}{2} / \ln 81$. Với $N \ge 3$, $\binom{N}{2} = N (N - 1)/2 \ge N$, vì $N - 1 \ge 2$. Từ đó suy ra cận thứ hai.

Các cạnh của một đồ thị là các bit có $x_e = -1$. Số cạnh là số chẵn khi và chỉ khi $\chi_{[n]}(x) = 1$, nên tính chất này là $f = -\chi_{[n]}$. Hai đồ thị đẳng cấu có cùng số cạnh, nên tính chất này đóng với phép đẳng cấu. Nó đúng với xác suất $\frac{1}{2}$, vì $n \ge 1$. Mỗi phép đổi một bit làm thay đổi $f$, nên $\mathbf{I}[f] = n = \binom{N}{2}$. Với $N = 6$, số này là $15$, còn cận là $\ln 15 / \ln 81 \approx 0.616$. Cận này cách xa ví dụ này, nhưng tính chất “không có đỉnh nào cô lập” trong @sec:kkln-kkl gần cận hơn nhiều.
:::

::: solution exr:kkln-no-isolated
Hàm Go `NoIsolated` của mã nguồn xây dựng tính chất này. Với $N = 5$ có $n = 10$ cạnh, và $768$ trong $1024$ đồ thị không có đỉnh nào cô lập. Vậy $\Pr[f = -1] = \frac{3}{4}$ và $\operatorname{Var}(f) = 4 \cdot \frac{3}{4} \cdot \frac{1}{4} = \frac{3}{4}$. Mỗi cạnh có độ ảnh hưởng $43/256 \approx 0.1680$, nên $\mathbf{I}[f] = 430/256 \approx 1.6797$. @cor:kkln-transitive cho $\operatorname{Inf}_e[f] \ge \frac{3}{4} \ln 10 / (10 \ln 81) \approx 0.0393$, và giá trị thật gấp khoảng $4.3$ lần số này. Với $N = 6$, @sec:kkln-kkl cho $\operatorname{Inf}_e[f] \approx 0.0963$, và cận là $0.5439 \ln 15 / (15 \ln 81) \approx 0.0223$. Tỉ số lại xấp xỉ $4.3$.
:::

::: solution exr:kkln-talagrand-four
Hàm Go `Increasing` của mã nguồn liệt kê $168$ hàm này, và phép thử Go `TestTalagrand` tính các tỉ số. Tỉ số lớn nhất là $0.504965$, làm tròn đến sáu chữ số thập phân, và hàm AND của hai bit đạt tỉ số đó. Với hàm này, $\operatorname{Var}(f) = \frac{3}{4}$, và hai bit thiết yếu có độ ảnh hưởng $\frac{1}{2}$. Mỗi số hạng của @eq:kkln-talagrand-boolean là $2/\ln(2 e^2) = 2/(2 + \ln 2)$, nên vế phải là $4/(2 + \ln 2) \approx 1.485251$, và tỉ số là $0.75/1.485251 \approx 0.504965$. Hàm OR của hai bit có cùng phương sai và cùng các độ ảnh hưởng, nên nó cho cùng tỉ số. Trên $168$ hàm này, bất đẳng thức đúng và còn dư khoảng một thừa số $2$.
:::

::: solution exr:kkln-tribes-noise
Theo phần 3 của @prop:infl-tribes, mỗi bit trong $m$ bit có $\operatorname{Inf}_i[f_w] < 2^{-w}/q^2$, và theo phần 1, $s_w \le 2^w \ln 2$, nên $m \le w \, 2^w \ln 2$. Do đó

$$ \sum_i \operatorname{Inf}_i[f_w]^2 < m \, \frac{4^{-w}}{q^4} \le \frac{w \ln 2 \cdot 2^{-w}}{q^4} . $$

Vì $q \ge \frac{3}{4}$ với $w \ge 2$ và $w \, 2^{-w} \to 0$, tổng này dần tới $0$.

Vì $m \le w \, 2^w \ln 2$, ta có $m^{-1/2} \ge (w \, 2^w \ln 2)^{-1/2}$. Vậy chỉ cần $w \ln 2 \cdot 2^{-w} / q^4 \le (w \, 2^w \ln 2)^{-1/2}$, tức là $(w \ln 2)^{3/2} \, 2^{-w/2} \le q^4$. Lôgarit của vế trái, $\frac{3}{2} \ln(w \ln 2) - \frac{1}{2} w \ln 2$, có đạo hàm $\frac{3}{2w} - \frac{1}{2} \ln 2$, và đạo hàm này âm khi $w > 3/\ln 2 \approx 4.33$. Vậy vế trái giảm khi $w \ge 5$, và $q^4$ tăng theo $w$. Tại $w = 7$, vế trái xấp xỉ $0.9447$ và $q^4 = (127/128)^4 \approx 0.9691$. Vậy cận này đúng với mọi $w \ge 7$. Tại $w = 6$, một chương trình tìm được $\sum_i \operatorname{Inf}_i^2 \approx 0.0665 > m^{-1/2} \approx 0.0615$, nên cận này không đúng tại đó.

Các số $m = w s_w$ dần tới $\infty$. Phần 1 của @prop:kkln-noise với $a = \frac{1}{2}$ cho thấy rằng dãy $(f_w)_{w \ge 7}$ nhạy với nhiễu.
:::

::: solution exr:kkln-parity
Ghép mỗi điểm $x$ với $x^{\oplus j}$. Các cặp này phủ hình lập phương. Trong mỗi cặp, $g$ có cùng một giá trị, còn $\chi_{[n]}$ có hai giá trị đối nhau, nên $g$ khác $\chi_{[n]}$ tại đúng một trong hai điểm. Vậy $\operatorname{dist}(\chi_{[n]}, g) = \frac{1}{2}$.

Với cách chứng minh thứ hai, cho $J = [n] \setminus \{j\}$. Hệ số khác $0$ duy nhất của $\chi_{[n]}$ nằm tại $[n] \not\subseteq J$, nên $h = \mathbb{E}_{\bar{J}} \chi_{[n]} = 0$ theo @eq:kkln-mean. Chứng minh của @prop:kkln-best-junta cho thấy rằng $\mathbb{E}[\chi_{[n]} g] = \mathbb{E}[h g] = 0$ với mỗi hàm Boole $g$ chỉ phụ thuộc vào $J$. Cùng với @prop:wcub-distance, ta có $\operatorname{dist}(\chi_{[n]}, g) = \frac{1}{2} - 0 = \frac{1}{2}$. Với $n = 1$, $J = \emptyset$ và $g$ là một hằng số.
:::

::: solution exr:kkln-sensitivity-junta
Cho $d = \deg f$. Vì $f$ không phải hằng, $d \ge 1$. Theo @thm:dsen-sensitivity, $s(f) \ge \sqrt{d}$, nên $d \le s(f)^2 \le s^2$. Theo @thm:dsen-nisan-szegedy, $f$ có không quá $d \, 2^{d - 1}$ tọa độ với độ ảnh hưởng khác không. Số $d \, 2^{d - 1}$ tăng theo $d$, nên nó không vượt quá $s^2 \, 2^{s^2 - 1}$. Theo cách kiểm tra thứ nhất của @sec:kkln-juntas, $f$ chỉ phụ thuộc vào các tọa độ này.

Theo @eq:dsen-mean-sensitivity, $\mathbf{I}[f] = \mathbb{E}[s(f, x)] \le s$. Vậy @thm:kkln-friedgut cho, với mỗi $\varepsilon \in (0, 1]$, một junta của không quá $27^{s/\varepsilon}$ bit và $\varepsilon$-gần $f$.

Kết quả thứ nhất là chính xác, và cận của nó chỉ phụ thuộc vào $s$. Nó cần độ nhạy lớn nhất. Định lý Friedgut chỉ cần độ nhạy trung bình, nhưng nó cho sự gần nhau chứ không cho sự bằng nhau, và cận của nó tăng khi $\varepsilon \to 0$. Riêng độ nhạy trung bình không thể cho một kết quả chính xác. Hàm của @sec:kkln-opening có $\mathbf{I}[f]$ lớn hơn $3$ một chút, và nó phụ thuộc vào cả $n$ bit.
:::

::: solution exr:kkln-lean-junta
Vì $S \not\subseteq J$, có một $j \in S$ với $j \notin J$. Cho $\sigma(x)$ là `Function.update x j (!x j)`, tức là điểm $x$ với bit $j$ bị đổi. Khi đó $\sigma(\sigma(x)) = x$, nên $\sigma$ là một song ánh của hình lập phương.

Hai điểm $x$ và $\sigma(x)$ trùng nhau trên $J$, vì $j \notin J$, nên $f(\sigma(x)) = f(x)$ theo `hf`. Trong tích `chi S (σ x)`, thừa số tại $j$ đổi dấu và các thừa số khác giữ nguyên, nên `chi S (σ x) = - chi S x`. Viết $\Sigma$ cho tổng. Phép đổi biến bằng song ánh $\sigma$ cho $\Sigma = \sum_x f(\sigma(x)) \, \chi_S(\sigma(x)) = -\Sigma$, nên $\Sigma = 0$.

Trong Lean, `Finset.not_subset` cho $j$. Bổ đề `Fintype.sum_equiv`, với phép đối hợp này được xem như một `Equiv`, thực hiện phép đổi biến, và `Finset.prod_erase_mul` tách thừa số tại $j$ ra.

```lean
theorem coeff_outside {n : ℕ} (J S : Finset (Fin n)) (f : (Fin n → Bool) → ℝ)
    (hf : ∀ x y : Fin n → Bool, (∀ i ∈ J, x i = y i) → f x = f y)
    (hS : ¬ S ⊆ J) :
    ∑ x : Fin n → Bool, f x * chi S x = 0 := by
  obtain ⟨j, hjS, hjJ⟩ := Finset.not_subset.mp hS
  let σ : (Fin n → Bool) → (Fin n → Bool) := fun x => Function.update x j (!x j)
  have hσ : Function.Involutive σ := by
    intro x
    funext i
    by_cases h : i = j
    · subst h; simp [σ]
    · simp [σ, Function.update_of_ne h]
  have hfσ : ∀ x, f (σ x) = f x := by
    intro x
    apply hf
    intro i hi
    have h : i ≠ j := fun h => hjJ (h ▸ hi)
    simp [σ, Function.update_of_ne h]
  have hchi : ∀ x, chi S (σ x) = -chi S x := by
    intro x
    unfold chi
    rw [← Finset.prod_erase_mul S _ hjS, ← Finset.prod_erase_mul S _ hjS]
    have h1 : ∏ i ∈ S.erase j, (if σ x i then (-1 : ℝ) else 1) =
        ∏ i ∈ S.erase j, if x i then (-1 : ℝ) else 1 := by
      apply Finset.prod_congr rfl
      intro i hi
      simp [σ, Function.update_of_ne (Finset.ne_of_mem_erase hi)]
    rw [h1]
    cases h : x j <;> simp [σ, h]
  have key : ∑ x, f x * chi S x = ∑ x, -(f x * chi S x) := by
    refine Fintype.sum_equiv hσ.toPerm _ _ ?_
    intro x
    simp [Function.Involutive.coe_toPerm, hfσ, hchi]
  rw [Finset.sum_neg_distrib] at key
  linarith
```
:::

::: solution exr:kkln-from-talagrand
Cho $M = \operatorname{MaxInf}[f]$. Nếu $\operatorname{Var}(f) = 0$, thì cận bằng $0$. Nếu $n = 1$, thì $\ln n = 0$ và cận bằng $0$. Vậy cho $\operatorname{Var}(f) > 0$ và $n \ge 2$. Khi đó $f$ không phải hằng, tập $P$ khác rỗng và $M > 0$.

Với $i \in P$, $0 < \operatorname{Inf}_i[f] \le M \le 1$. Hàm $t \mapsto \ln(e^2/t)$ giảm trên $(0, 1]$, và các giá trị của nó ít nhất bằng $2$. Vậy mỗi số hạng của @eq:kkln-talagrand-boolean không vượt quá $4 \operatorname{Inf}_i[f] / \ln(e^2/M)$, và

$$ \operatorname{Var}(f) \le \frac{4 \, \mathbf{I}[f]}{\ln(e^2/M)} \le \frac{4 n M}{\ln(e^2/M)} . $$

Trường hợp $M \le 1/\sqrt{n}$. Khi đó $\ln(e^2/M) \ge 2 + \frac{1}{2} \ln n > \frac{1}{2} \ln n > 0$. Vậy $\operatorname{Var}(f) < 8 n M / \ln n$, và $M > \operatorname{Var}(f) \ln n / (8n)$.

Trường hợp $M > 1/\sqrt{n}$. Cho $\varphi(x) = \ln x / \sqrt{x}$ với $x \ge 1$. Đạo hàm của nó là $(1 - \frac{1}{2} \ln x) / x^{3/2}$, nên $\varphi$ đạt giá trị lớn nhất tại $x = e^2$, và giá trị này là $2/e \approx 0.736 < 1$. Vậy $\ln n \le \sqrt{n}$, và $\ln n / n \le 1/\sqrt{n} < M$. Vì $\operatorname{Var}(f) \le 1$, ta có $M > \operatorname{Var}(f) \ln n / n \ge \operatorname{Var}(f) \ln n / (8n)$.

Trong cả hai trường hợp, $\operatorname{MaxInf}[f] \ge \frac{1}{8} \operatorname{Var}(f) \ln n / n$.
:::

::: solution exr:kkln-talagrand-junta
Đặt $d = I/\varepsilon > 1$. Như trong Bước 1 của chứng minh của @thm:kkln-friedgut, $k \ge 1$, $k < d$ và $W^{> k}[f] \le \varepsilon$.

Cho $S \not\subseteq J$ với $|S| \le k$. Khi đó $S$ chứa một $i \notin J$ nào đó, và $1 \le k/|S|$. Vậy

$$ \sum_{S \not\subseteq J, \, |S| \le k} \hat{f}(S)^2 \le k \sum_{i \notin J} \, \sum_{S \ni i} \frac{\hat{f}(S)^2}{|S|} . $$

Nếu $\operatorname{Inf}_i[f] = 0$, thì $\hat{f}(S) = 0$ với mỗi $S \ni i$ theo @prop:infl-fourier, và tổng bên trong bằng $0$. Trong trường hợp ngược lại, $i \in P$, và khẳng định thứ hai của @thm:kkln-talagrand, ở dạng Boole của @sec:kkln-talagrand, chặn tổng bên trong bởi $4 \operatorname{Inf}_i[f] / \ln(e^2 / \operatorname{Inf}_i[f])$. Với $i \notin J$, $\operatorname{Inf}_i[f] < \tau$, nên $\ln(e^2/\operatorname{Inf}_i[f]) > \ln(e^2/\tau) = 4 k I/\varepsilon$. Do đó tổng theo $i \notin J$ không vượt quá $k \cdot 4 I \cdot \varepsilon / (4 k I) = \varepsilon$.

Vậy trọng lượng bên ngoài $J$ không vượt quá $2 \varepsilon$, và theo @eq:kkln-best-junta, $\operatorname{sgn} \mathbb{E}_{\bar{J}} f$ là $\varepsilon$-gần $f$. Mỗi $i \in J$ đóng góp ít nhất $\tau$ vào $I$, nên $|J| \le I/\tau = I e^{4 k d - 2} < I e^{4 d^2 - 2}$, vì $k < d$.

Cận $27^d = e^{d \ln 27}$ có số mũ tuyến tính theo $d$, với $\ln 27 \approx 3.30$. Số mũ $4 d^2 - 2$ tăng như bình phương của $d$. Vậy với $I/\varepsilon$ lớn, cận này tệ hơn nhiều. Lý do là bất đẳng thức Talagrand chỉ cho thêm một thừa số cỡ $\ln(1/\operatorname{Inf}_i)$, còn @lem:kkln-derivative cho thêm lũy thừa $\operatorname{Inf}_i^{1/2}$.
:::

::: solution exr:kkln-increasing-junta
Theo @prop:infl-monotone, $\hat{f}(\{i\}) = \operatorname{Inf}_i[f]$. Nếu $i \in J$, thì $\operatorname{Inf}_i[f] \ge \tau$ và $a_i \ge \frac{3}{4} \tau \ge \frac{1}{2} \tau$, nên $i \in J'$. Nếu $i \in J'$, thì $\operatorname{Inf}_i[f] \ge a_i - \frac{1}{4} \tau \ge \frac{1}{4} \tau$. Tổng các độ ảnh hưởng bằng $\mathbf{I}[f]$, nên $\frac{1}{4} \tau \, |J'| \le \mathbf{I}[f]$.

Mỗi $S \not\subseteq J'$ có $S \not\subseteq J$, vì $J \subseteq J'$. Vậy trọng lượng bên ngoài $J'$ không vượt quá trọng lượng bên ngoài $J$, và theo @thm:kkln-friedgut, trọng lượng này không vượt quá $2 \varepsilon$. Theo @eq:kkln-best-junta, $\operatorname{sgn} \mathbb{E}_{\bar{J'}} f$ là $\varepsilon$-gần $f$.

Lấy $m$ mẫu độc lập có phân phối đều $x^{(1)}, \dots, x^{(m)}$, và cho $a_i$ là trung bình của $f(x^{(t)}) \, x_i^{(t)}$ theo $t$. Các số hạng này có giá trị trong $[-1, 1]$ và có trung bình $\hat{f}(\{i\})$. Theo @thm:hoeffding với $b - a = 2$,

$$ \Pr\big[ |a_i - \hat{f}(\{i\})| \ge \tfrac{1}{4} \tau \big] \le 2 \exp(-m \tau^2 / 32) . $$

Cận hợp theo $n$ tọa độ cho xác suất thất bại không quá $2 n \exp(-m \tau^2/32)$. Số này không vượt quá $\delta$ khi $m \ge 32 \ln(2n/\delta) / \tau^2$.
:::

::: solution exr:kkln-coalition
Cố định $t$, và cho $i$ là tọa độ được chọn. Hàm $f_{t + 1}$ không phụ thuộc vào $x_i$, nên $\mathbb{E}[f_{t + 1}]$ là trung bình của $f_t$ trên nửa hình lập phương $x_i = -1$. Trung bình của $f_t$ là trung bình cộng của các trung bình của nó trên hai nửa, và $\hat{f}_t(\{i\}) = \mathbb{E}[f_t x_i]$ bằng một nửa hiệu của chúng. Vậy $\mathbb{E}[f_{t + 1}] = \mathbb{E}[f_t] - \hat{f}_t(\{i\})$. Một hàm tăng vẫn là hàm tăng khi cố định một bit, nên mỗi $f_t$ là hàm Boole tăng, và $\hat{f}_t(\{i\}) = \operatorname{Inf}_i[f_t] = \operatorname{MaxInf}[f_t]$ theo @prop:infl-monotone.

Vậy các trung bình giảm dần, và $\mathbb{E}[f_t] \le \mathbb{E}[f_0] = 0$. Khi $\mathbb{E}[f_t] > -0.98$, ta có $\operatorname{Var}(f_t) = 1 - \mathbb{E}[f_t]^2 > 1 - 0.98^2 = 0.0396$. Hàm $f_t$ được xét trên $n \ge 2$ bit, nên @thm:kkln-kkl cho

$$ \operatorname{MaxInf}[f_t] \ge c = \frac{0.0396 \ln n}{n \ln 81} . $$

Cho quá trình thực hiện $T \ge 1$ bước. Trước bước cuối cùng, $\mathbb{E}[f_{T - 1}] > -0.98$, và mỗi bước trong $T - 1$ bước trước đó làm giảm trung bình ít nhất $c$. Vậy $-(T - 1) c \ge \mathbb{E}[f_{T - 1}] > -0.98$, và

$$ T < 1 + \frac{0.98}{c} = 1 + \frac{0.98 \ln 81}{0.0396} \cdot \frac{n}{\ln n} . $$

Ở đây $0.98 \ln 81 / 0.0396 \approx 108.7515 < 108.76$. Vậy quá trình dừng sau không quá $108.76 \, n/\ln n + 1$ bước. Cận này nhỏ hơn $n$ chỉ khi $\ln n > 108.76$, nên nó không nói gì về các cuộc bầu cử thật. Nội dung của nó là cỡ $n/\ln n$.

Cho $B$ là tập các tọa độ đã được chọn, nên $|B| \le T$. Khi đó $f_T$ là $f$ với các bit trong $B$ cố định bằng $-1$, và $\mathbb{E}[f_T] \le -0.98$. Vậy $\Pr[f_T = -1] = \frac{1}{2}(1 - \mathbb{E}[f_T]) \ge 0.99$. Phép thử Go `TestCoalition` của mã nguồn chạy quá trình này trên $\mathrm{Maj}_{15}$ và trên $\mathrm{Tribes}_{3, 5}$, và kiểm tra cận này.
:::
