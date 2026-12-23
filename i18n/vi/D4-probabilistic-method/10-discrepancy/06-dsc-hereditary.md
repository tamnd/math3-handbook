---
title: "Độ lệch di truyền"
source: content/D4-probabilistic-method/10-discrepancy/06-dsc-hereditary.md
source_hash: "be6c643a"
translator: agent
reviewed_by: ""
---

Một hệ có thể có độ lệch 0 vì một lý do dễ bị phá vỡ. Lấy một hệ bất kỳ $(T_1, \dots, T_m)$ trên $[n]$, và đặt $S_i = T_i \cup \{j + n : j \in T_i\}$ trên $[2n]$. Cho bản sao $j + n$ của mỗi điểm màu ngược lại; khi đó mọi tổng đều bằng 0. Nếu ta xóa các bản sao, hệ cũ trở lại, với độ lệch riêng của nó.

Với một hệ $\mathcal{S} = (S_1, \dots, S_m)$ trên $X$ và một tập khác rỗng $J \subseteq X$, thu hẹp $\mathcal{S}|_J$ là hệ $(S_1 \cap J, \dots, S_m \cap J)$ trên $J$.

::: definition def:dsc-hereditary (Độ lệch di truyền và độ lệch tuyến tính)
Cho $\mathcal{S} = (S_1, \dots, S_m)$ là một hệ tập trên $[n]$, với $n, m \ge 1$. Ta gọi số sau là **độ lệch di truyền** của $\mathcal{S}$:
$$ \operatorname{herdisc}(\mathcal{S}) = \max_{J} \operatorname{disc}(\mathcal{S}|_J) , $$
cực đại lấy trên mọi tập khác rỗng $J \subseteq [n]$. Ta gọi số sau là **độ lệch tuyến tính** của $\mathcal{S}$:
$$ \operatorname{lindisc}(\mathcal{S}) = \max_{w \in [-1, 1]^n} \; \min_{x \in \{-1, 1\}^n} \; \max_i \Bigl\lvert \sum_{j \in S_i} (x_j - w_j) \Bigr\rvert . $$ {#eq:dsc-lindisc}
:::

::: lean def:dsc-hereditary
:::

Cực đại theo $w$ tồn tại: cực tiểu trên hữu hạn vectơ $x$ là một hàm liên tục của $w$ trên hình lập phương đóng $[-1, 1]^n$.

Độ lệch tuyến tính hỏi ta có thể làm tròn tốt đến đâu một vectơ $w$ có các phần tử trong $[-1, 1]$ thành một vectơ các dấu, với sai số nhỏ trên mọi tập. Cách chọn $w = 0$ cho $\operatorname{disc}(\mathcal{S}) \le \operatorname{lindisc}(\mathcal{S})$, và $J = [n]$ cho $\operatorname{disc}(\mathcal{S}) \le \operatorname{herdisc}(\mathcal{S})$. Trong ví dụ ở trên, $\operatorname{disc} = 0$ nhưng $\operatorname{herdisc}$ ít nhất bằng độ lệch của hệ cũ.

::: example ex:dsc-herdisc-intervals (Trở lại các khoảng)
Cho $\mathcal{S}$ là hệ các khoảng của $[n]$ trong @ex:dsc-intervals, và cho $J = \{j_1 < j_2 < \dots < j_k\}$. Mỗi khoảng của $[n]$ giao với $J$ theo một tập các điểm liên tiếp $j_a, \dots, j_b$, hoặc không có điểm chung nào. Phép tô màu xen kẽ dọc theo $j_1, j_2, \dots$ cho mỗi tập như vậy tổng 0 hoặc $\pm 1$. Một khoảng một điểm có tổng $\pm 1$ dưới mọi phép tô màu, nên $\operatorname{herdisc}(\mathcal{S}) = 1$.
:::

## Làm tròn bằng độ lệch di truyền

Lovász, Spencer và Vesztergombi chứng minh rằng độ lệch di truyền nhỏ cho một cách làm tròn tốt với mọi vectơ [@lovaszspencervesztergombi1986]. Chứng minh làm tròn mỗi lần một chữ số nhị phân.

::: theorem thm:dsc-lindisc (Lovász, Spencer và Vesztergombi) {lean="none: a rounding argument over binary digits; the proof is long"}
Mọi hệ tập $\mathcal{S}$ trên $[n]$, với $n, m \ge 1$, có $\operatorname{lindisc}(\mathcal{S}) \le 2 \operatorname{herdisc}(\mathcal{S})$.
:::

::: proof
Đặt $H = \operatorname{herdisc}(\mathcal{S})$, và với $x \in \{-1, 1\}^n$ và $w \in [-1, 1]^n$, viết $E(x, w) = \max_i \lvert \sum_{j \in S_i} (x_j - w_j) \rvert$. Gọi $D_k$ là tập các vectơ trong $[-1, 1]^n$ có các phần tử là bội nguyên của $2^{-k}$. Ta chứng minh bằng quy nạp theo $k$: mỗi $w \in D_k$ có một $x$ với $E(x, w) \le (2 - 2^{-k}) H$.

Với $k = 0$, các phần tử của $w$ là $-1$, $0$ hoặc $1$. Đặt $x_j = w_j$ ở chỗ $w_j = \pm 1$, và gọi $J$ là tập các $j$ với $w_j = 0$. Nếu $J$ rỗng thì $E(x, w) = 0$. Nếu không, tô màu $J$ bằng một phép tô màu của $\mathcal{S}|_J$ có độ lệch không quá $H$. Khi đó $\sum_{j \in S_i} (x_j - w_j) = x(S_i \cap J)$, nên $E(x, w) \le H$.

Cho $k \ge 1$ và $w \in D_k$. Gọi $J$ là tập các $j$ sao cho $w_j$ là một bội lẻ của $2^{-k}$. Nếu $J$ rỗng thì $w \in D_{k-1}$, và khẳng định cho $k - 1$ kéo theo khẳng định cho $k$. Nếu không, cho $z$ là một phép tô màu của $\mathcal{S}|_J$ có độ lệch không quá $H$, và đặt $z_j = 0$ với $j \notin J$. Đặt $w' = w + 2^{-k} z$. Mỗi $w_j$ với $j \in J$ nằm thực sự giữa $-1$ và $1$, nên $\lvert w_j \rvert \le 1 - 2^{-k}$, và $w'$ thuộc $[-1, 1]^n$. Các phần tử của nó là các bội chẵn của $2^{-k}$, nên $w' \in D_{k-1}$. Theo khẳng định cho $k - 1$, có một $x$ với $E(x, w') \le (2 - 2^{-k+1}) H$. Khi đó
$$ \sum_{j \in S_i} (x_j - w_j) = \sum_{j \in S_i} (x_j - w_j') + 2^{-k} z(S_i \cap J) , $$
nên $E(x, w) \le (2 - 2^{-k+1}) H + 2^{-k} H = (2 - 2^{-k}) H$.

Bây giờ cho $w \in [-1, 1]^n$ là một vectơ bất kỳ, và cho $k \ge 0$. Làm tròn mỗi phần tử đến một bội gần nhất của $2^{-k}$ cho $w^{(k)} \in D_k$ với $\lvert w_j - w^{(k)}_j \rvert \le 2^{-k}$. Theo khẳng định, có một $x$ với $E(x, w) \le E(x, w^{(k)}) + n 2^{-k} \le 2H + n 2^{-k}$. Chỉ có $2^n$ vectơ $x$, nên một trong số chúng dùng được cho vô hạn giá trị $k$. Vectơ $x$ này có $E(x, w) \le 2H$. Vậy cực tiểu trong @eq:dsc-lindisc không quá $2H$ với mỗi $w$.
:::

Với các khoảng của @ex:dsc-herdisc-intervals, định lý cho $\operatorname{lindisc} \le 2$.

## Cấp số cộng

Một cấp số cộng trong $[n]$ là một tập $\{a, a + d, \dots, a + (k - 1) d\} \subseteq [n]$ với $k \ge 1$ và $d \ge 1$. Gọi $\mathcal{P}_n$ là hệ gồm mọi cấp số cộng trong $[n]$, mỗi tập được liệt kê một lần.

::: proposition prop:dsc-progressions (Cấp số cộng và phép tô màu ngẫu nhiên) {lean="none: rests on thm:dsc-random"}
Với mỗi $n \ge 1$, hệ $\mathcal{P}_n$ có không quá $n^3$ tập, và $\operatorname{disc}(\mathcal{P}_n) \le \sqrt{6 n \ln(2n)}$.
:::

::: proof
Có $n$ tập gồm một điểm. Một cấp số cộng có $k \ge 2$ điểm có điểm đầu $a \le n$, công sai $d \le n - 1$ và số điểm $k \le n$, và ba số này xác định nó. Vậy $\lvert \mathcal{P}_n \rvert \le n + n^2 (n - 1) \le n^3$. @thm:dsc-random với $m \le n^3$ cho cận $\sqrt{2 n \ln(2 n^3)}$. Vì $2 n^3 \le (2n)^3$, cận này không quá $\sqrt{6 n \ln(2n)}$.
:::

Với $n = 4$ có 13 cấp số cộng, và với $n = 5$ có 22 (@exr:dsc-progression-count). @fig:dsc-progressions cho thấy một phép tô màu ngẫu nhiên của $[64]$ và cấp số cộng xấu nhất của nó.

::: figure fig:dsc-progressions {fig=d4-dsc-progressions width=1}
Một phép tô màu ngẫu nhiên đều của $[64]$ (hạt giống 3), với các ô đậm cho $+1$ và các ô nhạt cho $-1$. Các chấm đánh dấu cấp số cộng xấu nhất trong 7888 cấp số cộng trong $[64]$, đó là $25, 27, \dots, 61$ với 19 điểm và tổng 13. Các cận của @prop:dsc-progressions là $\sqrt{2 n \ln(2m)} = 35.17$ với $m = 7888$, và $\sqrt{6 n \ln(2n)} = 43.16$.
:::

Ở đây một phép tô màu ngẫu nhiên còn xa sự thật. Roth chứng minh một cận dưới có cỡ nhỏ hơn.

::: proposition prop:dsc-roth (Roth) {lean="none: Roth's lower bound uses Fourier analysis; the proof is long"}
Có một hằng số $c > 0$ sao cho $\operatorname{disc}(\mathcal{P}_n) \ge c \, n^{1/4}$ với mọi $n \ge 1$.
:::

Ta phát biểu kết quả này mà không chứng minh [@roth1964]. Chứng minh của Roth dùng giải tích Fourier trên các số nguyên. Năm 1996, Matoušek và Spencer chứng minh rằng $\operatorname{disc}(\mathcal{P}_n) \le C n^{1/4}$ với một hằng số $C$ [@matousekspencer1996]. Chứng minh của họ dùng các phép tô màu một phần, như trong @sec:dsc-partial. Vậy $\operatorname{disc}(\mathcal{P}_n)$ có cỡ $n^{1/4}$.

::: check chk:dsc-hereditary
1. Cho $\mathcal{S}$ là hệ gồm một tập $S_1 = [n]$. Tìm $\operatorname{herdisc}(\mathcal{S})$.
2. Trong chứng minh của @thm:dsc-lindisc với $k = 1$, cho $n = 3$, $S_1 = [3]$ và $w = (1/2, 1/2, 0)$. Tìm $J$, một phép tô màu $z$, vectơ $w'$, và một $x$ cuối cùng với $E(x, w) \le 3H/2$.
3. Liệt kê 13 cấp số cộng trong $[4]$.
:::
