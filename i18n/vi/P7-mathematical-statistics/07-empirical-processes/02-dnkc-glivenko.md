---
title: "Các luật số lớn đều"
source: content/P7-mathematical-statistics/07-empirical-processes/02-dnkc-glivenko.md
source_hash: "42a6c985"
translator: agent
reviewed_by: ""
---

Theo luật mạnh số lớn, $P_n f \to P f$ hầu chắc chắn với mỗi $f$ có $P \lvert f \rvert < \infty$. Khi nào sự hội tụ này là đều trên một lớp?

## Các lớp

Cho $\mathcal{F}$ là một lớp khác rỗng gồm các hàm đo được trên không gian mẫu $S$. Một **hàm bao của lớp hàm** $\mathcal{F}$ là một hàm đo được $F : S \to [0, \infty)$ thỏa mãn $\lvert f \rvert \le F$ với mọi $f \in \mathcal{F}$. Với một hàm $z$ trên $\mathcal{F}$, ta viết $\lVert z \rVert_{\mathcal{F}} = \sup_{f \in \mathcal{F}} \lvert z(f) \rvert$, nên $\lVert P_n - P \rVert_{\mathcal{F}} = \sup_f \lvert P_n f - P f \rvert$.

Cận trên đúng của một họ không đếm được các biến không nhất thiết đo được. Như trong Mục 9.1 của P8, ta dùng *quy tắc về cận trên đúng*. Thứ nhất, có một tập đếm được $\mathcal{F}_0 \subseteq \mathcal{F}$ sao cho mỗi $f \in \mathcal{F}$ là giới hạn tại mọi điểm của một dãy lấy từ $\mathcal{F}_0$. Thứ hai, có một hàm bao $F$ với $P F < \infty$. Dọc theo một dãy như vậy, $P_n f$, các tổng có dấu và, theo định lý hội tụ trội, cả $P f$ cũng hội tụ. Vậy các cận trên đúng của $\lvert P_n f - P f \rvert$ và của các tổng có dấu trên $\mathcal{F}$ cũng là các cận trên đúng trên $\mathcal{F}_0$. Các lớp mới trong những chứng minh của ta cũng thỏa mãn quy tắc này:

- Các hàm $f \mathbf{1}\{F \le M\}$, các hiệu $f - g$, và, nếu $P F^2 < \infty$, các bình phương $(f - g)^2$ với hàm bao $4F^2$: ta lấy $f$ và $g$ từ $\mathcal{F}_0$.
- Các hiệu có $P (f - g)^2 < \delta^2$, nếu $P F^2 < \infty$: giả sử $f_k \to f$ và $g_k \to g$ với $f_k, g_k \in \mathcal{F}_0$. Theo định lý hội tụ trội, bất đẳng thức ngặt cũng đúng với $f_k - g_k$ khi $k$ đủ lớn.
- Các hàm $m_\theta - m_{\theta_0}$ với mọi $\theta$ trong một hình cầu hoặc trong một lớp vỏ của $\mathbb{R}^k$, nếu $\theta \mapsto m_\theta(x)$ liên tục với mọi $x$: ta lấy $\theta$ hữu tỉ.

::: definition def:dnkc-gc (Lớp Glivenko-Cantelli) {lean="none: Mathlib không có luật số lớn đều"}
Cho $\mathcal{F}$ thỏa mãn quy tắc về cận trên đúng dưới $P$. Lớp này là một **lớp Glivenko-Cantelli** đối với $P$ nếu $\lVert P_n - P \rVert_{\mathcal{F}} \to 0$ hầu chắc chắn.
:::

## Hữu hạn ngoặc

Với $l \le u$ trong $L_1(P)$, *ngoặc* (bracket) $[l, u]$ là tập mọi hàm $f$ thỏa mãn $l \le f \le u$. **Số ngoặc** $N_{[\,]}(\mathcal{F}, L_1(P), \varepsilon)$ là số nhỏ nhất các ngoặc có $P (u - l) < \varepsilon$ mà hợp của chúng chứa $\mathcal{F}$. Hai đầu của một ngoặc không nhất thiết thuộc $\mathcal{F}$. Khi thay điều kiện này bằng $(P (u - l)^2)^{1/2} < \varepsilon$ với hai đầu thuộc $L_2(P)$, ta được $N_{[\,]}(\mathcal{F}, L_2(P), \varepsilon)$.

::: theorem thm:dnkc-gc-bracketing (Hữu hạn ngoặc) {lean="none: Mathlib không có luật số lớn đều"}
Cho $\mathcal{F}$ thỏa mãn quy tắc về cận trên đúng. Nếu $N_{[\,]}(\mathcal{F}, L_1(P), \varepsilon) < \infty$ với mọi $\varepsilon > 0$ thì $\mathcal{F}$ là một lớp Glivenko-Cantelli đối với $P$.
:::

::: proof
Cho $[l_1, u_1], \ldots, [l_J, u_J]$ là các ngoặc ứng với $\varepsilon > 0$. Với $f \in [l_j, u_j]$, ta có
$$ P_n f - P f \le P_n u_j - P l_j \le (P_n - P) u_j + \varepsilon , \qquad P_n f - P f \ge (P_n - P) l_j - \varepsilon . $$
Vậy $\lVert P_n - P \rVert_{\mathcal{F}}$ không vượt quá $\varepsilon$ cộng với số lớn nhất trong $2J$ số $\lvert (P_n - P) u_j \rvert$ và $\lvert (P_n - P) l_j \rvert$. Theo luật mạnh số lớn (@prop:slaw-iid-truncation), các số này tiến tới $0$ hầu chắc chắn, do đó $\limsup_n \lVert P_n - P \rVert_{\mathcal{F}} \le \varepsilon$. Lấy $\varepsilon = \frac1m$ với mọi $m \ge 1$.
:::

::: example ex:dnkc-half-line-brackets (Các ngoặc cho nửa đường thẳng)
Gọi $F$ là hàm phân phối của một phân phối $P$ tùy ý trên $\mathbb{R}$, và cho $\mathcal{F}$ gồm các hàm $\mathbf{1}_{(-\infty, t]}$. Với một số nguyên $m > 1/\varepsilon$, đặt $q_0 = -\infty$, $q_m = \infty$ và, ở giữa chúng, $q_i = F^{-1}(i/m) = \inf \{ y : F(y) \ge \frac im \}$ (@fig:dnkc-brackets). Với $q_{i-1} \le t < q_i$
$$ \mathbf{1}_{(-\infty, q_{i-1}]} \le \mathbf{1}_{(-\infty, t]} \le \mathbf{1}_{(-\infty, q_i)} , \qquad P(X < q_i) - P(X \le q_{i-1}) \le \tfrac im - \tfrac{i-1}m = \tfrac1m . $$
Vậy $m$ ngoặc là đủ, và ta suy ra [[glivenko-cantelli-theorem|định lý Glivenko-Cantelli]] (@thm:desc-glivenko-cantelli) cho mọi phân phối.
:::

::: figure fig:dnkc-brackets {fig=p7-dnkc-brackets width=1.0 panels=2}
Các ngoặc cho hai lớp. (a) Các nửa đường thẳng dưới $N(0, 1)$, với $m = 4$: đường cong mảnh là hàm mật độ, và các vạch đánh dấu là các phân vị. Khoảng nét đậm, có khối lượng $\frac14$, nằm giữa hai đầu của ngoặc ứng với một $t$ (đường nét đứt). (b) Các đường cong $x \mapsto \cos(x - \theta)$: miền tô màu nằm giữa giá trị nhỏ nhất và giá trị lớn nhất trên $\lvert \theta - 0.5 \rvert \le 0.3$, và các đường cong nét liền có $\theta = 0.2$, $0.5$ và $0.8$.
:::

::: example ex:dnkc-criteria (Các tiêu chuẩn có tham số)
Cho $\Theta \subset \mathbb{R}^k$ là tập compact, và giả sử $\theta \mapsto m_\theta(x)$ liên tục với mọi $x$ còn $\sup_\theta \lvert m_\theta \rvert$ có kỳ vọng hữu hạn. Với $\theta \in \Theta$ và $r > 0$, gọi $l$ và $u$ là cận dưới đúng và cận trên đúng của $m_{\theta'}$ trên $\lvert \theta' - \theta \rvert < r$. Khi $r \to 0$, ta có $u - l \to 0$ tại mỗi điểm, nên $P(u - l) < \varepsilon$ với một $r = r(\theta)$ nào đó, theo định lý hội tụ trội. Hữu hạn hình cầu trong số này phủ $\Theta$, nên các hàm $m_\theta$ tạo thành một lớp Glivenko-Cantelli. Với một cực đại tách biệt, ước lượng M khi đó là vững, như trong Mục 5.3.
:::

## Các số phủ không phụ thuộc vào phân phối

Điều kiện thứ hai không dùng phân phối $P$. Đặt $\lVert f \rVert_{Q,2} = (Q f^2)^{1/2}$, và gọi $N(\mathcal{F}, L_2(Q), \varepsilon)$ là [[covering-number|số phủ]] của $\mathcal{F}$ đối với khoảng cách $\lVert f - g \rVert_{Q,2}$ (@def:rmn-covering).

::: theorem thm:dnkc-gc-vc (Các số phủ đều) {lean="none: Mathlib không có đối xứng hóa"}
Cho $\mathcal{F}$ thỏa mãn quy tắc về cận trên đúng với hàm bao $F$, $P F < \infty$. Giả sử với mọi $\varepsilon > 0$
$$ N_\varepsilon = \sup_Q N \big( \mathcal{F}, L_2(Q), \varepsilon \lVert F \rVert_{Q,2} \big) < \infty , $$ {#eq:dnkc-uniform-covering}
trong đó $Q$ chạy qua mọi phân phối có giá hữu hạn và có $\lVert F \rVert_{Q,2} > 0$. Khi đó $\mathcal{F}$ là một lớp Glivenko-Cantelli đối với $P$.
:::

Nếu $\lVert F \rVert_{Q,2} = 0$ thì mọi $f$ bằng $0$ trên giá của $Q$, và một hình cầu phủ tất cả các hàm này.

::: proof
*Phép cắt cụt.* Với $M > 0$, cho $\mathcal{F}_M$ gồm các hàm $f_M = f \mathbf{1}\{F \le M\}$ với $f \in \mathcal{F}$. Khi đó
$$ \lVert P_n - P \rVert_{\mathcal{F}} \le \lVert P_n - P \rVert_{\mathcal{F}_M} + P_n F \mathbf{1}\{F > M\} + P F \mathbf{1}\{F > M\} . $$
Theo luật mạnh số lớn, tổng hai số hạng cuối tiến tới $2 P F \mathbf{1}\{F > M\}$ hầu chắc chắn, và số này nhỏ khi $M$ lớn. Vậy chỉ cần xét $\mathcal{F}_M$ với các số nguyên $M \ge 1$.

*Kỳ vọng tiến tới $0$.* Cho $\varepsilon_1, \varepsilon_2, \ldots$ là các dấu ngẫu nhiên độc lập với nhau và không phụ thuộc vào dữ liệu. Theo phép đối xứng hóa (@thm:vcu-symmetrization)
$$ E \lVert P_n - P \rVert_{\mathcal{F}_M} \le 2 \, E \sup_{f \in \mathcal{F}} \Big\lvert \frac1n \sum_{i=1}^n \varepsilon_i f_M(X_i) \Big\rvert . $$
Giữ cố định mẫu. Nếu mọi $F(X_i)$ có $F(X_i) \le M$ đều bằng $0$, hoặc nếu không có số nào như vậy, thì cận trên đúng bằng $0$. Trong trường hợp còn lại, gọi $I$ là tập các $i \le n$ có $F(X_i) \le M$, và gọi $Q$ là phân phối đặt khối lượng $1/\lvert I \rvert$ tại $X_i$ với mỗi $i \in I$ (các điểm bằng nhau thì cộng khối lượng). Khi đó $0 < \lVert F \rVert_{Q,2} \le M$, và
$$ \frac1n \sum_{i=1}^n h_M(X_i)^2 \le Q h^2 \qquad \text{với mọi } h . $$
Theo @eq:dnkc-uniform-covering, có các hàm $f_1, \ldots, f_J \in \mathcal{F}$ với $J \le N_\varepsilon$ sao cho mỗi $f \in \mathcal{F}$ có khoảng cách nhỏ hơn $\varepsilon M$ trong $L_2(Q)$ đến một $f_j$ nào đó. Theo bất đẳng thức Cauchy-Schwarz, khi đó các trung bình có dấu của $f_M$ và của $f_{j,M}$ khác nhau nhiều nhất là $\varepsilon M$. Với $f_j$ cố định, trung bình có dấu có kỳ vọng của bình phương là $\frac1{n^2} \sum_i f_{j,M}(X_i)^2 \le M^2/n$. Vậy kỳ vọng của số lớn nhất trong $J$ giá trị tuyệt đối không vượt quá $(J M^2/n)^{1/2}$, và
$$ E \lVert P_n - P \rVert_{\mathcal{F}_M} \le 2 M \big( \varepsilon + \sqrt{N_\varepsilon / n} \big) . $$
Cho $n \to \infty$ rồi cho $\varepsilon \to 0$.

*Hội tụ hầu chắc chắn.* Các hàm $(f_M + M)/(2M)$ có giá trị trong $[0, 1]$, và đối với chúng, cận trên đúng là $Z_n = \lVert P_n - P \rVert_{\mathcal{F}_M} / (2M)$. Theo @prop:vcu-tail, ta có $P(Z_n \ge E Z_n + t) \le e^{-n t^2/2}$ với mỗi $t > 0$. Tổng theo $n$ là hữu hạn. Theo bổ đề Borel-Cantelli thứ nhất, hầu chắc chắn $Z_n < E Z_n + t$ với mọi $n$ đủ lớn. Vì $E Z_n \to 0$, ta được $\limsup_n Z_n \le t$. Lấy $t = \frac1m$ với mọi $m \ge 1$.
:::

## Phần dưới đồ thị

*Phần dưới đồ thị* của một hàm $f$ trên $S$ là tập $C_f = \{ (x, t) \in S \times \mathbb{R} : t < f(x) \}$ (@fig:dnkc-subgraph). Một lớp có số chiều hữu hạn nếu các phần dưới đồ thị của lớp đó có [[vc-dimension|số chiều VC]] hữu hạn.

::: proposition prop:dnkc-vc-subgraph (Số phủ từ các phần dưới đồ thị) {lean="none: Mathlib không có số chiều VC của các lớp vô hạn"}
Cho $\mathcal{F}$ có hàm bao $F$, và giả sử các phần dưới đồ thị của các phần tử trong lớp này có số chiều VC là $d$ với $1 \le d < \infty$. Khi đó với mọi phân phối $Q$ có $0 < \lVert F \rVert_{Q,2} < \infty$ và mọi $0 < \varepsilon < 1$
$$ N \big( \mathcal{F}, L_2(Q), \varepsilon \lVert F \rVert_{Q,2} \big) \le \Big( \frac4\varepsilon \Big)^{7d} . $$ {#eq:dnkc-subgraph-bound}
:::

::: proof
Ta cắt tích của $Q$ và độ đo Lebesgue tại $\lvert t \rvert \le F(x)$. Gọi $\Pi$ là độ đo trên $S \times \mathbb{R}$ với
$$ \Pi(dx, dt) = \frac{F(x) \, \mathbf{1}\{ \lvert t \rvert \le F(x) \}}{2 \lVert F \rVert_{Q,2}^2} \, Q(dx) \, dt . $$
Khối lượng toàn phần của độ đo này là $Q(F \cdot 2F) / (2 \lVert F \rVert_{Q,2}^2) = 1$. Với $f, g \in \mathcal{F}$, cả hai giá trị $f(x)$ và $g(x)$ thuộc $[-F(x), F(x)]$, và lát cắt của $C_f \mathbin{\triangle} C_g$ tại $x$ có độ dài $\lvert f(x) - g(x) \rvert$. Vậy
$$ \Pi( C_f \mathbin{\triangle} C_g ) = \frac{Q F \lvert f - g \rvert}{2 \lVert F \rVert_{Q,2}^2} . $$
Vì $\lvert f - g \rvert \le 2F$, ta có $\lvert f - g \rvert^2 \le 2 F \lvert f - g \rvert$. Do đó $\lVert f - g \rVert_{Q,2}^2 \le 4 \lVert F \rVert_{Q,2}^2 \, \Pi(C_f \mathbin{\triangle} C_g)$, và với khoảng cách có căn bậc hai $d_\Pi$ của @thm:vcu-covering
$$ \lVert f - g \rVert_{Q,2} \le 2 \lVert F \rVert_{Q,2} \, d_\Pi(C_f, C_g) . $$ {#eq:dnkc-subgraph-distance}
Vậy một lưới gồm các phần dưới đồ thị với bán kính $\frac\varepsilon2$ là đủ, và theo @thm:vcu-covering, có một lưới như vậy với nhiều nhất $(2/\frac\varepsilon2)^{7d}$ phần tử.
:::

::: figure fig:dnkc-subgraph {fig=p7-dnkc-subgraph width=0.8}
Phần dưới đồ thị của một hàm (miền tô màu) nằm bên dưới đồ thị của hàm đó (đường cong nét liền). Tập này chia bốn điểm thành hai nhóm: hai điểm tô đặc thuộc tập, còn hai điểm rỗng thì không.
:::

::: example ex:dnkc-vc-classes (Các lớp có số chiều hữu hạn)
1. *Tập hợp.* Cho $f = \mathbf{1}_A$ với $A \in \mathcal{A}$. Một điểm $(x, t)$ có $t < 0$ thuộc mọi phần dưới đồ thị, một điểm có $t \ge 1$ không thuộc phần dưới đồ thị nào, và với $0 \le t < 1$, điểm này thuộc $C_f$ khi và chỉ khi $x \in A$. Vậy các phần dưới đồ thị có số chiều VC của $\mathcal{A}$.
2. *Không gian tuyến tính.* Cho $\mathcal{F}$ là tập con của một không gian tuyến tính có số chiều $k$. Tập $C_f$ gồm các điểm mà tại đó hàm $f(x) - t$ dương. Các hàm này thuộc một không gian tuyến tính có số chiều $k + 1$, nên số chiều VC không vượt quá $k + 1$ (@prop:vcu-linear).
3. *Các phép tịnh tiến của một hàm đơn điệu.* Cho $f_\theta(x) = h(x - \theta)$ với một hàm đơn điệu $h$ và $\theta \in \mathbb{R}$. Trong hai phần dưới đồ thị, một phần chứa phần kia, nên số chiều không vượt quá $1$.
:::

Theo @thm:dnkc-gc-vc, mỗi lớp có số chiều hữu hạn và thỏa mãn quy tắc về cận trên đúng là một lớp Glivenko-Cantelli.

::: example ex:dnkc-intervals (Mọi đoạn dưới phân phối đều)
Cho $P$ là phân phối đều trên $[0, 1]$, cho $\mathcal{F}$ gồm các hàm chỉ thị của các đoạn $[a, b] \subseteq [0, 1]$, và cho $F = 1$. Bình phương khoảng cách giữa hai phần tử là độ dài của tập mà trên đó chúng khác nhau. Lấy một số nguyên $k > 1/\varepsilon^2$, chia $[0, 1]$ thành $k$ ô có độ dài bằng nhau, và chuyển $a$ và $b$ đến điểm giữa của ô chứa chúng. Việc này làm đoạn thay đổi trên một tập có độ dài không vượt quá $2 \cdot \frac1{2k} < \varepsilon^2$. Nếu cả hai ở trong cùng một ô, ta được một điểm. Vậy $\binom k2 + 1$ phần tử là đủ: $11$, $326$ và $5051$ phần tử ứng với $\varepsilon = 0.5$, $0.2$ và $0.1$. Các đoạn có số chiều VC là $2$, và @eq:dnkc-subgraph-bound chỉ cho $(4/\varepsilon)^{14}$. Nhưng cận này đúng cùng một lúc với mọi phân phối $Q$, và các mục tiếp theo chỉ cần một lũy thừa nào đó của $1/\varepsilon$.
:::

::: check chk:dnkc-glivenko
1. Trong chứng minh của @thm:dnkc-gc-bracketing, giả thiết chỉ có hữu hạn ngoặc được dùng ở đâu?
2. Phân phối $Q$ nào được dùng để phủ lớp bị cắt $\mathcal{F}_M$, và vì sao phân phối đó không phải là $P_n$?
3. Lớp gồm mọi hàm $x \mapsto \cos(x - \theta)$, $\theta \in [0, 2\pi]$, có phải là một lớp Glivenko-Cantelli đối với mọi $P$ trên $\mathbb{R}$ không?
:::
