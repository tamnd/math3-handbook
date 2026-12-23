---
title: "Một cạnh tới hạn"
source: content/D7-extremal-combinatorics/05-counting-removal/07-rmvl-critical.md
source_hash: "739c459b"
translator: agent
reviewed_by: ""
---

Với những đồ thị $H$ nào thì đồ thị Turán là đồ thị cực trị với mọi $n$ lớn? Ta thêm một cạnh vào bên trong một phần của $T_r(n)$. Nếu việc này không tạo ra bản sao nào của $H$ thì $T_r(n)$ không phải là đồ thị cực trị. Nó chỉ tạo ra một bản sao nếu $H$ có một cạnh đặc biệt.

::: definition def:rmvl-critical (Cạnh tới hạn)
Cho $H$ là một đồ thị có một cạnh $e$, và gọi $H - e$ là đồ thị thu được khi bỏ cạnh này. Cạnh $e$ là *tới hạn* nếu $\chi(H - e) < \chi(H)$. Một đồ thị có ít nhất một cạnh tới hạn được gọi là **đồ thị có cạnh tới hạn**.
:::

Nếu $e = uv$ là cạnh tới hạn thì $\chi(H - e) = \chi(H) - 1$, vì luôn có thể tô $u$ bằng một màu mới. Trong mỗi cách tô màu $H - e$ bằng $\chi(H) - 1$ màu, hai đỉnh $u$ và $v$ có cùng màu.

::: example ex:rmvl-critical-list (Các đồ thị có và không có cạnh tới hạn)
- Trong một chu trình lẻ, mỗi cạnh đều tới hạn: khi bỏ cạnh đó, chu trình trở thành một đường đi. Sắc số giảm từ 3 xuống 2.
- Trong $K_{r+1}$, mỗi cạnh đều tới hạn.
- Một bánh xe có một đỉnh, gọi là tâm, kề với mọi đỉnh của một chu trình, gọi là vành. Nếu vành là chu trình lẻ thì sắc số bằng 4. Khi xóa một cạnh của vành, ta được một đồ thị có sắc số 3. Vậy một cạnh như thế là tới hạn.
- Một bánh xe có vành gồm một số chẵn $k \ge 4$ đỉnh thì có sắc số 3 và có $k$ tam giác. Mỗi cạnh nằm trong không quá hai tam giác, nên dù xóa cạnh nào thì vẫn còn lại một tam giác. Vậy không có cạnh tới hạn.
- Khối bát diện có sắc số 3 và có 8 tam giác, và mỗi cạnh nằm trong hai tam giác. Nó không có cạnh tới hạn.
:::

::: theorem thm:rmvl-critical (Simonovits)
Cho $H$ là một đồ thị có $\chi(H) = r + 1 \ge 2$.

1. Nếu $H$ có một cạnh tới hạn thì có một $n_0$ sao cho $\operatorname{ex}(n, H) = t_r(n)$ với mọi $n \ge n_0$, và $T_r(n)$ là đồ thị duy nhất không chứa $H$ có $n$ đỉnh và $t_r(n)$ cạnh.
2. Nếu $H$ không có cạnh tới hạn thì $\operatorname{ex}(n, H) \ge t_r(n) + 1$ với mọi $n > r$.
:::

Vậy với các chu trình lẻ, giá trị lớn nhất là $\lfloor \frac{n^2}{4} \rfloor$ khi $n$ lớn, giống như với tam giác. Với các bánh xe có vành là chu trình lẻ, giá trị đó là $t_3(n)$, giống như với $K_4$.

Gọi $K_r^+(t)$ là đồ thị thu được từ đồ thị $r$-phần đầy đủ $K_r(t)$ khi thêm một cạnh vào bên trong một phần, với $t \ge 2$. @fig:rmvl-critical cho thấy vì sao đồ thị này quan trọng.

::: figure fig:rmvl-critical {fig=d7-rmvl-critical width=0.62}
Đồ thị Turán $T_2(10)$ thêm một cạnh $uv$ bên trong phần ở trên, và một chu trình 5 đỉnh đi qua cạnh này, vẽ đậm. Khi bỏ $uv$, chu trình 5 đỉnh trở thành một đường đi 5 đỉnh có hai đầu mút nằm trong cùng một phần.
:::

::: lemma lem:rmvl-plus (Một đồ thị cho tất cả)
Cho $H$ có $h$ đỉnh, có một cạnh tới hạn và có $\chi(H) = r + 1 \ge 2$. Khi đó $K_r^+(h)$ chứa $H$.
:::

::: proof
Tô màu $H - e$ bằng $r$ màu, trong đó $e = uv$ là cạnh tới hạn. Khi đó $u$ và $v$ có cùng màu. Mỗi lớp màu có không quá $h$ đỉnh. Ánh xạ mỗi lớp vào một phần riêng của $K_r^+(h)$. Lớp của $u$ và $v$ được đặt vào phần có cạnh thêm, sao cho $u$ và $v$ là hai đầu mút của cạnh này.
:::

Ta còn cần một bổ đề ngắn để tìm $K_r(t)$ ở nơi chỉ thiếu ít cạnh.

::: lemma lem:rmvl-rich (Thiếu ít cặp)
Cho $c > 0$, $\beta > 0$ và $t \ge 1$ với $t^2 \beta < c^2$. Cho $N_1, \dots, N_r$ là các tập đỉnh rời nhau trong một đồ thị trên $n$ đỉnh, mỗi tập có ít nhất $cn$ đỉnh và ít nhất $t$ đỉnh. Giả sử có không quá $\beta n^2$ cặp đỉnh lấy từ hai tập khác nhau mà không kề nhau. Khi đó có các tập $P_i \subseteq N_i$, mỗi tập $t$ đỉnh, sao cho mọi đỉnh của $P_i$ kề với mọi đỉnh của $P_j$ khi $i \ne j$.
:::

::: proof
Với mỗi $i$, chọn một tập ngẫu nhiên $P_i$ trong số tất cả các tập con $t$ đỉnh của $N_i$, các lựa chọn độc lập với nhau. Một cặp $x \in N_i$, $y \in N_j$ được chọn với xác suất $\frac{t}{\lvert N_i \rvert} \cdot \frac{t}{\lvert N_j \rvert} \le \frac{t^2}{c^2 n^2}$. Vậy kỳ vọng của số cặp được chọn mà không kề nhau không quá $\frac{t^2}{c^2 n^2} \cdot \beta n^2 < 1$. Do đó với một lựa chọn nào đó, không có cặp nào như vậy.
:::

## Chứng minh khi bậc nhỏ nhất lớn

Bước chính xét những đồ thị trong đó không đỉnh nào có bậc nhỏ. Bậc nhỏ nhất của $T_r(n)$ là $n - \lceil \frac{n}{r} \rceil$.

::: lemma lem:rmvl-critical-degree (Trường hợp các bậc lớn)
Cho $H$ có một cạnh tới hạn và có $\chi(H) = r + 1 \ge 3$. Có một $n_1$ sao cho điều sau đúng với mọi $n \ge n_1$. Nếu $G$ là một đồ thị không chứa $H$ trên $n$ đỉnh với $e(G) \ge t_r(n)$ và $\delta(G) \ge n - \lceil \frac{n}{r} \rceil$ thì $G = T_r(n)$.
:::

Kế hoạch có ba bước. Theo tính ổn định, $G$ gần như là $T_r(n)$. Một đỉnh có nhiều đỉnh kề trong chính phần của nó sẽ cho một bản sao của $K_r^+(h)$. Một cạnh nằm bên trong một phần cũng vậy.

::: proof
Đặt $h = v(H) \ge 3$, $c = \frac{1}{4r}$ và $\varepsilon = \frac{1}{(48 r h)^2}$. Khi đó $h^2 \cdot 2 \varepsilon < c^2$ và $6 \sqrt{\varepsilon} \le \frac{1}{8r}$. Theo @lem:rmvl-plus, đồ thị $G$ không chứa $K_r^+(h)$. Ta lấy $n$ đủ lớn cho từng bước.

*Bước 1: phân hoạch.* Theo @thm:rmvl-stability, đồ thị $G$ có khoảng cách không quá $\varepsilon n^2$ đến $T_r(n)$. Vậy có một phân hoạch của tập đỉnh thành $r$ phần với không quá $\varepsilon n^2$ cạnh nằm bên trong các phần. Gọi $V_1, \dots, V_r$ là một phân hoạch có số cạnh $i$ nằm bên trong các phần là nhỏ nhất, nên $i \le \varepsilon n^2$. Khi đó với mỗi đỉnh $v \in V_j$, số đỉnh kề của $v$ trong mỗi phần khác không nhỏ hơn số đỉnh kề của nó trong $V_j$. Nếu không, việc chuyển $v$ sang phần khác đó làm $i$ nhỏ đi.

Đặt $a_j = \lvert V_j \rvert$. Có $\frac{1}{2}(n^2 - \sum_j a_j^2)$ cặp đỉnh nằm trong các phần khác nhau. Gọi $m$ là số cặp không kề nhau trong số đó. Khi đó
$$ t_r(n) \le e(G) = i + \frac{1}{2} \Bigl( n^2 - \sum_j a_j^2 \Bigr) - m . $$ {#eq:rmvl-critical-count}
Kích thước các phần của $T_r(n)$ khác $\frac{n}{r}$ một lượng nhỏ hơn 1, nên $t_r(n) \ge \left(1 - \frac{1}{r}\right) \frac{n^2}{2} - \frac{r}{2}$. Vì $\sum_j a_j^2 - \frac{n^2}{r} = \sum_j (a_j - \frac{n}{r})^2$, từ bất đẳng thức @eq:rmvl-critical-count ta có
$$ m + \frac{1}{2} \sum_j \Bigl( a_j - \frac{n}{r} \Bigr)^2 \le i + \frac{r}{2} \le 2 \varepsilon n^2 $$
với $n$ lớn. Vậy có không quá $2 \varepsilon n^2$ cặp đỉnh trong các phần khác nhau mà không kề nhau, và $\lvert a_j - \frac{n}{r} \rvert \le 2 \sqrt{\varepsilon} \, n$ với mỗi $j$.

*Bước 2: ít đỉnh kề trong cùng phần.* Giả sử một đỉnh $v \in V_1$ có ít nhất $cn$ đỉnh kề trong $V_1$. Khi đó nó có ít nhất $cn$ đỉnh kề trong mỗi phần. Áp dụng @lem:rmvl-rich cho các tập $N_j = N(v) \cap V_j$ với $\beta = 2 \varepsilon$ và $t = h$. Bổ đề cho các tập $P_1, \dots, P_r$, mỗi tập $h$ đỉnh, tạo thành $K_r(h)$, và $v$ kề với tất cả các đỉnh của chúng. Lấy một đỉnh $p \in P_1$ và thay một đỉnh khác của $P_1$ bằng $v$. Ta được một $K_r(h)$ có thêm cạnh $vp$ trong phần thứ nhất, nên $G$ chứa $K_r^+(h)$, mâu thuẫn. Điều này cũng đúng với các phần khác. Vậy mỗi đỉnh có ít hơn $cn$ đỉnh kề trong chính phần của nó.

*Bước 3: không có cạnh nào bên trong một phần.* Giả sử $uv$ là một cạnh với $u, v \in V_1$. Đỉnh $u$ có ít nhất $n - \frac{n}{r} - 1$ đỉnh kề, và ít hơn $cn$ đỉnh trong số đó thuộc $V_1$. Bên ngoài $V_1$ có không quá $n - \frac{n}{r} + 2 \sqrt{\varepsilon} \, n$ đỉnh. Vậy có không quá $(c + 2\sqrt{\varepsilon}) n + 1$ đỉnh trong số này không kề với $u$. Điều này cũng đúng với $v$. Gọi $N_j$ là tập các đỉnh kề chung của $u$ và $v$ trong $V_j$ với $j \ge 2$, và đặt $N_1 = V_1 \setminus \{u, v\}$. Khi đó với mỗi $j$ ta có
$$ \lvert N_j \rvert \ge \frac{n}{r} - 2 \sqrt{\varepsilon} \, n - 2 (c + 2 \sqrt{\varepsilon}) n - 2 = \frac{n}{2r} - 6 \sqrt{\varepsilon} \, n - 2 \ge \frac{3n}{8r} - 2 \ge cn $$
khi $n$ lớn. Theo @lem:rmvl-rich, có các tập $P_j \subseteq N_j$, mỗi tập $h$ đỉnh, tạo thành $K_r(h)$. Thay hai đỉnh của $P_1$ bằng $u$ và $v$. Cả hai đỉnh này kề với mọi đỉnh của $P_2, \dots, P_r$, nên ta được $K_r^+(h)$ với cạnh thêm $uv$, mâu thuẫn.

Vậy $G$ là đồ thị $r$-phần, và nó là một đồ thị con của đồ thị $r$-phần đầy đủ có các phần $V_j$. Theo @prop:tur-edge-count, đồ thị $r$-phần đầy đủ này có không quá $t_r(n)$ cạnh, và đẳng thức chỉ xảy ra với $T_r(n)$. Vì $e(G) \ge t_r(n)$, ta được $G = T_r(n)$.
:::

## Kết thúc chứng minh

::: proof (Chứng minh của @thm:rmvl-critical)
*Phần 2.* Cho $n > r$. Khi đó có một phần của $T_r(n)$ chứa hai đỉnh, và ta thêm một cạnh $f$ giữa chúng. Giả sử đồ thị mới chứa một bản sao của $H$. Khi bỏ $f$, phần còn lại của bản sao nằm trong $T_r(n)$, nên nó tô được bằng $r$ màu. Vì $\chi(H) = r + 1$, bản sao phải chứa $f$, và $f$ là một cạnh tới hạn của nó. Vậy nếu $H$ không có cạnh tới hạn thì đồ thị mới không chứa $H$ và có $t_r(n) + 1$ cạnh.

*Phần 1 với $r = 1$.* Ở đây $H - e$ có sắc số 1, nên $H$ có đúng một cạnh. Với $n \ge v(H)$, một đồ thị không chứa $H$ thì không có cạnh nào, và $T_1(n)$ cũng không có cạnh nào.

*Phần 1 với $r \ge 2$.* Đồ thị $T_r(n)$ không chứa $H$, vì nó tô được bằng $r$ màu. Gọi $n_1 \ge 2$ là số mà @lem:rmvl-critical-degree cho, và cho $n \ge n_0 = n_1^2$. Cho $G$ là một đồ thị không chứa $H$ trên $n$ đỉnh có $e(G) \ge t_r(n)$. Ta phải chứng minh rằng $G = T_r(n)$.

Viết $\delta_m = m - \lceil \frac{m}{r} \rceil$ cho bậc nhỏ nhất của $T_r(m)$. Nếu xóa một đỉnh có bậc này khỏi $T_r(m)$, ta được $T_r(m - 1)$. Vậy $t_r(m - 1) = t_r(m) - \delta_m$. Bắt đầu với $G_n = G$. Chừng nào $m > n_1$ và $G_m$ còn có một đỉnh có bậc không quá $\delta_m - 1$, ta xóa đỉnh này để được $G_{m-1}$. Khi đó
$$ e(G_{m-1}) - t_r(m-1) \ge e(G_m) - (\delta_m - 1) - t_r(m) + \delta_m = e(G_m) - t_r(m) + 1 . $$
Vậy $e(G_m) \ge t_r(m) + (n - m)$ với mỗi đồ thị trong dãy. Nếu dãy đi đến $m = n_1$ thì $G_{n_1}$ có ít nhất $n - n_1 \ge n_1^2 - n_1 > \binom{n_1}{2}$ cạnh, và điều này là không thể. Vậy dãy dừng ở một $m > n_1$ nào đó với $\delta(G_m) \ge \delta_m$. Theo @lem:rmvl-critical-degree, $G_m = T_r(m)$, nên $e(G_m) = t_r(m)$. Điều này cho $n - m \le 0$. Vậy $m = n$, và $G = T_r(n)$.
:::

::: example ex:rmvl-pentagon (Chu trình 5 đỉnh)
Chu trình $C_5$ có một cạnh tới hạn và $r = 2$, nên $\operatorname{ex}(n, C_5) = \lfloor \frac{n^2}{4} \rfloor$ với mọi $n$ lớn. Với $n$ nhỏ thì điều này sai. Trên 4 đỉnh, không đồ thị nào chứa $C_5$, nên $\operatorname{ex}(4, C_5) = 6 > 4$. Trên 5 đỉnh, $K_4$ cùng với một đỉnh thêm có một cạnh cho 7 cạnh, trong khi $\lfloor \frac{25}{4} \rfloor = 6$. Trên 7 đỉnh, hai bản sao của $K_4$ có một đỉnh chung cho $12 = \lfloor \frac{49}{4} \rfloor$ cạnh. Vậy $T_2(7)$ không phải là đồ thị duy nhất có số cạnh này và không chứa $C_5$.
:::

::: pitfall pit:rmvl-large-n (Điều kiện về $n$)
Số $n_0$ của chứng minh đến từ bổ đề chính quy, nên nó cực kỳ lớn. Với một đồ thị $H$ cho trước, một chứng minh trực tiếp có thể cho một số nhỏ hơn nhiều. Định lý chỉ nói rằng đến một lúc nào đó thì không còn ngoại lệ nữa.
:::

::: check chk:rmvl-critical
1. Những cạnh nào của một bánh xe có vành gồm 5 đỉnh là tới hạn?
2. Đồ thị Petersen có sắc số 3 và có nhiều chu trình lẻ. Nó có cạnh tới hạn không? Từ đó suy ra điều gì về $\operatorname{ex}(n, H)$?
3. Bước 3 trong chứng minh của @lem:rmvl-critical-degree dùng bậc nhỏ nhất của $G$ ở đâu?
:::
