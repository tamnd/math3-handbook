---
title: Số Ramsey của đồ thị hai phía thưa
source: content/D4-probabilistic-method/06-dependent-random-choice/04-drch-ramsey.md
source_hash: "2cad0e89"
translator: agent
reviewed_by: ""
---

D1 Chương 14 định nghĩa [[ramsey-number|số Ramsey]] $R(s, t)$ cho các đồ thị đầy đủ (@def:ramsey-number). Câu hỏi ấy cũng có nghĩa với mỗi đồ thị $H$. $N$ phải lớn đến đâu để mỗi [[edge-coloring|cách tô 2 màu]] các cạnh của [[complete-graph|đồ thị đầy đủ]] $K_N$ đều có một bản sao của $H$ chỉ mang một màu?

::: definition def:drch-graph-ramsey (Số Ramsey của đồ thị)
Cho $H$ là một đồ thị. **Số Ramsey của đồ thị** $H$, ký hiệu $r(H)$, là số nguyên dương nhỏ nhất $N$ sao cho mọi cách tô các cạnh của $K_N$ bằng màu đỏ và màu xanh đều có một bản sao [[monochromatic|đơn sắc]] của $H$. Một bản sao đơn sắc là một [[subgraph|đồ thị con]] của $K_N$, đẳng cấu với $H$, có mọi cạnh cùng một màu.
:::

::: lean def:drch-graph-ramsey
:::

Cho $H$ có $k$ đỉnh. Khi đó $H$ là một đồ thị con của $K_k$, nên $r(H) \le R(k, k)$, và $r(H)$ tồn tại theo @thm:ramsey-finite. Ngoài ra $r(H) \ge k$, vì $K_{k-1}$ có quá ít đỉnh. Với đồ thị đầy đủ, $r(K_k) = R(k, k)$, và $R(k, k) > 2^{k/2}$ theo @thm:erdos-lower-bound. Vậy $r(H)$ có thể lớn theo hàm mũ của số đỉnh của $H$.

Với các đồ thị thưa, tình hình khác hẳn. Burr và Erdős [@burrerdos1975] phỏng đoán rằng $r(H) \le c(\Delta) \, n$ với mọi đồ thị $H$ có $n$ đỉnh và bậc lớn nhất $\Delta$, trong đó $c(\Delta)$ chỉ phụ thuộc vào $\Delta$. Chvátal, Rödl, Szemerédi và Trotter đã chứng minh điều này, và một số đồ thị hai phía cần $c(\Delta) \ge 2^{c \Delta}$ với một hằng số $c > 0$ [@foxsudakov2011, Section 6]. Với đồ thị hai phía, lựa chọn ngẫu nhiên phụ thuộc cho một cận có dạng $2^{c \Delta} n$.

::: theorem thm:drch-ramsey-bipartite (Đồ thị hai phía có bậc bị chặn) {lean="none: rests on dependent random choice for colorings and an embedding; the proof is long"}
Cho $H$ là một đồ thị hai phía có $n$ đỉnh và bậc lớn nhất $\Delta \ge 1$. Khi đó
$$ r(H) \le \Delta \, 2^{\Delta + 3} \, n \le 2^{2 \Delta + 3} \, n . $$
:::

Chứng minh là của Fox và Sudakov [@foxsudakov2009], như trong [@foxsudakov2011, Theorem 6.1 and Corollary 6.2]. Nó chứng minh một khẳng định về đồ thị dày, và màu có nhiều cạnh hơn cho ta định lý.

::: proof
Viết $d = \Delta$. Vì $H$ có một cạnh, $n \ge 2$. Ta chứng minh khẳng định sau. Cho $0 < \varepsilon \le 1$, và $G$ là một đồ thị có $N \ge 8d \, \varepsilon^{-d} n$ đỉnh và ít nhất $\varepsilon \binom{N}{2}$ cạnh. Khi đó $G$ chứa $H$.

Trong một cách tô màu $K_N$ với $N \ge d \, 2^{d+3} n$, có một màu có ít nhất $\frac{1}{2} \binom{N}{2}$ cạnh. Khẳng định với $\varepsilon = 1/2$ cần $N \ge 8d \, 2^d n = d \, 2^{d+3} n$, nên màu này chứa $H$. Ngoài ra $d \le 2^d$, và điều này cho cận thứ hai.

*Bước 1: một tập có ít tập xấu.* Đặt $\varepsilon_1 = (1 - 1/N) \, \varepsilon$. Bậc trung bình của $G$ ít nhất là $\varepsilon (N - 1) = \varepsilon_1 N$. Vì $N \ge 16 d$, ta có $(1 - 1/N)^d \ge 1 - d/N > 1/2$, nên $\varepsilon_1^d N > \varepsilon^d N / 2 \ge 4dn$.

Chọn $d$ đỉnh của $G$ một cách ngẫu nhiên đều, độc lập và có lặp lại, và gọi $A$ là lân cận chung của chúng. Như trong chứng minh của @thm:drch-lemma, $\mathbb{E} \lvert A \rvert \ge \varepsilon_1^d N$. Gọi một tập $S$ gồm $d$ đỉnh là *xấu* nếu $\lvert N(S) \rvert < n$, và gọi $Z$ là số tập xấu nằm trong $A$. Theo @eq:drch-subset,
$$ \mathbb{E}[Z] \le \binom{N}{d} \left( \frac{n}{N} \right)^d \le \frac{n^d}{d!} . $$
Đặt $\mu = (\mathbb{E} \lvert A \rvert)^d$. Trước hết giả sử $\mathbb{E}[Z] > 0$. Hàm $z \mapsto \max(z, 0)^d$ lồi, nên bất đẳng thức Jensen cho $\mathbb{E} \lvert A \rvert^d \ge \mu$. Vậy
$$ \mathbb{E} \left[ \lvert A \rvert^d - \frac{\mu \, Z}{2 \, \mathbb{E}[Z]} - \frac{\mu}{2} \right] \ge \mu - \frac{\mu}{2} - \frac{\mu}{2} = 0 . $$
Cố định một cách chọn cho giá trị ít nhất là 0. Khi đó $\lvert A \rvert^d \ge \mu / 2$, và $Z \le 2 \lvert A \rvert^d \, \mathbb{E}[Z] / \mu$. Nếu $\mathbb{E}[Z] = 0$ thì luôn có $Z = 0$, và ta cố định một cách chọn với $\lvert A \rvert \ge \mathbb{E} \lvert A \rvert$.

Trong cả hai trường hợp, $\lvert A \rvert \ge 2^{-1/d} \, \mathbb{E} \lvert A \rvert \ge \varepsilon_1^d N / 2 > 2dn$. Ngoài ra, với $\mu \ge (\varepsilon_1^d N)^d$ và $n / (\varepsilon_1^d N) < 1/(4d)$,
$$ Z \le \frac{2 \lvert A \rvert^d n^d}{d! \, (\varepsilon_1^d N)^d} < \frac{2 \lvert A \rvert^d}{d! \, (4d)^d} . $$
Đặt $u = \lvert A \rvert$. Vì $u > 2(d - 1)$, mỗi thừa số $u - i$ với $1 \le i \le d - 1$ lớn hơn $u/2$. Vậy $u^d \le 2^{d-1} d! \binom{u}{d}$, và $Z < (2d)^{-d} \binom{u}{d}$.

Vậy $G$ có một tập $U = A$ gồm $u > 2dn \ge 4d$ đỉnh trong đó có ít hơn $(2d)^{-d} \binom{u}{d}$ tập $d$ đỉnh là xấu.

*Bước 2: các tập tốt.* Với $S \subseteq U$ có $\lvert S \rvert = j \le d$, gọi $\beta(S)$ là số $d$-tập xấu trong $U$ chứa $S$. Gọi $S$ là *tốt* nếu
$$ \beta(S) < (2d)^{j - d} \binom{u}{d - j} . $$
Tập rỗng là tốt, theo Bước 1. Một tập tốt có $d$ đỉnh thì có $\beta(S) < 1$, nên nó không xấu, và nó có ít nhất $n$ đỉnh kề chung.

Cho $S$ tốt với $j < d$, và đặt $k = d - j$. Số $d$-tập trong $U$ chứa $S$ là $\binom{u - j}{k}$. Vì $u > 3d - 1$, mỗi thừa số trong
$$ \frac{\binom{u - j}{k}}{\binom{u}{k}} = \prod_{i = 0}^{k - 1} \left( 1 - \frac{j}{u - i} \right) $$
lớn hơn $1/2$. Vậy $\binom{u-j}{k} > 2^{-k} \binom{u}{k} \ge (2d)^{-k} \binom{u}{k} > \beta(S)$. Có một $d$-tập chứa $S$ không xấu, và $N(S)$ chứa lân cận chung của nó. Vậy mọi tập tốt đều có ít nhất $n$ đỉnh kề chung.

Lại cho $S$ tốt với $j < d$ và $k = d - j$. Gọi $B_S$ là tập các $v \in U \setminus S$ mà $S \cup \{v\}$ không tốt. Mỗi $d$-tập xấu chứa $S$ có $k$ đỉnh nằm ngoài $S$, nên $\sum_{v \in U \setminus S} \beta(S \cup \{v\}) = k \, \beta(S)$. Mỗi $v \in B_S$ góp ít nhất $(2d)^{1 - k} \binom{u}{k - 1}$ vào tổng. Với $\binom{u}{k} / \binom{u}{k-1} = (u - k + 1)/k$,
$$ \lvert B_S \rvert < \frac{k \, (2d)^{-k} \binom{u}{k}}{(2d)^{1 - k} \binom{u}{k - 1}} = \frac{u - k + 1}{2d} \le \frac{u}{2d} . $$

*Bước 3: phép nhúng.* Gọi $V_1$ và $V_2$ là hai phần của $H$, và liệt kê $V_1$ thành $w_1, \dots, w_p$. Ta ánh xạ $w_1, \dots, w_p$ vào $U$ lần lượt từng đỉnh bằng một đơn ánh $f$. Ta giữ quy tắc sau: với mỗi $w \in V_2$, ảnh $f(N(w) \cap \{w_1, \dots, w_i\})$ của các đỉnh kề của nó đã được nhúng là tốt. Lúc bắt đầu, mỗi ảnh là $\emptyset$, một tập tốt.

Ở bước $i$, cho $w \in V_2$ là một đỉnh kề của $w_i$. Tập $S_w = f(N(w) \cap \{w_1, \dots, w_{i-1}\})$ của nó là tốt, và có ít hơn $d$ đỉnh, vì $w_i$ là một đỉnh kề của $w$ nằm ngoài danh sách đó. Ta chọn $f(w_i)$ trong $U$, ngoài $i - 1$ đỉnh đã dùng và ngoài $B_{S_w}$ với mỗi $w$ như vậy. Vì $w_i$ có không quá $d$ đỉnh kề, có ít hơn $u/2 + i$ đỉnh bị loại. Ngoài ra $u/2 > dn \ge n > i$, nên có ít hơn $u$ đỉnh bị loại, và có một cách chọn. Khi đó mỗi ảnh mới $S_w \cup \{f(w_i)\}$ là tốt, và các ảnh khác không đổi.

Sau bước $p$, tập $f(N(w))$ là tốt với mỗi $w \in V_2$, nên nó có ít nhất $n$ đỉnh kề chung. Nếu $w$ không có đỉnh kề nào thì $f(N(w)) = \emptyset$, và $N(\emptyset) = V(G)$. Lấy lần lượt từng đỉnh của $V_2$, và ánh xạ mỗi $w$ tới một đỉnh chưa dùng của $N(f(N(w)))$. Mỗi lúc có ít hơn $n$ đỉnh đã dùng, nên điều này làm được. Mỗi cạnh của $H$ nối $V_1$ với $V_2$, và nó đi tới một cạnh của $G$. Vậy $G$ chứa $H$.
:::

Bước 1 chọn cùng một tập ngẫu nhiên $A$ như @thm:drch-lemma, nhưng các tập xấu có thể nhiều hơn số đỉnh của $U$, nên không thể bỏ hết chúng. Bước 3 lái phép nhúng tránh chúng.

@fig:drch-ramsey minh họa định lý cho hình lập phương $Q_3$, một đồ thị hai phía có 8 đỉnh và bậc lớn nhất 3.

::: figure fig:drch-ramsey {fig=d4-drch-ramsey width=1}
(a) Một cách tô màu ngẫu nhiên 45 cạnh của $K_{10}$ (hạt giống 1), với 23 cạnh nét liền và 22 cạnh nét đứt. (b) Một $Q_3$ đơn sắc ở màu nét đứt, trên 8 trong 10 đỉnh, tìm được bằng một phép tìm kiếm. Một cách tô màu không chứng minh được $r(Q_3) \le 10$, và định lý chỉ bảo đảm có một $Q_3$ đơn sắc khi $N \ge 1536$.
:::

## Số Ramsey của các hình lập phương

[[hypercube-graph|Đồ thị siêu lập phương]] $Q_d$ có các đỉnh là $2^d$ từ nhị phân độ dài $d$. Hai từ kề nhau khi chúng khác nhau ở đúng một vị trí (@def:graph-hypercube). Mỗi đỉnh có bậc $d$. Các từ có một số chẵn chữ số một tạo thành một phần và các từ còn lại tạo thành phần thứ hai, nên $Q_d$ là đồ thị hai phía. @fig:drch-cube vẽ $Q_3$ và $Q_4$.

::: figure fig:drch-cube {fig=d4-drch-cube width=1}
Các hình lập phương $Q_3$ và $Q_4$, các từ có trọng số chẵn tô màu nhấn và các từ có trọng số lẻ vẽ bằng mực. (a) $Q_3$ có 8 đỉnh chia thành hai phần 4 đỉnh, và 12 cạnh. (b) $Q_4$ có 16 đỉnh chia thành hai phần 8 đỉnh, và 32 cạnh.
:::

::: corollary cor:drch-cube (Số Ramsey của các hình lập phương) {lean="none: rests on thm:drch-ramsey-bipartite"}
Với mỗi $d \ge 1$,
$$ r(Q_d) \le d \, 2^{2d + 3} . $$
:::

::: proof
Hình lập phương $Q_d$ là đồ thị hai phía có $n = 2^d$ đỉnh và bậc lớn nhất $d$. Theo @thm:drch-ramsey-bipartite, $r(Q_d) \le d \, 2^{d+3} \, 2^d = d \, 2^{2d + 3}$.
:::

Với $Q_3$, cận là $3 \cdot 2^9 = 1536$, và với $Q_4$ nó là $4 \cdot 2^{11} = 8192$. Bổ đề cơ bản cho $r(Q_d) \le 2^{3d}$ với $t = 3d/2$ đỉnh ngẫu nhiên [@foxsudakov2011, Theorem 3.4], và đó là @exr:drch-cube-basic.

Số đỉnh của $Q_d$ là $2^d$, nên $r(Q_d) \ge 2^d$. Burr và Erdős phỏng đoán rằng $r(Q_d) \le c \, 2^d$ với một hằng số $c$. Một bản thảo của OpenAI, đề ngày 23 tháng 9 năm 2026, tuyên bố một chứng minh [@openai2026z]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. Hệ quả cho $r(Q_d) \le 2^{2d + 3 + \log_2 d}$, nên số mũ khoảng gấp đôi số mũ trong giả thuyết.

::: check chk:drch-ramsey
1. Vì sao $r(H) \ge \lvert V(H) \rvert$ đúng với mọi đồ thị $H$?
2. Ở Bước 3 của chứng minh, vì sao mỗi tập $S_w$ có ít hơn $d$ đỉnh khi $w_i$ là một đỉnh kề của $w$?
3. Với những $d$ nào thì cận $2^{3d}$ tốt hơn $d \, 2^{2d+3}$, và cận nào tốt hơn cho $Q_{10}$?
:::
