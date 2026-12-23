---
title: "Các mở rộng compact"
source: content/N16-ergodic-theory/11-multiple-recurrence/07-fmr-compact-extensions.md
source_hash: "c1223784"
translator: agent
reviewed_by: ""
---

Trong trường hợp compact, quỹ đạo của $f$ ở lại gần hữu hạn hàm. Đối với một nhân tử, ta đòi hỏi điều này trên mỗi thớ, với cùng một danh sách hữu hạn cho mọi thớ. Như trước, $\mu_x$ là các độ đo có điều kiện của σ-đại số bất biến $\mathcal{Y}$. Ta viết $\lVert f \rVert_x$ cho chuẩn của $f$ trong $L^2(\mu_x)$. Theo @eq:edc-fiber-norm, với hầu mọi $x$ ta có
$$ \lVert U^n f \rVert_x = \lVert f \rVert_{T^n x} \qquad \text{với mọi } n \in \mathbb{Z} . $$ {#eq:fmr-move-fiber}

::: definition def:fmr-compact-extension (Mở rộng compact)
1. Một hàm đo được bị chặn $f$ là một **hàm hầu tuần hoàn có điều kiện** trên $\mathcal{Y}$ nếu với mỗi $\varepsilon > 0$ có các hàm bị chặn $g_1, \dots, g_r$ sao cho với hầu mọi $x$
$$ \min_{1 \le i \le r} \lVert U^n f - g_i \rVert_x < \varepsilon \qquad \text{với mọi } n \in \mathbb{Z} . $$ {#eq:fmr-cap}
2. Một σ-đại số bất biến $\mathcal{Z}$ với $\mathcal{Y} \subseteq \mathcal{Z}$ là một **mở rộng compact** của $\mathcal{Y}$ nếu các hàm hầu tuần hoàn có điều kiện trong $L^2(X, \mathcal{Z}, \mu)$ trù mật trong không gian này.
:::

Danh sách $g_1, \dots, g_r$ là một lưới cho $f$ với sai số $\varepsilon$. Danh sách này không phụ thuộc vào $x$ hay $n$, nhưng chỉ số của $g_i$ gần nhất thì có. Với $\mathcal{Y}$ tầm thường, điều kiện nói rằng quỹ đạo của $f$ hoàn toàn bị chặn. Việc thay đổi $f$ trên một tập có độ đo không thì không làm thay đổi gì, theo phần 1 của @lem:edc-constant.

::: example ex:fmr-skew-net (Một lưới cho tích lệch)
Cho $F(x, y) = (x + \alpha, y + x)$, cho $\mathcal{Y}$ là σ-đại số của tọa độ thứ nhất, và $f(x, y) = e^{2\pi i y}$. Độ đo $\mu_x$ là độ đo đều trên đường tròn nằm trên $x$. Theo @eq:fmr-skew-powers, $U^n f = z \, e^{2\pi i y}$ với $z = e^{2\pi i (nx + n(n-1)\alpha/2)}$, và $z$ là hằng trên đường tròn này. Lấy $r$ hàm $g_i = e^{2\pi i \cdot i/r} \, e^{2\pi i y}$. Khi đó $\lVert U^n f - g_i \rVert_x = \lvert z - e^{2\pi i \cdot i/r} \rvert$. Có một $i$ làm cho số này không quá $2 \sin \frac{\pi}{2r}$. Với $r = 7$ cận này là $0.445\ldots$, nên bảy hàm tạo thành một lưới với sai số $\frac12$. Trong $L^2(\mu)$ quỹ đạo của $f$ không có lưới hữu hạn nào, vì các hàm $U^n f$ trực giao với nhau.
:::

::: lemma lem:fmr-ap-algebra (Một đại số)
Các hàm hầu tuần hoàn có điều kiện trên $\mathcal{Y}$ tạo thành một không gian vectơ chứa mọi hàm bị chặn đo được theo $\mathcal{Y}$. Cùng với $f$ và $f'$, không gian này chứa $f f'$, $\overline{f}$, $U f$ và $U^{-1} f$.
:::

::: proof
*Các hàm của nhân tử.* Cho $h$ đo được theo $\mathcal{Y}$ với $\lvert h \rvert \le c$. Với hầu mọi $x$ và mọi $n \in \mathbb{Z}$, hàm $U^n h$ là hằng hầu khắp nơi đối với $\mu_x$ (@lem:edc-constant), và hằng số này nằm trong đĩa bán kính $c$. Hữu hạn số của đĩa này, xem như các hàm hằng, tạo thành một lưới cho $h$.

*Tổng, liên hợp và phép dịch.* Các tổng của các hàm thuộc hai lưới tạo thành một lưới cho $f + f'$, và các sai số cộng lại với nhau. Một bội của một lưới là một lưới cho bội tương ứng của $f$. Các liên hợp của một lưới tạo thành một lưới cho $\overline{f}$. Một lưới cho $f$ cũng là một lưới cho $Uf$ và $U^{-1}f$, vì @eq:fmr-cap đúng với mọi $n \in \mathbb{Z}$.

*Tích.* Cho $\lvert f \rvert \le c$ và $\lvert f' \rvert \le c'$. Cho $g_1, \dots, g_r$ là một lưới cho $f$. Thay mỗi giá trị của $g_i$ bởi điểm gần nó nhất trong đĩa bán kính $c$. Việc này không làm tăng khoảng cách nào tới một điểm của đĩa, nên các hàm mới vẫn là một lưới với cùng sai số. Do đó ta có thể giả sử $\lvert g_i \rvert \le c$. Cho $g'_1, \dots, g'_s$ là một lưới cho $f'$. Khi đó
$$ \lVert U^n f \, U^n f' - g_i g'_j \rVert_x \le c' \, \lVert U^n f - g_i \rVert_x + c \, \lVert U^n f' - g'_j \rVert_x . $$
Vậy các tích $g_i g'_j$ tạo thành một lưới cho $f f'$, với sai số nhỏ tùy ý.
:::

Một hàm chỉ thị trong $L^2(X, \mathcal{Z}, \mu)$ chỉ ở gần các hàm hầu tuần hoàn có điều kiện. Nếu ta bỏ đi một số thớ, thì nó trở thành một hàm như vậy.

::: lemma lem:fmr-smaller-set (Một tập nhỏ hơn)
Cho $\mathcal{Z}$ là một mở rộng compact của $\mathcal{Y}$, và cho $A \in \mathcal{Z}$ với $\mu(A) > 0$. Khi đó có một tập $D \in \mathcal{Y}$ sao cho $A' = A \setminus D$ có độ đo $\mu(A') \ge \frac12 \mu(A)$, và $1_{A'}$ hầu tuần hoàn có điều kiện trên $\mathcal{Y}$.
:::

::: proof
*Tập cần tìm.* Với mỗi $l \ge 1$, chọn một hàm hầu tuần hoàn có điều kiện $f_l$ với $\lVert 1_A - f_l \rVert^2 \le \frac{\mu(A)}{l^2 2^{l+1}}$. Đặt $q_l = \mathbb{E}[\lvert 1_A - f_l \rvert^2 \mid \mathcal{Y}]$ và $D_l = \{ q_l \ge \frac{1}{l^2} \}$. Theo bất đẳng thức Markov, $\mu(D_l) \le l^2 \int q_l \, d\mu \le 2^{-l-1} \mu(A)$. Hợp $D$ của các tập $D_l$ thuộc $\mathcal{Y}$, và $\mu(D) \le \frac12 \mu(A)$.

*Lưới.* Cho $\varepsilon > 0$, và lấy $l$ với $\frac2l \le \varepsilon$. Cho $g_1, \dots, g_r$ là một lưới cho $f_l$ với sai số $\frac1l$. Ta chỉ ra rằng $0, g_1, \dots, g_r$ là một lưới cho $1_{A'}$ với sai số $\varepsilon$. Những điều sau đây đúng với hầu mọi $x$ và mọi $n \in \mathbb{Z}$. Theo @eq:fmr-move-fiber, ta có thể tính chuẩn của $U^n(\,\cdot\,)$ đối với $\mu_x$ trên thớ của $T^n x$. Hàm $1_D$ là hằng trên thớ đó.

- Nếu $T^n x \in D$, thì $1_{A'} = 0$ hầu khắp nơi đối với $\mu_{T^n x}$. Vậy $\lVert U^n 1_{A'} - 0 \rVert_x = 0$.
- Nếu $T^n x \notin D$, thì $1_{A'} = 1_A$ hầu khắp nơi đối với $\mu_{T^n x}$. Vậy $\lVert U^n 1_{A'} - U^n f_l \rVert_x^2 = \lVert 1_A - f_l \rVert_{T^n x}^2 = q_l(T^n x) < \frac{1}{l^2}$. Với một $i$ nào đó ta có $\lVert U^n f_l - g_i \rVert_x < \frac1l$, và khi đó $\lVert U^n 1_{A'} - g_i \rVert_x < \frac2l \le \varepsilon$.
:::

Bây giờ cố định một điểm $x$. Các tập $T^{-jn}A$ với $j = 0, 1, 2, \dots$ ở gần hữu hạn hàm trên thớ của $x$. Vì thế ta tô màu số $j$ theo hàm gần nhất. Hai số cùng một màu cho hai tập gần như bằng nhau trên thớ, và định lý van der Waerden tìm ra một cấp số cộng cùng một màu (@fig:fmr-compact-extension).

::: figure fig:fmr-compact-extension {fig=n16-fmr-compact-extension width=0.95}
Lưới của @ex:fmr-skew-net trên một thớ, với $\alpha = \sqrt2 - 1$, $x = 0$ và $n = 1$. Góc của $U^j f$ là $j(j-1)\alpha/2$ modulo $1$. Màu của $j$ là góc gần nhất trong $7$ góc cách đều nhau. Các điểm có vòng tròn bao quanh là cấp số cộng ba số hạng đầu tiên cùng một màu.
:::

::: theorem thm:fmr-compact-extension (Các mở rộng compact)
Cho $(X, \mathcal{B}, \mu, T)$ là chuẩn, khả nghịch và ergodic. Cho $\mathcal{Z}$ là một mở rộng compact của $\mathcal{Y}$. Nếu $\mathcal{Y}$ là SZ, thì $\mathcal{Z}$ là SZ.
:::

::: proof
Cho $A \in \mathcal{Z}$ với $\mu(A) > 0$, và cho $k \ge 2$. Với $k = 1$ không có gì phải chứng minh. Các trung bình trong @eq:fmr-positive không tăng nếu ta lấy một tập nhỏ hơn. Vậy theo @lem:fmr-smaller-set ta có thể giả sử $1_A$ hầu tuần hoàn có điều kiện.

*Các lựa chọn.* Đặt $\delta = \mu(A)$, và chọn $\varepsilon > 0$ với $16(k-1)\varepsilon^2 \le \delta$. Cho $g_1, \dots, g_r$ là một lưới cho $1_A$ với sai số $\varepsilon$. Đặt $K = W(r, k)$, tức là số van der Waerden (@cor:prc-vdw-finite). Nó có tính chất sau: với mỗi cách tô $\{0, 1, \dots, K - 1\}$ bằng $r$ màu có $a \ge 0$ và $d \ge 1$ sao cho $a, a + d, \dots, a + (k-1)d$ nhỏ hơn $K$ và có cùng một màu. Đặt $B = \{ \mathbb{E}[1_A \mid \mathcal{Y}] > \frac\delta2 \}$. Đây là một tập của $\mathcal{Y}$. Vì $\delta = \int \mathbb{E}[1_A \mid \mathcal{Y}] \, d\mu \le \mu(B) + \frac\delta2$, ta có $\mu(B) > 0$.

*Một thớ.* Cho $n \ge 1$ và $V_n = B \cap T^{-n}B \cap \dots \cap T^{-(K-1)n}B$. Với hầu mọi $x \in V_n$ và mọi $j < K$ ta có $\mu_x(T^{-jn}A) = \mu_{T^{jn}x}(A) > \frac\delta2$. Tô màu $i$ cho $j$ nếu $i$ là chỉ số nhỏ nhất với $\lVert U^{jn} 1_A - g_i \rVert_x < \varepsilon$. Cho $a, a + d, \dots, a + (k-1)d$ là một cấp số cộng cùng một màu. Khi đó với $s < k$
$$ \mu_x\big( T^{-an}A \mathbin{\triangle} T^{-(a+sd)n}A \big) = \lVert U^{an} 1_A - U^{(a+sd)n} 1_A \rVert_x^2 < 4\varepsilon^2 . $$
Từ $T^{-an}A$ ta bỏ đi các điểm nằm ngoài ít nhất một trong $k - 1$ tập còn lại. Điều này cho
$$ \mu_x\Big( \bigcap_{s<k} T^{-(a+sd)n}A \Big) \ge \frac\delta2 - 4(k-1)\varepsilon^2 \ge \frac\delta4 . $$ {#eq:fmr-one-fiber}

*Mọi thớ.* Cặp $(a, d)$ phụ thuộc vào $x$. Vì thế ta lấy tổng trên mọi cặp với $a \ge 0$, $d \ge 1$ và $a + (k-1)d < K$. Với hầu mọi $x \in V_n$, tổng của các vế trái của @eq:fmr-one-fiber ít nhất là $\frac\delta4$. Ta lấy tích phân trên $V_n$. Đặt $p(m) = \mu(A \cap T^{-m}A \cap \dots \cap T^{-(k-1)m}A)$. Vì $T^{an}$ bảo toàn $\mu$, tích phân của số hạng ứng với $(a, d)$ không quá $p(dn)$. Có không quá $K$ số $a$ cho mỗi $d$, nên
$$ K \sum_{d=1}^{K-1} p(dn) \ge \frac\delta4 \, \mu(V_n) . $$ {#eq:fmr-all-fibers}

*Các trung bình.* Cộng các bất đẳng thức này với $n = 1, \dots, N$. Mỗi số nguyên $m \le KN$ có dạng $dn$ với không quá $K$ cặp $(d, n)$ có $d < K$. Vậy
$$ \frac{1}{KN} \sum_{m=1}^{KN} p(m) \ge \frac{\delta}{4K^3} \cdot \frac1N \sum_{n=1}^{N} \mu(V_n) . $$ {#eq:fmr-compact-bound}
Vì $\mathcal{Y}$ là SZ và $\mu(B) > 0$, giới hạn dưới của vế phải là dương: hãy dùng @eq:fmr-positive cho $B$ và độ dài $K$. Các trung bình của $p$ tới những số khác $KN$ chỉ sai khác với các trung bình này một thừa số dần tới $1$. Vậy giới hạn dưới của các trung bình của $p(n)$ là dương.
:::

Để có các cấp số cộng $k$ số hạng trong $\mathcal{Z}$, ta đã dùng các cấp số cộng $W(r, k)$ số hạng trong $\mathcal{Y}$. Vì lý do này, định nghĩa của một σ-đại số SZ nói về mọi độ dài cùng một lúc.

::: check chk:fmr-compact-extensions
1. Cho $\mathcal{Y} = \mathcal{B}$. Những hàm nào hầu tuần hoàn có điều kiện?
2. Cho $\delta = 0.1$ và $k = 3$. Trong chứng minh, $\varepsilon$ có thể lớn đến mức nào? Trong @ex:fmr-skew-net, bao nhiêu hàm $g_i$ cho sai số này?
3. Vì sao chứng minh lấy tổng trên mọi cặp $(a, d)$ mà không lấy cặp ứng với $x$?
:::
