---
title: "Hai quy tắc"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/02-mcmc-rules.md
source_hash: "e8ba472b"
translator: agent
reviewed_by: ""
---

Cho $\pi$ là một phân phối trên một tập hữu hạn $S$ với $\pi(x) > 0$ với mọi $x$. Chúng ta muốn một xích Markov trên $S$ có phân phối dừng $\pi$ và có các bước dễ tính. Thường thì chúng ta chỉ biết $\pi$ sai khác một thừa số hằng, như với phân phối đều trên các cách tô màu đúng của một đồ thị lớn. Cả hai quy tắc dưới đây chỉ dùng các tỉ số của các giá trị của $\pi$.

## Xích Metropolis

::: definition def:mcmc-metropolis (Xích Metropolis) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean, with the matrix as Matrix.rowStochastic"}
Cho $H$ là một đồ thị liên thông có tập đỉnh $S$, gọi là đồ thị các nước đi, và cho $M$ không nhỏ hơn bậc lớn nhất của $H$. **Xích Metropolis** cho $\pi$ trên $H$ có ma trận chuyển
$$
P(x, y) = \frac1M \min\Big(1, \frac{\pi(y)}{\pi(x)}\Big)
$$
với các láng giềng $y$ của $x$ trong $H$, $P(x, y) = 0$ với các $y \ne x$ khác, và $P(x, x) = 1 - \sum_{y \ne x} P(x, y)$.
:::

Từ $x$, xích đề xuất mỗi láng giềng của $x$ với xác suất $1/M$, và nó ở lại $x$ với phần xác suất còn lại. Nó chấp nhận một $y$ được đề xuất với xác suất $\min(1, \pi(y)/\pi(x))$. Ma trận đề xuất $Q$, với $Q(x, y) = 1/M$ cho các láng giềng và $Q(x, x) = 1 - \deg(x)/M$, là đối xứng. Vậy định lý Metropolis của P1 (@thm:metropolis-stationary) áp dụng được: $\pi$ thỏa mãn điều kiện cân bằng chi tiết, $\pi$ là dừng, và xích tối giản vì $H$ liên thông.

::: example ex:mcmc-die (Một con xúc xắc lệch)
Cho $S = \{1, \dots, 6\}$, $\pi(i) = i/21$, cho $H$ là đường đi $1, 2, \dots, 6$ và $M = 2$. Một nước đi lên luôn được chấp nhận, và một nước đi từ $i$ xuống $i - 1$ được chấp nhận với xác suất $(i - 1)/i$ (@fig:mcmc-metropolis). Vậy $P(i, i + 1) = \frac12$ với $i \le 5$, $P(i, i - 1) = \frac{i - 1}{2i}$ với $i \ge 2$, và
$$
P(1, 1) = \tfrac12, \quad P(i, i) = \tfrac{1}{2i} \ (2 \le i \le 5),
    \quad P(6, 6) = \tfrac{7}{12}.
$$
Chương trình `TestNumbersMetropolis` tính $d(t)$ một cách chính xác. Điểm xuất phát xấu nhất là $1$, và $d(8) \approx 0.2751$ và $d(9) \approx 0.2351$, nên $t_{\mathrm{mix}}(\frac14) = 9$. Từ điểm xuất phát $6$, khoảng cách là $0.2102$ tại thời điểm $4$, đã nhỏ hơn $\frac14$.
:::

::: figure fig:mcmc-metropolis {fig=d15-mcmc-metropolis width=0.8}
Xích Metropolis của @ex:mcmc-die. Mỗi mũi tên đi lên là một đề xuất với xác suất $\frac12$ và luôn được chấp nhận. Mũi tên đi xuống từ $i$ được chấp nhận với xác suất $(i - 1)/i$, và đây là nhãn của nó. Các cột cho thấy $\pi(i) = i/21$.
:::

## Động lực học Glauber

Bây giờ cho $S \subseteq A^V$, trong đó $V$ là một tập gồm $n$ vị trí, thường là các đỉnh của một đồ thị, và $A$ là một tập hữu hạn các spin hoặc các màu. Với $x \in S$ và $v \in V$, cho $S_{x, v}$ là tập các $y \in S$ trùng với $x$ tại mọi vị trí khác $v$. Tập này chứa $x$.

::: definition def:mcmc-glauber (Động lực học Glauber) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean, as a ProbabilityTheory.Kernel"}
**Động lực học Glauber** cho $\pi$ là xích chọn một vị trí $v$ theo phân phối đều, rồi đi từ $x$ tới $y \in S_{x, v}$ với xác suất $\pi(y)/\pi(S_{x, v})$. Vậy
$$
P(x, y)
    = \frac1n \sum_{v \,:\, y \in S_{x, v}} \frac{\pi(y)}{\pi(S_{x, v})}.
$$
:::

Trong mỗi bước, spin mới tại $v$ có phân phối của spin tại $v$ theo $\pi$, khi biết mọi spin khác. Vì vậy các nhà vật lý gọi xích này là bể nhiệt. Với $y \ne x$, tổng có nhiều nhất một số hạng, ứng với vị trí mà tại đó $x$ và $y$ khác nhau.

::: proposition prop:mcmc-glauber-reversible (Động lực học Glauber là khả nghịch) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Phân phối $\pi$ thỏa mãn điều kiện cân bằng chi tiết đối với động lực học Glauber. Vậy $\pi$ là một phân phối dừng.
:::

::: proof
Cho $x \ne y$. Nếu $x$ và $y$ khác nhau tại hai vị trí trở lên, thì không tập $S_{x, v}$ nào chứa $y$, và không tập $S_{y, v}$ nào chứa $x$. Vậy $P(x, y) = P(y, x) = 0$. Nếu chúng khác nhau tại đúng vị trí $v$, thì $x$ và $y$ trùng nhau ngoài $v$, nên $S_{x, v} = S_{y, v}$. Khi đó
$$
\pi(x) P(x, y) = \frac{\pi(x) \pi(y)}{n \, \pi(S_{x, v})} = \pi(y) P(y, x).
$$
Cân bằng chi tiết cho một phân phối dừng (@prop:detailed-balance-stationary).
:::

Với các cách tô màu đúng bằng $q$ màu của một đồ thị $G = (V, E)$ và phân phối đều, cho $A_v(x)$ là tập các màu mà không láng giềng nào của $v$ có theo $x$. Ánh xạ $y \mapsto y(v)$ là một song ánh từ $S_{x, v}$ lên $A_v(x)$. Vậy động lực học Glauber cho $v$ một màu theo phân phối đều trên $A_v(x)$, và đây là quy tắc của @sec:mcmc-opening.

::: definition def:mcmc-hardcore (Mô hình hạt cứng) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Cho $G = (V, E)$ là một đồ thị và $\lambda > 0$, gọi là hoạt độ. **Mô hình hạt cứng** là phân phối trên các tập độc lập $I$ của $G$ với
$$
\pi(I) = \frac{\lambda^{|I|}}{Z(\lambda)},
    \qquad Z(\lambda) = \sum_{J} \lambda^{|J|},
$$
trong đó tổng lấy trên mọi tập độc lập $J$.
:::

Hãy viết một tập độc lập thành một vectơ trong $\{0, 1\}^V$. Nếu một láng giềng của $v$ nằm trong $I$, thì $S_{I, v} = \{I\}$. Nếu không, $S_{I, v} = \{I \setminus \{v\}, I \cup \{v\}\}$. Vậy động lực học Glauber chọn $v$ và làm $v$ trống nếu có một láng giềng bị chiếm. Nếu không, nó làm $v$ bị chiếm với xác suất $\lambda/(1 + \lambda)$ và làm $v$ trống với xác suất $1/(1 + \lambda)$. Xích này tối giản, vì mỗi tập có thể đi xuống $\emptyset$ rồi quay lại.

::: definition def:mcmc-ising (Mô hình Ising) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Cho $G = (V, E)$ là một đồ thị và $\beta \ge 0$, gọi là nghịch đảo nhiệt độ. **Mô hình Ising** là phân phối trên $\{-1, +1\}^V$ với
$$
\pi(\sigma)
    = \frac1Z \exp\Big(\beta \sum_{uv \in E} \sigma_u \sigma_v\Big).
$$
:::

Cho $d(\sigma)$ là số cạnh có hai đầu mang spin khác nhau. Khi đó tổng trong số mũ bằng $|E| - 2 d(\sigma)$, nên $\pi(\sigma)$ tỉ lệ với $r^{-d(\sigma)}$ với $r = e^{2\beta}$. Cho $s_v(\sigma)$ là tổng các spin của các láng giềng của $v$. Động lực học Glauber đặt spin tại $v$ bằng $+1$ với xác suất
$$
p_v(\sigma) = \frac{e^{\beta s_v(\sigma)}}{e^{\beta s_v(\sigma)}
    + e^{-\beta s_v(\sigma)}}
    = \frac{r^{s_v(\sigma)}}{r^{s_v(\sigma)} + 1},
$$
và bằng $-1$ trong trường hợp còn lại. Với $r = 2$ và bậc lớn nhất $2$, các xác suất này là $\frac15$, $\frac13$, $\frac12$, $\frac23$ và $\frac45$.

## Tính tối giản cho các cách tô màu

Cho $\Delta$ là bậc lớn nhất của $G$. Với $q \ge \Delta + 1$ màu, một cách tô màu đúng tồn tại, theo phương pháp tham lam. Nhưng @sec:mcmc-opening cho thấy $q = \Delta + 1$ không đủ cho tính tối giản. Thêm một màu nữa là đủ.

::: proposition prop:mcmc-colouring-irreducible (Tính tối giản với Δ + 2 màu) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Nếu $q \ge \Delta + 2$, thì động lực học Glauber trên các cách tô màu đúng bằng $q$ màu của $G$ là tối giản và không tuần hoàn.
:::

::: proof
Cho $x$ và $y$ là các cách tô màu đúng, và đánh số các đỉnh là $v_1, \dots, v_n$. Chúng ta đi từ $x$ tới $y$ trong $n$ giai đoạn. Trước giai đoạn $k$, cách tô màu hiện tại $z$ là đúng, và $z(v_i) = y(v_i)$ với mọi $i < k$.

Trong giai đoạn $k$, đặt $c = y(v_k)$. Lấy mỗi láng giềng $u$ của $v_k$ có $z(u) = c$. Đỉnh $u$ không phải là một trong các đỉnh $v_1, \dots, v_{k-1}$: các đỉnh này có màu của $y$, và $y(u) \ne y(v_k) = c$ vì $u$ là một láng giềng của $v_k$. Các láng giềng của $u$ dùng nhiều nhất $\Delta$ màu. Vậy có ít nhất $q - \Delta - 1 \ge 1$ màu khác $c$ và khác các màu của các láng giềng của $u$. Hãy cho $u$ một trong các màu đó. Đây là một nước đi của xích với xác suất dương, nó giữ $z$ đúng, và nó không cho láng giềng nào của $v_k$ màu $c$. Sau các nước đi này, $c \in A_{v_k}(z)$, và một nước đi cuối cùng cho $v_k$ màu $c$. Các màu của $v_1, \dots, v_{k-1}$ không đổi.

Sau giai đoạn $n$, ta có $z = y$. Mỗi nước đi có xác suất dương, nên từ $x$ đi tới được $y$, và xích là tối giản. Vì $x(v) \in A_v(x)$, ta có $P(x, x) > 0$, nên xích tối giản này không tuần hoàn (P1 Chương 12).
:::

::: example ex:mcmc-many-colours (Các chu trình với ba và bốn màu)
Chu trình $C_6$ có $\Delta = 2$. Với $3$ màu, nó có $2^6 + 2 = 66$ cách tô màu đúng. $6$ cách tô màu có dạng $abcabc$ bị đóng băng: mỗi đỉnh thấy hai màu khác nhau, nên $P(x, x) = 1$. Chương trình `TestC6ThreeColours` tìm thấy rằng $60$ cách tô màu còn lại tạo thành một lớp đóng. Với $4$ màu, có $3^6 + 3 = 732$ cách tô màu đúng, và với $5$ màu trên $C_5$, có $1020$ cách. Ở đây $q \ge \Delta + 2$, nên xích là tối giản theo @prop:mcmc-colouring-irreducible, và `TestManyColoursIrreducible` kiểm tra điều này.
:::

Chương trình cũng kiểm tra chính xác @prop:mcmc-glauber-reversible trên mọi đồ thị có nhiều nhất $5$ đỉnh, mỗi lớp đồ thị đẳng cấu lấy một đồ thị, tổng cộng $52$ đồ thị. Nó làm điều này cho các cách tô màu với $\Delta + 2$ màu, cho mô hình hạt cứng với $\lambda = \frac23$, cho mô hình Ising với $r = 2$ và cho xích Metropolis. Nó so sánh số cách tô màu với một phép đếm bằng bao hàm và loại trừ trên các tập cạnh, và so sánh tổng $Z(\lambda)$ với một phép đếm bằng phép đệ quy theo các đỉnh.

::: check chk:mcmc-rules

1. Hãy viết xích Metropolis cho phân phối đều trên các đỉnh của một chu trình. Đó là xích nào?
2. Trên đường đi có $3$ đỉnh, hãy cho xác suất để động lực học Glauber cho mô hình hạt cứng đi từ $\emptyset$ tới $\{2\}$, trong đó $2$ là đỉnh ở giữa.
:::
