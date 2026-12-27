---
title: "Nhiều giả thuyết"
source: content/P7-mathematical-statistics/08-minimax-bounds/05-mnlb-fano.md
source_hash: "3d21d5e1"
translator: agent
reviewed_by: ""
---

Một cái bướu làm thay đổi mật độ tại một điểm, nhưng tích phân của bình phương sự thay đổi đó rất nhỏ. Với sai số tích phân, các bướu phải có ở khắp nơi, và có nhiều cách chọn chúng.

## Một dạng hữu hạn của bất đẳng thức Fano

Bổ đề sau đây là một dạng của bất đẳng thức Fano. Gọi $D(P \Vert Q)$ là entropy tương đối.

::: lemma lem:mnlb-fano (Cận Fano cho M phân phối) {lean="none: dự định, với InformationTheory.klDiv"}
Cho $M \ge 2$, cho $P_1, \ldots, P_M$ là các phân phối trên cùng một không gian, và cho $\psi$ là một hàm đo được trên không gian đó với giá trị trong $\{1, \ldots, M\}$. Khi đó
$$ \frac1M \sum_{i=1}^M P_i(\psi \ne i) \ge 1 - \frac{\frac{1}{M^2} \sum_{i, j} D(P_i \Vert P_j) + \ln 2}{\ln M} . $$ {#eq:mnlb-fano}
:::

::: proof
Nếu một trong các $D(P_i \Vert P_j)$ là vô hạn thì vế phải là $-\infty$. Vậy giả sử tất cả đều hữu hạn. Theo @thm:lsi-variational, mỗi hàm đo được bị chặn $f$ thỏa mãn $\int f \, dP_i \le D(P_i \Vert P_j) + \ln \int e^f \, dP_j$. Lấy $f = \ln M$ trên biến cố $\{\psi = i\}$ và $f = 0$ ở nơi khác:
$$ \ln M \cdot P_i(\psi = i) \le D(P_i \Vert P_j) + \ln \big( 1 + (M - 1) P_j(\psi = i) \big) . $$ {#eq:mnlb-fano-pair}
Lấy trung bình trên mọi cặp $(i, j)$. Hàm lôgarit lõm, nên trung bình của các số hạng cuối không vượt quá lôgarit của trung bình. Với mỗi $j$ ta có $\sum_i P_j(\psi = i) = 1$, nên trung bình này là
$$ 1 + (M - 1) \frac{1}{M^2} \sum_{j=1}^M \sum_{i=1}^M P_j(\psi = i) = 1 + \frac{M - 1}{M} \le 2 . $$
Do đó $\ln M \cdot \frac1M \sum_i P_i(\psi = i) \le \frac{1}{M^2} \sum_{i, j} D(P_i \Vert P_j) + \ln 2$. Chia cho $\ln M$ và chuyển sang các biến cố $\{\psi \ne i\}$.
:::

Cũng như trước, một số ngẫu nhiên trong quy tắc không làm thay đổi gì. Với nhiều giả thuyết, các phân phối có thể cách xa nhau hơn: với $M = 2^m$, entropy tương đối có thể tăng như $m$.

## Các từ cách xa nhau

Để dùng nhiều giả thuyết, ta cần nhiều điểm có khoảng cách lớn. Với các hàm có $m$ bướu, mỗi bướu hoặc có mặt hoặc không. Vậy một hàm ứng với một từ gồm $m$ bit (@fig:mnlb-packing), và khoảng cách là số vị trí mà tại đó hai từ khác nhau, tức là khoảng cách Hamming $d_H$. Bổ đề sau đây là **bổ đề Varshamov-Gilbert**.

::: lemma lem:mnlb-varshamov-gilbert (Nhiều từ có khoảng cách lớn) {lean="none: dự định, với hammingDist"}
Cho $m \ge 8$. Có một tập gồm ít nhất $2^{m/8}$ từ trong $\{0, 1\}^m$ sao cho hai từ phân biệt bất kỳ của tập này khác nhau tại ít nhất $\frac m8$ vị trí.
:::

::: proof
Gọi $N$ là số nguyên nhỏ nhất với $N \ge 2^{m/8}$. Rút $N$ từ độc lập, mỗi từ có phân phối đều trên $\{0, 1\}^m$. Với hai từ trong số đó, số $S$ các vị trí khác nhau là một tổng của $m$ biến độc lập nhận các giá trị $0$ và $1$, có kỳ vọng $\frac12$. Vậy theo bất đẳng thức Hoeffding (@thm:hoeffding)
$$ \begin{aligned} P \Big( S < \frac m8 \Big) &\le P \Big( S - \frac m2 \le - \frac{3m}{8} \Big) \\ &\le \exp \Big( - \frac{2}{m} \cdot \frac{9 m^2}{64} \Big) = e^{-9m/32} . \end{aligned} $$ {#eq:mnlb-close-words}
Bây giờ ta đếm số cặp. Ta có $N - 1 < 2^{m/8}$ và, vì $2^{m/8} \ge 2$, ta cũng có $N < 2^{m/8} + 1 \le \frac32 \cdot 2^{m/8}$. Vậy có $\frac12 N (N - 1) < \frac34 \cdot 2^{m/4}$ cặp. Xác suất để có một cặp nào đó khác nhau tại ít hơn $\frac m8$ vị trí nhỏ hơn
$$ \tfrac34 \exp \Big( \frac{m \ln 2}{4} - \frac{9m}{32} \Big) \le \tfrac34 , $$
vì $\frac{\ln 2}{4} = 0.173$ và $\frac{9}{32} = 0.281$. Vậy với xác suất dương, mọi cặp đều khác nhau tại ít nhất $\frac m8$ vị trí. Do đó một tập như vậy tồn tại.
:::

::: example ex:mnlb-words (256 từ)
Với $m = 64$, có $256$ từ gồm $64$ bit với các khoảng cách ít nhất là $8$. Theo @lem:mnlb-fano với $M = 256$, xác suất sai lầm trung bình ít nhất là $\frac12$ nếu entropy tương đối trung bình không vượt quá $\frac12 \ln 256 - \ln 2 = 3 \ln 2 = 2.079$.
:::

## Sai số tích phân

::: figure fig:mnlb-packing {fig=p7-mnlb-packing width=0.9 panels=4}
Các hàm hồi quy ứng với bốn từ gồm $8$ bit. Trong mỗi ô của $8$ ô, hàm có một cái bướu và một chỗ trũng bằng như thế nếu bit là $1$, và hàm bằng $0$ nếu bit là $0$. Hai từ bất kỳ trong bốn từ khác nhau tại bốn vị trí. Các từ là (a) $11110000$, (b) $11001100$, (c) $10101010$ và (d) $10010110$.
:::

::: theorem thm:mnlb-l2-lower (Cận dưới cho sai số tích phân) {lean="none: dự định, sau các bổ đề của mục này"}
Cho $\beta > 0$ và $L > 0$. Có một số $c > 0$ sao cho với mọi $n \ge 1$
$$ \inf_T \, \sup_{f \in \mathcal{P}(\beta, L)} E_f \int_0^1 (T - f)^2 \, dx \ge c \, n^{-2\beta/(2\beta + 1)} , $$ {#eq:mnlb-l2-lower}
và $c$ chỉ phụ thuộc vào $\beta$ và $L$. Điều này cũng đúng cho mô hình hồi quy @eq:mnlb-regression với các sai số từ $N(0, \sigma^2)$ và mọi $g \in \Sigma(\beta, L)$ trên $[0, 1]$. Khi đó $c$ phụ thuộc vào $\beta$, $L$ và $\sigma$.
:::

::: proof
*Các hàm.* Lấy $\eta$ từ chứng minh của @thm:mnlb-point-lower và $K(u) = \eta(4u - 1) - \eta(4u - 3)$. Hàm này khả vi vô hạn lần và bằng $0$ ở ngoài $[0, 1]$, với $\int K = 0$ và $\lvert K \rvert \le 1$. Đặt $\kappa = \int K^2 > 0$, và giả sử $K \in \Sigma(\beta, H)$. Với $m \ge 1$, khoảng $[0, 1]$ có $m$ ô $\big[ \frac{k-1}{m}, \frac km \big]$. Với một từ $w \in \{0, 1\}^m$, đặt
$$ G_w(x) = L_1 m^{-\beta} \sum_{k=1}^m w_k K(mx - k + 1) , \qquad f_w = f_0 + G_w . $$ {#eq:mnlb-many-bumps}
Ở đây $f_0 \in \mathcal{P}(\beta, \frac L2)$ là mật độ chuẩn của @thm:mnlb-point-lower với $x_0 = \frac12$. Gọi $b > 0$ là giá trị nhỏ nhất của mật độ này trên $[0, 1]$, và đặt $L_1 = \min \big( \frac{L}{4H}, \frac b2 \big)$.

*Các hàm này thuộc lớp.* Cho $x < y$. Nếu cả hai điểm nằm trong cùng một ô thì $\lvert G_w^{(l)}(x) - G_w^{(l)}(y) \rvert \le L_1 H \lvert x - y \rvert^{\beta - l}$. Nếu không, giữa chúng có các đầu mút $z \le z'$ của các ô, đầu mút đầu tiên sau $x$ và đầu mút cuối cùng trước $y$. Hàm $G_w^{(l)}$ bằng $0$ tại $z$ và tại $z'$, nên hiệu này không vượt quá $2 L_1 H \lvert x - y \rvert^{\beta - l}$ về giá trị tuyệt đối. Do đó $G_w \in \Sigma(\beta, \frac L2)$ và $f_w \in \Sigma(\beta, L)$. Hơn nữa, $\int f_w = 1$ và $f_w \ge \frac b2$ trên $[0, 1]$. Vậy $f_w \in \mathcal{P}(\beta, L)$.

*Các khoảng cách.* Các ô không chồng lên nhau, nên
$$ \int_0^1 (f_w - f_{w'})^2 \, dx = L_1^2 \kappa \, m^{-2\beta - 1} \, d_H(w, w') . $$ {#eq:mnlb-hamming-loss}
Cho $m \ge 8$, và chỉ lấy các từ của @lem:mnlb-varshamov-gilbert. Khi đó tích phân này ít nhất là $(2s)^2 = \frac18 L_1^2 \kappa \, m^{-2\beta}$. Như trong @eq:mnlb-chi-bound, entropy tương đối của $n$ quan sát không vượt quá
$$ n \int \frac{(f_w - f_{w'})^2}{f_{w'}} \, dx \le \frac{2n}{b} L_1^2 \kappa \, m^{-2\beta} = n C' m^{-2\beta} . $$

*Cận Fano.* Ta có $\ln M \ge \frac m8 \ln 2$. Vậy xác suất sai lầm trung bình ít nhất là $1 - \frac{8 n C'}{\ln 2} m^{-2\beta - 1} - \frac8m$. Gọi $m$ là số nguyên nhỏ nhất với $m \ge 32$ và $m^{2\beta + 1} \ge \frac{32 C' n}{\ln 2}$. Khi đó xác suất sai lầm trung bình ít nhất là $\frac12$. Theo @lem:mnlb-reduction trong $L^2[0, 1]$, rủi ro lớn nhất ít nhất là $\frac{s^2}{2} = \frac{1}{64} L_1^2 \kappa \, m^{-2\beta}$. Mặt khác, $m \le C'' n^{1/(2\beta + 1)}$ với mọi $n \ge 1$, trong đó số $C''$ phụ thuộc vào $\beta$ và $L$.

*Hồi quy.* Lấy $g_w = G_w$. Entropy tương đối của hai phân phối chuẩn có phương sai $\sigma^2$ là bình phương hiệu của hai kỳ vọng, chia cho $2 \sigma^2$. Vậy với cả mẫu, entropy tương đối là $\frac{1}{2\sigma^2} \sum_i (g_w - g_{w'})(x_i)^2 \le \frac{n}{2\sigma^2} L_1^2 m^{-2\beta}$. Số này có dạng $n C' m^{-2\beta}$, và phần còn lại của chứng minh không thay đổi.
:::

Theo @thm:mnlb-kernel-upper và @thm:mnlb-local-polynomial, với $n$ lớn, sai số tích phân trên $[0, 1]$ của một phương pháp tốt có cấp $n^{-2\beta/(2\beta + 1)}$, đều trên lớp này. Vậy ở đây tốc độ minimax cũng là tốc độ này.

::: check chk:mnlb-fano
1. Với $M = 2$, @lem:mnlb-fano nói gì? Kết quả đó có ích không?
2. Trong chứng minh của @thm:mnlb-l2-lower, phương pháp hai điểm dùng bao nhiêu bướu có độ rộng $\frac1m$, và từ đó suy ra tốc độ nào cho sai số tích phân?
3. Vì sao ta không lấy tất cả $2^m$ từ làm giả thuyết?
:::
