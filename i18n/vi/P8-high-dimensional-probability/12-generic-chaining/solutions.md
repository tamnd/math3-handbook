---
title: "Lời giải"
source: content/P8-high-dimensional-probability/12-generic-chaining/solutions.md
source_hash: "aae55bfd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gnc-opening
1. Ta có $T_1 = \{t_{100}, t_1, t_2, t_3\}$ và $T_2 = \{t_{100}, t_1, \ldots, t_{15}\}$.
2. Với $t_1$, chỉ $m = 0$ cho một số hạng khác $0$, và số hạng này là $\lvert t_1 - t_{100} \rvert = \sqrt{1 + 1/(1 + \log 100)} = 1.09$. Điểm $t_4$ được đạt tới ở mức $2$, nên tổng của điểm này là $(1 + \sqrt2) \sqrt{a_4^2 + a_{100}^2} = 2.414 \cdot 0.773 = 1.87$.
:::

::: answer chk:gnc-gamma
1. Từ $n = 1$ trở đi, tập $T_n$ có thể chứa cả ba điểm. Vậy chỉ còn lại số hạng $n = 0$, và $\gamma_2$ là giá trị nhỏ nhất có thể của khoảng cách lớn nhất từ một điểm. Điểm $1$ cho $\gamma_2 = 2$.
2. Điều kiện này chặn số các mắt xích trong @eq:gnc-failure. Với $2^{4^n}$ điểm, các số hạng là $\exp(1.25 \cdot 4^n \log 2 - 2^n u^2)$, và tổng của các số hạng này là vô hạn với mỗi $u$. Khi đó các trọng số phải là $2^n$ thay cho $2^{n/2}$.
:::

::: answer chk:gnc-growth
1. Vì $F(\{t_l\}) = 0$, đó là bất đẳng thức Sudakov cho các điểm $t_1, \ldots, t_N$.
2. Vế trái là $F(H)$, còn vế phải là $F(H)$ cộng với một số dương. Với $r \ge 2$, các hình cầu quanh các điểm $t_l$ khác nhau thì rời nhau, nên trường hợp này không thể xảy ra.
:::

::: answer chk:gnc-partition
1. Chứng minh cần $F(H_l) \ge F(H_N) - \eta$, nên các hình cầu nhỏ được lấy ra phải lớn, tính theo $F$, ít nhất bằng các hình cầu nhỏ còn lại, với sai số không quá $\eta$. Với cách chọn khác, giá trị nhỏ nhất trong @eq:gnc-growth-condition có thể thuộc về một hình cầu có $F$ nhỏ, và khi đó không suy ra được gì cho các điểm của phần còn lại.
2. Các chỉ số trên một nhánh dần đến $\infty$, nên các đường kính dần đến $0$. Chỉ có hữu hạn khoảng cách, nên từ một mức nào đó trở đi, mọi đường kính bằng $0$. Khi đó tổng có hữu hạn số hạng.
:::

::: answer chk:gnc-majorizing
1. Cho $S > \gamma_2(T, d)$. Với một dãy thích hợp, $d(t, T_n) \le 2^{-n/2} S$ với mọi $t$. Vậy $N(T, d, \varepsilon) \le 2^{2^n}$ với $\varepsilon > 2^{-n/2} S$. Do đó $\varepsilon \sqrt{\log N(T, d, \varepsilon)} \le CS$, và đây lại là bất đẳng thức Sudakov.
2. Theo @thm:gcp-sudakov-fernique, $\mathbb{E} \sup X_t \le 2 \, \mathbb{E} \sup Y_t$. Từ $\gamma_2(T, d_X) \le 2 \gamma_2(T, d_Y)$ và @thm:gnc-majorizing, ta chỉ được hằng số $10/c$.
:::

::: answer chk:gnc-comparison
1. Ta có $\mathbb{E} \max(X_s, X_t) = \frac12 \mathbb{E} \lvert X_s - X_t \rvert$. Vậy bất đẳng thức này là $\mathbb{E} \lvert X_s - X_t \rvert \le CK \lVert Y_s - Y_t \rVert_{L^2}$, và đã suy ra được từ $\lVert \cdot \rVert_{L^1} \le \lVert \cdot \rVert_{L^2} \le \lVert \cdot \rVert_{\psi_2}$.
2. Không. Các biến này có phương sai dưới $1$, nên mômen cấp hai của các hiệu không vượt quá mômen cấp hai của các hiệu của $Y_i = g_i$. Nhưng trước khi trừ kỳ vọng, giá trị lớn nhất bằng $\sqrt n$ với xác suất $1 - (1 - \frac1n)^n \ge 0.63$. Vậy kỳ vọng của giá trị lớn nhất ít nhất là $0.63 \sqrt n - 1$, trong khi $\mathbb{E} \max_i g_i \le \sqrt{2 \log n}$.
:::

::: answer chk:gnc-deviation
1. Ở công thức $\mathbb{E} \xi_i = (\lvert x \rvert^2 - \lvert y \rvert^2)/\delta = 0$. Bất đẳng thức Bernstein cần kỳ vọng $0$.
2. Ta có $r = n$. Cận không vượt quá $\frac{1}{10}$ nếu $\frac nN$ không vượt quá một hằng số nhỏ chia cho $K^8$. Vậy $N \ge C K^8 n$ mẫu là đủ.
:::

::: answer chk:gnc-measures
1. Hình cầu $B(t, \varepsilon)$ là $\{t\}$ với $\varepsilon \le a$ và là cả tập với $\varepsilon > a$. Vậy tích phân bằng $a \sqrt{\log N}$.
2. Với hình cầu của $\ell^1$, lấy $T_1 = T$ và $T_2 = \{0\}$. Với hình cầu của $\ell^2$, lấy $T_1 = \{0\}$ và $T_2 = T$, vì $b(T) = \sqrt n \ge w(T)$.
:::

::: answer chk:gnc-computing
1. Các khoảng cách lớn nhất từ $0$, $1$, $3$ là $3$, $2$, $3$. Vậy $c_1$ là điểm $1$, và các tổng là $1, 0, 2$. Ở mức $1$, trước hết điểm $3$ rồi đến điểm $0$ trở thành tâm. Bây giờ mọi khoảng cách bằng $0$, và $Q = 2$.
2. Bước 7 chỉ lấy một điểm khi khoảng cách từ điểm đó đến tâm của điểm đó là dương. Mỗi bước thêm một tâm mới, và một bản sao của một tâm có khoảng cách $0$. Vậy có nhiều nhất $V$ bước.
:::

## Bài tập

::: solution exr:gnc-two-points
Một trong hai điểm là $T_0$, và $T_1 = T$. Vậy $\gamma_2(T, d) = a$. Kỳ vọng là $\mathbb{E} \max(X_s - X_t, 0) = a/\sqrt{2\pi}$. Tỉ số là $\sqrt{2\pi} = 2.51$.
:::

::: solution exr:gnc-sizes
1. Các số $2^{2^n}$ là $2, 4, 16, 256, 65536$. Các căn $\sqrt{\log 2^{2^n}}$ là $0.83, 1.18, 1.67, 2.35, 3.33$, và $2^{n/2}$ là $1, 1.41, 2, 2.83, 4$. Tỉ số luôn bằng $\sqrt{\log 2} = 0.833$.
2. Với $n < k$, tập $V_n$ không chứa mọi điểm, và một điểm không thuộc $V_{k-1}$ thì cũng không thuộc mọi tập trước đó. Vậy cận trên đúng nhỏ nhất là $1 + \sum_{n=1}^{k-1} \sqrt n$, có cỡ $k^{3/2}$. Nhưng $\gamma_2(T, d)$ có cỡ $\sqrt k$. Với các cỡ $2^n$, ta phải trả cùng một khoảng cách ở khoảng $k$ mức. Với các cỡ $2^{2^n}$, các trọng số tạo thành một chuỗi hình học, và mức cuối cùng chiếm một phần cố định của tổng.
:::

::: solution exr:gnc-lipschitz
Cho $(T_n)$ là một dãy chấp nhận được của $T$. Khi đó $(f(T_n))$ là một dãy chấp nhận được của $f(T)$, vì ảnh của một tập không có nhiều điểm hơn tập đó. Hơn nữa, $d'(f(t), f(T_n)) \le L \, d(t, T_n)$. Lấy cận dưới đúng trên mọi dãy. Một phép chiếu có $L = 1$, nên không làm tăng $\gamma_2$.
:::

::: solution exr:gnc-cardinality
Đặt $T_n = \{t_0\}$ với $n = 0$ và với mọi $n \ge 1$ có $2^{2^n} < N$, và $T_n = T$ với các $n$ khác. Nếu $N \ge 3$ thì mỗi $n$ có số hạng khác $0$ thỏa mãn $2^n \le \log_2 N$. Với $n$ lớn nhất như vậy
$$ \sum_{j \le n} 2^{j/2} \le (2 + \sqrt2) \, 2^{n/2} \le (2 + \sqrt2) \sqrt{\log_2 N} \le 4.2 \sqrt{\log N} . $$
Với $N = 2$, tổng là $1 \le 4.2 \sqrt{\log 2}$. Mỗi khoảng cách không vượt quá $\Delta(T)$.
:::

::: solution exr:gnc-dudley
Viết $N(\varepsilon) = N(T, d, \varepsilon)$. Vì $I < \infty$, ta có $N(\varepsilon) < \infty$ với mỗi $\varepsilon > 0$. Ta sẽ thường dùng nhận xét sau: một tổng các số $2^{n/2}$ với các $n \ge 0$ khác nhau không vượt quá $2 + \sqrt2$ lần số hạng lớn nhất.

1. Nếu $N(\varepsilon) = 1$ thì $T$ nằm trong một hình cầu bán kính $\varepsilon$, và $\Delta(T) \le 2 \varepsilon$. Vậy $N(\varepsilon) \ge 2$ với $\varepsilon < \Delta(T)/2$, và $I \ge \frac12 \Delta(T) \sqrt{\log 2}$. Nếu $\varepsilon < \varepsilon_n$ thì $N(\varepsilon) > 2^{2^n}$, nên $2^{n/2} < \sqrt{\log N(\varepsilon)/\log 2}$. Do đó
$$ \sum_n 2^{n/2} \varepsilon_n = \int_0^\infty \sum_{n : \, \varepsilon < \varepsilon_n} 2^{n/2} \, d\varepsilon \le \frac{2 + \sqrt2}{\sqrt{\log 2}} \int_0^\infty \sqrt{\log N(\varepsilon)} \, d\varepsilon . $$
2. Cho $\eta > 0$. Có một lưới $S_n$ gồm nhiều nhất $2^{2^n}$ điểm và có bán kính $\varepsilon_n + \eta 2^{-n}$. Đặt $T_0 = \{t_0\}$ và $T_n = T_0 \cup S_0 \cup \cdots \cup S_{n-1}$ với $n \ge 1$. Khi đó $\lvert T_1 \rvert \le 3$, và $\lvert T_{n+1} \rvert \le 2^{2^n} + 2^{2^n} \le 2^{2^{n+1}}$. Tổng của $t$ không vượt quá
$$ \Delta(T) + \sqrt2 \sum_{n \ge 0} 2^{n/2} ( \varepsilon_n + \eta 2^{-n} ) \le \frac{2 + \sqrt2 (2 + \sqrt2)}{\sqrt{\log 2}} \, I + C \eta \le 8.3 \, I + C \eta . $$
Cho $\eta \to 0$.
:::

::: solution exr:gnc-partitions
Đặt $\Delta = \Delta(T) \le 2S$. Nếu $\Delta = 0$ thì mọi tổng bằng $0$.

1. Cho $j(t)$ là số $j \le n$ lớn nhất có $d(t, T_n) \le 2^{-j} \Delta$. Hai điểm thuộc cùng một ô của $\mathcal{B}_n$ nếu hai điểm có cùng $j$ và cùng điểm gần nhất trong $T_n$ (điểm đầu tiên theo một thứ tự cố định). Mọi điểm trong ô của $t$ có cùng điểm gần nhất $s \in T_n$, nên đường kính không vượt quá hai lần khoảng cách lớn nhất đến $s$. Nếu $j(t) = j < n$ thì khoảng cách này không vượt quá $2^{-j} \Delta$, và $d(t, T_n) > 2^{-j-1} \Delta$. Vậy đường kính không vượt quá $4 d(t, T_n)$. Nếu $j(t) = n$ thì đường kính không vượt quá $2 \cdot 2^{-n} \Delta$.
2. Đặt $\mathcal{A}_0 = \mathcal{A}_1 = \{T\}$. Với $n \ge 2$, hai điểm thuộc cùng một phần của $\mathcal{A}_n$ nếu hai điểm thuộc cùng một ô của mỗi $\mathcal{B}_k$ với $k \le n - 2$. Các phân hoạch này mịn dần theo $n$. Phân hoạch $\mathcal{B}_k$ có nhiều nhất $(k + 1) 2^{2^k}$ ô. Vậy $\mathcal{A}_n$ có nhiều nhất $(n-1)! \, 2^{2^0 + \cdots + 2^{n-2}} \le (n-1)! \, 2^{2^{n-1}}$ phần, và $(n-1)! \le 2^{2^{n-1}}$ theo quy nạp. Từ đó $\lvert \mathcal{A}_n \rvert \le 2^{2^n}$. Với $n \ge 2$, phần $A_n(t)$ nằm trong ô của $t$ trong $\mathcal{B}_{n-2}$. Do đó
$$ \sum_n 2^{n/2} \Delta(A_n(t)) \le (1 + \sqrt2) \Delta + 2 \sum_{k \ge 0} 2^{k/2} \big( 4 d(t, T_k) + 2 \cdot 2^{-k} \Delta \big) \le 8 S + 17 \Delta \le 42 S . $$
Lấy cận dưới đúng trên các dãy. Vậy $C = 42$.
:::

::: solution exr:gnc-equal
Cho $L$ là tập các mức trong tổng và $M$ là phần tử lớn nhất của $L$. Với một dãy chấp nhận được, $\lvert T_M \rvert < N$, nên có một điểm $t \notin T_M$. Các tập tăng dần, nên $d(t, T_n) = a$ với mọi $n \in L$. Đây là cận dưới. Với cận trên, lấy $T_n$ gồm một điểm với $n \in L$ và $T_n = T$ với các $n$ khác.

Cận trên với $\sqrt{\log N}$ là @exr:gnc-cardinality. Với cận dưới, $2^{2^{M+1}} \ge N$ cho $2^{M/2} \ge \sqrt{\log_2 N / 2} \ge 0.84 \sqrt{\log N}$.
:::

::: solution exr:gnc-union
Cho $t_* \in T \cap S$, và cho $(T_n)$ và $(S_n)$ là các dãy chấp nhận được mà cận trên đúng của các tổng là $A$ và $B$. Đặt $U_0 = \{t_*\}$ và $U_n = \{t_*\} \cup T_{n-1} \cup S_{n-1}$ với $n \ge 1$. Khi đó $\lvert U_1 \rvert \le 3$ và $\lvert U_n \rvert \le 1 + 2 \cdot 2^{2^{n-1}} \le 2^{2^n}$ với $n \ge 2$. Với $t \in T$
$$ \sum_n 2^{n/2} d(t, U_n) \le \Delta(T) + \sqrt2 \sum_{n \ge 0} 2^{n/2} d(t, T_n) \le (2 + \sqrt2) A . $$
Với $t \in S$, ta có kết quả tương tự với $B$. Nếu không có điểm chung, mỗi tập $T$ và $S$ có thể chỉ gồm một điểm, và khoảng cách giữa hai điểm này là tùy ý. Khi đó vế phải bằng $0$ còn vế trái khác $0$.
:::

::: solution exr:gnc-tail
Nếu $\gamma_2(T, d) = 0$ thì $\Delta(T) = 0$ và $Y = 0$ hầu chắc chắn. Trong trường hợp ngược lại, lấy một dãy với $S \le 1.05 \, \gamma_2(T, d)$. Mọi cận đuôi đều theo @thm:sgv-equivalence.

1. Dùng ngưỡng $K \sqrt{2^m + u^2} \, d(v, t_0)$ cho các biến $X_v - X_{t_0}$ với $v \in T_m$, và ngưỡng $K \sqrt{3 \cdot 2^n} \, d(v, w)$ cho các mắt xích của các mức $n > m$. Với $m \ge 1$, xác suất để có một biến với $v \in T_m$ vượt ngưỡng không vượt quá
$$ 2 \cdot 2^{2^m} e^{-2^m - u^2} = 2 e^{-u^2} e^{-(1 - \log 2) 2^m} \le 0.55 \cdot 2 e^{-u^2} . $$
Với $m = 0$, chỉ có $v = t_0$, và không có biến nào vượt ngưỡng. Xác suất để có một mắt xích của các mức $n > m$ vượt ngưỡng không vượt quá $2 \sum_{n > m} \exp( - 2^n (3 - \frac32 \log 2) )$. Ở đây $3 - \frac32 \log 2 > 1.96$, $2^n \ge 2 \cdot 2^m$ và $u^2 \le 2^m$. Vậy tổng này không vượt quá $2 e^{-u^2} \sum_{n > m} \exp(-1.96 \cdot 2^n + 2^m) \le 0.06 \cdot 2 e^{-u^2}$. Tất cả cộng lại không vượt quá $2 e^{-u^2}$.

   Nếu $m \ge 1$ thì $2^m < 2 u^2$, nên ngưỡng thứ nhất không vượt quá $\sqrt3 \, K u \, \Delta(T)$. Như trong @eq:gnc-chain, các mắt xích sau mức $m$ cộng thêm nhiều nhất $\sqrt3 \, K (1 + \sqrt2) S$. Mỗi $X_t$ hầu chắc chắn là giới hạn dọc theo chuỗi của $t$, và do tính khả li, chỉ cần xét một tập đếm được các điểm $t$. Vậy $\lvert X_t - X_{t_0} \rvert \le \sqrt3 \, K (u \Delta(T) + (1 + \sqrt2) S)$ với mọi điểm $t$ này. Với hai điểm, ta nhân đôi cận này: $2 \sqrt3 \, (1 + \sqrt2) \cdot 1.05 < 9$.
2. Đặt $\gamma = \gamma_2(T, d)$, và cho $U \ge 0$ là số nhỏ nhất có $Y \le 9K(\gamma + U \Delta(T))$. Khi đó $\mathbb{P}(U > u) \le 2 e^{-u^2}$ và
$$ \mathbb{E} U^2 = \int_0^\infty \mathbb{P}(U^2 > v) \, dv \le \int_0^\infty \min(1, 2e^{-v}) \, dv = 1 + \log 2 . $$
Với $\Delta(T) \le 2 \gamma$, bất đẳng thức tam giác trong $L^2$ cho $(\mathbb{E} Y^2)^{1/2} \le 9 K \gamma (1 + 2 \sqrt{1.7}) \le 40 K \gamma$.
:::

::: solution exr:gnc-chevet
1. Hiệu này là $\sum_{i,j} a_{ij} (y_i x_j - y'_i x'_j)$. Theo @prop:sgv-sum, chuẩn của hiệu không vượt quá $CK$ nhân với căn bậc hai của tổng các bình phương của các trọng số. Căn này là chuẩn Euclid của ma trận
$$ y x^{\mathsf T} - y' x'^{\mathsf T} = y (x - x')^{\mathsf T} + (y - y') x'^{\mathsf T} , $$
nên không vượt quá $\lvert y \rvert \lvert x - x' \rvert + \lvert y - y' \rvert \lvert x' \rvert$.
2. Với $Y_{x,y} = r(S) \langle g, x \rangle + r(T) \langle h, y \rangle$, ta có $\mathbb{E} (Y_{x,y} - Y_{x',y'})^2 = r(S)^2 \lvert x - x' \rvert^2 + r(T)^2 \lvert y - y' \rvert^2$. Với $\alpha + \beta \le \sqrt2 (\alpha^2 + \beta^2)^{1/2}$, phần 1 cho @eq:gnc-comparison-increments với hằng số $CK$. Quá trình $X$ là quy tâm. Vậy @thm:gnc-comparison chặn cận trên đúng của quá trình này bằng $CK \, \mathbb{E} \sup Y_{x,y} = CK \big( r(S) w(T) + r(T) w(S) \big)$.
:::

::: solution exr:gnc-subset
1. Cho $(T_n)$ là một dãy chấp nhận được của $T$. Mỗi $p \in T$ có một điểm gần nhất $\sigma(p)$ trong tập hữu hạn $S$. Các tập $\sigma(T_n)$ tạo thành một dãy chấp nhận được của $S$. Với $s \in S$ và điểm $p \in T_n$ gần $s$ nhất
$$ d(s, \sigma(p)) \le d(s, p) + d(p, \sigma(p)) \le 2 d(s, p) = 2 d(s, T_n) . $$
2. Cho $T = \{-1, 0, 1\}$ và $S = \{-1, 1\}$. Với $T_0 = \{0\}$ và $T_1 = T$, ta được $\gamma_2(T) = 1$. Nhưng $\gamma_2(S) = 2$ theo @exr:gnc-two-points.
:::

::: solution exr:gnc-hull
Nếu $\gamma_2(T, d) = 0$ thì mọi $X_t$ bằng $0$ hầu chắc chắn, và chỉ cần lấy $Y_k = 0$. Theo @thm:gnc-majorizing, $\gamma_2(T, d) \le CM$. Ngoài ra, $\Delta(T) \le \sqrt{2\pi} \, M$, như trong chứng minh của định lý đó.

1. Lấy một dãy chấp nhận được với $\sup_t \sum_n 2^{n/2} d(t, T_n) \le 2 \gamma_2(T, d)$. Đặt $T_0' = \{t_0\}$ và $T_n' = T_{n-1} \cup \{t_0\}$ với $n \ge 1$, và cho $\pi_n(t)$ là một điểm gần nhất trong $T_n'$. Dãy $(T_n')$ là chấp nhận được. Theo bất đẳng thức tam giác, như trong @eq:gnc-chain, tổng không vượt quá
$$ (1 + \sqrt2) \sum_{n \ge 0} 2^{n/2} d(t, T_n') \le (1 + \sqrt2) \big( \Delta(T) + 2 \sqrt2 \, \gamma_2(T, d) \big) =: \theta \le CM . $$
2. Với $u \in T_n'$ và $v \in T_{n-1}'$ có $d(u, v) > 0$, lấy biến $\theta \, 2^{-n/2} (X_u - X_v)/d(u, v)$. Một biến của mức $n \ge 1$ có chuẩn $L^2$ bằng $\theta 2^{-n/2}$, và có phân phối Gauss đồng thời với quá trình. Có nhiều nhất $2^{2^n} \cdot 2^{2^{n-1}} \le 2^{2^{n+1}}$ biến như vậy. Xếp các biến thành một danh sách, lần lượt theo từng mức. Một biến của mức $n$ có chỉ số $k \le \sum_{j \le n} 2^{2^{j+1}} \le 2^{2^{n+2}}$, nên $1 + \log k \le 2^{n+2}$. Do đó chuẩn của biến này không vượt quá $2 \theta / \sqrt{1 + \log k}$. Nếu danh sách hữu hạn thì ta thêm các số $0$ vào cuối.
3. Vì $X_{t_0} = 0$ và $d(t, T_n') \to 0$, trong $L^2$ ta có
$$ X_t = \sum_{n \ge 1} ( X_{\pi_n(t)} - X_{\pi_{n-1}(t)} ) = \sum_{n \ge 1} \lambda_n Y^{(n)} , \qquad \lambda_n = \frac{2^{n/2} d(\pi_n(t), \pi_{n-1}(t))}{\theta} , $$
trong đó $Y^{(n)}$ là một biến của danh sách, hoặc là $0$ nếu mắt xích có độ dài $0$. Theo phần 1, $\sum_n \lambda_n \le 1$. Mỗi tổng riêng là một tổ hợp lồi của $0$ và các biến của danh sách.
:::

::: solution exr:gnc-measure
1. Cho $(T_n)$ là một dãy chấp nhận được có cận trên đúng $S$, cho $\mu = \sum_n 2^{-n-1} \mu_n$ với $\mu_n$ là độ đo đều trên $T_n$, và đặt $\delta_n = d(t, T_n)$. Với $\varepsilon > \delta_n$, hình cầu $B(t, \varepsilon)$ chứa một điểm của $T_n$. Vậy độ đo của hình cầu này ít nhất là $2^{-n-1} 2^{-2^n} \ge 2^{-2 \cdot 2^n}$. Với $\varepsilon > \Delta(T)$, độ đo này bằng $1$. Các số $\delta_n$ giảm dần đến $0$, và
$$ \int_0^\infty \sqrt{\log \frac{1}{\mu(B(t, \varepsilon))}} \, d\varepsilon \le \sqrt{2 \log 2} \, \Big( \Delta(T) + \sum_{n \ge 1} 2^{n/2} (\delta_{n-1} - \delta_n) \Big) \le \sqrt{2 \log 2} \, (2 + \sqrt2) S . $$
2. Cho $J < \infty$ là cận trên đúng trong @eq:gnc-measure của $\mu$, và cho $d(s, t) = \delta > 0$. Các hình cầu bán kính $\delta/2$ quanh $s$ và $t$ rời nhau, nên một trong hai hình cầu có độ đo không vượt quá $\frac12$. Do đó $J \ge \frac\delta2 \sqrt{\log 2}$, và $\Delta(T) \le 2J/\sqrt{\log 2}$. Nếu $\varepsilon < r_n(t)$ thì $\mu(B(t, \varepsilon)) < 2^{-2^n}$, nên $2^{n/2}$ nhỏ hơn $( \log \mu(B(t, \varepsilon))^{-1} / \log 2 )^{1/2}$. Lấy tổng theo $n$ và lấy tích phân theo $\varepsilon$ như trong phần 1 của @exr:gnc-dudley. Kết quả là $\sum_n 2^{n/2} r_n(t) \le (2 + \sqrt2) J/\sqrt{\log 2}$.
3. Cho $\Delta = \Delta(T) > 0$. Với $0 \le j \le n$, cho $U_{n,j}$ là một tập tối đại gồm các điểm $t$ có $r_n(t) \le 2^{-j} \Delta$ và có khoảng cách đôi một ít nhất là $4 \cdot 2^{-j} \Delta$. Các hình cầu $B(t, 2 \cdot 2^{-j} \Delta)$ với $t \in U_{n,j}$ rời nhau. Mỗi hình cầu có độ đo ít nhất là $2^{-2^n}$, vì bán kính lớn hơn $r_n(t)$. Vậy $\lvert U_{n,j} \rvert \le 2^{2^n}$, và có một tập tối đại. Đặt $U_n = U_{n,0} \cup \cdots \cup U_{n,n}$.

   Với $t \in T$, ta có $r_n(t) \le \Delta$. Cho $j \le n$ là số lớn nhất có $r_n(t) \le 2^{-j} \Delta$. Vì $U_{n,j}$ tối đại, $d(t, U_n) \le 4 \cdot 2^{-j} \Delta$. Nếu $j < n$ thì số này nhỏ hơn $8 r_n(t)$. Trong mọi trường hợp, $d(t, U_n) \le 8 r_n(t) + 4 \cdot 2^{-n} \Delta$.

   Đặt $T_0 = T_1 = \{t_0\}$ và $T_n = \{t_0\} \cup U_0 \cup \cdots \cup U_{n-2}$ với $n \ge 2$. Vì $\lvert U_k \rvert \le (k + 1) 2^{2^k} \le 2^{2^{k+1}}$, ta có $\lvert T_n \rvert \le 1 + \sum_{k \le n-1} 2^{2^k} \le 2^{2^n}$. Tổng của $t$ không vượt quá
$$ (1 + \sqrt2) \Delta + 2 \sum_{k \ge 0} 2^{k/2} \big( 8 r_k(t) + 4 \cdot 2^{-k} \Delta \big) \le C \Delta + 16 \sum_k 2^{k/2} r_k(t) \le C J . $$
:::

::: solution exr:gnc-ellipsoid
Đặt $\sigma^2 = \sum_i a_i^2$, cho $I_k$ là tập các $i \le n$ có $2^k \le i < 2^{k+1}$, và đặt $\alpha_k = 0$ nếu $2^k > n$.

1. Với $k \ge 1$, có $2^{k-1}$ số $i$ thỏa mãn $2^{k-1} < i \le 2^k$, và với các số này $a_i \ge \alpha_k$. Vậy $\sum_{k \ge 1} 2^k \alpha_k^2 \le 2 \sigma^2$, và $\alpha_0^2 = a_1^2 \le \sigma^2$. Do đó $\sum_k 2^k \alpha_k^2 \le 3 \sigma^2$. Đặt $c_k^2 = \sum_{i \in I_k} x_i^2/a_i^2$. Tổng của các số này không vượt quá $1$. Vì $a_i \le \alpha_k$ với $i \in I_k$, ta có $\lvert x^{(k)} \rvert \le \alpha_k c_k$.
2. Trong một khối $k < l$, làm tròn $c_k$ lên một số $2^{-j}$ với $0 \le j \le l$, và dùng một lưới của hình cầu bán kính $\alpha_k 2^{-j}$ với bán kính của lưới là $2^{-(l-k)} \alpha_k 2^{-j}$. Trong các khối $k \ge l$, lấy $0$. Cho $V_l$ là tập mọi tổng của các điểm như vậy. Theo @prop:rmn-volume, lưới trong khối $k$ có nhiều nhất $(1 + 2 \cdot 2^{l-k})^{2^k} \le 2^{(l-k+2) 2^k}$ điểm. Có $l + 1$ giá trị của $j$ với mỗi $k < l$. Vậy lôgarit cơ số $2$ của số điểm không vượt quá
$$ l \log_2(l + 1) + \sum_{k < l} (l - k + 2) 2^k \le 4 \cdot 2^l + 2^l \sum_{i \ge 1} (i + 2) 2^{-i} = 8 \cdot 2^l . $$
   Vậy $\lvert V_l \rvert \le 2^{2^{l+3}}$.
3. Số sau khi làm tròn không vượt quá $2 c_k + 2^{-l}$. Sai số của một tổng các khối không vượt quá tổng các sai số, nên
$$ d(x, V_l) \le \sum_{k < l} 2^{-(l-k)} \alpha_k (2 c_k + 2^{-l}) + \sum_{k \ge l} \alpha_k c_k . $$
Nhân với $2^{l/2}$ và lấy tổng theo $l$ trước. Các số hạng có $c_k$ cho nhiều nhất $C \sum_k 2^{k/2} \alpha_k c_k$, vì các tổng theo $l$ là các chuỗi hình học. Theo bất đẳng thức Cauchy-Schwarz, tổng này không vượt quá $C \sqrt3 \, \sigma$. Các số hạng có $2^{-l}$ cho nhiều nhất $\sum_k \alpha_k 2^k \sum_{l > k} 2^{-3l/2} \le C \sigma \sum_k 2^{-k/2}$.

   Đặt $W_n = \{0\}$ với $n \le 3$ và $W_n = \{0\} \cup V_0 \cup \cdots \cup V_{n-4}$ với $n \ge 4$. Khi đó $\lvert W_n \rvert \le 1 + \sum_{l \le n-4} 2^{2^{l+3}} \le 2^{2^n}$. Với $x \in \mathcal{E}$, tổng $\sum_n 2^{n/2} d(x, W_n)$ không vượt quá $8 \lvert x \rvert + 4 \sum_l 2^{l/2} d(x, V_l) \le C \sigma$. Các điểm của $W_n$ có thể nằm ngoài $\mathcal{E}$. Tập $\mathcal{E}$ là compact, nên có các điểm gần nhất trong $\mathcal{E}$. Thay mỗi điểm bằng một điểm gần nhất như vậy. Như trong phần 1 của @exr:gnc-subset, việc này tốn nhân tử $2$.
:::

::: solution exr:gnc-escape
Đặt $W = \mathbb{E} \sup_{x \in T} \lvert \langle g, x \rangle \rvert$. Theo nhận xét sau @thm:gnc-deviation, $W \le 2 w(T) + 1$. Gọi $C_1$ là hằng số trong @eq:gnc-deviation-tail. Ở đây $r(T) = 1$.

1. Nếu $x \in \ker A \cap T$ thì $\lvert R_x \rvert = \sqrt m$. Đặt $u = \sqrt m/(4 C_1 K^2)$ và giả sử $\sqrt m \ge 4 C_1 K^2 \cdot 2 (w(T) + 1)$. Khi đó $C_1 K^2 (W + u) \le \frac12 \sqrt m < \sqrt m$. Vậy biến cố đang xét nằm trong biến cố ngoại trừ, và có xác suất không vượt quá $2 e^{-u^2} = 2 \exp(-m/(16 C_1^2 K^4))$.
2. Trong @thm:gcp-escape, chỉ cần $\sqrt m$ lớn hơn $w(T)$ một ít là đủ. Định lý đó cho đúng số hàng cần thiết, chỉ với một sai số nhỏ, và số mũ có hằng số $\frac12$. Ở đây mọi hằng số đều không biết, nhưng các phần tử không cần là biến Gauss và thậm chí không cần độc lập trong cùng một hàng.
3. Cho $T = \{ (e_1 - e_2)/\sqrt2, (e_1 + e_2)/\sqrt2 \}$. Điểm thứ nhất thuộc hạt nhân nếu hai cột đầu tiên của $A$ bằng nhau, và điểm thứ hai thuộc hạt nhân nếu hai cột đó đối nhau. Mỗi biến cố có xác suất $2^{-m}$, và hai biến cố này xung khắc.
:::

::: solution exr:gnc-bernoulli
1. Cho $T$ hữu hạn. Các biến $\varepsilon_i \lvert g_i \rvert$ là các biến Gauss chuẩn tắc độc lập nếu các dấu và các $g_i$ độc lập. Với các dấu cố định, giá trị lớn nhất là một hàm lồi của các số $\lvert g_i \rvert$. Áp dụng bất đẳng thức Jensen cho kỳ vọng theo các số này, ta được
$$ w(T) = \mathbb{E} \max_{t \in T} \sum_i \varepsilon_i \lvert g_i \rvert t_i \ge \mathbb{E} \max_{t \in T} \sum_i \varepsilon_i \, \mathbb{E} \lvert g_i \rvert \, t_i = \sqrt{2/\pi} \; b(T) . $$
Với $t = x + y$, trong đó $x \in T_1$ và $y \in T_2$, ta có $\sum_i \varepsilon_i t_i \le \sum_i \lvert x_i \rvert + \sum_i \varepsilon_i y_i$. Lấy giá trị lớn nhất rồi lấy kỳ vọng, và dùng khẳng định thứ nhất cho $T_2$.
2. Cho $P_k$ là ánh xạ giữ lại $k$ tọa độ đầu tiên, và đặt $S_k = \{ P_k t^1, \ldots, P_k t^k \}$. Theo bất đẳng thức Jensen cho kỳ vọng theo các dấu sau dấu thứ $k$, $b(S_k) \le b(\{t^1, \ldots, t^k\}) \le b(T) =: b$. Vậy $P_k t^j = x^{j,k} + y^{j,k}$ với $j \le k$, trong đó $\sum_i \lvert x^{j,k}_i \rvert \le Cb$ và $w(\{ y^{1,k}, \ldots, y^{k,k} \}) \le Cb$. Mỗi tọa độ của $x^{j,k}$ có giá trị tuyệt đối không vượt quá $Cb$. Theo lập luận đường chéo, có một dãy con của các số $k$ sao cho dọc theo dãy con này $x^{j,k}_i \to x^j_i$ với mọi $i$ và $j$. Khi đó ta cũng có $y^{j,k}_i \to y^j_i = t^j_i - x^j_i$.

   Theo bổ đề Fatou, $\sum_i \lvert x^j_i \rvert \le Cb$. Vậy $x^j \in \ell^2$ và $y^j \in \ell^2$. Cũng theo bổ đề Fatou, $\lvert y^j - y^l \rvert \le \liminf_k \lvert y^{j,k} - y^{l,k} \rvert$. Cố định $m$ và $\delta > 0$. Với $k$ lớn trong dãy con, $\lvert y^j - y^l \rvert^2 \le \lvert y^{j,k} - y^{l,k} \rvert^2 + 2 \delta^2$ với mọi $j, l \le m$. Vế phải là mômen cấp hai của các gia số của $\langle g, y^{j,k} \rangle + \delta g'_j$, trong đó $g'_j$ là các biến mới độc lập. Theo @thm:gcp-sudakov-fernique
$$ w(\{ y^1, \ldots, y^m \}) \le Cb + \delta \sqrt{2 \log m} . $$
   Cho $\delta \to 0$. Vì $m$ tùy ý, $T_1 = \{x^1, x^2, \ldots\}$ và $T_2 = \{y^1, y^2, \ldots\}$ thỏa mãn định lý.
3. Không gian $\ell^2$ là khả li, nên $T$ có một tập con đếm được và trù mật $\{t^1, t^2, \ldots\}$. Lấy cách phân tích của tập con này. Với $t \in T$, chọn $t^{j_l} \to t$ sao cho $x^{j_l}$ hội tụ theo từng tọa độ đến một giới hạn $x$. Khi đó $\sum_i \lvert x_i \rvert \le Cb$, và $y^{j_l} \to y = t - x$ theo từng tọa độ. Cho $T_1$ là tập mọi $x$ như vậy và $T_2$ là tập mọi $y$ như vậy. Một tập con hữu hạn của $T_2$ là giới hạn của các tập con hữu hạn của $\{y^1, y^2, \ldots\}$, và độ rộng của các tập con này không vượt quá $Cb$. Lập luận của phần 2 cho $w(T_2) \le Cb$.
:::

::: solution exr:gnc-computing
Phép kiểm thử `TestRandomSets` của gói chương trình thực hiện việc này với một hạt giống cố định. Tỉ số nhỏ nhất là $1.27$ và tỉ số lớn nhất là $2.28$. Theo @eq:gnc-computing, tỉ số không thể nhỏ hơn $\frac15$ nếu ước lượng của $w(T)$ là chính xác. Nội dung của chương không cho biết một cận trên nào của tỉ số.
:::

::: solution exr:gnc-lean-sums
Chứng minh thứ nhất dùng quy nạp. Bước quy nạp cần $4 + \sqrt2 \le 4\sqrt2$, và bất đẳng thức này suy ra từ $\sqrt2 \ge \frac43$.

```lean
open Finset

example (m : ℕ) :
    ∑ n ∈ range (m + 1), (√2 : ℝ) ^ n ≤ 4 * √2 ^ m := by
  have h : (4 : ℝ) / 3 ≤ √2 := Real.le_sqrt_of_sq_le (by norm_num)
  induction m with
  | zero => norm_num
  | succ m ih =>
    rw [sum_range_succ, pow_succ]
    have hp : (0 : ℝ) < √2 ^ m := by positivity
    nlinarith [mul_le_mul_of_nonneg_left h hp.le]

example {α : Type*} (T : Finset α) (n : ℕ) (h : #T ≤ 2 ^ 2 ^ n) :
    #(T ×ˢ T) ≤ 2 ^ 2 ^ (n + 1) := by
  rw [card_product, pow_succ 2 n, mul_two, pow_add]
  exact Nat.mul_le_mul h h
```
:::
