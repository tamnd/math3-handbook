---
title: "Lời giải"
source: content/N16-ergodic-theory/12-amenable-groups/solutions.md
source_hash: "fcecb7de"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:flr-opening
1. Bước $S$ làm thay đổi $2k$ trong $nk$ điểm, tức là tỉ lệ $\frac2n$. Bước $T$ làm thay đổi tỉ lệ $\frac2k$.
2. Ta có $B_1 = \{1, a, a^{-1}, b, b^{-1}\}$ và $aB_1 = \{a, a^2, 1, ab, ab^{-1}\}$. Các từ $1$ và $a$ thuộc cả hai tập. Vậy sáu từ thuộc đúng một trong hai tập, và tỉ lệ là $\frac65$.
:::

::: answer chk:flr-actions
1. Một tập là bất biến khi và chỉ khi $T^{-1}A = A$, nên tác động là ergodic khi và chỉ khi $T$ là ergodic. Tác động không phải là trộn: $T_{(i,i)}$ là ánh xạ đồng nhất với vô hạn cặp $(i, i)$, và với các cặp này $\mu(A \cap A) - \mu(A)^2 > 0$.
2. Ta có $(S_g(S_hx))_k = (S_hx)_{gk} = x_{hgk}$, nên $S_gS_h = S_{hg}$. Công thức $(S_gx)_h = x_{g^{-1}h}$ cho một tác động.
:::

::: answer chk:flr-means
1. Mọi tập một điểm có cùng một kích thước $p$, và $kp \le m(\mathbb{Z}) = 1$ với mỗi $k$. Vậy $p = 0$ và $m(\{0, 5\}) = 0$. Các tập $A$, $A + 1$, $A + 2$ có cùng một kích thước và có hợp là $\mathbb{Z}$, nên $m(A) = \frac13$.
2. Phép dựng trong chứng minh của @thm:flr-folner cho giá trị $1$ với các khoảng $[0, n)$ và giá trị $0$ với các khoảng $[-n, 0)$.
:::

::: answer chk:flr-groups
1. Có. Nhóm này là hợp của các nhóm hữu hạn gồm các hoán vị chỉ dời chỗ các số nhỏ hơn $n$. Dùng phần 4 của @prop:flr-closure.
2. Đi tới vị trí $2$, đổi trạng thái của đèn $2$, đi tới vị trí $-1$, và đổi trạng thái của đèn $-1$. Kết quả là $(\{-1, 2\}, -1)$.
:::

::: answer chk:flr-invariant
1. Nhóm này là amenable: các phép tịnh tiến theo số nguyên là một nhóm con chuẩn tắc abel, và nhóm thương có hai phần tử. Không có độ đo xác suất bất biến nào, vì mọi khoảng $[k, k + 1)$ sẽ có cùng một độ đo. Đường thẳng không compact.
2. Mỗi giới hạn của một dãy con là một độ đo xác suất bất biến của $h$, nên nó là $\delta_0$.
:::

::: answer chk:flr-mean-ergodic
1. Trung bình trên mọi $g \in \Gamma$ đã bằng $\mathbb{E}[f \mid \mathcal{I}_\Gamma]$. Đó là trung bình của $f$ trên quỹ đạo.
2. Trung bình của $u \circ T_h \circ T_g^{-1}$ trên $g \in F_n$ là một tổng trên tập $F_nh^{-1}$. Vậy chứng minh cần $F_nh \triangle F_n$ nhỏ, và điều này không suy ra từ @eq:flr-folner. Với các nhóm abel thì không có gì khác nhau.
:::

::: answer chk:flr-pointwise
1. Khoảng $v + [0, n)$ phải chứa $0$, và ta cần $1 > \lambda n$, tức là $n \le k$ với $\varepsilon$ nhỏ. Vậy $E = \{-k + 1, \dots, 0\}$ có $k$ điểm. Vế phải là $\frac2\lambda$, lớn hơn $2k$ một chút.
2. Tổng của $x_u - \frac12$ trên một khoảng $n$ điểm có mômen bậc bốn $\frac{n}{16} + \frac{3n(n-1)}{16} \le \frac{3n^2}{16}$. Theo bất đẳng thức Markov, $\lvert A_{F_n}f - \frac12 \rvert > \varepsilon$ có xác suất không quá $\frac{3}{16 n^2 \varepsilon^4}$. Tổng theo $n$ là hữu hạn, nên theo bổ đề Borel-Cantelli thứ nhất, với hầu mọi $x$ điều này chỉ xảy ra hữu hạn lần. Dãy này không ôn hòa: hợp trong @eq:flr-tempered chứa mọi số nguyên từ $1$ tới $c_n = \frac{n(n-1)}{2}$. Vậy tính ôn hòa là đủ cho định lý, nhưng nó không cần thiết đối với một hàm.
:::

::: answer chk:flr-beyond
1. Theo modulo $2$ ta có $x_{i,1} = x_{i,0} + x_{i+1,0}$ và $x_{i,2} = x_{i,1} + x_{i+1,1} = x_{i,0} + x_{i+2,0}$. Với $i = 0$ đây là tam giác gồm $x_{0,0}$, $x_{2,0}$ và $x_{0,2}$.
2. Không. Ta có $1 + a^3 + (1 + a)^3 = a + a^2 \ne 0$, và các tổng của một hoặc hai trong ba giá trị cũng khác $0$. Vậy ba bit độc lập, và độ đo là $\frac18$.
:::

::: answer chk:flr-computing
1. Phần tử đơn vị có độ dài $0$. Với $n = 0$ số phần tử là $1$, và $t, t^{-1}, a$ nhận độ dài $1$. Với $n = 1$ số phần tử là $4$. Các tích của $t, t^{-1}, a$ với ba phần tử này là phần tử đơn vị (ba lần) và sáu phần tử mới $t^2$, $t^{-2}$, $at$, $at^{-1}$, $ta$, $t^{-1}a$. Vậy số phần tử tiếp theo là $10$.
2. Nếu không có các phần tử nghịch đảo, nó chỉ đếm các tích của các phần tử trong danh sách. Với $\mathbb{Z}$ và danh sách chỉ có phần tử $1$, nó sẽ cho các tập $\{0, \dots, n\}$ và không bao giờ tới các số nguyên âm.
:::

## Bài tập

::: solution exr:flr-intervals
Bước $1$ đưa một điểm ra khỏi khoảng và đưa một điểm vào. Vậy các tỉ lệ là $\frac2n$ và $\frac{2}{n+1}$, và chúng dần tới $0$. Số $1$ sinh ra $\mathbb{Z}$, nên @lem:flr-generators cho điều phải chứng minh. Điểm đầu của khoảng không có vai trò gì.
:::

::: solution exr:flr-finite
Cho $m$ là một trung bình bất biến, và gọi $\delta_g$ là hàm chỉ thị của $\{g\}$. Do tính bất biến, $m(\delta_g)$ là cùng một số với mọi $g$, và tổng theo $g$ là $m(1) = 1$. Vậy $m(\delta_g) = \frac{1}{\lvert \Gamma \rvert}$, và $m(\varphi) = \sum_g \varphi(g) \, m(\delta_g)$ là trung bình thông thường. Trung bình này bất biến, nên có đúng một trung bình bất biến.
:::

::: solution exr:flr-sphere
Có $4$ cách chọn chữ cái đầu tiên. Mỗi chữ cái sau đó có thể là chữ cái bất kỳ khác nghịch đảo của chữ cái đứng ngay trước, nên có $3$ cách chọn. Vậy với $n \ge 1$ có $4 \cdot 3^{n-1}$ từ. Cùng với từ rỗng ta có
$$ \lvert B_n \rvert = 1 + 4 \sum_{k=1}^{n} 3^{k-1} = 1 + 4 \cdot \frac{3^n - 1}{2} = 2 \cdot 3^n - 1 . $$
:::

::: solution exr:flr-diagonal
Điểm $(i, j)$ ở lại trong hình vuông khi và chỉ khi $i \le n - 2$ và $j \le n - 2$. Vậy $n^2 - (n - 1)^2 = 2n - 1$ điểm rời khỏi, và cũng có chừng ấy điểm đi vào. Tỉ lệ là $\frac{2(2n-1)}{n^2}$, nhỏ hơn một chút so với hai lần tỉ lệ $\frac2n$ của một bước dọc theo một trục.
:::

::: solution exr:flr-not-tempered
Với $k < n$ các hiệu $u - v$ với $u \in F_n$ và $v \in F_k$ lấp đầy khoảng từ $n^2 - k^2 - k$ tới $n^2 + n - k^2$. Khoảng ứng với $k$ bắt đầu tại $n^2 - k(k+1)$, còn khoảng ứng với $k + 1$ kết thúc tại $n^2 + n - (k+1)^2 = n^2 - k(k+1) + (n - k - 1)$. Vậy với $k + 1 < n$ hai khoảng giao nhau hoặc kề nhau. Hợp với $k = 1, \dots, n - 1$ là khoảng từ $n^2 - (n-1)n = n$ tới $n^2 + n - 1$, với $n^2$ phần tử. Nhưng $\lvert F_n \rvert = n + 1$, và $\frac{n^2}{n+1}$ không bị chặn.
:::

::: solution exr:flr-tempered-subsequence
Ta chọn $n_1 = 1$ rồi lần lượt chọn $n_2 < n_3 < \cdots$. Giả sử đã chọn $n_1, \dots, n_j$. Tập $U = \bigcup_{i \le j} F_{n_i}^{-1}$ hữu hạn. Với mỗi $n$ ta có
$$ \Big\lvert \bigcup_{g \in U} gF_n \Big\rvert \le \lvert F_n \rvert + \sum_{g \in U} \lvert gF_n \setminus F_n \rvert . $$
Tổng này có hữu hạn số hạng, và mỗi số hạng chia cho $\lvert F_n \rvert$ dần tới $0$. Vậy với một $n_{j+1} > n_j$ nào đó tổng này không quá $\varepsilon\lvert F_{n_{j+1}} \rvert$. Do đó dãy con là ôn hòa với $C = 1 + \varepsilon$, với $\varepsilon > 0$ bất kỳ mà ta cố định từ trước. Ta không thể đạt được một $C < 1$, vì mỗi tập $gF_n$ có $\lvert F_n \rvert$ phần tử.
:::

::: solution exr:flr-subexponential
Ta khẳng định rằng $\liminf_n \lvert B_{n+1} \rvert / \lvert B_n \rvert = 1$. Nếu không, có $c > 1$ và $n_0$ sao cho $\lvert B_{n+1} \rvert \ge c \lvert B_n \rvert$ với mọi $n \ge n_0$. Khi đó $\lvert B_n \rvert \ge c^{n - n_0}$ với $n \ge n_0$. Theo giả thiết $\lvert B_n \rvert \le c^{n/2}$ với mọi $n$ đủ lớn, và đây là một mâu thuẫn.

Vậy dọc theo một dãy con $\lvert B_{n+1} \rvert / \lvert B_n \rvert \to 1$. Với $s \in S$ ta có $sB_n \subseteq B_{n+1}$, và hai tập $sB_n$ và $B_n$ có cùng số phần tử. Vậy
$$ \frac{\lvert sB_n \triangle B_n \rvert}{\lvert B_n \rvert} = \frac{2 \lvert sB_n \setminus B_n \rvert}{\lvert B_n \rvert} \le 2 \, \frac{\lvert B_{n+1} \rvert - \lvert B_n \rvert}{\lvert B_n \rvert} , $$
và đại lượng này dần tới $0$ dọc theo dãy con. Theo @lem:flr-generators dãy con này là một dãy Følner.
:::

::: solution exr:flr-translates
Ánh xạ $x \mapsto xg_n$ là một song ánh của $\Gamma$, và nó giao hoán với $x \mapsto gx$. Nó đưa $F_n$ tới $F_ng_n$ và đưa $gF_n$ tới $gF_ng_n$. Vậy $\lvert gF_ng_n \triangle F_ng_n \rvert = \lvert gF_n \triangle F_n \rvert$, và $\lvert F_ng_n \rvert = \lvert F_n \rvert$.
:::

::: solution exr:flr-two-rotations
Cho $\alpha$ vô tỉ. Một tập bất biến của tác động thì bất biến dưới phép quay với $\alpha$, và phép quay này là ergodic theo @thm:mps-rotation. Vậy tập ấy có độ đo $0$ hoặc $1$. Với $\beta$ vô tỉ, chứng minh giống như vậy.

Bây giờ cho $\alpha$ và $\beta$ hữu tỉ với mẫu số chung $q$. Tập các $x$ mà $qx$ modulo $1$ thuộc $[0, \frac12)$ không thay đổi khi ta cộng thêm một bội của $\frac1q$. Nó có độ đo $\frac12$, nên tác động không ergodic.
:::

::: solution exr:flr-lamplighter
*Tăng theo hàm mũ.* Với các bit $e_0, \dots, e_{n-1}$ hãy xét từ $a^{e_0}ta^{e_1}t \cdots a^{e_{n-1}}t$. Nó có không quá $2n$ chữ cái. Giá trị của nó là $(\{ k : e_k = 1 \}, n)$. Vậy các bit khác nhau cho các phần tử khác nhau, và $\lvert B_{2n} \rvert \ge 2^n$.

*Không phải là dãy Følner.* Đặt $S = \{t, t^{-1}, a\}$. Ta có $B_{n+1} = B_n \cup \bigcup_{s \in S} sB_n$. Vậy
$$ \frac{\lvert B_{n+1} \rvert}{\lvert B_n \rvert} \le 1 + \sum_{s \in S} \frac{\lvert sB_n \setminus B_n \rvert}{\lvert B_n \rvert} . $$
Nếu các hình cầu là một dãy Følner, thì vế phải sẽ dần tới $1$. Khi đó với mỗi $c > 1$ ta sẽ có $\lvert B_{n+1} \rvert \le c\lvert B_n \rvert$ với mọi $n$ lớn, và do đó $\lvert B_n \rvert \le K c^n$ với một $K$ nào đó. Với $c < \sqrt2$ điều này mâu thuẫn với $\lvert B_{2n} \rvert \ge 2^n$.

Một nhóm amenable có một dãy Følner nào đó. Dãy ấy không nhất thiết phải gồm các hình cầu, nên không có mâu thuẫn với @ex:flr-lamplighter.
:::

::: solution exr:flr-sl2
Gọi $V$ là tập các $(x, y) \in \mathbb{Z}^2$ với $\lvert x \rvert < \lvert y \rvert$, và $W$ là tập với $\lvert x \rvert > \lvert y \rvert$. Cả hai khác rỗng, và chúng rời nhau. Với $k \ne 0$ ta có $A^k(x, y) = (x + 2ky, y)$. Nếu $(x, y) \in V$, thì $\lvert x + 2ky \rvert \ge 2\lvert y \rvert - \lvert x \rvert > \lvert y \rvert$. Vậy $A^kV \subseteq W$, và tương tự $B^kW \subseteq V$.

Cho $w$ là một từ rút gọn khác rỗng theo $A$ và $B$. Ta chứng minh rằng ma trận của nó không phải là ma trận đơn vị.

*Trường hợp 1.* Từ này bắt đầu và kết thúc bằng một lũy thừa của $A$: $w = A^{k_1}B^{l_1}A^{k_2} \cdots A^{k_m}$ với các số mũ khác $0$. Khi đó các bao hàm thức cho $wV \subseteq W$, nên $w$ không phải là ma trận đơn vị.

*Trường hợp 2.* Mọi từ khác. Ta chọn $j \ne 0$ sao cho dạng rút gọn của $A^jwA^{-j}$ bắt đầu và kết thúc bằng một lũy thừa của $A$. Nếu $w$ bắt đầu bằng $A^k$, ta cần $j \ne -k$. Nếu $w$ kết thúc bằng $A^k$, ta cần $j \ne k$. Có một $j$ như vậy. Theo trường hợp 1, ma trận $A^jwA^{-j}$ không phải là ma trận đơn vị, nên $w$ cũng không phải.

Vậy $a \mapsto A$, $b \mapsto B$ cho một đồng cấu đơn ánh từ nhóm tự do vào $\mathrm{SL}_2(\mathbb{Z})$. Theo @thm:flr-free nhóm này không phải là amenable.
:::

::: solution exr:flr-heisenberg
Tích của các ma trận là $(x, y, z)(x', y', z') = (x + x', \, y + y', \, z + z' + xy')$. Các phần tử $a = (1, 0, 0)$, $b = (0, 1, 0)$ và $c = (0, 0, 1)$ sinh ra nhóm, vì $(x, y, z) = b^ya^xc^z$. Ta lấy $h_n = n^2$, nên $\lvert F_n \rvert = n^4$.

*Bước $c$.* Ta có $c(x, y, z) = (x, y, z + 1)$. Chỉ các điểm với $z = n^2 - 1$ rời khỏi hình hộp, và có $n^2$ điểm như vậy. Tỉ lệ là $\frac{2}{n^2}$.

*Bước $b$.* Ta có $b(x, y, z) = (x, y + 1, z)$. Các điểm với $y = n - 1$ rời khỏi hình hộp, và có $n^3$ điểm như vậy. Tỉ lệ là $\frac2n$.

*Bước $a$.* Ta có $a(x, y, z) = (x + 1, y, z + y)$. Có $n^3$ điểm với $x = n - 1$, và chúng rời khỏi hình hộp. Một điểm với $x < n - 1$ rời khỏi hình hộp nếu $z + y \ge n^2$, và với mỗi $x$ và $y$ có $y$ giá trị như vậy của $z$. Vậy với $n \ge 2$, có tất cả ít hơn $n^3 + n \cdot \frac{n(n-1)}{2} < \frac32 n^3$ điểm rời khỏi hình hộp. Tỉ lệ nhỏ hơn $\frac3n$.

Cả ba tỉ lệ dần tới $0$. Chiều cao phải tăng nhanh hơn $n$: với $h_n = n$, tỉ lệ bị thay đổi bởi bước $a$ sẽ không dần tới $0$.
:::

::: solution exr:flr-ledrappier-patterns
Theo quy tắc, mỗi hàng của hình vuông được suy ra từ hàng bên dưới và từ bit cuối cùng của nó (@alg:flr-ledrappier). Vậy $2n - 1$ bit của hàng dưới cùng và cột bên phải xác định mẫu, và có không quá $2^{2n-1}$ mẫu. Các vị trí $(i, 0)$ với $0 \le i < n$ và $(n - 1, j)$ với $1 \le j < n$ có các giá trị $a^i$ và $a^{n-1}(1 + a)^j$. Các bậc $0, 1, \dots, 2n - 2$ của chúng khác nhau, nên không có tổng nào của một số trong chúng bằng $0$. Theo chứng minh của @prop:flr-ledrappier, $2n - 1$ bit này là độc lập và cân đối. Vậy mỗi cách chọn đều xuất hiện, với xác suất $2^{-(2n-1)}$.

*Entropy.* Đặt $Q_n = [0, n)^2$. Với $m \ge 0$ gọi $\xi_m$ là phân hoạch theo các bit trên $[-m, m]^2$. Khi đó $\xi_m^{Q_n}$ là phân hoạch theo các mẫu trên một hình vuông cạnh $n + 2m$. Vì mỗi phép dịch bảo toàn $\mu$, entropy của nó là $(2n + 4m - 1)\log 2$. Theo các phần 2, 3, 4 và 6 của @thm:kse-entropy-rules ta có
$$ H(\zeta^{Q_n}) \le H(\xi_m^{Q_n}) + \sum_{u \in Q_n} H(T_u^{-1}\zeta \mid T_u^{-1}\xi_m) = (2n + 4m - 1)\log 2 + n^2 H(\zeta \mid \xi_m) . $$
Ta chia cho $n^2$ và cho $n \to \infty$. Vậy giới hạn trên của $\frac{1}{n^2}H(\zeta^{Q_n})$ không quá $H(\zeta \mid \xi_m)$ với mỗi $m$. Các phân hoạch $\xi_m$ sinh ra σ-đại số của $X$, nên theo các phần 5 và 7 của cùng định lý ấy $H(\zeta \mid \xi_m) \to 0$.
:::

::: solution exr:flr-uniform
Giả sử sự hội tụ không đều với một $f \in C(X)$ nào đó. Khi đó có $\varepsilon > 0$, $n_1 < n_2 < \cdots$ và các điểm $x_k \in X$ với
$$ \Big\lvert A_{F_{n_k}}f(x_k) - \int f \, d\mu \Big\rvert \ge \varepsilon \qquad \text{với mọi } k . $$
Như trong chứng minh của @thm:flr-invariant-measure, có một dãy con mà dọc theo nó $A_{F_{n_k}}u(x_k)$ có giới hạn $\int u \, d\nu$ với mỗi $u \in C(X)$, trong đó $\nu$ là một độ đo xác suất. Cận @eq:flr-almost-invariant đúng tại mỗi điểm, nên $\nu$ là bất biến. Do đó $\nu = \mu$. Nhưng với $u = f$, giới hạn khác $\int f \, d\mu$ ít nhất $\varepsilon$. Đó là một mâu thuẫn.
:::

::: solution exr:flr-lindenstrauss
*1. Trên nhóm.* Cho $a : \Gamma \to [0, \infty)$ bằng $0$ bên ngoài một tập hữu hạn, $\lambda > 0$ và $R \ge 1$. Gọi $E$ là tập các $v \in \Gamma$ mà có một $n \le R$ nào đó thỏa mãn $\sum_{u \in F_nv} a(u) > \lambda \lvert F_n \rvert$. Với mỗi $v \in E$ hãy chọn một $n = n(v)$ như vậy. Tập $F_{n(v)}v$ gặp tập hữu hạn những điểm có $a \ne 0$, nên $E$ hữu hạn. Ta lần lượt chọn các tập $F_{n(v)}v$, luôn lấy một tập có $n(v)$ lớn nhất trong những tập không gặp các tập đã chọn trước đó. Điều này cho các tập rời nhau $F_{n_1}v_1, \dots, F_{n_k}v_k$.

Với $v \in E$, tập $F_{n(v)}v$ gặp một $F_{n_i}v_i$ nào đó với $n_i \ge n(v)$. Vậy $gv = g'v_i$ với $g \in F_{n(v)} \subseteq F_{n_i}$ và $g' \in F_{n_i}$, và $v \in F_{n_i}^{-1}F_{n_i}v_i$. Do đó
$$ \lvert E \rvert \le \sum_{i=1}^{k} \lvert F_{n_i}^{-1}F_{n_i} \rvert \le C \sum_{i=1}^{k} \lvert F_{n_i} \rvert \le \frac C\lambda \sum_{i=1}^{k} \; \sum_{u \in F_{n_i}v_i} a(u) \le \frac C\lambda \sum_{u} a(u) . $$

*Từ nhóm sang hệ.* Cho $f \ge 0$, và gọi $E_R$ là tập các $x$ có $A_{F_n}f(x) > \lambda$ với một $n \le R$ nào đó. Với $N \ge 1$ đặt $D_N = F_N \cup F_RF_N$. Cố định $x$, và đặt $a(u) = f(T_ux)$ với $u \in D_N$ và $a(u) = 0$ với mọi $u$ khác. Cho $v \in F_N$ với $T_vx \in E_R$. Khi đó, với một $n \le R$ nào đó, tổng của $f(T_{gv}x)$ theo $g \in F_n$ lớn hơn $\lambda \lvert F_n \rvert$. Đó là tổng của $a$ trên $F_nv \subseteq F_RF_N$, nên $v \in E$. Ta lấy tích phân cận của $\lvert E \rvert$ theo $x$ và được
$$ \lvert F_N \rvert \, \mu(E_R) \le \frac C\lambda \lvert D_N \rvert \, \lVert f \rVert_1 . $$
Mặt khác $\lvert D_N \rvert \le \lvert F_N \rvert + \sum_{g \in F_R} \lvert gF_N \setminus F_N \rvert$, nên $\lvert D_N \rvert / \lvert F_N \rvert \to 1$ khi $N \to \infty$. Sau đó cho $R \to \infty$.

*2.* Gọi $P$ là kỳ vọng có điều kiện theo $\mathcal{I}_\Gamma$, và gọi $D$ là bao tuyến tính của các hàm bất biến của $L^2$ và các hàm $V_hu - u$ với $u$ bị chặn. Như trong chứng minh của @thm:flr-pointwise, $D$ trù mật trong $L^1$. Với $f = V_hu - u$ ta có $\lvert A_{F_n}f \rvert \le \sup \lvert u \rvert \cdot \lvert hF_n \triangle F_n \rvert / \lvert F_n \rvert \to 0$ tại mỗi điểm, và $Pf = 0$. Vậy $A_{F_n}g \to Pg$ hầu khắp nơi với $g \in D$. Với $f \in L^1$ và $\varepsilon > 0$ lấy $g \in D$ với $\lVert f - g \rVert_1 < \varepsilon$. Hầu khắp nơi ta có
$$ \limsup_{n \to \infty} \lvert A_{F_n}f - Pf \rvert \le \sup_n A_{F_n}\lvert f - g \rvert + \lvert P(f - g) \rvert . $$
Theo cận yếu, vế phải lớn hơn $2\lambda$ trên một tập có độ đo không quá $(C + 1)\varepsilon / \lambda$. Ở đây $\varepsilon$ là một số dương bất kỳ, nên vế trái bằng $0$ hầu khắp nơi.
:::

::: solution exr:flr-intermediate
*1.* Ta dùng quy nạp theo độ dài của các từ. Với từ rỗng thì không có gì phải chứng minh. Ta có $b^2(0w) = 0a^2(w)$ và $b^2(1w) = 1c^2(w)$, và tương tự với $c$ và $d$. Vậy cả bốn bình phương là ánh xạ đồng nhất. Tiếp theo, $bc(0w) = 0a^2(w) = 0w = d(0w)$ và $bc(1w) = 1cd(w) = 1b(w) = d(1w)$ theo giả thiết quy nạp cho các từ ngắn hơn. Ta cũng có $cd(0w) = 0a(w) = b(0w)$, $cd(1w) = 1db(w) = 1c(w) = b(1w)$, và $db(0w) = 0a(w) = c(0w)$, $db(1w) = 1bc(w) = 1d(w) = c(1w)$. Các nghịch đảo cho $cb = d$, $dc = b$, $bd = c$.

Một phần tử thuộc $H$ khi và chỉ khi các từ của nó có số chẵn chữ cái $a$. Vậy $H$ được sinh bởi $b, c, d$ và $aba, aca, ada$. Ta tìm được
$$ b \mapsto (a, c) , \quad c \mapsto (a, d) , \quad d \mapsto (1, b) , \quad aba \mapsto (c, a) , \quad aca \mapsto (d, a) , \quad ada \mapsto (b, 1) . $$
Vậy $g_0$ và $g_1$ thuộc $G$. Ánh xạ này là một đồng cấu, vì $gh(0w) = 0g_0(h_0(w))$. Nó là đơn ánh, vì $g_0$ và $g_1$ xác định $g$.

*2.* Viết $\lvert a \rvert$ cho trọng số của $a$, và tương tự với các chữ cái khác. Từ $\eta^3 + \eta^2 + \eta = 2$ ta được
$$ \eta(\lvert a \rvert + \lvert b \rvert) = \lvert a \rvert + \lvert c \rvert , \qquad \eta(\lvert a \rvert + \lvert c \rvert) = \lvert a \rvert + \lvert d \rvert , \qquad \eta(\lvert a \rvert + \lvert d \rvert) = \lvert b \rvert . $$
Chẳng hạn $\lvert a \rvert + \lvert c \rvert = 2 - \eta^3 - \eta^2 = \eta$. Mọi trọng số đều dương, và $\lvert b \rvert = \lvert c \rvert + \lvert d \rvert$ là số lớn nhất trong $\lvert b \rvert, \lvert c \rvert, \lvert d \rvert$. Vậy mỗi số trong ba số này không quá tổng của hai số kia.

Lấy một từ có trọng số nhỏ nhất cho $g$, và trong các từ này lấy một từ có ít chữ cái nhất. Hai chữ cái kề nhau không bao giờ bằng nhau, vì khi đó ta có thể giản ước chúng. Chúng cũng không bao giờ là hai chữ cái khác nhau trong $b, c, d$, vì chữ cái thứ ba có trọng số không lớn hơn trọng số của hai chữ cái ấy cộng lại. Vậy các chữ cái $a$ xen kẽ với các chữ cái $x_1, \dots, x_m$ lấy trong $b, c, d$, và có ít nhất $m - 1$ chữ cái $a$. Cho $g \in H$. Theo các cặp của phần 1 và ba phương trình cho các trọng số, mỗi $x_i$ đóng góp cho $g_0$ và $g_1$ những chữ cái có tổng trọng số $\eta(\lvert a \rvert + \lvert x_i \rvert)$. Vậy
$$ \lVert g_0 \rVert + \lVert g_1 \rVert \le \eta \sum_{i=1}^{m} (\lvert a \rvert + \lvert x_i \rvert) \le \eta(\lVert g \rVert + \lvert a \rvert) . $$

Gọi $V(n)$ là số các $g \in G$ có $\lVert g \rVert \le n$. Mọi trọng số không quá $1$, nên $\lvert B_n \rvert \le V(n)$. Với mỗi $g \in G$, một trong hai phần tử $g$ và $ag$ thuộc $H$. Nếu $\lVert g \rVert \le n$, thì phần tử này có trọng số không quá $n + \lvert a \rvert$, nên cặp của nó thỏa mãn $\lVert g_0 \rVert + \lVert g_1 \rVert \le \eta(n + 2\lvert a \rvert) \le \eta n + 1$. Với bước cuối, lưu ý rằng $0.8 < \eta < 0.82$, nên $2\eta\lvert a \rvert < 2 \cdot 0.82 \cdot 0.49 < 1$. Cặp này xác định phần tử. Ta xếp các cặp theo phần nguyên $i$ của $\lVert g_0 \rVert$ và được
$$ V(n) \le 2 \sum_{0 \le i \le \eta n + 1} V(i + 1) \, V(\eta n + 1 - i) . $$
Đặt $\lambda = \limsup_n V(n)^{1/n}$. Số này hữu hạn, vì mỗi chữ cái có trọng số dương, và $\lambda \ge 1$. Với $c > \lambda$ có một $K$ sao cho $V(r) \le K c^r$ với mọi số thực $r \ge 0$. Vậy $V(n) \le 2(\eta n + 2) K^2 c^{\eta n + 2}$, và do đó $\lambda \le c^\eta$. Điều này đúng với mỗi $c > \lambda$, nên $\lambda \le \lambda^\eta$. Vì $\eta < 1$ và $\lambda \ge 1$, ta được $\lambda = 1$. Vậy $\lvert B_n \rvert$ tăng chậm hơn mọi hàm mũ.

*3. Nhóm này vô hạn.* Phần tử $a$ không thuộc $H$, nên $H$ là một nhóm con thực sự. Theo các cặp của phần 1, các giá trị $g_1$ với $g = b, c, d, aba$ là $c, d, b, a$. Vậy $g \mapsto g_1$ đưa $H$ lên $G$. Điều này không thể xảy ra với một nhóm $G$ hữu hạn.

*Nhóm con $N$.* Trong $G / N$ ta có $b = 1$ và do đó $c = d$. Nhóm thương được sinh bởi $a$ và $d$ với $a^2 = d^2 = 1$. Phần tử $(ad)^2 = (ada)d$ có cặp $(b, b)$, nên $(ad)^4 = 1$. Một nhóm có hai phần tử sinh như vậy có không quá $8$ phần tử.

Phần tử $d$ có cặp $(1, b)$. Với $g \in G$ lấy $h \in H$ với $h_1 = g$. Khi đó $hdh^{-1}$ có cặp $(1, gbg^{-1})$. Các phần tử $gbg^{-1}$ sinh ra $N$, nên ảnh của $H$ chứa $\{1\} \times N$. Ta liên hợp bởi $a$, và phép này đổi chỗ hai tọa độ. Vậy ảnh chứa $N \times \{1\}$, và do đó chứa $N \times N$.

*Sự tăng.* Đặt $\gamma(n) = \lvert B_n \rvert$ và $\beta(n) = \lvert B_n \cap N \rvert$. Mỗi lớp kề của $N$ có một phần tử với độ dài không quá một số $q$ nào đó, nên $\gamma(n) \le 8\beta(n + q)$. Nhóm con $M = N \times N$ có chỉ số hữu hạn trong $G \times G$. Cho $r_1, \dots, r_k$ là các phần tử của các tập $Mg$, mỗi tập một phần tử, với $1$ cho $M$. Viết một phần tử của $M$ dưới dạng một tích $s_1 \cdots s_l$ của các phần tử sinh $(s, 1)$ và $(1, s)$ của $G \times G$. Gọi $\rho_i$ là phần tử được chọn trong $Ms_1 \cdots s_i$. Khi đó tích này là $\prod_i \rho_{i-1}s_i\rho_i^{-1}$ với $\rho_0 = \rho_l = 1$, và mỗi thừa số thuộc một tập con hữu hạn của $M$. Mỗi phần tử của tập con này là cặp của một phần tử của $H$ có độ dài không quá một số $Q \ge 1$ nào đó.

Một cặp trong $M$ mà hai phần của nó có độ dài không quá $n$ là một tích như vậy với $l \le 2n$. Vậy nó là cặp của một phần tử của $H$ có độ dài không quá $2nQ$, và $\gamma(2nQ) \ge \beta(n)^2$. Với $n = 2m$ và $m \ge q$ điều này cho
$$ \gamma(4Qm) \ge \beta(2m)^2 \ge \frac{\gamma(2m - q)^2}{64} \ge \frac{\gamma(m)^2}{64} . $$
Vì $G$ vô hạn, có một $m_0 \ge q$ với $\gamma(m_0) \ge 128$. Theo quy nạp $\gamma\big( (4Q)^k m_0 \big) \ge 64 \cdot 2^{2^k}$ với mọi $k \ge 0$. Bán kính $(4Q)^k m_0$ chỉ tăng như một lũy thừa của $2^k$. Vậy $\gamma(n) \ge 2^{c n^\alpha}$ với mọi $n$ lớn, với một $c > 0$ nào đó và $\alpha = \log 2 / \log(4Q)$. Hàm này tăng nhanh hơn mọi lũy thừa của $n$.
:::

::: solution exr:flr-shares
Chương trình cho @alg:flr-ball-growth cho các số sau. Trong mỗi hình cầu, ba phần tử $t$, $t^{-1}$ và $a$ cho cùng một tỉ lệ.

| $n$ | $\lvert B_n \rvert$ | tỉ lệ | | $n$ | $\lvert B_n \rvert$ | tỉ lệ | |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $0$ | $1$ | $2$ | | $7$ | $278$ | $\frac{78}{139}$ | $0.5612$ |
| $1$ | $4$ | $1$ | | $8$ | $490$ | $\frac{134}{245}$ | $0.5469$ |
| $2$ | $10$ | $\frac45$ | $0.8000$ | $9$ | $850$ | $\frac{226}{425}$ | $0.5318$ |
| $3$ | $22$ | $\frac{8}{11}$ | $0.7273$ | $10$ | $1457$ | $\frac{762}{1457}$ | $0.5230$ |
| $4$ | $44$ | $\frac{7}{11}$ | $0.6364$ | $11$ | $2474$ | $\frac{636}{1237}$ | $0.5141$ |
| $5$ | $84$ | $\frac{13}{21}$ | $0.6190$ | $12$ | $4167$ | $\frac{2114}{4167}$ | $0.5073$ |
| $6$ | $155$ | $\frac{18}{31}$ | $0.5806$ | | | | |

Tỉ lệ giảm chậm. Theo @exr:flr-lamplighter, ba tỉ lệ này không thể cùng dần tới $0$. Vì ở đây chúng bằng nhau, ta chờ đợi một giới hạn dương. Bảng không chứng minh điều này.
:::

::: solution exr:flr-lean
```lean
import Mathlib.Data.Int.Interval
import Mathlib.Data.Finset.SymmDiff
import Mathlib.Algebra.Order.Ring.Rat
import Mathlib.Tactic

open scoped symmDiff

theorem share_interval (n : ℕ) (hn : 1 ≤ n) :
    ((((Finset.Ico (0 : ℤ) n).image (· + 1)) ∆ Finset.Ico (0 : ℤ) n).card : ℚ)
      / (Finset.Ico (0 : ℤ) n).card = 2 / n := by
  have h : ((Finset.Ico (0 : ℤ) n).image (· + 1)) ∆ Finset.Ico (0 : ℤ) n
      = {0, (n : ℤ)} := by
    ext x
    simp only [Finset.mem_symmDiff, Finset.mem_image, Finset.mem_Ico,
      Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro (⟨⟨y, hy, rfl⟩, h⟩ | ⟨h, h'⟩)
      · omega
      · by_contra hx
        exact h' ⟨x - 1, by omega, by omega⟩
    · rintro (rfl | rfl)
      · exact Or.inr ⟨by omega, by rintro ⟨y, hy, h⟩; omega⟩
      · exact Or.inl ⟨⟨n - 1, by omega, by omega⟩, by omega⟩
  have h0 : (0 : ℤ) ≠ n := by omega
  rw [h, Finset.card_pair h0, Int.card_Ico]
  simp
```
Tập $(F + 1) \triangle F$ là $\{0, n\}$: điểm $0$ rời khỏi và điểm $n$ đi vào. Mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
