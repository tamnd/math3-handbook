---
title: "Lời giải"
source: content/C7-combinatorial-optimization/10-lp-rounding/solutions.md
source_hash: "297588bc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lpro-opening
1. Khu phố b gần các địa điểm 1 và 3, và $\frac23 + \frac13 = 1$. Khu phố g gần 6 và 7, và $\frac12 + \frac12 = 1$. Địa điểm 4 nhận $\frac13 + \frac23 = 1$ từ c và d, và địa điểm 7 nhận $\frac12 + \frac12 = 1$ từ e và g.
2. Các khu phố a, b, c, d cần hai trạm thật, chẳng hạn ở các địa điểm 1 và 2, vì không địa điểm nào gần cả bốn. Các khu phố e, f, g cần $\frac32$ trong bài toán quy hoạch và cần hai trạm thật.
3. Bây giờ a chỉ có địa điểm 2, b chỉ có địa điểm 3, và c chỉ có địa điểm 4. Vậy $x_2 = x_3 = x_4 = 1$, và giá trị là $3 + \frac32 = \frac92$.
4. Chi phí đó ít nhất là 10 và nhiều nhất là 12.
:::

::: answer chk:lpro-half-integral
1. Đỉnh giữa nhận 1 và hai đầu nhận 0. Giá trị là 1, và nó tối ưu vì riêng một cạnh đã cần tổng 1. Tập $S$ chỉ có đỉnh giữa.
2. $L = 4$. Nghiệm có 0 ở tâm và 1 ở các lá có giá trị này, và nó là một phủ. Các cạnh có thể trả 1, 1 và 2, và điều này được phép ở tâm vì $4 \le 5$. Vậy không nghiệm nào rẻ hơn.
3. $L = 2$, với 1 ở hai đỉnh có trọng số 1 và 0 ở đỉnh thứ ba. Nghiệm này tối ưu: nếu đỉnh thứ ba có giá trị $t \le 1$, thì mỗi đỉnh rẻ cần ít nhất $1 - t$, và giá trị ít nhất là $2(1 - t) + 5t \ge 2$. Tập $S$ có hai đỉnh rẻ, và nó là một phủ tốt nhất.
:::

::: answer chk:lpro-set-cover
1. Các phần tử là các cạnh, và tập của một đỉnh gồm các cạnh tại đỉnh này. Ta có $f = 2$, và $k$ là bậc lớn nhất. Với bậc 3, thuật toán tham lam có tỉ số $H_3 = \frac{11}{6}$, tốt hơn 2.
2. Bây giờ tập lớn tốn $\frac{59}{5} = 11.8 < 12$ cho mỗi phần tử. Thuật toán tham lam lấy nó, và như thế là tối ưu.
3. Tỉ số là $H_2 = \frac32$. Với các chi phí bằng nhau, hãy lấy một cặp ghép lớn nhất trong đồ thị của các tập có hai phần tử, rồi lấy thêm một tập cho mỗi phần tử chưa được phủ. Đây là một phủ cạnh nhỏ nhất.
:::

::: answer chk:lpro-random
1. Nếu $x$ đúng, thì trọng số là $2 + 1 = 3$. Giá trị tối ưu là 3, vì $x$ và $\neg x$ không bao giờ cùng đúng. Đồng xu cân đối đạt $1 + \frac12 + \frac34 = \frac94$. Trong bài toán quy hoạch, hai mệnh đề tuyển đầu cho nhiều nhất $2 y_1 + (1 - y_1) \le 2$, nên $L = 3$.
2. Số kỳ vọng các mệnh đề tuyển đúng là $7 \cdot \frac78 > 6$. Vậy có những giá trị chân lý thỏa mãn nhiều hơn 6 mệnh đề tuyển, tức là cả bảy.
3. Tỉ số là $1 - \frac14 = \frac34$, kể cả khi so sánh với tổng của mọi trọng số.
:::

::: answer chk:lpro-primal-dual
1. Con đường cd trả 2, và c được trả đủ. Con đường ad trả 3, và a và d được trả đủ. Các con đường ab và bc đã có người gác. Phủ $\{a, c, d\}$ có chi phí 10, và giá trị đối ngẫu là 5. Bước cuối đi ngược lại từ d và bỏ d. Phần còn lại $\{a, c\}$ có chi phí 5 và là tối ưu.
2. Các cạnh trả 1, 1 và 2, và mỗi lá được trả đủ. Tâm chỉ mới nhận 4 trong số 5. Phủ gồm các lá có chi phí 4, và đây là giá trị đối ngẫu. Vậy phủ này tối ưu, và tỉ số của lần chạy này là 1.
3. Phương pháp lấy một trong hai cạnh. Khi đó cạnh kia có cả hai đầu mút trong thành phần. Nó không nằm trong $\delta(U)$ nào về sau, và nó không bao giờ được lấy.
:::

::: answer chk:lpro-steiner
1. Các thị trấn A, B, D, G hoạt động. Con đường DG có độ dài 4 được trả đủ ở thời điểm 2, và D và G dừng lại. Con đường AB được trả đủ ở thời điểm $\frac52$. Chi phí là $4 + 5 = 9$, và giá trị đối ngẫu là $2 + 2 + \frac52 + \frac52 = 9$. Vậy rừng này tối ưu.
2. Đó là các tập $\{A\}$ và $\{G\}$, mỗi tập bị một con đường vượt qua, và các tập $\{C\}$ và $\{F\}$, mỗi tập bị hai con đường vượt qua.
3. Mọi sự kiện đều ở thời điểm 0. Thuật toán trả về một rừng Steiner có chi phí 0 và $y = 0$. Cả hai đều tối ưu.
:::

::: answer chk:lpro-facility
1. Các địa điểm 3 và 2 mở. Việc mở tốn 6 và các đường đi tốn $1 + 3 + 5 + 2 + 5 + 4 = 20$. Chi phí 26 chính là giá trị đối ngẫu, nên phương án này tối ưu.
2. Không hai địa điểm mở nào có người trả tiền chung, và mỗi địa điểm được trả đủ mà vẫn đóng thì xung đột với một địa điểm mở. Thứ tự không đóng vai trò gì: tập $O$ nào có hai tính chất này cũng tốt.
3. Đường vòng từ cửa hàng 5 đến địa điểm 3, đến cửa hàng 1 rồi đến địa điểm 1 có độ dài 9, và $100 > 9$. Vậy @eq:lpro-detour sai, và bài toán không phải là mêtric.
:::

::: answer chk:lpro-corner
1. Việc 2 vào máy 1 và việc 4 vào máy 2. Các tải là $4 + 2 + 6 = 12$ và 5. Thời gian hoàn thành lại là 12.
2. Nhiều nhất 3 việc bị chia, nên ít nhất 97 việc là việc nguyên.
3. $T^* = 5$, vì với $T < 5$ không có cặp nào có $p_{ij} \le T$.
4. Cặp ghép giao cho một máy thêm một việc. Không có quy tắc này, việc đó có thể cần nhiều hơn $T$ giờ trên máy này.
:::

::: answer chk:lpro-computing
1. Định lý nói về tập $F'$ được giữ. Về tập $F$ gồm mọi cạnh đã mua, nó không nói gì.
2. Giá trị tối ưu ít nhất là 300 và nhiều nhất là 540.
3. Bài toán cây Steiner là một trường hợp riêng của bài toán rừng Steiner. Một thuật toán cho rừng có một tỉ số nào đó thì cũng có tỉ số này cho cây.
:::

## Bài tập

::: solution exr:lpro-complete
Giá trị là $\frac n2$. Vectơ có $\frac12$ ở mọi chỗ là chấp nhận được và có giá trị này. Với cận dưới, hãy cộng các bất đẳng thức của tất cả $\frac{n(n-1)}{2}$ cạnh. Mỗi đỉnh nằm trên $n - 1$ cạnh, nên $(n - 1) \sum_v x_v \ge \frac{n(n-1)}{2}$.

Nếu một tập thiếu hai đỉnh, thì cạnh giữa hai đỉnh đó không được phủ. Vậy một phủ có ít nhất $n - 1$ đỉnh, và mỗi tập có $n - 1$ đỉnh là một phủ. Thương là $\operatorname{opt} / L = 2 - \frac2n$. Một chứng minh cho thấy $w(S) \le \rho L$ với mọi đồ thị thì cần $\rho \ge 2 - \frac2n$ với mỗi $n$, do đó $\rho \ge 2$.
:::

::: solution exr:lpro-five-sets
Lúc đầu, các chi phí cho mỗi phần tử mới là $1$, $1$, $\frac34$, $\frac32$ và $1$. Thuật toán tham lam lấy $\{1,2,4,5\}$, và các phần tử này có giá $\frac34$. Còn lại các phần tử 3 và 6. Bây giờ các chi phí là 3, 3, $\frac32$ và 1 với các tập $\{1,2,3\}$, $\{4,5,6\}$, $\{3,6\}$ và $\{6\}$. Thuật toán tham lam lấy $\{6\}$, với giá 1 cho phần tử 6. Với phần tử 3, nó trả 3. Chi phí là $3 + 1 + 3 = 7$.

Các tập $\{1,2,3\}$ và $\{4,5,6\}$ có tổng chi phí 6. Để chứng minh, hãy lấy $y = (1, 0, 2, 1, 1, 1)$. Năm tập nhận $1 + 0 + 2 = 3$, $1 + 1 + 1 = 3$, $1 + 0 + 1 + 1 = 3$, $2 + 1 = 3$ và $1$. Vậy $y$ là một nghiệm đối ngẫu chấp nhận được có giá trị 6, và không phủ nào rẻ hơn.
:::

::: solution exr:lpro-three-literals
1. Mỗi mệnh đề tuyển đúng với xác suất $\frac78$. Vậy trọng số kỳ vọng là $\frac78$ của tổng trọng số, và tỉ số là $\frac78$ theo giá trị kỳ vọng.
2. Giả sử $m < 8$. Số kỳ vọng các mệnh đề tuyển sai là $\frac m8 < 1$. Vậy có những giá trị chân lý không làm mệnh đề tuyển nào sai. Để có ví dụ, hãy lấy ba biến và tất cả tám mệnh đề tuyển chứa mỗi biến một lần, có hoặc không có $\neg$. Mỗi cách chọn các giá trị chân lý làm đúng một trong các mệnh đề tuyển này sai.
:::

::: solution exr:lpro-steiner-cheaper
Mỗi lá cần cạnh duy nhất của nó, nên hình sao là cây Steiner rẻ nhất, với chi phí $n$. Một cây khung của các lá trong bao đóng mêtric có $n - 1$ cạnh, mỗi cạnh có chi phí 2. Nó có chi phí $2n - 2$, gấp $2 - \frac2n$ lần. Với $n = 2$, hai chi phí bằng nhau. Với $n \ge 3$, tâm giúp tiết kiệm tiền, dù không ai cần được nối với nó.
:::

::: solution exr:lpro-set-round
Gọi $e$ là một phần tử. Nó nằm trong nhiều nhất $f$ tập, và các số $x_i$ của những tập này có tổng ít nhất là 1. Vậy một trong các số đó ít nhất là $\frac1f$, và tập tương ứng được chọn. Các tập được chọn là một phủ. Với mỗi tập được chọn, $1 \le f x_i$, và $c_i \ge 0$. Vậy chi phí nhiều nhất là $\sum_i c_i f x_i = f \sum_i c_i x_i = f L$.

Phần đầu đúng với mỗi $x$ chấp nhận được. Chỉ đẳng thức cuối cùng cần $x$ tối ưu.

Để có ví dụ, hãy lấy một phần tử và $f$ tập đều chứa nó, mỗi tập có chi phí 1. Giá trị là $L = 1$, và $x_i = \frac1f$ với mọi $i$ là một nghiệm tối ưu. Phép làm tròn lấy tất cả $f$ tập.
:::

::: solution exr:lpro-set-coins
1. Các đồng xu độc lập. Với $1 - t \le e^{-t}$, xác suất để không tập nào chứa $e$ được chọn là
$$ \prod_{i \, : \, e \in S_i} (1 - x_i) \le \exp \Bigl( - \sum_{i \, : \, e \in S_i} x_i \Bigr) \le \frac1e . $$
2. Kết quả là một phủ, nhờ bước cuối. Trong một vòng, chi phí kỳ vọng là $\sum_i c_i x_i = L$. Vậy $t$ vòng tốn nhiều nhất $t L$ theo giá trị kỳ vọng. Sau $t$ vòng độc lập, xác suất để một phần tử không được phủ nhiều nhất là $e^{-t} \le \frac1n$.

Gọi $e$ là một phần tử, và $c(e)$ là chi phí của một tập rẻ nhất chứa nó. Khi đó $c(e) \le \sum_{i : e \in S_i} c(e) x_i \le \sum_{i : e \in S_i} c_i x_i \le L$. Vậy bước cuối tốn nhiều nhất $\sum_e \frac1n c(e) \le n \cdot \frac1n \cdot L = L$ theo giá trị kỳ vọng. Cộng lại, chi phí này nhiều nhất là $(\lceil \ln n \rceil + 1) L$.
:::

::: solution exr:lpro-minimal-cover
1. Sau mỗi bước, tập này là một phủ. Gọi $v$ là một đỉnh được giữ lại. Khi ta xem $v$, phần còn lại không phải là một phủ. Vậy có một cạnh $uv$ mà $u$ không nằm trong tập. Về sau tập này chỉ nhỏ đi. Vậy lúc kết thúc, $u$ vẫn không nằm trong $C'$, và cạnh $uv$ cần $v$. Do đó không thể bỏ đỉnh nào khỏi $C'$. Các trọng số ít nhất là 0, nên $w(C') \le w(C) \le 2 \sum_e y_e$.
2. Lấy $K_n$ với các trọng số 1. Mỗi phủ có ít nhất $n - 1$ đỉnh, nên $w(C') \ge n - 1$. Với mỗi $y$ chấp nhận được, tổng trên mọi đỉnh cho $2 \sum_e y_e = \sum_v \sum_{e \in \delta(v)} y_e \le n$. Vậy $w(C') \ge \bigl( 2 - \frac2n \bigr) \sum_e y_e$. Nếu một hệ số $\rho$ đúng cho mọi đồ thị, thì $\rho \ge 2 - \frac2n$ với mọi $n$, và $\rho \ge 2$.
:::

::: solution exr:lpro-double-tree
Gọi $T$ là một cây Steiner rẻ nhất cho $R$. Một phép tìm kiếm theo chiều sâu trong $T$ đi dọc theo mỗi cạnh một lần đi và một lần về. Đó là một hành trình khép kín có chi phí $2c(T)$ và thăm mọi đỉnh của $T$. Với mỗi đỉnh của $R$, đánh dấu lần thăm đầu tiên của nó. Có $k$ dấu, và chúng cắt hành trình khép kín thành $k$ phần. Phần đắt nhất tốn ít nhất $\frac{2 c(T)}{k}$. Hãy bỏ phần này. $k - 1$ phần còn lại nối lần lượt các đỉnh của $R$ với nhau, và chúng tốn nhiều nhất $\bigl( 2 - \frac2k \bigr) c(T)$.

Mỗi phần là một hành trình giữa hai đỉnh của $R$, nên chi phí của nó ít nhất bằng chi phí của cạnh giữa hai đỉnh này trong bao đóng mêtric. Vậy bao đóng mêtric có một đường đi qua mọi đỉnh của $R$ với chi phí không quá số này. Đường đi này là một cây khung của $R$, và một cây khung rẻ nhất không đắt hơn. Nếu ta thay các cạnh của nó bằng các đường đi ngắn nhất, thì ta được một tập cạnh liên thông chứa $R$. Chi phí không tăng, vì một cạnh của $G$ xuất hiện trong hai đường đi chỉ được trả một lần.
:::

::: solution exr:lpro-tight-forest
Lúc đầu, $k$ đỉnh bắt buộc hoạt động, và tâm không hoạt động. Một cạnh của chu trình được trả đủ ở thời điểm $m$, từ cả hai phía. Một cạnh đến tâm nhận tiền từ một phía và sẽ được trả đủ ở thời điểm $m + 1$. Vậy ở thời điểm $m$, mọi cạnh của chu trình được trả đủ, và thuật toán lấy $k - 1$ cạnh trong số đó, tất cả cùng một lúc. Khi đó mọi đỉnh bắt buộc được nối với nhau. Các cạnh này tạo thành một đường đi qua mọi đỉnh bắt buộc, và bước cuối không bỏ gì. Chi phí là $2m(k - 1)$. Mỗi hào trong $k$ hào có bề rộng $m$, nên giá trị đối ngẫu là $km$. Thương đúng bằng $2 - \frac2k$.

*Giá trị tối ưu.* Hình sao của tâm có chi phí $k(m + 1)$. Gọi $T$ là một cây Steiner bất kỳ. Nếu $T$ không chứa tâm, thì nó có ít nhất $k - 1$ cạnh của chu trình và có chi phí ít nhất là $2m(k - 1)$. Ta có $2m(k-1) - k(m+1) = m(k - 2) - k \ge 3(k - 2) - k = 2k - 6 \ge 0$. Nếu $T$ chứa tâm, thì nó có $k + 1$ đỉnh và $k$ cạnh, và mỗi cạnh có chi phí ít nhất là $m + 1$, vì $2m \ge m + 1$. Vậy giá trị tối ưu là $k(m + 1)$.

Chi phí của thuật toán chia cho giá trị tối ưu là $\frac{2m(k-1)}{k(m+1)} = \bigl( 2 - \frac2k \bigr) \frac{m}{m+1}$. Với $m$ lớn, số này gần $2 - \frac2k$ đến mức ta muốn. Vậy với thuật toán này, không thể làm cho tỉ số trong @thm:lpro-steiner-forest nhỏ hơn, dù so sánh với giá trị đối ngẫu hay so sánh với giá trị tối ưu.
:::

::: solution exr:lpro-nonmetric
Cho một thể hiện của bài toán phủ tập hợp. Mỗi tập $S_i$ trở thành một địa điểm có chi phí mở $c_i$, và mỗi phần tử trở thành một khách hàng. Đặt $d_{ij} = 0$ nếu $j \in S_i$, và $d_{ij} = M$ nếu không, với $M = 1 + \sum_i c_i$. Một phủ $I$ là một tập địa điểm mở có chi phí $c(I)$, vì mỗi khách hàng có khoảng cách 0. Theo chiều ngược lại, một phương án mà trong đó có khách hàng có khoảng cách $M$ thì tốn ít nhất $M$, nhiều hơn phương án mở mọi địa điểm. Vậy một phương án có chi phí dưới $M$ là một phủ có cùng chi phí. Hai bài toán có cùng giá trị tối ưu.

Giả sử một thuật toán cho bài toán đặt cơ sở phục vụ có tỉ số $\rho(n)$ với $n$ khách hàng. Chạy nó trên thể hiện mới. Nếu phương án có chi phí ít nhất là $M$, hãy lấy mọi địa điểm thay cho nó, và như thế rẻ hơn. Ta được một phủ có chi phí nhiều nhất bằng $\rho(n)$ lần giá trị tối ưu. Mọi bước đều là đa thức. Nếu P $\neq$ NP, thì bài toán phủ tập hợp không có thuật toán đa thức nào có tỉ số $(1 - \varepsilon) \ln n$ [@dinursteurer2014]. Vậy bài toán đặt cơ sở phục vụ không có mêtric cũng không có thuật toán nào như vậy.
:::

::: solution exr:lpro-dicut
Bài toán quy hoạch là
$$ \max \sum_a w_a z_a \quad \text{với điều kiện} \quad z_a \le x_u , \ z_a \le 1 - x_v \ \text{ với mỗi cung } a = (u, v), \qquad 0 \le x_v \le 1 , \ z_a \ge 0 . $$
Một tập $U$ cho một điểm chấp nhận được: $x_v = 1$ với $v \in U$ và $x_v = 0$ với các đỉnh khác, và $z_a = 1$ đúng với các cung từ $U$ đến $V \setminus U$. Vậy giá trị $L$ là một cận trên của giá trị tối ưu.

Gọi $a = (u, v)$. Vì $u \ne v$, hai đồng xu độc lập. Cung này được tính nếu $u \in U$ và $v \notin U$, và điều đó có xác suất
$$ \Bigl( \frac14 + \frac{x_u}{2} \Bigr) \Bigl( 1 - \frac14 - \frac{x_v}{2} \Bigr) = \Bigl( \frac14 + \frac{x_u}{2} \Bigr) \Bigl( \frac14 + \frac{1 - x_v}{2} \Bigr) \ge \Bigl( \frac14 + \frac{z_a}{2} \Bigr)^2 . $$
Ta có $\bigl( \frac14 + \frac{z_a}{2} \bigr)^2 - \frac{z_a}{2} = \bigl( \frac14 - \frac{z_a}{2} \bigr)^2 \ge 0$. Vậy xác suất ít nhất là $\frac{z_a}{2}$. Tổng trên mọi cung với các trọng số của chúng cho ít nhất $\frac12 L$.
:::

::: solution exr:lpro-deletion
Các thành phần $\{s\}$ và $\{t\}$ hoạt động. $q$ cạnh rẻ chỉ nhận tiền từ $s$, và chúng được trả đủ ở thời điểm 1. Thuật toán mua lần lượt từng cạnh, và thành phần của $s$ vẫn hoạt động. Cạnh $st$ nhận tiền từ cả hai phía và được trả đủ ở thời điểm $\frac32$. Vậy thuật toán mua mọi cạnh với tổng chi phí $q + 3$, và nó chỉ giữ $st$ với chi phí 3. Giá trị đối ngẫu là $2 \cdot \frac32 = 3$. Không có bước cuối, thương là $\frac{q + 3}{3}$, và nó không bị chặn.

Trong chứng minh của @lem:lpro-degrees, câu “Theo bước 4, cạnh $e$ nằm trên đường đi trong $F$ giữa $s_i$ và $t_i$ với một $i$ nào đó” sai khi thay $F'$ bằng $F$. Trước thời điểm 1, các lá ở các cạnh rẻ là các thành phần không hoạt động có bậc 1 trong đồ thị $H$ của $F$. Các thành phần hoạt động có các bậc $q + 1$ và 1.
:::

::: solution exr:lpro-bad-family
*Thuật toán tham lam.* Giả sử đúng các phần tử $1, \dots, j$ vẫn còn mới. Tập $\{i\}$ với $i \le j$ tốn $\frac1i \ge \frac1j$ cho phần tử mới của nó, và chỉ $\{j\}$ đạt $\frac1j$. Tập lớn tốn $\frac{1 + \varepsilon}{j} > \frac1j$. Vậy thuật toán tham lam lấy $\{j\}$. Quá trình này bắt đầu với $j = k$ và đi xuống đến $j = 1$. Phủ tham lam có chi phí $H_k$.

*Giá trị tối ưu và bài toán quy hoạch.* Riêng tập lớn đã là một phủ, với chi phí $1 + \varepsilon$, nên $L \le \operatorname{opt} \le 1 + \varepsilon$. Với chiều ngược lại, hãy lấy nghiệm đối ngẫu $y_i = \frac1k$ với $i \ge 2$ và $y_1 = \frac1k + \varepsilon$. Với $i \ge 2$, tập $\{i\}$ nhận $\frac1k \le \frac1i$. Tập $\{1\}$ nhận $\frac1k + \varepsilon \le 1$, theo điều kiện về $\varepsilon$. Tập lớn nhận $1 + \varepsilon$. Vậy $y$ chấp nhận được với giá trị $1 + \varepsilon$, và $L = \operatorname{opt} = 1 + \varepsilon$.

Thương là $H_k / (1 + \varepsilon)$. Giả sử $\rho < H_k$. Với một $\varepsilon$ nhỏ, thương lớn hơn $\rho$, nên $\rho$ không đúng cho $k$ này.
:::

::: solution exr:lpro-routing
1. Viết $X = X_1 + \dots + X_r$ với $\Pr(X_l = 1) = p_l$. Đặt $t = \ln(1 + \delta) > 0$. Theo tính độc lập và $1 + u \le e^u$,
$$ \mathbb{E} \bigl[ e^{tX} \bigr] = \prod_{l=1}^{r} \bigl( 1 + p_l (e^t - 1) \bigr) \le e^{\delta \sum_l p_l} \le e^{\delta \mu} . $$
Nếu $X \ge (1 + \delta) \mu$, thì $e^{tX} \ge e^{t (1 + \delta) \mu}$. Vậy xác suất của điều này nhiều nhất là
$$ e^{-t (1 + \delta) \mu} \, \mathbb{E} \bigl[ e^{tX} \bigr] \le e^{- \mu ( (1 + \delta) \ln (1 + \delta) - \delta )} . $$
Còn phải chứng minh $h(\delta) = (1 + \delta) \ln (1 + \delta) - \delta - \frac{\delta^2}{3} \ge 0$ với $0 \le \delta \le 1$. Ta có $h(0) = 0$ và $h'(\delta) = \ln (1 + \delta) - \frac{2 \delta}{3}$. Hàm $h'$ lõm với $h'(0) = 0$ và $h'(1) = \ln 2 - \frac23 > 0$. Vậy $h' \ge 0$ trên $[0, 1]$, và $h$ không giảm.
2. Bài toán quy hoạch có một số $x_P \ge 0$ cho mỗi đường đi $P$ trong mỗi danh sách. Nó yêu cầu tìm $W$ nhỏ nhất sao cho $\sum_P x_P = 1$ với danh sách của mỗi cuộc gọi, và sao cho với mỗi cung $a$, tổng của mọi $x_P$ có $a \in P$ nhiều nhất là $W$. Một cách chọn các đường đi có nhiều nhất $K$ đường đi trên mỗi cung là một nghiệm với $W = K$, nên giá trị $W$ là một cận dưới của giá trị tối ưu.

Với mỗi cuộc gọi, chọn một đường đi trong danh sách của nó, đường đi $P$ với xác suất $x_P$, độc lập giữa các cuộc gọi khác nhau. Gọi $a$ là một cung. Số $X$ các đường đi được chọn qua $a$ là một tổng của các biến độc lập có các giá trị 0 và 1, mỗi cuộc gọi một biến, và $\mathbb{E}[X] = \sum_{P \ni a} x_P \le W$. Đặt $\delta = \sqrt{6 \ln m / W}$. Khi đó $0 < \delta \le 1$, vì $m \ge 2$ và $W \ge 6 \ln m$. Phần 1 với $\mu = W$ nói rằng $X \ge W + \delta W$ có xác suất nhiều nhất là $e^{-\delta^2 W / 3} = e^{-2 \ln m} = m^{-2}$. Ở đây $\delta W = \sqrt{6 W \ln m}$. Có $m$ cung. Vậy xác suất để điều này xảy ra trên một cung nào đó nhiều nhất là $m \cdot m^{-2} = \frac1m$.
:::

::: solution exr:lpro-k-center
1. Gọi $r^*$ là giá trị nhỏ nhất có thể của khoảng cách lớn nhất. Gọi $r$ là khoảng cách lớn nhất từ một điểm đến các tâm của thuật toán, và $p$ là một điểm có khoảng cách này. Khi một tâm mới được chọn, nó là điểm xa nhất, và khoảng cách từ nó đến các tâm trước đó ít nhất bằng khoảng cách từ $p$ đến các tâm ấy, tức là ít nhất $r$. Vậy $k$ tâm và $p$ là $k + 1$ điểm có khoảng cách đôi một ít nhất là $r$. Trong một nghiệm tốt nhất, hai trong các điểm này có cùng tâm gần nhất. Theo bất đẳng thức tam giác, khoảng cách giữa chúng nhiều nhất là $2r^*$. Do đó $r \le 2r^*$. Khối lượng tính toán là đa thức.
2. Cho một đồ thị không có khuyên với tập đỉnh $V$ và tập cạnh $E$, và một số $k$ với $1 \le k \le \lvert V \rvert$. Việc quyết định xem đồ thị có một phủ đỉnh với nhiều nhất $k$ đỉnh hay không là NP-đầy đủ. Các điểm là $V \cup E$. Hai đỉnh khác nhau có khoảng cách 1. Một đỉnh và một cạnh có khoảng cách 1 nếu đỉnh này là một đầu mút của cạnh. Mọi cặp điểm khác nhau còn lại có khoảng cách 2. Bất đẳng thức tam giác đúng, vì $2 \le 1 + 1$.

Gọi $C$ là một phủ có nhiều nhất $k$ đỉnh. Thêm các đỉnh cho đến khi nó có $k$ đỉnh. Với các tâm này, mỗi điểm có khoảng cách nhiều nhất là 1. Theo chiều ngược lại, cho $k$ tâm sao cho mỗi điểm có khoảng cách nhiều nhất là 1. Thay mỗi tâm là một cạnh bằng một trong các đầu mút của nó. Gọi $e$ là một cạnh của đồ thị. Hoặc $e$ là một tâm, và bây giờ một trong các đầu mút của $e$ được chọn. Hoặc $e$ có một tâm ở khoảng cách 1, và tâm này là một đầu mút của $e$. Vậy ta có một phủ với nhiều nhất $k$ đỉnh.

Mọi khoảng cách là 0, 1 hoặc 2. Một thuật toán có tỉ số $\rho < 2$ trả về một nghiệm có khoảng cách lớn nhất dưới 2, do đó nhiều nhất là 1, khi và chỉ khi có một nghiệm như vậy. Vậy nó sẽ quyết định bài toán phủ đỉnh trong thời gian đa thức.
:::

::: solution exr:lpro-facility-coins
1. Ta có thể giả sử $z_i = \max_j x_{ij}$. Một số nhỏ hơn thì không được phép, và nếu ta giảm $z_i$ xuống số lớn nhất này, thì chi phí không tăng. Khi đó $z_i \le 1$. Các địa điểm có $z_i = 0$ không được dùng, và ta xóa chúng. Với một địa điểm $i$, gọi $0 < a_1 < \dots < a_s = z_i$ là các số dương khác nhau trong các $x_{ij}$. Thay $i$ bằng $s$ bản sao ở cùng một điểm với chi phí mở $f_i$, và với các phần $a_1, a_2 - a_1, \dots, a_s - a_{s-1}$. Một khách hàng có $x_{ij} = a_l$ dùng toàn bộ $l$ bản sao đầu tiên và hoàn toàn không dùng các bản sao còn lại. Tổng của các phần là $z_i$, và $C_j$ giữ nguyên. Vậy giá trị $L$ không đổi. Nếu mỗi bản sao của $i$ nhận các số $\beta_{ij}$, thì nghiệm đối ngẫu vẫn chấp nhận được, với giá trị $L$. Vậy cả hai nghiệm đều tối ưu cho thể hiện mới. Một phương án cho thể hiện mới cho một phương án không đắt hơn cho thể hiện cũ.

Nếu $x_{ij} > 0$, thì điều kiện bù (@prop:pldy-slackness) cho $\alpha_j - \beta_{ij} = d_{ij}$, và $\beta_{ij} \ge 0$. Vậy $d_{ij} \le \alpha_j$.

2. Nếu $j$ là một khách hàng đại diện, thì mọi khách hàng còn ở lại có các tập không giao với $N(j)$. Vậy các tập $N(j)$ của những khách hàng đại diện rời nhau. Ta có $\sum_{i \in N(j)} x_{ij} = 1$, nên “đúng một địa điểm, $i$ với xác suất $x_{ij}$” là có thể. Một địa điểm $i \in N(j)$ mở với xác suất $x_{ij} = z_i$, và mọi địa điểm khác cũng mở với xác suất $z_i$. Chi phí mở kỳ vọng là $\sum_i f_i z_i$.
3. Chia $N(k)$ thành các nhóm: các tập khác rỗng $N(k) \cap N(j)$ với các khách hàng đại diện $j$, và từng địa điểm riêng lẻ nằm ngoài mọi tập này. Trong một nhóm có nhiều nhất một địa điểm mở. Nhóm $c$ có một địa điểm mở với xác suất $p_c = \sum_{i \in c} x_{ik}$, vì $x_{ik} = z_i$ trong $N(k)$. Các nhóm độc lập, và $\sum_c p_c = 1$. Vậy xác suất để không địa điểm nào của $N(k)$ mở là $q = \prod_c (1 - p_c) \le e^{-1}$.

Giả sử biến cố này có xác suất dương. Khi đó $k$ không phải là khách hàng đại diện. Nó bị xóa vì một khách hàng đại diện $j$ có $N(j) \cap N(k) \ne \emptyset$, và $\alpha_j + C_j \le \alpha_k + C_k$, vì $j$ được chọn trước. Gọi $i$ là địa điểm mở của $N(j)$. Trong biến cố của ta, $i$ nằm trong $N(j) \setminus N(k)$. Gọi $D$ là giá trị kỳ vọng của $d_{ij}$ dưới điều kiện này, tức là trung bình của $d_{ij}$ trên $N(j) \setminus N(k)$ với các trọng số $x_{ij}$. Với mỗi $i' \in N(j) \cap N(k)$,
$$ d_{ik} \le d_{i'k} + d_{i'j} + d_{ij} \le \alpha_k + d_{i'j} + d_{ij} . $$
Nếu $D \le C_j$, hãy lấy một $i'$ như vậy bất kỳ. Khi đó $d_{i'j} \le \alpha_j$, và giá trị kỳ vọng của $d_{ik}$ nhiều nhất là $\alpha_k + \alpha_j + C_j$. Nếu $D > C_j$, thì trung bình của $d_{i'j}$ trên $N(j) \cap N(k)$ nhỏ hơn $C_j$, vì trung bình trên toàn bộ $N(j)$ là $C_j$. Vậy có một $i'$ với $d_{i'j} \le C_j$. Với $d_{ij} \le \alpha_j$, ta lại được nhiều nhất $\alpha_k + C_j + \alpha_j$. Trong cả hai trường hợp, số này nhiều nhất là $2 \alpha_k + C_k$.

4. Gọi $\bar d_c$ là trung bình của $d_{ik}$ trên nhóm $c$ với các trọng số $x_{ik}$. Khi đó $\sum_c p_c \bar d_c = C_k$. Đánh số các nhóm sao cho $\bar d_1 \le \bar d_2 \le \dots$. Nếu có một địa điểm của $N(k)$ mở, hãy cho $k$ đi đến địa điểm mở trong nhóm đầu tiên có địa điểm mở. Nhóm $c$ là nhóm đầu tiên này với xác suất $a_c = p_c \prod_{b < c} (1 - p_b)$, và khi đó khoảng cách kỳ vọng là $\bar d_c$, vì các nhóm độc lập. Ta có $\sum_c a_c = 1 - q$. Ta khẳng định rằng
$$ \sum_c a_c \bar d_c \le (1 - q) C_k . $$
Các số $\frac{a_c}{1 - q}$ và các số $p_c$ đều có tổng 1. Thương $\frac{a_c}{(1 - q) p_c}$ không tăng theo $c$. Vậy có một chỉ số $s$ sao cho $\frac{a_c}{1 - q} \ge p_c$ với $c \le s$ và $\frac{a_c}{1 - q} \le p_c$ với $c > s$. Do đó mỗi số hạng của $\sum_c \bigl( \frac{a_c}{1 - q} - p_c \bigr) (\bar d_c - \bar d_s)$ nhiều nhất là 0, và tổng này là $\frac{1}{1 - q} \sum_c a_c \bar d_c - C_k$. Điều này chứng minh khẳng định.

Nếu không địa điểm nào của $N(k)$ mở, thì phần 3 cho một khoảng cách kỳ vọng nhiều nhất là $2 \alpha_k + C_k$. Gộp lại, khoảng cách kỳ vọng của $k$ nhiều nhất là
$$ (1 - q) C_k + q (2 \alpha_k + C_k) = C_k + 2 q \alpha_k \le C_k + \frac2e \alpha_k . $$
Cộng các chi phí mở và mọi khách hàng. Chi phí kỳ vọng nhiều nhất là $\sum_i f_i z_i + \sum_k C_k + \frac2e \sum_k \alpha_k = \bigl( 1 + \frac2e \bigr) L$, vì cả hai bài toán quy hoạch có giá trị $L$. Số này khoảng $1.736 L$.
:::

::: solution exr:lpro-mean-ratios
Hàm `MeasureSets` trong `examples/C7/approx/instances.go` làm việc này, với 30 họ cho mỗi $n$. Phương thức `Prune` đi qua các tập được chọn, các tập đắt nhất trước, và bỏ mỗi tập không cần thiết.

| $n$ | Tham lam | Làm tròn | Tham lam, rồi bỏ bớt | Làm tròn, rồi bỏ bớt |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 1.065 | 1.000 | 1.010 | 1.000 |
| 10 | 1.100 | 1.029 | 1.048 | 1.008 |
| 20 | 1.160 | 1.682 | 1.093 | 1.057 |

Trước khi bỏ bớt, làm tròn là phương pháp kém hơn với $n = 20$. Sau khi bỏ bớt, nó là phương pháp tốt hơn với cả ba kích thước. Phép làm tròn lấy quá nhiều tập, nhưng các tập mà nó lấy là những tập tốt. Các số của bạn phụ thuộc vào các họ ngẫu nhiên, nhưng chúng sẽ cho thấy cùng một hình ảnh.
:::

::: solution exr:lpro-lean-cover
Đếm theo hai cách các cặp gồm một đỉnh trong $S$ và một cạnh tại đỉnh đó. Với $S = C$, mỗi cạnh được đếm nhiều nhất hai lần. Với $S = D$, nó được đếm ít nhất một lần.

```lean
import Mathlib

open Finset in
/-- Weighted vertex cover: vertices that are paid completely cost at most twice as much as any cover. -/
theorem weight_le_two_mul_cover {V : Type*} [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (w : V → ℝ) (y : Sym2 V → ℝ) (hy : ∀ e, 0 ≤ y e)
    (hw : ∀ v, ∑ e ∈ G.incidenceFinset v, y e ≤ w v) (C D : Finset V)
    (hC : ∀ v ∈ C, ∑ e ∈ G.incidenceFinset v, y e = w v) (hD : G.IsVertexCover (D : Set V)) :
    ∑ v ∈ C, w v ≤ 2 * ∑ v ∈ D, w v := by
  have count (S : Finset V) : ∑ v ∈ S, ∑ e ∈ G.incidenceFinset v, y e
      = ∑ e ∈ G.edgeFinset, (#{v ∈ S | v ∈ e} : ℝ) * y e := by
    rw [sum_comm' (t' := G.edgeFinset) (s' := fun e => {v ∈ S | v ∈ e})]
    · simp
    · intro v e
      simp [SimpleGraph.mem_incidenceFinset, SimpleGraph.incidenceSet]
      tauto
  have two (e : Sym2 V) : #{v ∈ C | v ∈ e} ≤ 2 := by
    induction e with
    | _ a b =>
      calc #{v ∈ C | v ∈ s(a, b)} ≤ #{a, b} := card_le_card fun v hv => by simpa using (mem_filter.mp hv).2
        _ ≤ 2 := card_le_two
  have one (e : Sym2 V) (he : e ∈ G.edgeFinset) : 1 ≤ #{v ∈ D | v ∈ e} := by
    induction e with
    | _ a b =>
      rw [Nat.one_le_iff_ne_zero, ← Nat.pos_iff_ne_zero, card_pos]
      rcases hD (by simpa using he : G.Adj a b) with h | h
      · exact ⟨a, by simpa using h⟩
      · exact ⟨b, by simpa using h⟩
  calc ∑ v ∈ C, w v = ∑ e ∈ G.edgeFinset, (#{v ∈ C | v ∈ e} : ℝ) * y e := by
        rw [← count, sum_congr rfl hC]
    _ ≤ ∑ e ∈ G.edgeFinset, 2 * ((#{v ∈ D | v ∈ e} : ℝ) * y e) := by
        refine sum_le_sum fun e he => ?_
        have h₁ : (#{v ∈ C | v ∈ e} : ℝ) ≤ 2 := by exact_mod_cast two e
        have h₂ : (1 : ℝ) ≤ #{v ∈ D | v ∈ e} := by exact_mod_cast one e he
        nlinarith [mul_le_mul_of_nonneg_right h₁ (hy e), mul_le_mul_of_nonneg_right h₂ (hy e)]
    _ = 2 * ∑ v ∈ D, ∑ e ∈ G.incidenceFinset v, y e := by rw [count, mul_sum]
    _ ≤ 2 * ∑ v ∈ D, w v := by gcongr with v; exact hw v
```
:::
