---
title: "Lời giải"
source: content/N13-harmonic-analysis/12-kakeya/solutions.md
source_hash: "5dbd2baa"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hkk-opening
1. Quay được góc $\frac\pi3$, là góc của tam giác. Hình quạt bán kính $1$ tại một đỉnh chỉ chạm cạnh đối diện ở trung điểm của nó.
2. Đường kính theo hướng $e$ là một đoạn thẳng đơn vị. Hai điểm của một hình tròn đường kính $d < 1$ có khoảng cách không quá $d$.
3. Hợp của $K$ và ảnh của nó qua phép quay góc $\frac\pi2$. Tập thứ hai có các hướng với góc thuộc $[\frac\pi2, \pi]$.
:::

::: answer chk:hkk-perron
1. Các thừa số là $\frac34$, $\frac23$ và $\frac{11}{16}$.
2. Bổ đề dành cho hai nửa của cùng một tam giác, có cùng chiều cao và có đáy bằng nhau. Các lõi có chiều cao khác nhau không phải là hai nửa của một tam giác, nên bổ đề không áp dụng được cho chúng. Chứng minh của nó dùng việc hai khoảng trên mỗi đường thẳng nằm ngang có cùng độ dài.
3. Từ phải sang trái: $V_1$ là đỉnh đầu tiên kể từ bên phải, vì $t_1 > t_2 > \dots$.
4. Mọi $R_j$ đều chứa đỉnh chung, nên chúng không rời nhau.
:::

::: answer chk:hkk-besicovitch
1. Giới hạn của các đoạn thẳng $I + v_i$ phải nằm trong mỗi $\overline{U_m}$. Đoạn thẳng $I + v_i$ nằm trong $U_m$ với mọi $i \ge m$ vì các tập lồng nhau, và giới hạn nằm trong $\overline{U_m}$ vì tập này đóng.
2. Các tam giác mỏng dời đi ít hơn độ dài đáy của tam giác mà ta cắt. Vậy chúng ở lại trong lân cận $U$ nếu đáy này ngắn.
3. Nó là $\frac{1}{\sin 0.001} = 1000$.
4. Có. Khi đó các tập $\overline{U_i}$ compact và liên thông, và giao của một dãy giảm các tập compact liên thông là liên thông.
:::

::: answer chk:hkk-rectangles
1. Chuẩn là $1$: một trung bình của $|f|$ không quá $\lVert f \rVert_\infty$, và với các hàm hằng ta có đẳng thức.
2. Với $f = 1_E$ và $\beta = \frac17$ vế trái ít nhất là $|T| = \frac12$, còn vế phải không quá $C 7^p \varepsilon$.
3. Hình chữ nhật quanh $T_j \cup R_j$ có diện tích không quá $3w$, nên $T_j$ là một phần cố định của nó. Quanh một tam giác rộng cũng có một hình chữ nhật như vậy, nhưng không có các tam giác mỏng thì ta không có cây nào với diện tích nhỏ.
:::

::: answer chk:hkk-maximal
1. Mỗi trung bình của $|f|$ không quá $\lVert f \rVert_\infty$.
2. Nó là $\delta^2$, diện tích của một hình vuông.
3. Ở đây $K_\delta 1_{E_\delta} = 1$, nên $2\pi \le C^2 \log \frac1\delta \, |E_\delta|$. Nếu $|E_\delta| = \infty$ thì không có gì phải chứng minh.
4. Trong cận cho tổng các phần chồng nhau. Trong $\mathbb{R}^n$ có khoảng $m^{n-2}$ hướng tạo góc khoảng $m\delta$ với một hướng cho trước, và tổng trở thành một lũy thừa của $\frac1\delta$ nhân với $|T_j|$.
:::

::: answer chk:hkk-dimension
1. Các tập $E_k$ gồm những hình cầu cùng một cỡ chỉ chứa một phần của mỗi đoạn thẳng, và độ dài của phần đó có thể nhỏ đến $\frac{1}{2k^2}$. Vậy ta cần cận cho các ống chỉ được lấp đầy một phần.
2. Như trong @eq:hkk-restricted, $\lambda^2 \sigma(S) \le C \delta^{-1/2} |E|$. Vậy $n - s_0 = \frac12$, và số chiều ít nhất là $\frac32$.
3. Nó là $3$: ít nhất là $2 + 1$ theo hai sự kiện đó, và không quá $3$ trong $\mathbb{R}^3$.
:::

::: answer chk:hkk-ball
1. Một hình vuông là phần chung của bốn nửa mặt phẳng, nên nó chỉ dùng bốn hướng. Mâu thuẫn trong chứng minh cần $2^k$ hướng của một cây với mọi $k$.
2. Trong @eq:hkk-upper-sum số mũ $1 - \frac2p$ của $|E|$ phải dương. Các chuẩn ứng với $p$ và $p'$ bằng nhau theo quy tắc 2 của @prop:hml-rules, nên một cận với $p < 2$ cho một cận với $p' > 2$.
3. Ở đó $t = 1$ và $s = 0$, và giá trị là $\frac{1}{2\pi} \log 2 = 0.110$.
4. Không. Cho $\chi \in C_c^\infty$ bằng $1$ với $|\xi| \le \frac32$ và bằng $0$ với $|\xi| \ge 2$. Nó là một nhân tử. Nếu $m$ là hàm đã cho, thì $\chi - \chi m = 1_{\{|\xi| < 1\}}$. Vậy $m$ sẽ cho hình cầu.
:::

::: answer chk:hkk-higher
1. Bụi cho $\frac32$, $2$ và $\frac{11}{2}$. Định lý của Wolff cho $2$, $\frac52$ và $6$.
2. Trong cận cho sự chồng nhau: nhiều nhất $C\lambda^{-(n-1)}$ hướng ở gần hướng của $y - x$. Số hướng $N$ cũng có vai trò ở đây.
3. Tổng các độ đo $|T_j|$ ít nhất là $c$, và mọi ống có thể nằm trong một hình cầu bán kính $1$. Vậy $\int (\sum_j 1_{T_j})^{s/2} \, dx \ge c$ theo bất đẳng thức Hölder. Với $s < \frac{2n}{n-1}$ vế phải của @eq:hkk-square-tubes sẽ dần tới $0$. Với $s > \frac{2n}{n-1}$ nó là một lũy thừa âm của $\delta$, và cận trở nên yếu hơn.
:::

::: answer chk:hkk-computing
1. Một cạnh như vậy không nằm trên biên của hợp, và diện tích là một tích phân chỉ lấy trên biên.
2. Nó có $3 \cdot 1024 = 3072$ cạnh. Mỗi cạnh được so với $1023$ tam giác khác, và điều này cho nhiều nhất $3\,142\,656$ khoảng.
:::

## Bài tập

::: solution exr:hkk-triangle
Cho $s$ là độ dài cạnh. Chiều cao là $\frac{\sqrt3}{2} s = 1$, nên $s = \frac{2}{\sqrt3}$ và diện tích là $\frac s2 = \frac{1}{\sqrt3}$.

Cho tam giác là $ABC$. Khoảng cách từ một đỉnh đến cạnh đối diện là $1$, nên hình quạt bán kính $1$ tại mỗi đỉnh nằm trong tam giác. Đặt cây kim trên $AB$ với đầu thứ nhất ở $A$. Nó quay góc $\frac\pi3$ quanh $A$ đến cạnh $AC$, và trượt cho đến khi đầu thứ hai ở $C$. Nó quay quanh $C$ đến cạnh $CB$, và trượt cho đến khi đầu thứ nhất ở $B$. Nó quay quanh $B$ đến cạnh $BA$, và trượt cho đến khi đầu thứ hai ở $A$. Bây giờ nó ở đúng chỗ cũ, nhưng hai đầu đã đổi chỗ cho nhau.
:::

::: solution exr:hkk-three-steps
Cận là $(\frac34)^6 + 2 \cdot \frac14 = 0.678$. Các tai của ba bước có diện tích $\frac18$, $\frac18 \cdot \frac{9}{16}$ và $\frac18 \cdot \frac{81}{256}$ nhân với $|T|$, theo @eq:hkk-step. Vậy tổng cùng với lõi là $0.178 + 0.235 = 0.413$.

Cho $w$ là một phần tám của đáy. Các lõi trước ba bước có đáy $w$, $\frac32 w$ và $\frac94 w$. Trong mỗi bước nhóm bên phải lấp khe giữa các lõi, rồi đi tiếp một đoạn bằng $2 \cdot \frac14$ đáy của một lõi. Các khe là $0$, $2w - \frac32 w$ và $4w - \frac94 w$. Vậy các độ dời là $\frac12 w$, $\frac54 w$ và $\frac{23}{8} w$.

Tam giác cuối cùng thuộc nhóm bên phải trong mỗi bước, nên quãng đường của nó là tổng $\frac{37}{8} w$. Quãng đường này là $\frac{37}{64} = 0.578$ của đáy. Có một cách kiểm tra ngắn: đáy của nó kết thúc ở chỗ đáy của lõi cuối cùng kết thúc, tại $(\frac34)^3 = \frac{27}{64}$ của đáy của $T$, và $1 - \frac{27}{64} = \frac{37}{64}$.

Tổng đó đếm các tai của những bước và những nhóm khác nhau như thể chúng rời nhau. Một số tai chồng lên nhau, và vì thế diện tích nhỏ hơn.
:::

::: solution exr:hkk-crossing
Phần chung là một hình bình hành. Hai chiều cao của nó là các bề rộng $\delta$ của hai dải. Một cạnh trên biên của dải này đi qua dải kia theo góc $\theta$, nên độ dài của nó là $\frac{\delta}{\sin\theta}$. Diện tích là $\frac{\delta}{\sin\theta} \cdot \delta = \frac{\delta^2}{\sin\theta}$.
:::

::: solution exr:hkk-product
Tập này có độ đo $|B| \cdot 1 = 0$. Mỗi hướng trong $\mathbb{R}^n$ là $(re, w)$ với $e \in S^1$, $r \ge 0$, $w \in \mathbb{R}^{n-2}$ và $r^2 + |w|^2 = 1$. Tập $B$ chứa một đoạn thẳng $\{a + te : 0 \le t \le 1\}$. Cho $b_i = 0$ nếu $w_i \ge 0$, và $b_i = 1$ nếu $w_i < 0$. Vì $r \le 1$ và $|w_i| \le 1$, các điểm $(a + tre, \, b + tw)$ với $0 \le t \le 1$ thuộc $B \times [0, 1]^{n-2}$. Chúng tạo thành một đoạn thẳng đơn vị theo hướng $(re, w)$.
:::

::: solution exr:hkk-deltoid
1. Ta có $z' = \frac i2 (e^{i\theta} - e^{-2i\theta})$ và $\bar z = \frac12 e^{-i\theta} + \frac14 e^{2i\theta}$. Tích của chúng là $\frac i2 (\frac12 - \frac14) = \frac i8$ cộng với các bội của $e^{3i\theta}$ và $e^{-3i\theta}$, mà tích phân của các bội này là $0$. Vậy diện tích là $\frac12 \cdot 2\pi \cdot \frac18 = \frac\pi8$.

2. Cho $D$ là tập mọi điểm $z = \frac14 (u_1 + u_2 + u_3)$ của gợi ý. Vì $\bar u_i = u_i^{-1}$ và $u_1 u_2 u_3 = 1$, ta có $u_1 u_2 + u_1 u_3 + u_2 u_3 = 4\bar z$. Vậy các $u_i$ là các nghiệm của $X^3 - 4zX^2 + 4\bar z X - 1$, và $z$ xác định chúng. Đường cong gồm các điểm với $u_1 = u_2 = e^{i\theta}$ và $u_3 = e^{-2i\theta}$. Nghiệm kép được $z$ xác định, nên đường cong không tự cắt.

Cho $u_1 = e^{i\theta}$, $u_2 = e^{-i\theta/2 + i\psi}$ và $u_3 = e^{-i\theta/2 - i\psi}$. Các số này cho điểm $\frac14 e^{i\theta} + \frac12 \cos\psi \, e^{-i\theta/2}$, và mọi điểm của các đoạn thẳng đều có dạng này. Vậy các đoạn thẳng nằm trong $D$.

Ánh xạ $(\alpha, \beta) \mapsto \frac14 (e^{i\alpha} + e^{i\beta} + e^{-i(\alpha + \beta)})$ có các đạo hàm riêng $\frac i4 (u_1 - u_3)$ và $\frac i4 (u_2 - u_3)$. Chúng phụ thuộc tuyến tính trên $\mathbb{R}$ chỉ khi ba điểm $u_i$ của đường tròn đơn vị nằm trên một đường thẳng, tức là khi hai trong số chúng bằng nhau. Vậy mỗi điểm của $D$ ở ngoài đường cong là một điểm trong của $D$. Cho $U$ là thành phần không bị chặn của phần bù của đường cong. Khi đó $D \cap U$ mở, và nó đóng trong $U$, vì $D$ compact. Vì $U$ liên thông và $D$ bị chặn, $D \cap U = \varnothing$. Vậy $D$ nằm trong miền đóng bên trong đường cong.
:::

::: solution exr:hkk-best-ratio
1. Hàm này lồi theo $\alpha > 0$. Đạo hàm $2k\alpha^{2k-1} - 2$ của nó bằng $0$ khi $\alpha_k^{2k-1} = \frac1k$. Giá trị nhỏ nhất là $\frac{\alpha_k}{k} + 2(1 - \alpha_k)$. Vì $\alpha_k = \exp(-\frac{\log k}{2k-1})$, số hạng thứ hai là $\frac{2\log k}{2k - 1} (1 + o(1))$. Số hạng thứ nhất không quá $\frac1k$. Vậy thương của giá trị nhỏ nhất và $\frac{\log k}{k}$ dần tới $1$.

2. Trước bước $i$ các lõi có tỉ số $P_{i-1}$ so với các tam giác sinh ra chúng. Theo @lem:hkk-step các tai của bước $i$ cùng nhau có diện tích $2(1 - \alpha_i)^2 P_{i-1}^2 |T| = 2(P_{i-1} - P_i)^2 |T|$. Lõi cuối cùng có diện tích $P_k^2 |T|$.

3. Cho $x = 1 - P_k = \sum_i (P_{i-1} - P_i)$. Theo bất đẳng thức Cauchy-Schwarz tổng các bình phương ít nhất là $\frac{x^2}{k}$, với đẳng thức khi các hiệu bằng nhau. Hàm $(1 - x)^2 + \frac{2x^2}{k}$ nhỏ nhất tại $x = \frac{k}{k+2}$, với giá trị
$$ \frac{4}{(k+2)^2} + \frac{2k}{(k+2)^2} = \frac{2}{k+2} . $$
Vậy các hiệu là $\frac{1}{k+2}$, $P_i = \frac{k + 2 - i}{k + 2}$ và $\alpha_i = \frac{k + 2 - i}{k + 3 - i}$. Mọi tỉ số này ít nhất là $\frac23$, nên bổ đề áp dụng được.
:::

::: solution exr:hkk-pal
1. Diện tích là $\varphi = 0.01$. Cây kim trượt từ $A$ đến $A'$, trên độ dài $\frac{1}{\sin 0.01} = 100$.

2. Ta có thể giả sử rằng $K$ là một tập Borel. Cho cây kim tại thời điểm $t \in [0, 1]$ là đoạn thẳng từ $a(t)$ đến $a(t) + e(t)$, với $a$ và $e$ liên tục. Cố định $t_0$ và chọn tọa độ với $a(t_0) = 0$ và $e(t_0) = (1, 0)$. Với $t$ trong một khoảng $J$ quanh $t_0$, đoạn thẳng chứa đồ thị của một hàm affine $x \mapsto g(x, t)$ trên $[\frac14, \frac34]$, và $g$ liên tục. Với $x$ cố định tập $\{g(x, t) : t \in J\}$ là một khoảng, và $K$ chứa các điểm $(x, y)$ với $y$ thuộc khoảng này. Theo định lý Fubini khoảng đó có độ dài $0$ với hầu khắp $x$. Vậy $g(x, t) = g(x, t_0)$ với các $x$ này và mọi $t \in J$. Hai giá trị của $x$ xác định hàm affine. Vậy đường thẳng của cây kim là như nhau với mọi $t \in J$, và theo tính liên tục $e(t) = e(t_0)$. Do đó $e$ là hằng số địa phương trên $[0, 1]$, nên nó là hằng số.
:::

::: solution exr:hkk-kakeya-l1
1. Một trung bình của $|f|$ không quá $\lVert f \rVert_\infty$. Nó cũng không quá $|T_\delta^e(a)|^{-1} \lVert f \rVert_1 = C \delta^{-(n-1)} \lVert f \rVert_1$. Tích phân trên mặt cầu cho cận thứ hai.

2. Cho $f$ là hàm chỉ thị của hình cầu bán kính $\frac\delta2$ quanh $0$. Ống $T_\delta^e(0)$ chứa hình cầu này với mỗi $e$. Vậy $K_\delta f(e) \ge c \, \delta^{-(n-1)} \lVert f \rVert_1$ với mỗi $e$.
:::

::: solution exr:hkk-lower
Trong tọa độ cực
$$ \lVert f \rVert_2^2 = \pi\delta^2 \cdot \delta^{-2} + 2\pi \int_\delta^1 \frac{dr}{r} = \pi + 2\pi \log \frac1\delta . $$
Với $x = te + v$ trong $T_\delta^e(0)$ và $|t| \ge \delta$ ta có $|x| \le (t^2 + \frac{\delta^2}{4})^{1/2} \le \frac{\sqrt5}{2} |t| \le 1$. Vậy $f(x) \ge \frac{2}{\sqrt5 \, |t|}$, vì số này nhỏ hơn $\frac1\delta$. Với mỗi $e$, trung bình trên ống cho
$$ K_\delta f(e) \ge 2 \int_\delta^{1/2} \frac{2}{\sqrt5 \, t} \, dt = \frac{4}{\sqrt5} \log \frac{1}{2\delta} \ge \frac{2}{\sqrt5} \log \frac1\delta , $$
vì $2\delta \le \delta^{1/2}$ khi $\delta \le \frac14$. Vậy $\lVert K_\delta f \rVert_{L^2(S^1)} \ge c \log \frac1\delta$ và $\lVert f \rVert_2 \le C (\log \frac1\delta)^{1/2}$. Thương ít nhất là $c (\log \frac1\delta)^{1/2}$.
:::

::: solution exr:hkk-dimension
Cho $B$ chứa một đoạn thẳng đơn vị theo mọi phương, và cho $0 < s < s_0$. Ta chứng minh $\mathcal{H}^s(B) > 0$. Khi đó $\dim_H B \ge s$, và ta được bổ đề. Cho $\varepsilon = \frac{s_0 - s}{3}$, và chọn $k_0$ với $2^{-k_0} < \delta_\varepsilon$.

*Các hình cầu.* Cho $U_1, U_2, \dots$ là các tập khác rỗng phủ $B$, với các đường kính $d_i \le 2^{-k_0 - 1}$, và cho $\eta > 0$. Nếu $d_i > 0$, thì $U_i$ nằm trong một hình cầu mở bán kính $r_i = 2d_i$. Nếu $d_i = 0$, ta lấy một bán kính $r_i \le 2^{-k_0}$ với $r_i^s \le 2^{-i} \eta$. Khi đó $\sum r_i^s \le 2^s \sum d_i^s + \eta$. Vậy chỉ cần tìm $c > 0$ sao cho $\sum r_i^s \ge c$ với mỗi phủ của $B$ bằng các hình cầu mở $B(x_i, r_i)$ với $r_i \le 2^{-k_0}$.

*Một thang đo.* Với $k > k_0$ cho $I_k$ là tập các $i$ với $2^{-k} < r_i \le 2^{-k+1}$. Cho $E_k$ là hợp của các hình cầu $B(x_i, r_i)$ và $E_k'$ là hợp của các hình cầu $B(x_i, 2r_i)$ với $i \in I_k$. Cho $\lambda_k = \frac{1}{2k^2}$, và cho $S_k$ là tập các $e \in S^{n-1}$ sao cho có một $a$ với
$$ |\{ t \in [0, 1] : a + te \in E_k \}| > \lambda_k . $$
Với $a$ cố định, vế trái nửa liên tục dưới theo $e$, theo bổ đề Fatou, vì $E_k$ mở. Vậy $S_k$ mở. Với mỗi $e$ tập $B$ chứa một đoạn thẳng đơn vị theo hướng này, và các $E_k$ phủ nó. Các phần của nó trong các $E_k$ có tổng độ dài ít nhất là $1$, trong khi $\sum_k \lambda_k \le \frac{\pi^2}{12} < 1$. Vậy mỗi $e$ thuộc một $S_k$ nào đó. Do đó có một $k$ với $\sigma(S_k) \ge \frac{c}{k^2}$, trong đó $c = \frac{6}{\pi^2} \sigma(S^{n-1})$. Ta cố định $k$ này.

*Cận.* Cho $\delta = 2^{-k}$, $e \in S_k$ và $a$ như trên. Nếu $a + te \in E_k$ và $|v| \le \frac\delta2$, thì $a + te + v \in E_k'$, vì $\frac\delta2 < r_i$ với $i \in I_k$. Vậy ống có tâm $a + \frac e2$ có ít nhất phần $\lambda_k$ của độ đo của nó trong $E_k'$, và $K_\delta 1_{E_k'}(e) \ge \lambda_k$. Giả thiết @eq:hkk-dimension cho
$$ |E_k'| \ge c_\varepsilon \, 2^{-k(n - s_0 + \varepsilon)} \, \Big( \frac{1}{2k^2} \Big)^M \Big( \frac{c}{k^2} \Big)^M \ge c' \, 2^{-k(n - s_0 + 2\varepsilon)} , $$
vì $2^{\varepsilon k} k^{-4M}$ có một cận dưới dương. Cho $m$ là số phần tử của $I_k$. Khi đó $|E_k'| \le C m 2^{-kn}$, nên $m \ge c \, 2^{k(s_0 - 2\varepsilon)}$. Ta được
$$ \sum_i r_i^s \ge m \, 2^{-ks} \ge c \, 2^{k(s_0 - 2\varepsilon - s)} = c \, 2^{k\varepsilon} \ge c . $$
Hằng số $c$ phụ thuộc vào $\varepsilon$, $n$ và $M$, nhưng không phụ thuộc vào phủ.
:::

::: solution exr:hkk-slices
Cho $f, g \in \mathcal{S}(\mathbb{R}^{n-1})$, $\varphi(t) = e^{-t^2/p}$ và $\psi(t) = e^{-t^2/p'}$. Với $\varepsilon > 0$ cho $F(x) = \varepsilon^{1/p} f(x') \varphi(\varepsilon x_n)$ và $G(x) = \varepsilon^{1/p'} g(x') \psi(\varepsilon x_n)$. Vì $\int \varphi^p \, dt = \int \psi^{p'} \, dt = \int e^{-t^2} \, dt = \sqrt\pi$, ta có $\lVert F \rVert_p \lVert G \rVert_{p'} = \sqrt\pi \, \lVert f \rVert_p \lVert g \rVert_{p'}$. Biến đổi của $F$ là $\varepsilon^{1/p - 1} \hat f(\xi') \hat\varphi(\frac{\xi_n}{\varepsilon})$. Theo định lý Plancherel và phép thế $\xi_n = \varepsilon\eta$
$$ \int T_m F \, \overline{G} \, dx = \int_{\mathbb{R}^{n-1}} \int_{\mathbb{R}} m(\xi', \varepsilon\eta) \, \hat f(\xi') \, \overline{\hat g(\xi')} \, \hat\varphi(\eta) \, \overline{\hat\psi(\eta)} \, d\eta \, d\xi' . $$
Vế trái không quá $\lVert m \rVert_{\mathcal{M}_p} \sqrt\pi \, \lVert f \rVert_p \lVert g \rVert_{p'}$. Khi $\varepsilon \to 0$ và với hầu khắp $\xi'$ thừa số $m(\xi', \varepsilon\eta)$ dần tới $m_0(\xi')$. Hàm $m$ bị chặn, nên định lý hội tụ bị trội áp dụng được. Giới hạn là
$$ \int m_0 \, \hat f \, \overline{\hat g} \, d\xi' \int \hat\varphi \, \overline{\hat\psi} \, d\eta = \sqrt\pi \int T_{m_0} f \, \overline{g} \, dx' , $$
vì $\int \hat\varphi \, \overline{\hat\psi} \, d\eta = \int \varphi\psi \, dt = \int e^{-t^2} \, dt$. Ta chia cho $\sqrt\pi$:
$$ \Big| \int T_{m_0} f \, \overline{g} \, dx' \Big| \le \lVert m \rVert_{\mathcal{M}_p} \lVert f \rVert_p \lVert g \rVert_{p'} \qquad (f, g \in \mathcal{S}(\mathbb{R}^{n-1})) . $$
Các hàm Schwartz xấp xỉ mỗi hàm trong $L^2 \cap L^p$ theo cả hai chuẩn, và cũng xấp xỉ mỗi hàm trong $L^2 \cap L^{p'}$. Vậy cận đúng với mọi $f \in L^2 \cap L^p$ và $g \in L^2 \cap L^{p'}$. Cùng với @lem:hip-converse điều này cho $\lVert T_{m_0} f \rVert_p \le \lVert m \rVert_{\mathcal{M}_p} \lVert f \rVert_p$.
:::

::: solution exr:hkk-tubes
1. Cho $U$ là hợp. Theo bất đẳng thức Cauchy-Schwarz và @eq:hkk-overlap
$$ (N\delta)^2 = \Big( \int_U \sum_j 1_{T_j} \, dx \Big)^2 \le |U| \sum_{j, k} |T_j \cap T_k| \le |U| \cdot C N \delta \log \frac1\delta . $$

2. Một ánh xạ tuyến tính nhân mọi diện tích với cùng một thừa số và biến các bản tịnh tiến thành các bản tịnh tiến. Vậy ta có thể lấy $T$ với các đỉnh $(-\frac12, 0)$, $(\frac12, 0)$ và $(0, 1)$. Cho $w = 2^{-k}$, và cho $u_j$ là vectơ từ trung điểm $(x_j, 0)$ của đáy của tam giác mỏng thứ $j$ đến đỉnh của nó. Vậy $u_j = (-x_j, 1)$ và $1 \le |u_j| \le \frac{\sqrt5}{2}$. Với $h = (1, 0)$ tam giác mỏng chứa hình bình hành gồm các điểm
$$ V_j - tu_j + sh , \qquad \tfrac12 \le t \le 1 , \quad |s| \le \tfrac w4 . $$
Cho $n_j$ là một vectơ đơn vị trực giao với $u_j$. Khi đó $n_j = \pm |u_j| h + \beta u_j$ với $|\beta| \le \frac12$. Vậy hình bình hành chứa các điểm $V_j - \frac34 u_j + \tau \frac{u_j}{|u_j|} + \rho n_j$ với $|\tau| \le \frac18$ và $|\rho| \le \frac w8$. Các điểm này tạo thành một hình chữ nhật có độ dài $\frac14$ và bề rộng $\frac w4$. Phép co giãn với hệ số $4$ biến nó thành một ống có bề rộng $\delta = w$.

Với $i \ne j$ sin của góc giữa $u_i$ và $u_j$ là $\frac{|x_i - x_j|}{|u_i| |u_j|} \ge \frac45 |i - j| w$. Vậy nếu cứ hai chỉ số lấy một, các hướng cách nhau ít nhất $\delta$. Phần thứ nhất với $N \ge \frac{1}{2\delta}$ ống cho thấy rằng hợp sau phép co giãn có diện tích ít nhất là $\frac{c}{\log(1/\delta)} = \frac{c}{k \log 2}$. Thừa số $16$ của phép co giãn và $|T| = \frac12$ chỉ làm thay đổi $c$.
:::

::: solution exr:hkk-partial-sums
Giả sử $S_N f$ hội tụ trong $L^p$ với mỗi $f$. Theo @thm:omap-banach-steinhaus có một hằng số $C$ với $\lVert S_N f \rVert_p \le C \lVert f \rVert_p$ với mọi $N$ và $f$. Ta chứng minh rằng khi đó hàm chỉ thị của hình tròn đơn vị là một nhân tử trên $L^p$, mâu thuẫn với @thm:hkk-fefferman.

Cho $f, g \in C_c^\infty(\mathbb{R}^2)$, và cho $N$ lớn đến mức cả hai hàm bằng $0$ ở ngoài hình vuông $[-\frac N2, \frac N2]^2$. Cho $F_N$ là hàm tuần hoàn bằng $f(Nx)$ trên $[-\frac12, \frac12]^2$, và cho $G_N$ được xác định tương tự với $g$. Các hệ số của chúng là $N^{-2} \hat f(\frac kN)$ và $N^{-2} \hat g(\frac kN)$. Các chuẩn là $\lVert F_N \rVert_p = N^{-2/p} \lVert f \rVert_p$ và $\lVert G_N \rVert_{p'} = N^{-2/p'} \lVert g \rVert_{p'}$. Vậy
$$ \Big| N^{-4} \sum_{|k| \le N} \hat f \big( \tfrac kN \big) \, \overline{\hat g \big( \tfrac kN \big)} \Big| = \Big| \int_{\mathbb{T}^2} S_N F_N \, \overline{G_N} \, dx \Big| \le C N^{-2} \lVert f \rVert_p \lVert g \rVert_{p'} . $$
Ta nhân với $N^2$. Khi đó vế trái là một tổng Riemann, và khi $N \to \infty$ nó dần tới tích phân của $\hat f \, \overline{\hat g}$ trên hình tròn đơn vị. Nếu $T$ là toán tử có ký hiệu là hàm chỉ thị của hình tròn, thì tích phân này là $\int Tf \, \overline{g} \, dx$. Vậy
$$ \Big| \int Tf \, \overline{g} \, dx \Big| \le C \lVert f \rVert_p \lVert g \rVert_{p'} \qquad (f, g \in C_c^\infty(\mathbb{R}^2)) . $$
Như ở cuối lời giải của @exr:hkk-slices, tính trù mật và @lem:hip-converse cho $\lVert Tf \rVert_p \le C \lVert f \rVert_p$. Với $p' = \infty$ ta xấp xỉ một hàm đơn giản $g$ theo chuẩn của $L^2$ bằng các hàm trơn có cùng cận cho $|g|$.
:::

::: solution exr:hkk-box
*Toán tử thác triển.* Cho $\frac{2n}{n-1} < s < \infty$. Theo @eq:hrs-restriction-conjecture $\lVert Eg \rVert_s \le C \lVert g \rVert_\infty$ với mọi hàm Borel bị chặn $g$ trên mặt cầu.

*Các sóng.* Cho $\delta > 0$ nhỏ, và cho $e_1, \dots, e_N$ là một tập tối đại các hướng cách nhau ít nhất $5\delta$. Khi đó $N \ge c \, \delta^{-(n-1)}$. Các chỏm $S_j = \{\xi \in S^{n-1} : |\xi - e_j| \le 2\delta\}$ rời nhau. Với các điểm $y_j \in \mathbb{R}^n$ cho $g_j(\xi) = e^{-2\pi i y_j \cdot \xi} 1_{S_j}(\xi)$. Khi đó $Eg_j(x) = E1_{S_j}(x - y_j)$. Theo @eq:hrs-knapp, với $2\delta$ thay cho $\delta$, ta có $|Eg_j| \ge c \, \delta^{n-1}$ trên
$$ P_j = \Big\{ y_j + \tau e_j + x' : |\tau| \le \frac{1}{24\delta^2} , \ x' \perp e_j , \ |x'| \le \frac{1}{24\delta} \Big\} . $$
Cho $r_1, \dots, r_N$ là các hàm Rademacher trong @thm:hlp-khinchin. Với mỗi $t$ hàm $g = \sum_j r_j(t) g_j$ thỏa mãn $|g| \le 1$. Vậy $\int |\sum_j r_j(t) Eg_j|^s \, dx \le C$. Ta lấy tích phân theo $t$, đổi thứ tự và dùng bất đẳng thức Khinchin:
$$ c \, \delta^{(n-1)s} \int \Big( \sum_j 1_{P_j} \Big)^{s/2} dx \le \int \Big( \sum_j |Eg_j|^2 \Big)^{s/2} dx \le C . $$
Phép co giãn với hệ số $12\delta^2$ biến $P_j$ thành một ống $T_j$ có độ dài $1$ và bề rộng $\delta$ theo hướng $e_j$. Tâm $12\delta^2 y_j$ của nó là tùy ý. Tích phân theo $x$ bằng $(12\delta^2)^{-n}$ lần tích phân mới. Đây là @eq:hkk-square-tubes.

*Tập đã cho.* Cho $B$ bị chặn và có một đoạn thẳng đơn vị theo mọi phương. Với $T_j$ ta lấy ống quanh đoạn thẳng theo hướng $e_j$. Nó nằm trong $\frac\delta2$-lân cận đóng $B_\delta$. Tổng các độ đo $|T_j|$ ít nhất là $c$. Bất đẳng thức Hölder với số mũ $\frac s2 > 1$ cho
$$ c \le \int_{B_\delta} \sum_j 1_{T_j} \, dx \le |B_\delta|^{1 - 2/s} \, \big( C \, \delta^{2n - (n-1)s} \big)^{2/s} . $$
Vậy $|B_\delta| \ge c \, \delta^\kappa$ với $\kappa = \frac{2((n-1)s - 2n)}{s - 2}$. Nếu có $N_\delta(B)$ hình lập phương của lưới cạnh $\delta$ gặp $B$, thì các hình cầu bán kính $(\sqrt n + 1)\delta$ quanh tâm của chúng phủ $B_\delta$. Vậy $N_\delta(B) \ge c \, \delta^{-n} |B_\delta| \ge c \, \delta^{\kappa - n}$, và số chiều đếm hộp dưới ít nhất là $n - \kappa$. Khi $s \to \frac{2n}{n-1}$ ta có $\kappa \to 0$. Số chiều đếm hộp trên không quá $n$. Vậy cả hai đều là $n$.
:::

::: solution exr:hkk-wolff
Trong lời giải này $c$ và $C$ phụ thuộc vào $c_0$ và $\theta_0$. Cho $E = \bigcup T_j$, và cho $A = \sum |T_j|$. Khi đó $A \ge c$, và $N \le C\delta^{-2}$ vì các hướng tách nhau.

*Hai ống.* Nếu $x$ và $x + h$ thuộc $T_j \cap T_k$, thì các thành phần của $h$ trực giao với $e_j$ và với $e_k$ không quá $\delta$. Vậy $|h| \sin\theta_{jk} \le C\delta$, và
$$ |T_j \cap T_k| \le \frac{C\delta^3}{\delta + \theta_{jk}} . $$

*Một cán.* Bất đẳng thức Cauchy-Schwarz cho $A^2 \le |E| \sum_{j,k} |T_j \cap T_k|$. Theo giả thiết, các cặp với $\theta_{jk} \ge \theta_0$ có tổng ít nhất là $\frac{A^2}{2|E|}$. Vậy có một ống, gọi là *cán* $T_0$, mà tổng theo chỉ số kia ít nhất là $\frac{A^2}{2N|E|} \ge \frac{c \, \delta^2}{|E|}$. Mỗi số hạng không quá $C\delta^3$. Vậy ít nhất $m = \frac{c}{\delta |E|}$ ống gặp cán theo một góc ít nhất là $\theta_0$. Các ống này là các *sợi cước*.

*Các mặt phẳng.* Cho $e_0$ là hướng của cán và $\ell$ là trục của nó. Cho $P_1, \dots, P_L$ là các mặt phẳng qua $\ell$ sao cho mỗi mặt phẳng qua $\ell$ tạo với một trong số chúng một góc không quá $\delta$. Ta lấy chúng với $L \le \frac C\delta$ và với các góc giữa chúng ít nhất là $\frac\delta2$. Một sợi cước theo hướng $e$ chứa một điểm cách một điểm $p \in \ell$ không quá $\frac\delta2$. Vậy nó nằm cách mặt phẳng $p + \operatorname{span}(e_0, e)$ không quá $C\delta$, và cách một $P_i$ nào đó không quá $C\delta$. Ta gán nó cho $i$ này. Cho $m_i$ là số sợi cước của $P_i$, nên $\sum m_i \ge m$.

*Ở xa cán.* Cho $\rho = c \, \theta_0$, và cho $T_j'$ là phần của một sợi cước $T_j$ cách $\ell$ ít nhất $\rho$. Phần của $T_j$ cách $\ell$ không quá $\rho$ có độ dài không quá $\frac{C(\rho + \delta)}{\sin\theta_0}$. Vậy với $c$ nhỏ và $\delta$ nhỏ ta có $|T_j'| \ge \frac12 |T_j|$. Với một điểm cách $\ell$ ít nhất $\rho$, có nhiều nhất $C$ mặt phẳng $P_i$ cách nó không quá $C\delta$. Cho $E_i$ là hợp của các $T_j'$ ứng với các sợi cước $T_j$ của $P_i$. Vậy mỗi điểm thuộc nhiều nhất $C$ tập $E_i$, và $|E| \ge c \sum_i |E_i|$.

*Một mặt phẳng.* Các hướng của các sợi cước của $P_i$ cách một đường tròn lớn không quá $C\delta$, và khoảng cách giữa chúng ít nhất là $\delta$. Vậy với $j$ cố định, nhiều nhất $C$ hướng trong số đó có $\theta_{jk} \in [r\delta, (r+1)\delta)$, với mỗi số nguyên $r \ge 0$. Như trong @eq:hkk-overlap, tổng của $|T_j \cap T_k|$ trên các sợi cước $k$ của $P_i$ không quá $C\delta^2 \log \frac1\delta$. Bất đẳng thức Cauchy-Schwarz cho
$$ (c \, m_i \delta^2)^2 \le |E_i| \cdot C m_i \delta^2 \log \frac1\delta , \qquad |E_i| \ge \frac{c \, m_i \delta^2}{\log \frac1\delta} . $$

*Kết thúc.* Ta cộng các cận này:
$$ |E| \ge \frac{c \, m \, \delta^2}{\log \frac1\delta} \ge \frac{c \, \delta}{|E| \log \frac1\delta} . $$
Vậy $|E|^2 \ge \frac{c \, \delta}{\log(1/\delta)}$. Với $\delta$ không nhỏ, chỉ cần dùng $|E| \ge |T_1|$ là đủ.

Định lý đầy đủ của [@wolff1995] không cần giả thiết nào về các góc, và nó đúng trong $\mathbb{R}^n$ và với các tập $E$ chỉ chứa một phần của mỗi ống. Chứng minh của nó xử lý các góc nhỏ bằng một phép đổi thang đo. Ta không chứng minh điều này ở đây. Kết quả cho số chiều $\frac{n+2}{2}$, và $\frac52 = 3 - \frac12$ với $n = 3$.
:::

::: solution exr:hkk-finite-fields
Cho $V$ là không gian mọi đa thức $n$ biến trên $F$ có bậc không quá $q - 1$. Các đơn thức $x_1^{i_1} \cdots x_n^{i_n}$ với $i_1 + \dots + i_n \le q - 1$ là một cơ sở, nên $\dim V = \binom{q + n - 1}{n}$.

Giả sử $|K| < \dim V$. Các điều kiện $P(x) = 0$ với $x \in K$ là $|K|$ phương trình tuyến tính cho các hệ số của $P$. Vậy có một $P \in V$, $P \ne 0$, triệt tiêu trên $K$. Cho $d$ là bậc của nó. Vì $K$ khác rỗng, $1 \le d \le q - 1$. Cho $P_d$ là tổng các số hạng bậc $d$, nên $P_d \ne 0$.

Cho $b \ne 0$, và cho $a$ như trong giả thiết. Đa thức $t \mapsto P(a + tb)$ có bậc không quá $d < q$, và nó bằng $0$ tại cả $q$ phần tử $t \in F$. Vậy mọi hệ số của nó bằng $0$. Hệ số của $t^d$ là $P_d(b)$. Do đó $P_d(b) = 0$ với mọi $b \ne 0$, và $P_d(0) = 0$ vì $d \ge 1$.

Nhưng một đa thức $Q \ne 0$ có bậc theo mỗi biến nhỏ hơn $q$ không thể triệt tiêu trên cả $F^n$. Với $n = 1$ nó có ít hơn $q$ nghiệm. Với $n > 1$ ta viết $Q = \sum_i Q_i(x_1, \dots, x_{n-1}) x_n^i$. Có một $Q_i$ khác $0$, và theo quy nạp nó khác $0$ tại một điểm $(x_1, \dots, x_{n-1})$ nào đó. Khi đó $Q$ là một đa thức khác không theo $x_n$ với ít hơn $q$ nghiệm. Điều này mâu thuẫn với $P_d = 0$ trên $F^n$.

Vậy $|K| \ge \binom{q+n-1}{n} = \frac{q(q+1) \cdots (q + n - 1)}{n!} \ge \frac{q^n}{n!}$.
:::

::: solution exr:hkk-search
Hàm `Search` của `examples/N13/kakeya` có bước đầu tiên $0.02$ và chia đôi bước chừng nào nó còn ít nhất bằng dung sai $0.001$, nên bước cuối cùng là $0.00125$. Diện tích giảm từ $0.280 \, |T|$ xuống $0.250 \, |T|$, tức là $\frac{2}{k+2}$ với $k = 6$. Khi đó các tỉ số vào khoảng $0.862$, $0.870$, $0.823$, $0.810$, $0.705$ và $0.710$. Các tỉ số của @exr:hkk-best-ratio là $\frac78$, $\frac67$, $\frac56$, $\frac45$, $\frac34$ và $\frac23$. Hai bộ tỉ số không cách xa nhau, và ở gần điểm này diện tích thay đổi ít.

Phép tìm kiếm dừng ở đó, nhưng $\frac{2}{k+2}$ không phải là diện tích nhỏ nhất. Nó là giá trị nhỏ nhất của cận, mà cận thì đếm các tai như thể chúng rời nhau. Với $k = 3$ và các tỉ số $\frac23$, $\frac78$, $\frac23$ diện tích là $\frac{1553}{3888} |T| = 0.3994 \, |T|$, nhỏ hơn $\frac25 |T|$. Với $k = 4$ và $\frac45$, $\frac23$, $\frac{9}{10}$, $\frac23$ nó là $\frac{3731}{11250} |T| = 0.3316 \, |T|$, nhỏ hơn $\frac13 |T|$. Với $k = 6$ và $0.856$, $0.760$, $0.945$, $0.660$, $0.894$, $0.681$ nó vào khoảng $0.248 \, |T|$. Với các tỉ số này cận lớn hơn $\frac{2}{k+2}$, nhưng các phần chung của các tai có diện tích lớn hơn độ chênh này.
:::

::: solution exr:hkk-lean
Thương $\frac{\log k}{k}$ dần tới $0$. Với $k \ge 1$ ta có $0 \le 1 - \frac{\log k}{k}$ và $\big( 1 - \frac{\log k}{k} \big)^k \le e^{-\log k} = \frac1k$. Vậy số hạng thứ nhất nằm giữa $0$ và $\frac{1}{k^2}$.

```lean
import Mathlib.Analysis.Complex.Exponential
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Analysis.SpecificLimits.Basic

open Filter Topology Real

/-- For `α = 1 - log k / k`, the bound `α ^ (2k) + 2(1 - α)` of the tree tends to 0. -/
theorem tree_bound_tendsto : Tendsto
    (fun k : ℕ => (1 - log k / k) ^ (2 * k) + 2 * (1 - (1 - log k / k))) atTop (𝓝 0) := by
  have h1 : Tendsto (fun k : ℕ => log k / k) atTop (𝓝 0) :=
    isLittleO_log_id_atTop.tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop
  have h2 : Tendsto (fun k : ℕ => (1 / (k : ℝ)) ^ 2) atTop (𝓝 0) := by
    simpa using (tendsto_one_div_atTop_nhds_zero_nat (𝕜 := ℝ)).pow 2
  have h3 : Tendsto (fun k : ℕ => (1 - log k / k) ^ (2 * k)) atTop (𝓝 0) := by
    refine squeeze_zero' (Eventually.of_forall fun k => ?_) ?_ h2
    · rw [pow_mul]
      positivity
    · filter_upwards [eventually_ge_atTop 1] with k hk
      have hk' : (0 : ℝ) < k := by exact_mod_cast hk
      have hle : log k ≤ k := (log_le_sub_one_of_pos hk').trans (by linarith)
      have hq : (0 : ℝ) ≤ 1 - log k / k := by
        rw [sub_nonneg, div_le_one hk']
        exact hle
      have he : (1 - log k / k) ^ k ≤ 1 / k := by
        calc (1 - log k / k) ^ k ≤ exp (-log k) := one_sub_div_pow_le_exp_neg hle
          _ = 1 / k := by rw [exp_neg, exp_log hk', one_div]
      calc (1 - log k / k) ^ (2 * k) = ((1 - log k / k) ^ k) ^ 2 := by rw [mul_comm, pow_mul]
        _ ≤ (1 / (k : ℝ)) ^ 2 := pow_le_pow_left₀ (pow_nonneg hq k) he 2
  simpa using h3.add (h1.const_mul 2)
```

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
