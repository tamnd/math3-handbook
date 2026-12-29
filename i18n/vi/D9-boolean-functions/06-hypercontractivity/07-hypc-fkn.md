---
title: "Định lý Friedgut-Kalai-Naor"
source: content/D9-boolean-functions/06-hypercontractivity/07-hypc-fkn.md
source_hash: "8055cb98"
translator: agent
reviewed_by: ""
---

Một hàm Boole $f : \{-1, 1\}^n \to \{-1, 1\}$ có toàn bộ trọng lượng ở mức $1$ là một hàm độc tài hoặc một hàm phản độc tài. Để thấy điều này, cho $W^1[f] = 1$. Theo đẳng thức Parseval (@thm:wcub-parseval), $f = \ell$, với $\ell = \sum_i a_i x_i$ và $a_i = \hat{f}(\{i\})$. Khi đó $\sum_i a_i^2 = 1$, và $\mathbb{E}[\ell^4] = 1$ vì $\ell^4 = f^4 = 1$. Vậy @eq:hypc-linear cho $1 = 3 - 2 \sum_i a_i^4$, tức là $\sum_i a_i^4 = 1 = \sum_i a_i^2$. Mỗi $a_i^2 \le 1$, nên $a_i^4 \le a_i^2$, và đẳng thức chỉ xảy ra khi $a_i^2 \in \{0, 1\}$. Do đó một $a_i$ bằng $\pm 1$ và mọi $a_i$ khác bằng $0$.

Nếu trọng lượng ở mức $1$ chỉ gần $1$ thì sao? Lấy $f(x) = \operatorname{sgn}(9 x_1 + x_2 + \dots + x_{21})$. Tổng của $20$ số hạng nhỏ là một số chẵn, nên đối số của $\operatorname{sgn}$ không bao giờ bằng $0$, và $f$ bằng $x_1$, trừ khi tổng này có giá trị tuyệt đối ít nhất là $10$. Tính chính xác các tổng hệ số nhị thức, ta được $\hat{f}(\{1\}) \approx 0.958611$ và $\hat{f}(\{j\}) \approx 0.0221786$ với $j \ge 2$. Vậy $W^1[f] \approx 0.928772$, trọng lượng nằm ngoài mức $1$ là $\varepsilon \approx 0.071228$, và $\Pr[f(x) \ne x_1] = (1 - \hat{f}(\{1\}))/2 \approx 0.0207$, khoảng $0.29 \, \varepsilon$.

::: theorem thm:hypc-fkn (Định lý Friedgut-Kalai-Naor) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $n \ge 1$, cho $f : \{-1, 1\}^n \to \{-1, 1\}$, và cho $\varepsilon \ge 0$ với $W^1[f] \ge 1 - \varepsilon$. Khi đó có một chỉ số $i$ và một dấu $s \in \{-1, 1\}$ sao cho
$$ \Pr\big[ f(x) \ne s \, x_i \big] \le 14 \, \varepsilon . $$
:::

Đây là **định lý Friedgut-Kalai-Naor**. Kế hoạch chứng minh có bốn bước.

1. Nếu $\varepsilon \ge \frac{1}{28}$, cận $14 \varepsilon \ge \frac{1}{2}$ đúng với một trong hai hàm $x_1$ và $-x_1$.
2. Phương sai của $\ell^2$ kiểm soát hệ số lớn nhất $\max_i \lvert a_i \rvert$.
3. Vì $f^2 = 1$, hàm $\ell^2 - 1$ phân tích thành $(\ell - f)(\ell + f)$, và thừa số thứ nhất của nó nhỏ trong $L^2$.
4. Bổ đề Bonami cho bậc $2$ biến chuẩn $L^{4/3}$ nhỏ này thành một phương sai nhỏ.

::: proof
*Bước 1.* Với mỗi $i$, $\Pr[f(x) \ne x_i] + \Pr[f(x) \ne -x_i] = 1$, nên một trong hai số này không vượt quá $\frac{1}{2}$. Nếu $\varepsilon \ge \frac{1}{28}$ thì $\frac{1}{2} \le 14 \varepsilon$. Vậy từ đây trở đi $\varepsilon < \frac{1}{28}$. Cho $a_i = \hat{f}(\{i\})$, $\ell = \sum_i a_i x_i$, $W = W^1[f] = \mathbb{E}[\ell^2]$ và $\eta = 1 - W$, khi đó $0 \le \eta \le \varepsilon$. Theo đẳng thức Parseval, $\mathbb{E}[(f - \ell)^2]$ là trọng lượng của $f$ nằm ngoài mức $1$, tức là $\eta$.

*Bước 2.* Khai triển $\ell^2 = W + 2 \sum_{i < j} a_i a_j x_i x_j$. Các đặc trưng $x_i x_j$ là trực chuẩn, nên
$$ \operatorname{Var}[\ell^2] = 4 \sum_{i < j} a_i^2 a_j^2 = 2 \Big( W^2 - \sum_i a_i^4 \Big) . $$
Cho $M = \max_i \lvert a_i \rvert$. Khi đó $\sum_i a_i^4 \le M^2 \sum_i a_i^2 = M^2 W$, nên
$$ M^2 \ge W - \frac{\operatorname{Var}[\ell^2]}{2 W} . $$ {#eq:hypc-fkn-max}

*Bước 3.* Cho $g = \ell^2 - 1$. Trung bình của $\ell^2$ là $W$, và $\mathbb{E}[(\ell^2 - c)^2]$ nhỏ nhất tại $c = W$, nên $\operatorname{Var}[\ell^2] \le \mathbb{E}[g^2]$. Vì $f(x)^2 = 1$ với mọi $x$, $g = (\ell - f)(\ell + f)$. Áp dụng bất đẳng thức Hölder (@thm:lsp-holder) cho $\lvert \ell - f \rvert^{4/3}$ và $\lvert \ell + f \rvert^{4/3}$ với các số mũ $\frac{3}{2}$ và $3$:
$$ \lVert g \rVert_{4/3} \le \lVert \ell - f \rVert_2 \, \lVert \ell + f \rVert_4 \le \sqrt{\eta} \, \big( \lVert \ell \rVert_4 + \lVert f \rVert_4 \big) \le \sqrt{\eta} \, \big( 3^{1/4} + 1 \big) . $$
Bước ở giữa là bất đẳng thức Minkowski (@thm:lsp-minkowski). Bước cuối cùng dùng $\lVert f \rVert_4 = 1$ và $\mathbb{E}[\ell^4] \le 3 W^2 \le 3$, từ @eq:hypc-linear.

*Bước 4.* Hàm $g$ có bậc không quá $2$, nên @lem:hypc-bonami cho $\lVert g \rVert_4 \le 81^{1/4} \lVert g \rVert_2 = 3 \lVert g \rVert_2$. Bất đẳng thức Hölder với các số mũ $\frac{4}{3}$ và $4$ cho $\lVert g \rVert_2^2 = \mathbb{E}[\lvert g \rvert \cdot \lvert g \rvert] \le \lVert g \rVert_{4/3} \lVert g \rVert_4 \le 3 \lVert g \rVert_{4/3} \lVert g \rVert_2$. Vậy $\lVert g \rVert_2 \le 3 \lVert g \rVert_{4/3}$, kể cả khi $g = 0$, và cùng với Bước 3,
$$ \operatorname{Var}[\ell^2] \le \lVert g \rVert_2^2 \le 9 \big( 1 + 3^{1/4} \big)^2 \eta = C \eta , \qquad C = 9 \big( 1 + 3^{1/4} \big)^2 \approx 48.2778 . $$
Bây giờ chọn $i$ sao cho $\lvert a_i \rvert = M$ và $s$ sao cho $s \, a_i = M$. Vì $f(x) \, s x_i$ bằng $1$ ở nơi hai hàm trùng nhau và bằng $-1$ ở nơi khác, $\Pr[f(x) \ne s x_i] = (1 - \mathbb{E}[f(x) \, s x_i])/2 = (1 - M)/2$. Vì $0 \le M \le 1$, $1 - M \le 1 - M^2$. Cùng với @eq:hypc-fkn-max và $W = 1 - \eta \ge \frac{27}{28}$,
$$ \Pr[f(x) \ne s x_i] \le \frac{1 - M^2}{2} \le \frac{\eta}{2} \Big( 1 + \frac{C}{2 (1 - \eta)} \Big) \le \frac{\varepsilon}{2} \Big( 1 + \frac{28 C}{54} \Big) \le 13.02 \, \varepsilon . $$
:::

Các Bước 1, 3 và 4 dùng các giá trị $\pm 1$ của $f$, và Bước 3 dùng chúng một cách thiết yếu, qua $f^2 = 1$. Không có các giá trị này thì định lý không còn đúng: $(x_1 + x_2)/\sqrt{2}$ có toàn bộ trọng lượng ở mức $1$ và ở xa mọi $\pm x_i$ (@exr:hypc-real-fkn).

::: remark rem:hypc-fkn-constant (Hằng số 14 tốt đến mức nào)
Chứng minh cho $13.02 \, \varepsilon$ với $\varepsilon < \frac{1}{28}$, và $(1 + C/2) \, \varepsilon/2 \approx 12.57 \, \varepsilon$ khi $\varepsilon \to 0$. Chứng minh trong sách của O'Donnell [@odonnell2014, Section 9.1] dùng một cận cùng loại với @cor:hypc-anticoncentration cho bậc $2$ và chỉ nhắm tới $O(\varepsilon)$; nó cho $1601 \, \varepsilon$. Cận tốt nhất đã biết là $\frac{1}{4} \varepsilon + O(\varepsilon^2 \log(2/\varepsilon))$ [@odonnell2014, Theorem 5.33], [@jendrejoleszkiewiczwojtaszczyk2015]. Chứng minh của Định lý 5.33 trong sách đó bắt đầu từ một cận $O(\varepsilon)$, như cận ở trên. Các hàm trong [@odonnell2014, Exercise 5.36] cho thấy không thể thay thừa số $\frac{1}{4}$ bằng một số nhỏ hơn. Vậy $14$ còn xa giá trị đúng, nhưng chứng minh chỉ dùng bổ đề Bonami và các bất đẳng thức Hölder và Minkowski.
:::

@fig:hypc-fkn vẽ các hàm ngưỡng tuyến tính $\operatorname{sgn}(t x_1 + x_2 + \dots + x_{101})$ với $t$ lẻ. Khi $t$ tăng, khoảng cách tới $x_1$ tiến gần $\varepsilon/4$, hằng số tốt nhất. Định lý cho phép $14 \varepsilon$, lớn hơn khoảng $56$ lần.

::: figure fig:hypc-fkn {fig=d9-hypc-fkn width=0.85}
Khoảng cách $\Pr[f(x) \ne x_1]$ theo trọng lượng $\varepsilon = 1 - W^1[f]$ nằm ngoài mức $1$, với $f = \operatorname{sgn}(t x_1 + x_2 + \dots + x_{101})$ và $t = 1, 3, \dots, 45$ (các chấm), trên các thang lôgarit. Đường nét đứt là cận $14 \varepsilon$ của @thm:hypc-fkn, tới độ cao $\frac{1}{2}$, và đường nét liền là $\varepsilon/4$. Với $t \ge 21$, các chấm nằm cách đường nét liền không quá $15\%$.
:::

## Định lý Arrow với ít vòng quẩn

@prop:nstb-robust nói rằng một quy tắc bỏ phiếu có ít vòng quẩn có gần như toàn bộ trọng lượng ở mức $1$. Cùng với @thm:hypc-fkn, ta được một dạng của định lý Arrow, trong đó cho phép một vài vòng quẩn.

::: corollary cor:hypc-robust-arrow (Ít vòng quẩn buộc phải có một hàm độc tài) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $f : \{-1, 1\}^n \to \{-1, 1\}$ quyết định mỗi cặp trong ba cặp của một cuộc bầu cử có ba ứng viên, và cho $\varepsilon \ge 0$. Nếu trong mô hình văn hóa vô tư kết quả là hợp lý với xác suất ít nhất $1 - \varepsilon$, thì có $i$ và $s \in \{-1, 1\}$ sao cho $\Pr[f(x) \ne s x_i] \le 63 \, \varepsilon$.
:::

::: proof
Theo phần 2 của @prop:nstb-robust, $W^1[f] \ge 1 - \frac{9}{2} \varepsilon$. Áp dụng @thm:hypc-fkn với $\frac{9}{2} \varepsilon$ thay cho $\varepsilon$: $14 \cdot \frac{9}{2} = 63$.
:::

Với $\varepsilon = 0$, hệ quả cho $f = x_i$ hoặc $f = -x_i$. Bước 2 của chứng minh của @thm:nstb-arrow đi tới cùng kết luận đó.

::: check chk:hypc-fkn

1. Với $f = \operatorname{sgn}(9 x_1 + x_2 + \dots + x_{21})$, tại sao $\Pr[f(x) \ne x_1]$ bằng $\frac{1}{2} \Pr[\lvert x_2 + \dots + x_{21} \rvert \ge 10]$?
2. @thm:hypc-fkn nói gì với $\varepsilon = \frac{1}{10}$?
3. Trong Bước 4, tại sao chứng minh có thể dùng bổ đề Bonami cho $g$ nhưng không cho $f$?
:::
