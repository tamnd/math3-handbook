---
title: "Hình cầu không phải là một nhân tử"
source: content/N13-harmonic-analysis/12-kakeya/07-hkk-ball.md
source_hash: "f0d018a4"
translator: agent
reviewed_by: ""
---

## Câu hỏi

Trong một chiều, phép cắt các tần số theo một khoảng bị chặn trên $L^p$ với $1 < p < \infty$. Trong $\mathbb{R}^n$ điều đó cũng đúng với một nửa không gian và với một đa giác (@prop:hml-polygon). Một hình cầu là giới hạn của các đa giác có ngày càng nhiều cạnh. Hàm chỉ thị của nó có phải cũng là một nhân tử không? Các số trong Mục 6.9 đã tăng.

::: theorem thm:hkk-fefferman (Fefferman) {lean="none: new; Mathlib has no multipliers on Lp"}
Cho $n \ge 2$, $1 \le p \le \infty$, và cho $B$ là hình cầu đơn vị của $\mathbb{R}^n$. Hàm $1_B$ là một nhân tử trên $L^p$ khi và chỉ khi $p = 2$.
:::

Đây là **định lý nhân tử hình cầu** [@fefferman1971]. Theo quy tắc 4 của @prop:hml-rules nó đúng với mỗi hình cầu. Chứng minh có ba bước. Một hình cầu trong $\mathbb{R}^n$ dẫn đến một hình tròn. Một hình tròn lớn trông giống một nửa mặt phẳng ở gần mỗi điểm biên của nó. Vì vậy một cận cho hình tròn cho một cận chung cho các nửa mặt phẳng theo mọi hướng cùng một lúc. Cây cho thấy rằng không có cận nào như vậy.

## Từ hình cầu đến các nửa mặt phẳng

::: lemma lem:hkk-slices (Các lát cắt của một nhân tử) {lean="none: new; Mathlib has no multipliers on Lp"}
Cho $n \ge 2$, $1 < p < \infty$ và $m \in \mathcal{M}_p(\mathbb{R}^n)$. Cho $m$ là một hàm Borel bị chặn, liên tục tại $(\xi', 0)$ với hầu khắp $\xi' \in \mathbb{R}^{n-1}$. Khi đó $m_0(\xi') = m(\xi', 0)$ thuộc $\mathcal{M}_p(\mathbb{R}^{n-1})$ với $\lVert m_0 \rVert_{\mathcal{M}_p} \le \lVert m \rVert_{\mathcal{M}_p}$.
:::

Chứng minh (@exr:hkk-slices) thử $m$ với các hàm $f(x') \varphi(\varepsilon x_n)$. Các tần số của chúng ở gần siêu phẳng $\xi_n = 0$. Hàm $1_B$ liên tục tại mọi điểm không thuộc mặt cầu đơn vị, và lát cắt của nó là hàm chỉ thị của hình cầu đơn vị trong $\mathbb{R}^{n-1}$. Vậy nếu $1_B$ là một nhân tử với một $n \ge 3$ nào đó, thì hình tròn cũng cho một nhân tử với cùng $p$.

Với một vectơ đơn vị $v \in \mathbb{R}^2$ cho $P_v$ là toán tử có ký hiệu $1_{\{\xi \cdot v > 0\}}$, tức là phép cắt theo một nửa mặt phẳng.

::: lemma lem:hkk-meyer (Bổ đề Meyer) {lean="none: new; Mathlib has no multipliers on Lp"}
Cho $1 < p < \infty$, và cho $N$ là chuẩn của hàm chỉ thị của hình tròn đơn vị trong $\mathcal{M}_p(\mathbb{R}^2)$. Giả sử $N < \infty$. Khi đó với mọi vectơ đơn vị $v_1, \dots, v_J$ và mọi $f_1, \dots, f_J \in L^2 \cap L^p$
$$ \Big\lVert \Big( \sum_j |P_{v_j} f_j|^2 \Big)^{1/2} \Big\rVert_p \le C_p N \, \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p , $$ {#eq:hkk-meyer}
với một hằng số $C_p$ không phụ thuộc vào $J$, $v_j$ và $f_j$.
:::

Trong @fig:hkk-meyer ta thấy ý tưởng. Các hình tròn có bán kính $r$ và tâm $r v_j$ đều có gốc tọa độ trên biên. Khi $r \to \infty$ chúng lớn dần thành các nửa mặt phẳng. Nhưng chúng là các bản tịnh tiến của cùng một hình tròn, và một phép tịnh tiến của ký hiệu chỉ nhân các hàm với những sóng có môđun $1$.

::: figure fig:hkk-meyer {fig=n13-hkk-meyer width=0.85}
Trái: các hình tròn bán kính $r = 1$, $2$ và $4$ có tâm $r v$ và giới hạn $\xi \cdot v > 0$. Phải: với năm vectơ $v_j$ các hình tròn là các bản tịnh tiến của một hình tròn quanh $0$ (nét đứt).
:::

::: proof
Cho $S_r$ là toán tử có ký hiệu $1_{\{|\xi| < r\}}$. Nó có chuẩn $N$ trên $L^p$ theo quy tắc 4 của @prop:hml-rules. Theo @prop:hlp-marcinkiewicz-zygmund, với $C_p = \frac{B_p}{A_p}$,
$$ \Big\lVert \Big( \sum_j |S_r g_j|^2 \Big)^{1/2} \Big\rVert_p \le C_p N \, \Big\lVert \Big( \sum_j |g_j|^2 \Big)^{1/2} \Big\rVert_p . $$
Lấy $g_j(x) = e^{-2\pi i r v_j \cdot x} f_j(x)$. Khi đó $|g_j| = |f_j|$, và $e^{2\pi i r v_j \cdot x} S_r g_j$ là hàm có biến đổi là $\hat f_j$ được cắt theo hình tròn $|\xi - r v_j| < r$. Hình tròn này là tập $|\xi|^2 < 2r \, \xi \cdot v_j$. Khi $r \to \infty$ hàm chỉ thị của nó dần tới $1_{\{\xi \cdot v_j > 0\}}$ tại mỗi $\xi$. Vậy theo định lý Plancherel và định lý hội tụ bị trội $e^{2\pi i r v_j \cdot x} S_r g_j \to P_{v_j} f_j$ trong $L^2$. Với một dãy $r_i \to \infty$ sự hội tụ này xảy ra hầu khắp nơi với mọi $j$. Khi đó $|S_{r_i} g_j| \to |P_{v_j} f_j|$, và bổ đề Fatou cho @eq:hkk-meyer.
:::

## Một nửa mặt phẳng tác động lên một tam giác

Toán tử $P_v$ chỉ tác động theo hướng $v$. Trên mỗi đường thẳng song song với $v$ nó là phép chiếu $P = \frac12(I + iH)$ của @ex:hht-half-line. Vậy ở ngoài giá của $f$ nó là một nửa biến đổi Hilbert của $f$ dọc theo đường thẳng, sai khác thừa số $i$.

::: example ex:hkk-half-plane (Tam giác bên cạnh)
Cho $T_j$ là một tam giác mỏng của một cây với đỉnh $V_j$, và cho $R_j$ là hình phản xạ của nó qua $V_j$. Cho $u$ là vectơ từ trung điểm của đáy đến $V_j$, $v_j = \frac{u}{|u|}$, và cho $h$ là một vectơ dọc theo một nửa của đáy. Khi đó
$$ T_j = \{ V_j - tu + sh : 0 \le t \le 1, \ |s| \le t \} , \qquad R_j = \{ V_j + \tau u + sh : 0 \le \tau \le 1, \ |s| \le \tau \} . $$ {#eq:hkk-coordinates}
Cho $f_j = 1_{R_j}$ và cho $x = V_j - tu + sh$ là một điểm của $T_j$ với $t > 0$ và $|s| \le \frac t2$. Đường thẳng qua $x$ theo hướng $u$ gặp $R_j$ khi $|s| \le \tau \le 1$. Biến đổi Hilbert trên một đường thẳng không phụ thuộc vào đơn vị độ dài, nên
$$ |P_{v_j} f_j(x)| = \frac{1}{2\pi} \int_{|s|}^1 \frac{d\tau}{\tau + t} = \frac{1}{2\pi} \log \frac{1 + t}{|s| + t} \ge \frac{1}{2\pi} \log \frac{1 + t}{\frac32 t} \ge \frac{1}{2\pi} \log \frac43 > 0.045 . $$ {#eq:hkk-half-plane}
Các điểm với $|s| \le \frac t2$ lấp đầy một nửa diện tích của $T_j$ (@fig:hkk-half-plane).
:::

::: figure fig:hkk-half-plane {fig=n13-hkk-half-plane width=0.9}
Trái: một tam giác mỏng, hình phản xạ $R$ của nó, và nửa của tam giác với $|s| \le \frac t2$ (phần đậm). Phải: $|P_v 1_R|$ dọc theo đường thẳng $s = 0$ theo hướng $u$, với vị trí tính theo đơn vị $|u|$ và $0$ ở đỉnh. Trong tam giác, ở bên trái, nó ít nhất là $\frac{1}{2\pi} \log 2 = 0.110$.
:::

Vậy $P_{v_j}$ chuyển một phần cố định của hàm $1_{R_j}$ sang $T_j$. Các tập $R_j$ rời nhau, nhưng các $T_j$ nằm chồng lên nhau trong một tập nhỏ.

## Chứng minh

::: proof (Chứng minh của @thm:hkk-fefferman)
Với $p = 2$ mỗi hàm bị chặn là một nhân tử. Giả sử $1_B$ là một nhân tử trên $L^p$ với một $p \ne 2$ nào đó. Theo quy tắc 2 và quy tắc 3 của @prop:hml-rules nó là một nhân tử với $p'$ và với mọi số mũ giữa $p$ và $p'$. Vậy ta có thể giả sử $2 < p < \infty$. Áp dụng @lem:hkk-slices $n - 2$ lần, ta có thể giả sử $n = 2$. Cho $N$ là chuẩn ứng với $p$ này.

Cho $T$ là một tam giác có diện tích $1$ và $\varepsilon > 0$. Theo @thm:hkk-perron có một cây $T_1, \dots, T_J$ của $T$ có hợp $E$ với diện tích nhỏ hơn $\varepsilon$. Cho $R_j$, $v_j$ và $f_j = 1_{R_j}$ như trong @ex:hkk-half-plane. Tổng các diện tích $|T_j|$ là $1$. Vậy @eq:hkk-half-plane cho
$$ \int_E \sum_j |P_{v_j} f_j|^2 \, dx \ge \sum_j \int_{T_j} |P_{v_j} f_j|^2 \, dx \ge \sum_j (0.045)^2 \, \tfrac12 |T_j| = c_0 > 0 . $$ {#eq:hkk-lower-sum}
Ở đây lấy $c_0 = 0.001$ là đủ. Để có cận trên, ta dùng bất đẳng thức Hölder trên $E$ với số mũ $\frac p2 > 1$, rồi dùng @lem:hkk-meyer:
$$ \int_E \sum_j |P_{v_j} f_j|^2 \, dx \le |E|^{1 - 2/p} \, \Big\lVert \Big( \sum_j |P_{v_j} f_j|^2 \Big)^{1/2} \Big\rVert_p^2 \le \varepsilon^{1 - 2/p} \, (C_p N)^2 \, \Big\lVert \Big( \sum_j 1_{R_j} \Big)^{1/2} \Big\rVert_p^2 . $$ {#eq:hkk-upper-sum}
Theo @lem:hkk-reach các $R_j$ rời nhau, nên chuẩn cuối cùng là $1$. Do đó $c_0 \le \varepsilon^{1 - 2/p} (C_p N)^2$ với mỗi $\varepsilon > 0$. Điều này sai với $\varepsilon$ nhỏ.
:::

Chứng minh dùng ba sự kiện: một nửa mặt phẳng chuyển khối lượng sang tam giác bên cạnh, có nhiều hướng, và với $p > 2$ sự tập trung trên một tập nhỏ làm chuẩn lớn lên. Một đa giác có hữu hạn hướng, nên với nó không có mâu thuẫn. Nhưng chuẩn của một đa giác đều phải tăng không bị chặn khi số cạnh của nó tăng. Nếu không, quy tắc 5 của @prop:hml-rules sẽ cho hình tròn.

::: example ex:hkk-slow-growth (Cần có nhiều hướng)
Chứng minh cần bao nhiêu nửa mặt phẳng với $p = 4$? Cho $A$ là hằng số tốt nhất thay cho $C_p N$ trong @eq:hkk-meyer với các hướng $v_j$ của một cây có $2^k$ tam giác mỏng. Cây của @exr:hkk-best-ratio có $|E| \le \frac{2}{k+2}$ khi $|T| = 1$. Từ @eq:hkk-lower-sum và @eq:hkk-upper-sum ta được
$$ A \ge \sqrt{c_0} \, \Big( \frac{k+2}{2} \Big)^{\frac12 - \frac1p} , \qquad c_0 = \tfrac12 (0.045)^2 . $$ {#eq:hkk-slow-growth}
Với $p = 4$ số mũ là $\frac14$. Chỉ một nửa mặt phẳng đã cần $A \ge 1$, và vế phải chỉ lớn hơn $1$ khi $k$ lớn hơn khoảng $1.95$ triệu. Vậy hằng số tăng không bị chặn, nhưng cận dưới chỉ tăng như một lũy thừa của lôgarit của số hướng. Với $p$ gần $2$ số mũ gần $0$, và với $p = 2$ không có gì tăng.
:::

Định lý có một hệ quả cho chuỗi Fourier. Với $f$ trên hình xuyến $\mathbb{T}^2$, các tổng riêng trên các hình vuông $|k_i| \le N$ hội tụ tới $f$ trong $L^p$ khi $1 < p < \infty$. Các tổng riêng trên các hình tròn $|k| \le N$ có tính chất này với mọi $f \in L^p$ chỉ khi $p = 2$ (@exr:hkk-partial-sums). Một phép cắt trơn hơn thì giúp được. Các trung bình Bochner-Riesz có ký hiệu $(1 - |\xi|^2)^a$ trong hình cầu, và @thm:hrs-bochner-riesz cho các cận của chúng.

::: check chk:hkk-ball
1. Vì sao @thm:hkk-fefferman không mâu thuẫn với @prop:hml-polygon cho một hình vuông?
2. Chứng minh dùng $p > 2$ ở đâu, và vì sao khi đó trường hợp $p < 2$ cũng xong?
3. Hãy tính $|P_{v_j} f_j|$ tại trung điểm của đáy của $T_j$.
4. Hàm $1_{\{1 \le |\xi| < 2\}}$ có phải là một nhân tử trên $L^p$ với một $p \ne 2$ nào đó không?
:::
