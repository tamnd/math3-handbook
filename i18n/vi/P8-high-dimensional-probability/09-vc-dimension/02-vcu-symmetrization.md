---
title: "Đối xứng hóa"
source: content/P8-high-dimensional-probability/09-vc-dimension/02-vcu-symmetrization.md
source_hash: "4fef975a"
translator: agent
reviewed_by: ""
---

Sai số $P_N f - Pf$ chứa phân phối $P$ chưa biết. Bước đầu tiên thay $P$ bằng một mẫu thứ hai, rồi thay việc so sánh hai mẫu bằng các dấu ngẫu nhiên.

Cho $\varepsilon_1, \ldots, \varepsilon_N$ là các dấu ngẫu nhiên độc lập với nhau và độc lập với mẫu. Một **bất đẳng thức đối xứng hóa** chặn sai số bằng các tổng có dấu $\sum_i \varepsilon_i f(X_i)$.

::: definition def:vcu-rademacher (Độ phức tạp Rademacher) {lean="none: Mathlib không có độ phức tạp Rademacher"}
Với một tập khác rỗng bị chặn $T \subset \mathbb{R}^N$, ta đặt
$$ r(T) = \mathbb{E} \sup_{t \in T} \frac1N \sum_{i=1}^N \varepsilon_i t_i . $$ {#eq:vcu-average}
**Độ phức tạp Rademacher** của lớp $\mathcal{F}$ đối với các mẫu gồm $N$ điểm có phân phối $P$ là $R_N(\mathcal{F}) = \mathbb{E} \, r(\mathcal{F}(X))$, trong đó $\mathcal{F}(X)$ là tập ngẫu nhiên gồm các vectơ $(f(X_1), \ldots, f(X_N))$ với $f \in \mathcal{F}$.
:::

Vậy $R_N(\mathcal{F})$ là kỳ vọng của $\sup_f \frac1N \sum_i \varepsilon_i f(X_i)$. Số này lớn khi có một $f \in \mathcal{F}$ có thể đi theo dãy dấu. Số này không bao giờ âm, vì một hàm $f$ cố định cho kỳ vọng $0$.

::: theorem thm:vcu-symmetrization (Đối xứng hóa) {lean="none: Mathlib không có bất đẳng thức đối xứng hóa cho một lớp hàm số"}
Cho $\mathcal{F}$ là một lớp thỏa mãn quy tắc về cận trên đúng. Khi đó
$$ \mathbb{E} \sup_{f \in \mathcal{F}} (P_N f - Pf) \le 2 R_N(\mathcal{F}) , \qquad \mathbb{E} \sup_{f \in \mathcal{F}} \lvert P_N f - Pf \rvert \le 2 \, \mathbb{E} \sup_{f \in \mathcal{F}} \Big\lvert \frac1N \sum_{i=1}^N \varepsilon_i f(X_i) \Big\rvert . $$ {#eq:vcu-symmetrization}
Theo chiều ngược lại, với các hàm đã quy tâm, ta có
$$ \frac12 \, \mathbb{E} \sup_{f \in \mathcal{F}} \Big\lvert \frac1N \sum_{i=1}^N \varepsilon_i \big( f(X_i) - Pf \big) \Big\rvert \le \mathbb{E} \sup_{f \in \mathcal{F}} \lvert P_N f - Pf \rvert . $$ {#eq:vcu-desymmetrization}
:::

Khi hai mẫu có cùng phân phối, không ai có thể biết điểm nào trong một cặp đến từ mẫu thứ nhất. Trong chứng minh, ta đổi chỗ hai điểm của một cặp (@fig:vcu-symmetrization).

::: figure fig:vcu-symmetrization {fig=p8-vcu-symmetrization width=0.9 panels=2}
Tám cặp $(X_i, X_i')$. (a) Mẫu thứ nhất (chấm đặc) nằm ở hàng trên, và mẫu thứ hai (chấm rỗng) nằm ở hàng dưới. (b) Cũng các điểm đó sau khi đổi chỗ trong các cặp có dấu $\varepsilon_i = -1$. Các dấu nằm dưới các cặp, và một đoạn thẳng có màu nối hai điểm của mỗi cặp đã đổi chỗ. Hai hình có cùng phân phối.
:::

::: proof
*Các cận trên.* Cho $X_1', \ldots, X_N'$ là một mẫu thứ hai có phân phối $P$, độc lập với các $X_i$ và các $\varepsilon_i$, và có độ đo thực nghiệm $P_N'$. Gọi $\mathbb{E}'$ là kỳ vọng chỉ theo mẫu thứ hai. Khi đó $Pf = \mathbb{E}' P_N' f$, nên $P_N f - Pf = \mathbb{E}'(P_N f - P_N' f) \le \mathbb{E}' \sup_g (P_N g - P_N' g)$. Lấy cận trên đúng theo $f$ rồi lấy kỳ vọng theo mẫu thứ nhất, ta được
$$ \mathbb{E} \sup_f (P_N f - Pf) \le \mathbb{E} \sup_f \frac1N \sum_{i=1}^N \big( f(X_i) - f(X_i') \big) . $$
Việc đổi chỗ $X_i$ và $X_i'$ không làm thay đổi phân phối đồng thời của $2N$ điểm, và làm đổi dấu số hạng thứ $i$. Vậy với mỗi cách chọn dấu cố định, vế phải bằng kỳ vọng của $\sup_f \frac1N \sum_i \varepsilon_i ( f(X_i) - f(X_i') )$. Bây giờ lấy kỳ vọng theo các dấu. Cận trên đúng của một tổng không vượt quá tổng các cận trên đúng, nên vế phải không vượt quá
$$ \mathbb{E} \sup_f \frac1N \sum_{i=1}^N \varepsilon_i f(X_i) + \mathbb{E} \sup_f \frac1N \sum_{i=1}^N (-\varepsilon_i) f(X_i') = 2 R_N(\mathcal{F}) , $$
vì $-\varepsilon_i$ cũng là một dấu ngẫu nhiên. Làm lại các bước này với giá trị tuyệt đối, ta được cận thứ hai.

*Cận dưới.* Đặt $g = f - Pf$. Khi đó $\mathbb{E} \, g(X_i) = 0$. Cố định một tập $I$ gồm các chỉ số. Kỳ vọng của $\sum_{i \le N} g(X_i)$ theo các điểm $X_i$ với $i \notin I$ là $\sum_{i \in I} g(X_i)$. Như trong phần thứ nhất, $\mathbb{E} \sup_f \lvert \sum_{i \in I} g(X_i) \rvert \le \mathbb{E} \sup_f \lvert \sum_{i \le N} g(X_i) \rvert$. Với các dấu cố định, áp dụng bất đẳng thức này cho $I = \{i : \varepsilon_i = 1\}$ và cho phần bù của $I$, cộng hai cận lại rồi chia cho $N$. Sau đó lấy kỳ vọng theo các dấu.
:::

Cận dưới cần các hàm đã quy tâm. Với lớp chỉ gồm một hàm $f = 1$, sai số $P_N f - Pf$ bằng $0$, nhưng $\mathbb{E} \lvert \frac1N \sum_i \varepsilon_i \rvert > 0$.

::: example ex:vcu-walk (Nửa đường thẳng)
Cho $P$ là một phân phối trên $\mathbb{R}$ có hàm mật độ, và cho $\mathcal{F}$ gồm các hàm chỉ của các nửa đường thẳng $(-\infty, t]$. Với xác suất $1$, các điểm đôi một khác nhau. Khi xếp các điểm theo thứ tự tăng dần, các dấu của chúng là các gia số của một bước ngẫu nhiên cân đối $W_0 = 0, W_1, \ldots, W_N$, và một nửa đường thẳng chứa $k$ điểm cho tổng $W_k$. Vậy
$$ R_N(\mathcal{F}) = \frac1N \, \mathbb{E} \max_{0 \le k \le N} W_k . $$
Với $N = 100$, số này là $0.0750$, và @eq:vcu-symmetrization cho $\mathbb{E} \sup_t ( F_N(t) - F(t) ) \le 0.150$. Theo bất đẳng thức Doob trong $L^2$ (@thm:mart-doob-lp), $\mathbb{E} \max_k W_k \le 2 \sqrt N$ với mọi $N$, và bất đẳng thức này vẫn đúng khi thay $W_k$ bằng $\lvert W_k \rvert$. Vậy kỳ vọng của $D_N$ không vượt quá $4/\sqrt N$, phù hợp với @fig:vcu-opening.
:::

Kỳ vọng của sai số lớn nhất mô tả gần như mọi mẫu, vì một điểm chỉ làm thay đổi sai số nhiều nhất $\frac1N$.

::: proposition prop:vcu-tail (Sai số gần kỳ vọng của nó) {lean="none: Mathlib có một bất đẳng thức Azuma-Hoeffding, nhưng không có bất đẳng thức hiệu bị chặn"}
Cho $\mathcal{F}$ thỏa mãn quy tắc về cận trên đúng, trong đó $0 \le f \le 1$ với mọi $f \in \mathcal{F}$. Cho $Z$ là $\sup_f \lvert P_N f - Pf \rvert$ hoặc $\sup_f (P_N f - Pf)$. Khi đó với $t > 0$
$$ \mathbb{P}(Z \ge \mathbb{E}Z + t) \le e^{-Nt^2/2} , \qquad \mathbb{P}(Z \le \mathbb{E}Z - t) \le e^{-Nt^2/2} . $$ {#eq:vcu-tail}
:::

Chứng minh là @exr:vcu-tail, dùng bất đẳng thức Azuma-Hoeffding (@prop:mart-azuma). Theo @thm:lsi-bounded-differences, số mũ $-2Nt^2$ cũng đúng, như trong @eq:vcu-one-set cho một tập.

::: check chk:vcu-symmetrization
1. Hãy tìm $R_N(\mathcal{F})$ với lớp gồm hai hàm $f = 1$ và $f = -1$ và với $N = 2$.
2. Vì sao $R_N(\mathcal{F} \cup \{0\})$ không vượt quá $\mathbb{E} \sup_{f \in \mathcal{F}} \lvert \frac1N \sum_i \varepsilon_i f(X_i) \rvert$?
3. Cho $\mathcal{F}$ gồm các hàm chỉ của mọi tập con hữu hạn của $[0, 1]$, và cho $P$ là phân phối đều. Hãy tìm kỳ vọng của $\sup_f \frac1N \sum_i \varepsilon_i f(X_i)$.
:::
