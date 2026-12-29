---
title: "Lời giải"
source: content/D9-boolean-functions/06-hypercontractivity/solutions.md
source_hash: "729e38cc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hypc-opening

1. Các giá trị của $f$ là $2$, $0$, $0$ và $-2$. Vậy $\mathbb{E}[f^2] = 2$, $\mathbb{E}[f^4] = 8$, và tỉ số là $8/4 = 2$. Với $n = 2$, ta cũng có $3 - 2/n = 2$.
2. Bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz-expectation) cho $f^2$ và hằng số $1$ cho $\mathbb{E}[f^2 \cdot 1]^2 \le \mathbb{E}[f^4] \, \mathbb{E}[1]$, và $\mathbb{E}[1] = 1$.
3. Trên tỉ lệ $2^{-40}$: hàm này chỉ khác $0$ tại điểm $(1, \dots, 1)$. Hàm chỉ thị của một điểm là $\prod_i \frac{1 + x_i}{2}$, hàm này có bậc $40$. Vậy @lem:dsen-nonzero chỉ cho $2^{-40}$, và đó đúng là điều xảy ra.
:::

::: answer chk:hypc-bonami

1. Ở đây $\sum_i a_i^2 = 9 + 1 + 4 + 25 = 39$ và $\sum_i a_i^4 = 81 + 1 + 16 + 625 = 723$. Vậy $\mathbb{E}[\ell^4] = 3 \cdot 39^2 - 2 \cdot 723 = 4563 - 1446 = 3117$, nhỏ hơn $3 \cdot 39^2 = 4563$.
2. Các hàm $g^3 h$ chỉ phụ thuộc vào $x'$, và $x_n$ độc lập với $x'$. Vậy $\mathbb{E}[x_n g^3 h] = \mathbb{E}[x_n] \, \mathbb{E}[g^3 h] = 0$. Chỉ có tính độc lập của $x_n$ với cặp $(g, h)$ là quan trọng.
3. Bước cuối cùng. Với $C = 8$, cận là $8^k (G^2 + (6/\sqrt{8}) G H + H^2/8)$, và $6/\sqrt{8} \approx 2.12 > 2$. Với $G = 1$ và một $H > 0$ nhỏ, $1 + 2.12 H + H^2/8 > (1 + H)^2 = 1 + 2H + H^2$. Vậy cận này lớn hơn $8^k (G + H)^2$, và phép quy nạp không thành công.
:::

::: answer chk:hypc-two-four

1. Ở đây $\lVert T_\rho f \rVert_4^4 = 1 + 6 \rho^2 b^2 + \rho^4 b^4 = 1 + 2.16 b^2 + 0.1296 b^4$ và $\lVert f \rVert_2^4 = 1 + 2 b^2 + b^4$. Hiệu là $0.16 b^2 - 0.8704 b^4$. Nó dương khi và chỉ khi $b^2 < 0.16/0.8704$, tức là với $0 < b < 0.4287$.
2. Hàm $h$ chỉ phụ thuộc vào $x'$, nên $x_n h = \sum_{T} \hat{h}(T) \chi_{T \cup \{n\}}$ với $n \notin T$. Toán tử $T_\rho$ nhân $\chi_{T \cup \{n\}}$ với $\rho^{\lvert T \rvert + 1}$. Vậy $T_\rho (x_n h) = \rho x_n \sum_T \rho^{\lvert T \rvert} \hat{h}(T) \chi_T = \rho x_n T_\rho h$.
3. Với $n = 2$, @ex:hypc-point cho $\lVert T_\rho f \rVert_2^2 = 3^{-2} = \frac{1}{9} \approx 0.111$ và $\lVert f \rVert_{4/3}^2 = (2^{-2})^{3/2} = \frac{1}{8} = 0.125$. Vậy $\lVert T_\rho f \rVert_2 \le \lVert f \rVert_{4/3}$.
:::

::: answer chk:hypc-two-point

1. Các giá trị của $1 + x$ là $2$ và $0$, nên $\lVert 1 + x \rVert_2 = \sqrt{(4 + 0)/2} = \sqrt{2} \approx 1.414$. Theo định lý nhị thức, $\mathbb{E}[(1 + x/\sqrt{3})^4] = 1 + 6 \cdot \frac{1}{3} + \frac{1}{9} = \frac{28}{9}$, nên $\lVert 1 + x/\sqrt{3} \rVert_4 = (28/9)^{1/4} \approx 1.328$.
2. $\rho^* = \sqrt{(3/2 - 1)/(3 - 1)} = \sqrt{1/4} = \frac{1}{2}$. Bước 4 có $\rho_1 = \sqrt{1/2} \approx 0.7071$ và $\rho_2 = 1/\sqrt{2} \approx 0.7071$, và $\rho_2 \rho_1 = \frac{1}{2}$.
3. Với $1 < r \le 2$, bốn thừa số có các dấu $r > 0$, $r - 1 > 0$, $r - 2 \le 0$ và $r - 3 < 0$. Tích của hai thừa số cuối không âm, nên tích của cả bốn thừa số không âm.
:::

::: answer chk:hypc-tensor

1. Ở chỗ cần $r = q/p \ge 1$. Bất đẳng thức Minkowski đúng với số mũ $r \ge 1$; với $r < 1$, nói chung nó sai.
2. Trên hai bit, toán tử nhiễu của bit cuối cùng nhân $\chi_{\{1, 2\}}$ với $\rho$, vì tập này chứa $2$. Toán tử nhiễu của bit đầu tiên lại nhân kết quả với $\rho$. Kết quả $\rho^2 \chi_{\{1, 2\}}$ là $T_\rho \chi_{\{1, 2\}}$.
3. Vế trái là $\mathbb{E}[1 \cdot 1] = 1$. Mỗi chuẩn của hằng số $1$ là $\mathbb{E}[1]^{1/(1 + r)} = 1$, nên vế phải cũng bằng $1$. Vậy ở đây bất đẳng thức là một đẳng thức, và không có hằng số nào nhỏ hơn $1$ có thể đứng ở vế phải.
:::

::: answer chk:hypc-consequences

1. Phần 1 với $q = 6$ cho $\lVert f \rVert_6 \le 5^{k/2} \lVert f \rVert_2 = 5$ với $k = 2$. Vậy $\mathbb{E}[f^6] \le 5^6 = 15625$.
2. Bit $1$ và bit $2$ cho các cặp độc lập, và $\Pr[x_i = 1, \ y_i = 1] = \frac{1}{2} \cdot \frac{1 + \rho}{2} = \frac{3}{8}$. Vậy $\Pr[x \in A, \ y \in A] = (3/8)^2 = \frac{9}{64} \approx 0.1406$. Với $\alpha = \frac{1}{4}$, cận là $4^{-4/3} \approx 0.1575$.
3. Chứng minh lấy $\rho = k/(2L)$ với $L = \ln(1/\alpha)$. Cận cho độ ổn định cần $\rho \le 1$, tức là $L \ge k/2$, nghĩa là $\alpha \le e^{-k/2}$.
:::

::: answer chk:hypc-fkn

1. Đặt $Y = x_2 + \dots + x_{21}$, một tổng của $20$ dấu, nên $Y$ chẵn. Nếu $\lvert Y \rvert \le 8$ thì $9 x_1 + Y$ có dấu của $x_1$, và $f = x_1$. Nếu $\lvert Y \rvert \ge 10$ thì $f = \operatorname{sgn} Y$. Dấu này độc lập với $x_1$, nên nó khác $x_1$ với xác suất $\frac{1}{2}$. Giá trị $\lvert Y \rvert = 9$ không xảy ra.
2. Không có gì mới. Với $\varepsilon = \frac{1}{10}$, cận là $1.4 > 1$. Bước 1 cho nhiều hơn: có một hàm $\pm x_i$ khác $f$ với xác suất không vượt quá $\frac{1}{2}$.
3. Hàm $g = \ell^2 - 1$ có bậc không quá $2$, nên hằng số là $81$. Hàm Boole $f$ có thể có bậc $n$, và khi đó bổ đề chỉ cho $9^n$. Với chính $f$, bổ đề là tầm thường, theo @pit:hypc-boolean. Chứng minh cần một cận cho một hàm nhỏ, và $g$ là nhỏ.
:::

::: answer chk:hypc-biased

1. Với $p = 0.1$, $\sqrt{p (1 - p)} = 0.3$. Vậy $\mathbb{E}[X^3] = 0.8/0.3 \approx 2.667$ và $\mathbb{E}[X^4] = 0.73/0.09 \approx 8.111$. Mômen bậc bốn không vượt quá $9$, nhưng $\mathbb{E}[X^3] \ne 0$, nên phần 2 không áp dụng được. Phần 1 áp dụng được với $\lambda = 0.1$ và cho $90^k$.
2. Hai lần. Trong $\mathbb{E}[F^2]$, số hạng chéo là $2 \, \mathbb{E}[X_n] \, \mathbb{E}[g h] = 0$, nên $\mathbb{E}[F^2] = G + H$. Trong $\mathbb{E}[F^4]$, số hạng $4 \, \mathbb{E}[X_n] \, \mathbb{E}[g^3 h]$ bằng $0$.
3. $\rho = 0.01^{1/4}/2 \approx 0.1581$. Với $F$ bậc $k$, đặt $F_1 = T_{1/\rho} F$, khi đó $F = T_\rho F_1$ và $\lVert F_1 \rVert_2 \le \rho^{-k} \lVert F \rVert_2$. Vậy $\lVert F \rVert_4 \le \lVert F_1 \rVert_2 \le \rho^{-k} \lVert F \rVert_2$, và $\mathbb{E}[F^4] \le \rho^{-4k} \, \mathbb{E}[F^2]^2 = (16/\lambda)^k \, \mathbb{E}[F^2]^2 = 1600^k \, \mathbb{E}[F^2]^2$. Cận này kém hơn cận $900^k$ của phần 1 của @prop:hypc-biased.
:::

## Bài tập

::: solution exr:hypc-one-bit
Vì $x^2 = 1$ nên $(a + b x)^4 = a^4 + 6 a^2 b^2 + b^4 + x (4 a^3 b + 4 a b^3)$, và $\mathbb{E}[x] = 0$. Vậy $\mathbb{E}[f^4] = a^4 + 6 a^2 b^2 + b^4$, và $\mathbb{E}[f^2] = a^2 + b^2$. Khi đó
$$ 2 (a^2 + b^2)^2 - (a^4 + 6 a^2 b^2 + b^4) = a^4 - 2 a^2 b^2 + b^4 = (a^2 - b^2)^2 \ge 0 , $$
với dấu bằng khi và chỉ khi $a^2 = b^2$. Vậy trên một bit, hằng số là $2$, đạt được tại $1 + x$, trong khi bổ đề cho $9$ với $k = 1$.
:::

::: solution exr:hypc-degree-zero
Với $k = 0$, hàm $f$ là một hằng số $c$, và $\mathbb{E}[f^4] = c^4 = 9^0 \, \mathbb{E}[f^2]^2$. Vậy bổ đề đúng với dấu bằng.

Với $n = 1$ và $f = a + b x$, ta có $h = D_1 f = b$ và $g = f - x h = a$. Vậy $G = a^2$ và $H = b^2$. Lũy thừa bậc bốn có trung bình $a^4 + 6 a^2 b^2 + b^4$, theo @exr:hypc-one-bit. Chứng minh dùng ba bất đẳng thức.

1. Bất đẳng thức Cauchy-Schwarz: $\mathbb{E}[g^2 h^2] = a^2 b^2 = \sqrt{\mathbb{E}[g^4] \, \mathbb{E}[h^4]}$. Ở đây nó là một đẳng thức, vì $g$ và $h$ là các hằng số.
2. Bổ đề cho $0$ tọa độ: $\mathbb{E}[g^4] = a^4 \le 9 G^2$ và $\mathbb{E}[h^4] = b^4 \le 9^0 H^2$. Bất đẳng thức thứ nhất làm mất thừa số $9$, vì chứng minh dùng $9^k$ cho $g$ dù $g$ là hằng số. Bất đẳng thức thứ hai là một đẳng thức.
3. Bước cuối: $9 (G^2 + 2 G H + H^2/9) \le 9 (G + H)^2$. Bước này mất $8 H^2 = 8 b^4$.

Tổng cộng, chứng minh cho $9 a^4 + 18 a^2 b^2 + b^4$ thay cho $a^4 + 6 a^2 b^2 + b^4$.
:::

::: solution exr:hypc-largest-rho
Theo @thm:hypc-main với $p = 2$ và $q = 6$, giá trị $\rho$ lớn nhất là $\sqrt{1/5} \approx 0.4472$. Phần 2 của @thm:hypc-two-point chỉ ra rằng không có $\rho$ nào lớn hơn dùng được, ngay trên một bit. Với $(\frac{4}{3}, 4)$, giá trị đó là $\sqrt{(1/3)/3} = \frac{1}{3}$.

Với $p = 2$ và $\rho = \frac{1}{2}$, khi $q \ge 2$, điều kiện là $\frac{1}{4} \le 1/(q - 1)$, tức là $q \le 5$. Khi $1 \le q < 2$, @prop:lsp-inclusions và trường hợp $p = q = 2$ cho $\lVert T_\rho f \rVert_q \le \lVert T_\rho f \rVert_2 \le \lVert f \rVert_2$. Vậy mọi $q$ với $1 \le q \le 5$ đều được phép.
:::

::: solution exr:hypc-indicator-norm
Vì $1_A$ chỉ nhận các giá trị $0$ và $1$ nên $1_A^p = 1_A$ với $p > 0$. Vậy $\lVert 1_A \rVert_p = \mathbb{E}[1_A]^{1/p} = \alpha^{1/p}$. Với $0 < \alpha < 1$ thì $\ln \alpha < 0$, và $\alpha^{1/p} = \exp(\ln \alpha / p)$ tăng theo $p$. Với $\alpha = 1$, mọi chuẩn đều bằng $1$.
:::

::: solution exr:hypc-point-noise
Theo @ex:hypc-point, $f = \prod_i (1 + a_i x_i)$ và $T_\rho f = \prod_i (1 + \rho a_i x_i)$. Thừa số thứ $i$ bằng $1 + \rho$ nếu $x_i = a_i$ và bằng $1 - \rho$ trong trường hợp còn lại, và điều này cho công thức. Các thừa số phụ thuộc vào các tọa độ khác nhau, nên
$$ \mathbb{E}[(T_\rho f)^4] = \prod_{i=1}^n \mathbb{E}[(1 + \rho a_i x_i)^4] = (1 + 6 \rho^2 + \rho^4)^n , $$
theo phép tính của @exr:hypc-one-bit với $a = 1$ và $b = \rho a_i$. Ngoài ra $\mathbb{E}[f^2] = 4^n \cdot 2^{-n} = 2^n$, nên $\lVert f \rVert_2^4 = 4^n$. Bất đẳng thức là $(1 + 6 \rho^2 + \rho^4)^n \le 4^n$, và nó đúng khi và chỉ khi $\rho^4 + 6 \rho^2 \le 3$, với mọi $n$.

Tam thức bậc hai $u^2 + 6 u - 3$ theo $u = \rho^2$ có nghiệm dương $u = 2 \sqrt{3} - 3 \approx 0.464102$. Vậy giá trị $\rho$ lớn nhất là $\sqrt{2 \sqrt{3} - 3} \approx 0.681250$, lớn hơn $1/\sqrt{3} \approx 0.5774$. Hàm $f$ này không phải là hàm quyết định $\rho^*$. Các hàm $1 + \varepsilon x$ với $\varepsilon$ nhỏ quyết định nó, theo phần 2 của @thm:hypc-two-point. Một chương trình xác nhận công thức của $T_\rho f$ và điều kiện với $n \le 6$.
:::

::: solution exr:hypc-real-fkn
Các hệ số là $\hat{f}(\{1\}) = \hat{f}(\{2\}) = 1/\sqrt{2}$, nên $W^1[f] = \frac{1}{2} + \frac{1}{2} = 1$. Các giá trị là $\pm \sqrt{2}$ tại những điểm có $x_1 = x_2$ và $0$ tại những điểm có $x_1 \ne x_2$. Không giá trị nào bằng $\pm 1$, nên $f(x) \ne s x_i$ tại mọi điểm.

Ba bước không còn đúng. Ở Bước 1, $\Pr[f \ne x_1] + \Pr[f \ne -x_1] = 2$, không phải $1$. Ở Bước 3, $\ell = f$ và $(\ell - f)(\ell + f) = 0$, nhưng $g = f^2 - 1$ nhận các giá trị $\pm 1$, nên $\mathbb{E}[g^2] = 1$ trong khi $\eta = 0$. Ở Bước 4, đẳng thức $\Pr[f \ne s x_i] = (1 - M)/2$ cần các giá trị $\pm 1$; ở đây $M = 1/\sqrt{2}$, và xác suất là $1$, không phải $0.146$.
:::

::: solution exr:hypc-sixth
Phần 1 của @prop:hypc-norms với $q = 6$ cho $\lVert f \rVert_6 \le 5^{k/2} \lVert f \rVert_2$. Nâng cả hai vế lên lũy thừa $6$: $\mathbb{E}[f^6] \le 5^{3k} \, \mathbb{E}[f^2]^3 = 125^k \, \mathbb{E}[f^2]^3$.

Đặt $S = x_1 + \dots + x_n$. Khai triển $\mathbb{E}[S^6]$ thành một tổng theo các bộ $6$ chỉ số $(i_1, \dots, i_6)$ của $\mathbb{E}[x_{i_1} \cdots x_{i_6}]$. Trung bình này bằng $1$ nếu mỗi chỉ số xuất hiện một số chẵn lần, và bằng $0$ trong trường hợp còn lại. Có ba loại bộ như vậy.

1. Một chỉ số xuất hiện sáu lần: $n$ bộ.
2. Một chỉ số xuất hiện bốn lần và một chỉ số khác xuất hiện hai lần: $n (n - 1)$ cặp chỉ số có thứ tự, và $\binom{6}{2} = 15$ cách chọn hai vị trí: $15 n (n - 1)$ bộ.
3. Ba chỉ số khác nhau, mỗi chỉ số xuất hiện hai lần: $\binom{n}{3}$ tập và $6!/(2!)^3 = 90$ thứ tự: $15 n (n - 1)(n - 2)$ bộ.

Tổng là $n + 15 n (n - 1)^2 = 15 n^3 - 30 n^2 + 16 n$. Chia cho $n^3$: $\mathbb{E}[\ell^6] = 15 - 30/n + 16/n^2$. Với $n = 2$, giá trị này là $15 - 15 + 4 = 4$, và đúng là $\ell^6$ bằng $8$ trên một nửa số điểm và bằng $0$ trên nửa còn lại. Các giá trị luôn nhỏ hơn $15$ với $n \ge 1$, nhỏ hơn nhiều so với cận $125$. Một chương trình xác nhận phép đếm với $n \le 12$.
:::

::: solution exr:hypc-two-sets
Với $\rho = 0$, các điểm $x$ và $y$ độc lập, và xác suất là $\alpha \beta$. Cho $0 < \rho \le 1$. Xác suất là $\mathbb{E}[1_A(x) 1_B(y)]$. Phần 2 của @thm:hypc-main với $r = s = \rho$ áp dụng được, vì $\rho^2 \le r s$. Kết hợp với @exr:hypc-indicator-norm, ta được
$$ \Pr[x \in A, \ y \in B] \le \lVert 1_A \rVert_{1 + \rho} \, \lVert 1_B \rVert_{1 + \rho} = (\alpha \beta)^{1/(1 + \rho)} . $$

Cho $\alpha, \beta > 0$. Cận này nhỏ hơn $\alpha$ khi và chỉ khi $\beta^{1/(1 + \rho)} < \alpha^{\rho/(1 + \rho)}$, tức là khi và chỉ khi $\beta < \alpha^\rho$. Tương tự, nó nhỏ hơn $\beta$ khi và chỉ khi $\alpha < \beta^\rho$. Vậy nó tốt hơn $\min(\alpha, \beta)$ khi và chỉ khi $\beta < \alpha^\rho$ và $\alpha < \beta^\rho$. Với $\alpha = \beta < 1$ và $\rho < 1$, điều này luôn đúng. Với $\rho = 1$, điều này không bao giờ đúng.
:::

::: solution exr:hypc-level-one-sharp
Theo @prop:nstb-stability, $\operatorname{Stab}_\rho[1_A] = \sum_S \rho^{\lvert S \rvert} \hat{1}_A(S)^2$. Mọi số hạng đều không âm khi $\rho \ge 0$. Giữ lại các số hạng có $\lvert S \rvert \le 1$: hệ số $\hat{1}_A(\emptyset) = \alpha$ cho $\alpha^2$, và mức $1$ cho $\rho W^1[1_A]$.

Kết hợp với @prop:hypc-small-set, với mỗi $0 < \rho \le 1$ ta được
$$ W^1[1_A] \le \frac{\alpha^{2/(1 + \rho)} - \alpha^2}{\rho} . $$
Khi $\rho \to 0^+$, vế phải tiến tới đạo hàm của $\rho \mapsto \alpha^{2/(1 + \rho)} = \exp(2 \ln \alpha / (1 + \rho))$ tại $\rho = 0$. Đạo hàm này là $\alpha^2 \cdot (-2 \ln \alpha) = 2 \alpha^2 \ln(1/\alpha)$. Cận đúng với mỗi $\rho$, nên nó đúng ở giới hạn.

@prop:hypc-level-k với $k = 1$ cho $2e \, \alpha^2 \ln(1/\alpha)$, lớn hơn $e$ lần. Nó cũng cần $\alpha \le e^{-1/2}$, trong khi chứng minh này dùng được với mọi $0 < \alpha < 1$. Chứng minh của @prop:hypc-level-k cũng đặt thừa số $\rho^k$ trước mức $0$. Vì vậy nó không trừ đi $\alpha^2$, và cận của nó tăng vô hạn khi $\rho \to 0$.
:::

::: solution exr:hypc-q-moments
Vì $x_i^2 = 1$ nên $S^2 = n + 2 \sum_{i < j} x_i x_j$, và điều này cho công thức của $Q_n$. Vậy
$$ \mathbb{E}[Q_n^4] = \frac{\mathbb{E}[(S^2 - n)^4]}{16 \binom{n}{2}^2} , \qquad \Pr[S = n - 2j] = \binom{n}{j} 2^{-n} . $$
Với $n = 3$: $S^2 - 3$ bằng $6$ với xác suất $\frac{1}{4}$ và bằng $-2$ với xác suất $\frac{3}{4}$. Vậy $\mathbb{E}[(S^2 - 3)^4] = 324 + 12 = 336$, và $\mathbb{E}[Q_3^4] = 336/144 = \frac{7}{3}$. Tính tổng tương tự với các giá trị $n$ khác, ta được bảng sau.

| $n$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| $\mathbb{E}[Q_n^4]$ | $\frac{7}{3}$ | $\frac{14}{3}$ | $\frac{32}{5}$ | $\frac{23}{3}$ | $\frac{181}{21}$ | $\frac{131}{14}$ | $\frac{179}{18}$ | $\frac{469}{45}$ | $\frac{119}{11}$ | $\frac{368}{33}$ |

Các giá trị tăng từ $2.33$ đến $11.15$, nhỏ hơn nhiều so với $81$. Phép đếm của @exr:hypc-sixth, mở rộng tới $8$ thừa số, cho $\mathbb{E}[(S^2 - n)^4] = 60 n^4 - 312 n^3 + 524 n^2 - 272 n$. Chia cho $4 n^2 (n - 1)^2$, ta được
$$ \mathbb{E}[Q_n^4] = \frac{15 n^2 - 63 n + 68}{n (n - 1)} , $$
và giá trị này tiến tới $15$. Một chương trình kiểm tra bảng, cả hai công thức và các giá trị của $\mathbb{E}[S^8]$ bằng phép duyệt toàn bộ với $n \le 12$.
:::

::: solution exr:hypc-nonzero
Đặt $Z = \{x : f(x) \ne 0\}$. Vì $f^2 = f^2 1_Z$ nên bất đẳng thức Cauchy-Schwarz cho
$$ \mathbb{E}[f^2]^2 = \mathbb{E}[f^2 1_Z]^2 \le \mathbb{E}[f^4] \, \Pr[Z] \le 9^k \, \mathbb{E}[f^2]^2 \, \Pr[Z] . $$
Vì $f \ne 0$ nên $\mathbb{E}[f^2] > 0$, và sau khi chia ta được $\Pr[Z] \ge 9^{-k}$. Đây là @cor:hypc-anticoncentration với $\theta = 0$. @lem:dsen-nonzero cho cận tốt hơn $2^{-k}$, và cận này chặt với $\prod_{i \le k} (1 + x_i)$. Chứng minh ở đây chỉ dùng mômen bậc bốn. Vì vậy, cùng với phần 1 của @prop:hypc-biased, nó cũng cho $\Pr[F \ne 0] \ge (\lambda/9)^k$ với các biến của @sec:hypc-biased.
:::

::: solution exr:hypc-triangles
Mỗi số hạng $x_{ij} x_{jk} x_{ik}$ là đặc trưng của tập ba cạnh của tam giác. Các tam giác khác nhau có các tập cạnh khác nhau, nên $f$ là một tổng của $\binom{m}{3}$ đặc trưng khác nhau, mỗi đặc trưng có hệ số $1$. Vậy $f$ có bậc $3$, và đẳng thức Parseval cho $\mathbb{E}[f^2] = \binom{m}{3}$.

@prop:hypc-tail với $k = 3$ áp dụng được khi $t \ge (2e)^{3/2} \approx 12.7$, nên áp dụng được với $t = 100$. Nó cho
$$ \Pr\Big[ \lvert f \rvert \ge 100 \binom{m}{3}^{1/2} \Big] \le \exp\Big( -\frac{3}{2e} \cdot 100^{2/3} \Big) = e^{-11.889} \approx 6.87 \cdot 10^{-6} . $$
Trung bình của $f$ là $0$, nên bất đẳng thức Chebyshev cho $1/100^2 = 10^{-4}$. Cận không phụ thuộc vào $m$. Khi $\binom{m}{3} < 10^4$, biến cố là rỗng, vì $\lvert f \rvert \le \binom{m}{3}$. Một chương trình kiểm tra $\mathbb{E}[f^2]$ và bậc với $m \le 5$.
:::

::: solution exr:hypc-duality
Viết $T = T_\rho$. Theo @prop:nstb-noise-operator, $\mathbb{E}[g \cdot T f] = \sum_S \rho^{\lvert S \rvert} \hat{f}(S) \hat{g}(S) = \mathbb{E}[f \cdot T g]$ với mọi $f$ và $g$.

Giả sử cận thứ nhất đúng, và cho trước $g$. Nếu $T g = 0$ thì không có gì phải chứng minh. Trong trường hợp còn lại, lấy $f = T g / \lVert T g \rVert_2$, với $\lVert f \rVert_2 = 1$. Theo bất đẳng thức Hölder (@thm:lsp-holder),
$$ \lVert T g \rVert_2 = \mathbb{E}[f \cdot T g] = \mathbb{E}[g \cdot T f] \le \lVert g \rVert_{q'} \lVert T f \rVert_q \le \lVert g \rVert_{q'} . $$

Giả sử cận thứ hai đúng, và cho trước $f$. Nếu $T f = 0$ thì không có gì phải chứng minh. Trong trường hợp còn lại, đặt $u = T f$ và $g = \operatorname{sgn}(u) \lvert u \rvert^{q - 1}$. Khi đó $g u = \lvert u \rvert^q$ và $\lvert g \rvert^{q'} = \lvert u \rvert^q$, vì $(q - 1) q' = q$. Vậy $\lVert g \rVert_{q'} = \lVert u \rVert_q^{q - 1}$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \lVert u \rVert_q^q = \mathbb{E}[g \cdot T f] = \mathbb{E}[f \cdot T g] \le \lVert f \rVert_2 \lVert T g \rVert_2 \le \lVert f \rVert_2 \lVert u \rVert_q^{q - 1} . $$
Chia cho $\lVert u \rVert_q^{q - 1} > 0$.

Với $q = 3$, @thm:hypc-main cho cặp $(2, 3)$ với $\rho = 1/\sqrt{2}$, và $q' = \frac{3}{2}$. Vậy $\lVert T_\rho g \rVert_2 \le \lVert g \rVert_{3/2}$ với $\rho = 1/\sqrt{2}$, và đây là @thm:hypc-main cho $(\frac{3}{2}, 2)$ với cùng $\rho^*$.
:::

::: solution exr:hypc-leave-set
Theo @prop:hypc-small-set, $\Pr[y \in A \mid x \in A] \le \alpha^{(1 - \rho)/(1 + \rho)}$. Ở đây, phân phối đều trên $A$ chính là phân phối của $x$ với điều kiện $x \in A$. Với $\rho = \frac{1}{2}$, số mũ là $\frac{1}{3}$, và cận là $2^{-20/3} \approx 0.00984$.

Cận không vượt quá $\frac{1}{2}$ khi và chỉ khi $20 (1 - \rho)/(1 + \rho) \ge 1$, tức là khi và chỉ khi $\rho \le \frac{19}{21} \approx 0.905$. Với $\rho = \frac{19}{21}$, mỗi bit bị lật với xác suất $(1 - \rho)/2 = \frac{1}{21} \approx 0.048$. Vậy một bước đi đổi khoảng một bit trong $21$ bit sẽ rời khỏi $A$ với xác suất ít nhất là $\frac{1}{2}$.
:::

::: solution exr:hypc-unbounded
Đặt $\rho^* = \sqrt{(p - 1)/(q - 1)}$. Theo phần 2 của @thm:hypc-two-point, có một $\varepsilon > 0$ sao cho
$$ c = \frac{\lVert 1 + \rho \varepsilon x \rVert_q}{\lVert 1 + \varepsilon x \rVert_p} > 1 . $$
Cho $f = \prod_{i \le n} (1 + \varepsilon x_i)$. Khi đó $T_\rho f = \prod_{i \le n} (1 + \rho \varepsilon x_i)$, theo @ex:hypc-point. Với một tích $\prod_i u_i(x_i)$ của các hàm theo các tọa độ khác nhau, $\mathbb{E}[\prod_i \lvert u_i \rvert^r] = \prod_i \mathbb{E}[\lvert u_i \rvert^r]$, nên chuẩn bậc $r$ của tích là tích của các chuẩn. Vậy $\lVert T_\rho f \rVert_q / \lVert f \rVert_p = c^n$, và đại lượng này tiến tới vô cùng, nên không có $C$ nào dùng được với mọi $n$.

Với $p = 2$, $q = 4$, $\rho = 0.7$ và $\varepsilon = 0.2$: $\mathbb{E}[(1 + 0.14 x)^4] = 1 + 6 \cdot 0.0196 + 0.14^4 = 1.11798416$, nên tử số là $1.028274$. Mẫu số là $\sqrt{1.04} \approx 1.019804$. Vậy $c \approx 1.008306$, $c^{100} \approx 2.287$ và $c^{1000} \approx 3911$. Một chương trình xác nhận các số này.
:::

::: solution exr:hypc-three-k
Nếu $f = 0$ thì cả hai vế bằng $0$. Trong trường hợp còn lại, áp dụng bất đẳng thức Hölder với các số mũ $\frac{3}{2}$ và $3$ cho $\lvert f \rvert^{2/3}$ và $\lvert f \rvert^{4/3}$:
$$ \mathbb{E}[f^2] \le \mathbb{E}[\lvert f \rvert]^{2/3} \, \mathbb{E}[f^4]^{1/3} \le \lVert f \rVert_1^{2/3} \, 9^{k/3} \, \mathbb{E}[f^2]^{2/3} . $$
Bước thứ hai là @lem:hypc-bonami. Chia cho $\mathbb{E}[f^2]^{2/3} > 0$ và nâng lên lũy thừa $3$: $\mathbb{E}[f^2] \le 9^k \lVert f \rVert_1^2$. Lấy căn bậc hai.

Với $f = \prod_{i \le k} (1 + x_i)$, xem như một hàm của $k$ bit đầu tiên, $f$ bằng $2^k$ tại một điểm trong $2^k$ điểm và bằng $0$ tại các điểm còn lại. Vậy $\lVert f \rVert_1 = 1$ và $\lVert f \rVert_2 = (4^k/2^k)^{1/2} = 2^{k/2}$. Tỉ số là $2^{k/2} \approx 1.414^k$. Vậy hằng số $c$ tốt nhất với $\lVert f \rVert_2 \le c^k \lVert f \rVert_1$ cho mọi $k$ ít nhất là $\sqrt{2}$. Nó không vượt quá $e$, theo phần 3 của @prop:hypc-norms, mà chứng minh của phần này dùng định lý đầy đủ.
:::

::: solution exr:hypc-reverse
*Phần 1.* Theo định nghĩa, $\binom{r}{2j} = r (r - 1) \prod_{i=2}^{2j-1} (r - i) / (2j)!$. Tích này có $2j - 2$ thừa số, một số chẵn, nên nó bằng $\prod_{i=2}^{2j-1} (i - r) = B_j(r)$. Ngoài ra $r - 1 = -(1 - r)$. Điều này cho công thức. Với $j = 1$, tích là rỗng và $B_1 = 1$. Mỗi thừa số $i - r$ có $i \ge 2 > r$, nên $B_j(r) > 0$.

*Phần 2.* Nếu $b = 0$ thì cả hai vế bằng $a$. Trong trường hợp còn lại, chia cả hai vế cho $a$, và đặt $\varepsilon = b/a$, với $0 < \lvert \varepsilon \rvert < 1$. Vì $p > q$ nên $\rho < 1$, do đó $\lvert \rho \varepsilon \rvert < 1$. Cả hai hàm đều dương, và chuỗi nhị thức (@thm:binomial-series, và với số mũ thực là Bước 2 của chứng minh @thm:hypc-two-point) hội tụ tuyệt đối. Các số hạng lẻ có trung bình $0$, nên
$$ \begin{aligned} \mathbb{E}[(1 + \varepsilon x)^p] &= 1 + \sum_{j \ge 1} \binom{p}{2j} \varepsilon^{2j} , \\ \mathbb{E}[(1 + \rho \varepsilon x)^q] &= 1 + t , \quad t = \sum_{j \ge 1} \binom{q}{2j} \rho^{2j} \varepsilon^{2j} . \end{aligned} $$
Ở đây $1 + t > 0$. Vì $\theta = p/q > 1$, hàm lồi $(1 + u)^\theta$ nằm phía trên tiếp tuyến của nó tại $0$ khi $u \ge -1$. Vậy
$$ \lVert 1 + \rho \varepsilon x \rVert_q^p = (1 + t)^{p/q} \ge 1 + \sum_{j \ge 1} \frac{p}{q} \binom{q}{2j} \rho^{2j} \varepsilon^{2j} . $$
Chỉ cần chỉ ra rằng $\frac{p}{q} \binom{q}{2j} \rho^{2j} \ge \binom{p}{2j}$ với mỗi $j \ge 1$. Khi đó vế phải ít nhất là $\lVert 1 + \varepsilon x \rVert_p^p$, và căn bậc $p$, với $p > 0$, giữ nguyên thứ tự.

Theo phần 1 và $(1 - q) \rho^2 = 1 - p$,
$$ \begin{aligned} \frac{p}{q} \binom{q}{2j} \rho^{2j} &= -\frac{p (1 - q) \rho^{2j} B_j(q)}{(2j)!} = -\frac{p (1 - p) \rho^{2j - 2} B_j(q)}{(2j)!} , \\ \binom{p}{2j} &= -\frac{p (1 - p) B_j(p)}{(2j)!} . \end{aligned} $$
Vậy khẳng định là $\rho^{2j - 2} B_j(q) \le B_j(p)$. Với $j = 1$, cả hai vế bằng $1$. Với $j \ge 2$, viết $\rho^{2j-2}$ thành một tích của $2j - 2$ thừa số $\sqrt{1 - p}/\sqrt{1 - q}$, mỗi thừa số ứng với một $i$ từ $2$ đến $2j - 1$. Khẳng định trở thành $\prod_i h_i(q) \le \prod_i h_i(p)$, với $h_i(r) = (i - r)/\sqrt{1 - r}$. Mỗi $h_i$ dương trên $[0, 1)$, và
$$ h_i'(r) = \frac{(i - r) - 2 (1 - r)}{2 (1 - r)^{3/2}} = \frac{i - 2 + r}{2 (1 - r)^{3/2}} > 0 \qquad \text{với } i \ge 2 , \ 0 < r < 1 . $$
Vậy $h_i(q) < h_i(p)$ với mỗi $i$, vì $q < p$, và tích của các thừa số dương giữ nguyên thứ tự.

*Phần 3.* Cho $0 \le \rho < 1$, và lấy $f = 1_A$, $g = 1_B$ và $r = s = -\rho$. Khi đó $r, s \le 0$ và $\sqrt{r s} = \rho \le 1$. Số mũ $1 + r = 1 - \rho$ là dương, và như trong @exr:hypc-indicator-norm, $\lVert 1_A \rVert_{1 - \rho} = \alpha^{1/(1 - \rho)}$. Vậy $\Pr[x \in A, \ y \in B] = \mathbb{E}[1_A(x) 1_B(y)] \ge (\alpha \beta)^{1/(1 - \rho)}$. Một chương trình kiểm tra phần 1 một cách chính xác, và kiểm tra khẳng định theo từng số hạng cùng bất đẳng thức của phần 2 trên một lưới các giá trị của $p$, $q$ và $\varepsilon$.
:::

::: solution exr:hypc-lean-one-bit
Hai giá trị của $a + b x$ là $a + b$ và $a - b$. Đặt $u = a^2$ và $v = b^2$. Vế trái là $u^2 + 6 u v + v^2$ và vế phải là $9 (u + v)^2$, theo @exr:hypc-one-bit. Hiệu của chúng là $8 u^2 + 12 u v + 8 v^2 \ge 0$, một tổng các tích của những bình phương. Chiến thuật `nlinarith` tìm ra nó từ các gợi ý. Lean cùng Mathlib chấp nhận chứng minh này.

```lean
import Mathlib.Tactic

theorem bonami_one_bit (a b : ℝ) :
    ((a + b) ^ 4 + (a - b) ^ 4) / 2 ≤ 9 * (((a + b) ^ 2 + (a - b) ^ 2) / 2) ^ 2 := by
  nlinarith [sq_nonneg (a ^ 2 - b ^ 2), sq_nonneg (a * b), sq_nonneg a, sq_nonneg b,
    mul_nonneg (sq_nonneg a) (sq_nonneg b), pow_two_nonneg (a ^ 2), pow_two_nonneg (b ^ 2)]
```
:::
