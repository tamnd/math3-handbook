---
title: "Lời giải"
source: content/P5-information-theory/09-channel-coding/solutions.md
source_hash: "64c6d30b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ccth-opening
1. Sai số là $3 \cdot 0.2^2 \cdot 0.8 + 0.2^3 = 0.104$.
2. Chỉ khi cả $n$ bản sao đều bị mất, với xác suất $\alpha^n$. Với $\alpha = 0.1$ và $n = 3$, xác suất này là 0.001. Khi đó bên nhận phải đoán, nên sai số là 0.0005. Kênh đối xứng có sai số 0.028. Một sự mất mà bên nhận nhìn thấy gây hại ít hơn một lần lật.
3. Cả hai bản sao đều sai với xác suất 0.01. Hai đầu ra khác nhau với xác suất $2 \cdot 0.1 \cdot 0.9 = 0.18$, và khi đó một nửa số lần đoán là sai. Tổng là $0.01 + 0.09 = 0.1$.
:::

::: answer chk:ccth-joint
1. Mọi từ đều điển hình, và cặp từ cần $p(x^n, y^n) > 0$. Vậy các cặp điển hình đồng thời chính là các cặp có $x^n = y^n$, với mỗi $\varepsilon$. Ở đây $I(X; Y) = 1$, và cặp thật luôn thuộc tập này. Phần 3 cho một xác suất nằm giữa $2^{-n (1 + 3 \varepsilon)}$ và $2^{-n (1 - 3 \varepsilon)}$. Xác suất chính xác là $2^{-n}$.
2. Ở đây $I(X; Y) = 0$. Cận trên là $2^{3 n \varepsilon} \ge 1$ và không nói gì. Thực ra hai cặp từ có cùng phân phối, nên chúng có cùng xác suất.
3. Lấy @ex:ccth-joint-bsc và $x^n = y^n$. Mỗi từ, xét riêng, đều điển hình. Nhưng $t = 0$, và số thứ ba là $0.1 \cdot \log 9 = 0.317 > 0.01$.
4. Trong @eq:ccth-pointwise. Với một cặp có $p(x^n, y^n) = 0$ và $p(x^n) q(y^n) > 0$, bất đẳng thức bên phải sai. Các cặp như vậy có thể đóng góp vào xác suất đối với các từ độc lập, và không có gì chặn chúng.
:::

::: answer chk:ccth-coding
1. Trong biến cố thứ hai: $Y^n$ phụ thuộc vào $X^n(m)$ và nhiễu, và phải độc lập với $X^n(m')$. Chỉ có các cặp từ xuất hiện. Cận hợp không đòi hỏi gì hơn.
2. Phép này giữ lại $\lceil \frac72 \rceil = 4$ thông điệp, và bảo đảm sai số lớn nhất không vượt quá 0.1.
3. Mọi tốc độ $R < 0.3$. Chứng minh chỉ dùng việc có thể đặt $R'$ vào giữa $R$ và $I(p, W)$.
4. “Có”. Nếu bộ giải mã chọn một trong các thông điệp khớp, thì đôi khi bộ giải mã đúng, trong khi câu trả lời 0 luôn sai. Đối với sai số trung bình, việc này chỉ có thể có lợi. Chứng minh không cần đến việc đó.
:::

::: answer chk:ccth-one-shot
1. Mật độ bằng $\log k$ với xác suất một, và $t = \log \frac{k - 1}2$. Vậy cận là $\frac{k - 1}{2k}$, gần $\frac12$ khi $k$ lớn. Sai số tốt nhất là 0. Trung bình trên các bảng ngẫu nhiên ở đây là kém vì các chữ cái lặp lại.
2. Nếu bit đến nơi thì $i(X; Y) = \log \frac{1 - \alpha}{(1 - \alpha)/2} = 1$. Nếu bit bị mất thì $i(X; Y) = \log \frac\alpha\alpha = 0$. Vậy $V = \alpha (1 - \alpha)$.
3. Phần này bảo đảm một mã với ít nhất $0.02 \cdot 13^n$ thông điệp và sai số trung bình không vượt quá 0.01. Mã chỉ dùng các chữ cái được chọn theo cách cứ hai chữ cái lấy một chữ cái thì có $13^n$ từ và không có sai số.
4. Ta có $\frac{0.214}{0.5} = 0.43$, tức là 43 phần trăm, nếu ta tin vào cận trong bảng.
:::

::: answer chk:ccth-exponent
1. Các đầu ra 0 và 1, mỗi đầu ra cho $(\frac12 \sqrt{1/2})^2 = \frac18$, còn ký hiệu của sự mất đóng góp $\frac12$. Vậy $E_0(1) = - \log \frac34 = 0.415$.
2. Ở bước lấy trung bình trên các mã. Hàm $u \mapsto u^\rho$ chỉ lõm khi $\rho \le 1$.
3. Lấy thêm chữ số cho bảng, ta được $E_r(0.25) = 0.08196$. Ta cần $n \cdot 0.08196 \ge \log 10^6 = 19.93$, nên $n = 244$ là đủ.
4. Mọi hàng của $W$ bằng nhau, nên tổng bên trong là $W(y \mid x)^{1/(1 + \rho)}$ và $E_0(\rho, p) = - \log 1 = 0$. Cận là $(M - 1)^\rho \ge 1$ và không nói gì.
:::

::: answer chk:ccth-linear
1. Hàng thứ nhất phải khác 0, và điều đó có xác suất $\frac78$. Hàng thứ hai phải khác 0 và khác hàng thứ nhất, và điều đó có xác suất $\frac68$. Tích là $\frac{21}{32} = 0.656$.
2. Hai từ mã $c \ne c'$ khác nhau ở đúng những chỗ mà $c + c'$ có số một. Tổng này là một từ mã và khác 0. Ngược lại, với mỗi từ mã $c \ne 0$, số các số một của $c$ bằng khoảng cách từ $c$ đến từ mã 0.
3. Ở hai chỗ. Phép tịnh tiến theo $v_n$ không thay đổi sai số nào vì các lần lật không phụ thuộc vào đầu vào. Và biến cố từ các lần lật là một đại diện có cùng xác suất với mỗi thông điệp.
:::

::: answer chk:ccth-polar
1. Ở đây $a = (u_1 + u_2, u_3 + u_4)$ và $b = (u_2, u_4)$. Vậy $T_2(u) = (u_1 + u_2 + u_3 + u_4, \; u_3 + u_4, \; u_2 + u_4, \; u_4)$, theo modulo 2.
2. Chỉ với $z = 0$ và $z = 1$. Một số nằm giữa 0 và 1 di chuyển ở mỗi bước, lên hoặc xuống. Vậy các số chỉ có thể dừng lại ở hai đầu.
3. Bit $u_2$ chỉ có xác suất $z^2$ đối với một bên nhận biết $u_1$. Khi không có $u_1$, đầu ra $x_1$ không nói gì về $u_2$, và $u_2 = x_2$ bị mất với xác suất $z$.
4. Một lần giảm đến trước: $(10 - 1) \cdot 4 = 36$. Lần giảm đến sau cùng: $10 \cdot 4 - 1 = 39$.
:::

::: answer chk:ccth-separation
1. Entropy là $H = 1.75$ bit. Một kênh nhị phân đối xứng có $C \le 1$, nên một lần dùng là chưa đủ. Ba lần dùng cho mỗi chữ cái mang $3 (1 - h(p))$ bit, theo @exr:ccth-kappa. Số này lớn hơn 1.75 khi $h(p) < 0.4167$, tức là khi $p < 0.0842$ hoặc $p > 0.9158$.
2. Cận là $0.4 - \frac1n$. Với $n = 5$, cận bằng 0.2, và cận dần tới 0.4.
3. Các từ của nguồn không có xác suất như nhau. Một mã với sai số trung bình nhỏ có thể có một vài thông điệp xấu, và nguồn có thể dùng những thông điệp này thường xuyên hơn các thông điệp khác.
4. Với $k = 2$, cả hai lần dùng phải thành công. Vậy trung bình có $2 (1 - 0.81) = 0.38$ bit bị mất. Khi không dùng mã, có $2 \cdot 0.1 = 0.2$ bit bị mất.
:::

## Bài tập

::: solution exr:ccth-small-table
Các phân phối biên là $p(0) = \frac34$, $p(1) = \frac14$ và $q(0) = q(1) = \frac12$. Các entropy là $H(X) = 0.811$, $H(Y) = 1$ và $H(X, Y) = 1.5$.

1. Mỗi từ $y^2$ có $\frac12 \log \frac1{q(y^2)} = 1$, nên điều kiện thứ hai luôn được thỏa mãn. Với $x^2$ không có số 1, có một số 1 và có hai số 1, số thứ nhất là 0.415, 1.208 và 2. Các khoảng cách đến 0.811 là 0.396, 0.396 và 1.189, nên $x^2 = 11$ bị loại. Đối với cặp từ, gọi $s$ là số vị trí có $(0, 0)$. Một vị trí như vậy thêm 1 bit, và mỗi vị trí có thể khác thêm 2 bit. Vậy số thứ ba là 1, 1.5 hoặc 2 với $s = 2, 1, 0$, và chỉ $s = 1$ là được phép. Tập này có bốn cặp: $(00, 01)$, $(00, 10)$, $(01, 01)$ và $(10, 10)$.
2. Mỗi cặp trong bốn cặp có xác suất $\frac12 \cdot \frac14 = \frac18$, tổng cộng là $\frac12$. Đối với các từ độc lập, mỗi cặp trong hai cặp đầu có xác suất $\frac9{16} \cdot \frac14$ và mỗi cặp trong hai cặp cuối có xác suất $\frac3{16} \cdot \frac14$. Tổng là $\frac{24}{64} = 0.375$.
3. Ở đây phần 1 không nói gì, vì $\frac{0.471 + 0 + 0.25}{2 \cdot 0.16} = 2.25$ lớn hơn 1. Phần 2 cho phép $2^{2 \cdot 1.9} = 13.9$ cặp, và có 4 cặp. Ở đây $I(X; Y) = 0.311$, và phần 3 cho các cận $\frac12 \cdot 2^{-2 \cdot 1.511} = 0.062$ và $2^{2 \cdot 0.889} = 3.43$. Số 0.375 nằm giữa hai cận này. Với một từ ngắn như vậy, cận trên không nói gì.
:::

::: solution exr:ccth-table-size
1. Bảng có $2^{30}$ hàng, mỗi hàng 60 bit. Tổng cộng là $6.44 \cdot 10^{10}$ bit, tức là 8.05 gigabyte. Bộ giải mã đọc trong 1.07 giây.
2. Bảng có $2^{64}$ hàng, mỗi hàng 16 byte, nên có $2.95 \cdot 10^{20}$ byte, tức là 295 tỉ gigabyte. Bộ giải mã đọc trong $1.84 \cdot 10^{10}$ giây, tức là 585 năm.
3. Ma trận cần $64 \cdot 128 = 8192$ bit, tức là 1024 byte.
:::

::: solution exr:ccth-polar-four
1. Một bước cho $2 \cdot 0.3 - 0.09 = 0.51$ và 0.09. Bước thứ hai cho $1.02 - 0.2601 = 0.7599$, rồi 0.2601, rồi $0.18 - 0.0081 = 0.1719$, và 0.0081. Tổng là 1.2, nên trung bình là 0.3.
2. Các vị trí tốt nhất là 3 và 4, và $u_1 = u_2 = 0$. Theo @eq:ccth-polar-halves, $a = (0, u_3 + u_4)$ và $b = (0, u_4)$. Vậy từ mã là $(u_3 + u_4, u_3 + u_4, u_4, u_4)$. Bên nhận cần một trong hai bit đầu và một trong hai bit cuối. Điều này có xác suất $(1 - 0.09)^2 = 0.8281$, nên sai số là 0.1719. Cận là $0.1719 + 0.0081 = 0.18$.
:::

::: solution exr:ccth-bsc-rate
1. Ta có $C = 1 - h(0.2) = 0.278$. Vậy $\frac15$ và $\frac14$ đạt được, còn $\frac3{10}$ thì không.
2. Tốc độ là $\frac13$. Sai số trung bình ít nhất là $1 - 3 \cdot 0.27807 - \frac1{1000} = 0.1648$.
3. Kênh mới là kênh đối xứng với nhiễu 0.104, và dung lượng của kênh này là $1 - h(0.104) = 0.518$. Một lần dùng kênh cũ mang một phần ba số đó, tức là 0.173. Vậy các mã cho kênh mới đạt mỗi tốc độ nhỏ hơn 0.173 và không đạt tốc độ nào lớn hơn. Kênh cũ cho phép đến 0.278. Quyết định theo đa số không giữ lại kết quả bỏ phiếu là 3 phiếu chống 0 hay 2 phiếu chống 1, và thông tin này bị mất.
:::

::: solution exr:ccth-nearest-word
1. Từ được gửi có khoảng cách $t$ đến đầu ra. Các từ khác, có $M - 1$ từ, độc lập với đầu ra và độc lập với nhau. Bộ giải mã chỉ có thể đúng nếu không có từ nào trong số đó gần hơn. Nếu có đúng $s$ từ trong số đó cũng có khoảng cách $t$ thì bộ giải mã đúng với xác suất $\frac1{s + 1}$. Vậy xác suất cần tìm là
$$ \sum_{s=0}^{M-1} \binom{M-1}s a^s b^{M-1-s} \frac1{s + 1} = \frac1{Ma} \sum_{s=0}^{M-1} \binom M{s + 1} a^{s+1} b^{M-1-s} = \frac{(a + b)^M - b^M}{Ma} , $$
vì $\frac1{s + 1} \binom{M-1}s = \frac1M \binom M{s+1}$. Bước cuối cùng là định lý nhị thức, bỏ đi số hạng $b^M$.

2. Với $M = 2$, xác suất này là $\frac{(a + b)^2 - b^2}{2a} = b + \frac a2$. Với $t = 0, 1, 2, 3$, ta có $a = \frac18, \frac38, \frac38, \frac18$ và $b = \frac78, \frac12, \frac18, 0$, nên các xác suất là $\frac{15}{16}, \frac{11}{16}, \frac5{16}, \frac1{16}$. Nhiễu có các trọng số 0.729, 0.243, 0.027 và 0.001. Trung bình là 0.859, và sai số là 0.141.

3. Chọn $\beta$ với $p < \beta < \frac12$ và $h(\beta) < 1 - R$. Nếu $t \le \beta n$ thì một sai số cần một từ sai có khoảng cách không vượt quá $t$. Theo @cor:aepr-ball, một từ ngẫu nhiên có tính chất này với xác suất không vượt quá $2^{-n} \, 2^{n h(\beta)}$. Có $M - 1 \le 2^{nR}$ từ sai, nên sai số không vượt quá $2^{-n (1 - R - h(\beta))}$. Cận này dần tới 0. Xác suất để $t > \beta n$ dần tới 0 theo @thm:hoeffding. Vậy trung bình của sai số trên các mã dần tới 0, và với mỗi $n$ có một mã không tệ hơn trung bình.
:::

::: solution exr:ccth-feinstein
1. Với $y$ trong $B_x$, ta có $q(y) = W(y \mid x) \, 2^{-i(x; y)} < W(y \mid x) \, \frac{2^{-\gamma}}M$. Cộng bất đẳng thức này trên $B_x$. Tổng của $W(y \mid x)$ không vượt quá 1.
2. Giả sử quy trình dừng lại khi có $k < M$ từ. Gọi $D$ là hợp của $D_1, \ldots, D_k$. Với mỗi đầu vào $x$, tập $B_x$ sau khi bỏ đi $D$ có xác suất nhỏ hơn $1 - \varepsilon$ theo $W_x$. Lấy trung bình theo $x$ với phân phối $p$. Vậy
$$ \mathbb{P}(Y \in B_X) < 1 - \varepsilon + \mathbb{P}(Y \in D) . $$
Mỗi $D_j$ là tập con của $B_{x_j}$. Theo phần 1, $\mathbb{P}(Y \in D) = q(D) \le \frac kM 2^{-\gamma} < 2^{-\gamma}$. Vậy $\mathbb{P}(Y \in B_X) < 1 - \varepsilon + 2^{-\gamma} = 1 - \mathbb{P}(i(X; Y) \le \log M + \gamma)$. Nhưng $Y \in B_X$ có nghĩa là $i(X; Y) > \log M + \gamma$, nên hai vế bằng nhau. Đây là một mâu thuẫn.

   Bộ giải mã trả lời $m$ với $y$ trong $D_m$, và trả lời 0 nếu $y$ không thuộc tập nào trong các tập này. Thông điệp $m$ có sai số không vượt quá $\varepsilon$ theo cách chọn $x_m$.
3. Cận vẫn là cùng một số, nhưng bây giờ cận này đúng với mỗi thông điệp. Với mã hóa ngẫu nhiên, ta đã phải bỏ đi một nửa số từ và nhân đôi cận. Với nhiễu 0.11, $n = 1000$ và $\log M = 390$, cách chọn $\gamma = 13$ cho $\varepsilon = 0.00088$. Vậy có thể đạt tốc độ 0.390 với sai số lớn nhất nhỏ hơn 0.001.
:::

::: solution exr:ccth-erasure-exponent
1. Đầu ra 0 có tổng bên trong là $\frac12 (1 - \alpha)^{1/(1 + \rho)}$, và lũy thừa của tổng này là $2^{-1 - \rho} (1 - \alpha)$. Đầu ra 1 cho cùng kết quả. Ký hiệu cho sự mất có tổng bên trong là $\alpha^{1/(1 + \rho)}$ và lũy thừa là $\alpha$. Tổng của ba số này là $(1 - \alpha) 2^{-\rho} + \alpha$.
2. Đạo hàm là
$$ E_0'(\rho) = \frac{(1 - \alpha) \, 2^{-\rho}}{(1 - \alpha) \, 2^{-\rho} + \alpha} . $$
Đạo hàm này giảm từ $1 - \alpha$ tại $\rho = 0$ đến $\frac{1 - \alpha}{1 + \alpha}$ tại $\rho = 1$. Hàm $E_0(\rho) - \rho R$ đạt giá trị lớn nhất tại $\rho = 1$ khi và chỉ khi đạo hàm của hàm này tại đó ít nhất là 0, tức là $R \le \frac{1 - \alpha}{1 + \alpha}$.
3. Bây giờ giá trị lớn nhất đạt được tại điểm có $E_0'(\rho) = R$. Đặt $A = (1 - \alpha) \, 2^{-\rho} + \alpha$. Khi đó $\frac\alpha A = 1 - R$ và $\frac{(1 - \alpha) \, 2^{-\rho}}A = R$. Vậy $- \log A = \log \frac{1 - R}\alpha$ và $- \rho = \log \frac R{1 - \alpha} + \log A$. Do đó
$$ E(R) = - \log A - \rho R = (1 - R) \log \frac{1 - R}\alpha + R \log \frac R{1 - \alpha} = d(1 - R \,\Vert\, \alpha) . $$
Theo @lem:aepr-type-class, đây là số mũ của xác suất để tỉ lệ $1 - R$ của tất cả các chữ cái bị mất. Khi đó chỉ có $nR$ chữ cái đến nơi. Nếu số chữ cái đến nơi còn ít hơn nữa thì không mã nào có thể chuyển được $nR$ bit mà không phải đoán. Vậy một mã ngẫu nhiên thất bại với tần suất gần bằng tần suất mà mỗi mã buộc phải thất bại.
4. Ranh giới là $\frac13$. Với $R = 0.25$, $\rho$ tốt nhất là 1, và $E(0.25) = 0.415 - 0.25 = 0.165$. Với $R = 0.4$, ta được $E(0.4) = d(0.6 \,\Vert\, 0.5) = 1 - h(0.6) = 0.02905$. Ta cần $n \ge \frac{19.93}{0.02905}$, và $n = 687$ là đủ.
:::

::: solution exr:ccth-two-words
1. Giả sử $x$ được gửi, và gọi $x'$ là từ kia. Bộ giải mã tốt nhất chỉ sai với các đầu ra có $W^n(y \mid x') \ge W^n(y \mid x)$. Với các đầu ra này, $1 \le \sqrt{W^n(y \mid x') / W^n(y \mid x)}$, nên sai số không vượt quá $\sum_y \sqrt{W^n(y \mid x) W^n(y \mid x')}$. Đây là một tích theo các vị trí. Một vị trí mà hai từ giống nhau cho $p + (1 - p) = 1$, và một vị trí mà hai từ khác nhau cho $2 \sqrt{p (1 - p)} = r$.
2. Hai từ khác nhau ở mỗi vị trí với xác suất $\frac12$, một cách độc lập. Vậy trung bình của $r^D$ là $(\frac{1 + r}2)^n$. Và $2^{-E_0(1)} = \frac12 (\sqrt p + \sqrt{1 - p})^2 = \frac12 (1 + r)$.
3. Ở đây $r = 0.6$. Số mũ của trung bình là $- \log 0.8 = 0.322$. Với $D = \frac n2$, số mũ là $- \frac12 \log 0.6 = 0.368$, và với $D = n$, số mũ là 0.737.
4. Trung bình là $\sum_d \binom nd 2^{-n} r^d$. Các số hạng tỉ lệ với một phân phối nhị thức có xác suất $\frac r{1 + r} = 0.375$. Vậy các khoảng cách gần $0.375 n$ quyết định trung bình, mặc dù các cặp gần nhau như vậy là hiếm. Một số ít mã không may làm cho trung bình tệ hơn một mã thường gặp. Ở các tốc độ gần 0, việc loại bỏ các từ quá gần các từ khác là đáng làm.
:::

::: solution exr:ccth-one-type
1. Có nhiều nhất $(n + 1)^{|\mathcal{X}|}$ kiểu đối với độ dài $n$, xem @sec:aepr-types. Vậy một kiểu nào đó thuộc về ít nhất $\frac M{(n + 1)^{|\mathcal{X}|}}$ thông điệp. Giữ lại các thông điệp này. Bộ giải mã trả lời 0 nếu câu trả lời cũ là một thông điệp khác. Sai số của các thông điệp được giữ lại không thay đổi.
2. Với hai chữ cái, kiểu được xác định bởi số các số một, nên có $n + 1 = 1001$ kiểu. Phần bị mất không vượt quá $\log 1001 = 9.97$ bit trong 500 bit.
3. Cho thông điệp $m$ có phân phối đều, và gọi $X^n$ là từ mã của $m$. Gọi $p_i$ là phân phối của $X_i$. Mỗi từ mã có kiểu $P$, nên trung bình của $p_1, \ldots, p_n$ là $P$. Theo @thm:mutu-data-processing, @thm:cpty-n-letters và phần 1 của @thm:mutu-concave-convex,
$$ I(m; Y^n) \le \sum_{i=1}^n I(p_i, W) \le n \, I(P, W) . $$
Theo @thm:cnvs-fano, $H(m \mid Y^n) \le 1 + e \log M$. Tổng của hai số ít nhất là $\log M$. Vậy $(1 - e) \log M \le n I(P, W) + 1$.
:::

::: solution exr:ccth-linear-distance
1. Với $u \ne 0$, từ $uG$ có phân phối đều, như trong chứng minh của @lem:ccth-linear-pairs. Theo @cor:aepr-ball, từ này có không quá $an$ số một với xác suất không vượt quá $2^{-n} \, 2^{n h(a)}$. Có ít hơn $2^k$ từ $u \ne 0$. Cận hợp cho khẳng định.
2. Ta có $k - n (1 - h(a)) \le 1 - n (1 - R - h(a))$. Vậy cận dần tới 1 nếu $h(a) < 1 - R$. Với $R = \frac12$, điều kiện này có nghĩa là $a < 0.110$, và với $R = \frac14$ có nghĩa là $a < 0.215$, cả hai số đều đã làm tròn.
3. Cho $d \ge an$ là khoảng cách nhỏ nhất của một mã với $M \ge 2^{nR}$ từ, và đặt $e = \lceil \frac{an}2 \rceil - 1$. Khi đó $2e + 1 \le d$, vì $2e < an \le d$. Theo @thm:ms-packing-bound, $M \binom ne \le 2^n$. Theo @lem:aepr-type-class, $\binom ne \ge \frac{2^{n h(e/n)}}{(n + 1)^2}$. Vậy $R + h(\frac en) \le 1 + \frac2n \log (n + 1)$. Khi $n \to \infty$, ta có $\frac en \to \frac a2$, và $h$ liên tục. Vậy $h(\frac a2) \le 1 - R$ nếu có các mã như vậy với $n$ lớn tùy ý. Điều này sai theo giả thiết. Các giới hạn cho $a$ ở đây gấp đôi các số của phần 2: 0.220 với $R = \frac12$ và 0.429 với $R = \frac14$. Một ma trận ngẫu nhiên đạt một nửa những gì cận đóng gói cho phép.
4. Mã sửa được mỗi mẫu có ít hơn $0.055 n$ lần lật, vì quanh hai từ có khoảng cách $d$ có các hình cầu rời nhau bán kính $\frac{d - 1}2$. Theo @thm:ccth-linear, có các mã tốt với tốc độ $\frac12$ cho mỗi nhiễu có $h(p) < \frac12$, tức là $p < 0.110$. Với các mức nhiễu này, kênh lật đến khoảng $0.11 n$ bit. Vậy một mã tốt sửa được hầu hết các mẫu vượt xa bán kính mà mã có thể bảo đảm.
:::

::: solution exr:ccth-kappa
1. Chọn $\varepsilon > 0$ và $R < C$ với $H + \varepsilon < \kappa R$. Cho $T$ là tập các từ điển hình như trong chứng minh của @thm:ccth-separation. Tập này có nhiều nhất $2^{n (H + \varepsilon)}$ từ. Với $N = \lfloor \kappa n \rfloor$ lần dùng, có các mã với ít nhất $2^{NR}$ thông điệp và các sai số lớn nhất dần tới 0. Ở đây $NR \ge (\kappa n - 1) R \ge n (H + \varepsilon)$ khi $n$ lớn. Vậy mỗi từ của $T$ có một từ mã, và sai số từ không vượt quá $\mathbb{P}(V^n \notin T) + \mu_N \to 0$.
2. Trong @eq:ccth-separation-chain, bây giờ kênh mang không quá $NC \le \kappa n C$ bit. Vậy sai số từ ít nhất là $\frac{\overline H - \kappa C}{\log |\mathcal{V}|} - \frac1{n \log |\mathcal{V}|}$.
3. Entropy là 1.75 và $C = 0.531$. Đặt $\kappa_0 = \frac{1.75}C$, số này khoảng 3.296. Mọi $\kappa > \kappa_0$ đều đủ, và với $\kappa < \kappa_0$, sai số từ luôn cách 0 một khoảng cố định.
:::

::: solution exr:ccth-exact-match
1. Sai số bit là $p$. Một từ đúng với xác suất $(1 - p)^n$, nên sai số từ là $1 - (1 - p)^n$, và sai số này dần tới 1.
2. Một mã như vậy gửi $n$ bit cân đối trong $n$ lần dùng, nên tốc độ của mã là 1. Theo @prop:cnvs-bit-error, sai số bit $b$ thỏa mãn $1 - h(b) \le C = 1 - h(p)$, nên $h(b) \ge h(p)$. Vì $h$ tăng trên $[0, \frac12]$ và $p < \frac12$, ta được $b \ge p$.
3. Bit đầu sai với xác suất 0.028 và mỗi bit khác sai với xác suất $\frac12$. Trung bình là $\frac{0.028 + 1}3 = 0.343$, lớn hơn 0.1 nhiều. Nếu điều cần quan tâm là tỉ lệ các bit sai, thì nguồn và kênh này khớp với nhau mà không cần mã, và không cần độ trễ nào.
:::

::: solution exr:ccth-own-inverse
Mọi tổng được lấy theo modulo 2.

1. Ta có $T_1(u) = (u_0 + u_1, u_1)$ và $T_2(u) = (u_0 + u_1 + u_2 + u_3, \; u_2 + u_3, \; u_1 + u_3, \; u_3)$. Đặt $x = T_2(u)$. Khi đó $x_0 + x_1 + x_2 + x_3 = u_0 + 2 u_1 + 2 u_2 + 4 u_3 = u_0$. Tương tự, $x_2 + x_3 = u_1$, $x_1 + x_3 = u_2$ và $x_3 = u_3$.
2. Ta dùng quy nạp theo $n$. Với $n = 1$, vị trí 0 có $u_0 + u_1$ và vị trí 1 có $u_1$, nên $x_{i_1}$ là tổng của các $u_{j_1}$ có $i_1 \le j_1$. Cho $n \ge 2$. Chữ số $i_1$ cho biết $x_i$ ở trong $T_{n-1}(a)$ hay trong $T_{n-1}(b)$. Cho $l$ là một vị trí với các chữ số $l_1, \ldots, l_{n-1}$. Bit $a_l$ là tổng của hai số $u_j$ có $j_1 = l_1, \ldots, j_{n-1} = l_{n-1}$ và $j_n \ge 0$. Bit $b_l$ là cùng tổng đó với $j_n \ge 1$. Cả hai quy tắc đều nói rằng $i_1 \le j_n$. Theo giả thiết quy nạp, $x_i$ là tổng của các $a_l$ hoặc các $b_l$ có $i_2 \le l_{n-1}, \ldots, i_n \le l_1$. Đó là khẳng định.
3. Đặt $w = T_n(T_n(u))$. Theo phần 2, $w_l$ là một tổng của các số hạng $u_j$, và $u_j$ xuất hiện một lần cho mỗi vị trí $i$ có
$$ l_{n + 1 - k} \le i_k \le j_{n + 1 - k} \qquad \text{với } k = 1, \ldots, n . $$
Có thể chọn từng chữ số của $i$ một. Nếu $l$ và $j$ giống nhau ở chữ số $n + 1 - k$ thì có một cách chọn $i_k$. Nếu chữ số này là 0 trong $l$ và 1 trong $j$ thì có hai cách chọn, và nếu là 1 trong $l$ và 0 trong $j$ thì không có cách nào. Vậy chỉ khi $j = l$ thì số các vị trí $i$ mới là số lẻ, và khi đó số này bằng 1. Do đó $w_l = u_l$.
:::

::: solution exr:ccth-concave-exponent
1. Đặt $a = \sum_i a_i$ và $b = \sum_i b_i$. Nếu $a = 0$ hoặc $b = 0$ thì mọi tích đều bằng 0. Trong trường hợp ngược lại, $s^\lambda t^{1 - \lambda} \le \lambda s + (1 - \lambda) t$ với $s, t \ge 0$, vì lôgarit là hàm lõm. Lấy $s = \frac{a_i}a$ và $t = \frac{b_i}b$ rồi cộng theo $i$. Ta được $\sum_i (\frac{a_i}a)^\lambda (\frac{b_i}b)^{1 - \lambda} \le \lambda + (1 - \lambda) = 1$.
2. Ta có $1 + \rho = \lambda (1 + \rho_1) + (1 - \lambda)(1 + \rho_2)$. Vậy $1 - \theta = \frac{(1 - \lambda)(1 + \rho_2)}{1 + \rho}$, và vế phải là $\frac\lambda{1 + \rho} + \frac{1 - \lambda}{1 + \rho}$.
3. Cho $0 < \lambda < 1$, nên $0 < \theta < 1$. Theo phần 2, $p(x) W(y \mid x)^{1/(1 + \rho)}$ là tích của $\big( p(x) W(y \mid x)^{1/(1 + \rho_1)} \big)^\theta$ và $\big( p(x) W(y \mid x)^{1/(1 + \rho_2)} \big)^{1 - \theta}$. Phần 1 với $\theta$ cho $A_y(\rho) \le A_y(\rho_1)^\theta A_y(\rho_2)^{1 - \theta}$. Nâng bất đẳng thức này lên lũy thừa bậc $1 + \rho$, ta được khẳng định cho $A_y$. Cộng khẳng định đó theo $y$, và dùng phần 1 với $\lambda$ cho các số $A_y(\rho_1)^{1 + \rho_1}$ và $A_y(\rho_2)^{1 + \rho_2}$. Vậy
$$ 2^{-E_0(\rho, p)} \le \big( 2^{-E_0(\rho_1, p)} \big)^\lambda \big( 2^{-E_0(\rho_2, p)} \big)^{1 - \lambda} , $$
tức là $E_0(\rho, p) \ge \lambda E_0(\rho_1, p) + (1 - \lambda) E_0(\rho_2, p)$.
4. Theo @prop:ccth-exponent-positive, hàm này bắt đầu tại 0 với đạo hàm $I(p, W)$. Một hàm lõm nằm dưới tiếp tuyến của nó. Vậy với $R \ge I(p, W)$, số mũ $E_0(\rho, p) - \rho R$ không vượt quá 0 với mỗi $\rho$, và cận không dần tới 0. Với $R < I(p, W)$, cận có ích.
:::

::: solution exr:ccth-compound
Hàm $p \mapsto \min_j I(p, W_j)$ liên tục trên một tập đóng và bị chặn, nên giá trị lớn nhất tồn tại.

1. Lấy một mã $(n, M)$ với $M \ge 2$ có sai số trung bình không vượt quá $e < 1$ đối với cả hai kênh. Thông điệp có phân phối đều. Gọi $p_i$ là phân phối của chữ cái $i$ trong từ mã của thông điệp, và gọi $\bar p$ là trung bình của $p_1, \ldots, p_n$. Các phân phối này không phụ thuộc vào kênh. Như trong @exr:ccth-one-type, với $j = 1, 2$,
$$ (1 - e) \log M \le 1 + \sum_{i=1}^n I(p_i, W_j) \le 1 + n \, I(\bar p, W_j) . $$
Dùng bất đẳng thức này cho $j$ có $I(\bar p, W_j)$ nhỏ hơn. Vậy $(1 - e) \log M \le 1 + n C^*$. Nếu $M \ge 2^{nR}$ với $R > C^*$ thì $e \ge 1 - \frac{C^*}R - \frac1{nR}$, và $e$ không dần tới 0.
2. Cho $0 \le R < R' < C^*$, cho $p$ là một phân phối đạt giá trị lớn nhất, và cho $R' < \tau < C^*$. Lấy ngẫu nhiên $M = \lceil 2^{nR'} \rceil$ từ với các chữ cái độc lập theo $p$. Gọi $i_j(x^n; y^n)$ là mật độ đối với $W_j^n$ và phân phối đầu ra $q_j^n$ của kênh này. Từ $m$ khớp với $y^n$ nếu $i_1(x^n(m); y^n) > n \tau$ hoặc $i_2(x^n(m); y^n) > n \tau$. Bộ giải mã lấy $m$ nhỏ nhất khớp với $y^n$, và trả lời 0 nếu không có $m$ nào.

   *Từ đúng.* Giả sử kênh là $W_1$. Từ đúng không khớp với xác suất không vượt quá $\mathbb{P}(i_1(X^n; Y^n) \le n \tau)$. Mật độ là một tổng của $n$ số hạng độc lập với trung bình $I(p, W_1) \ge C^* > \tau$, nên xác suất này dần tới 0 theo luật yếu số lớn.

   *Một từ sai.* Từ này độc lập với $Y^n$. Vậy ta cố định $y^n$. Với $j = 1, 2$ mà $q_j^n(y^n) > 0$, một từ ngẫu nhiên $\tilde X^n$ theo $p$ có
$$ \mathbb{P}\big( i_j(\tilde X^n; y^n) > n \tau \big) \le \sum_{x^n} p(x^n) \, 2^{-n \tau} \, \frac{W_j^n(y^n \mid x^n)}{q_j^n(y^n)} = 2^{-n \tau} . $$
Với $q_j^n(y^n) = 0$, xác suất này bằng 0. Vậy một từ sai khớp với xác suất không vượt quá $2 \cdot 2^{-n \tau}$, bất kể kênh nào đã tạo ra $y^n$. Tất cả các từ sai cộng lại cho không quá $2 \cdot 2^{-n (\tau - R')}$.

   *Một mã cho cả hai kênh.* Vậy trung bình trên các mã của sai số trung bình dần tới 0 đối với $W_1$, và cũng như vậy đối với $W_2$. Trung bình của tổng hai sai số đó cũng dần tới 0. Với mỗi $n$, lấy một mã mà tổng này, ký hiệu là $a_n$, không lớn hơn trung bình của tổng. Thông điệp $m$ có hai sai số $\lambda_m^1$ và $\lambda_m^2$, và $a_n$ là trung bình của $\lambda_m^1 + \lambda_m^2$. Hơn một nửa số thông điệp có tổng không vượt quá $2 a_n$. Giữ lại $\lceil \frac M2 \rceil$ thông điệp trong số đó, như trong phép loại bỏ từ mã xấu. Số thông điệp này ít nhất là $2^{nR}$ khi $n$ lớn.
3. Gọi $g(s)$ là thông tin qua $W_1$ nếu chữ cái 1 có xác suất $s$. Do tính đối xứng, $W_2$ cho $g(1 - s)$. Hàm $g$ lõm theo @thm:mutu-concave-convex, nên $\min(g(s), g(1 - s)) \le \frac12 (g(s) + g(1 - s)) \le g(\frac12)$. Vậy $C^* = g(\frac12) = h(\frac14) - \frac12 = 0.311$. Mỗi kênh, xét riêng, có $C = \log \frac54 = 0.322$, là giá trị của kênh Z. Giá trị này cần $s = \frac25$ đối với $W_1$ và $\frac35$ đối với $W_2$. Ở đây, việc không biết kênh làm mất 0.011 bit.
:::

::: solution exr:ccth-polar-gap
1. Theo @eq:ccth-polar-f, tính trung bình, một bước nhân $f(z)$ với $\frac12 (g(z) + g(1 - z))$, trong đó $g(u) = \sqrt{u + u^2}$. Hàm $g$ lõm trên $[0, 1]$ với $g(0) = 0$ và $g(1) = \sqrt2$. Vậy đồ thị của hàm nằm trên dây cung, tức là $g(u) \ge \sqrt2 \, u$. Tổng ít nhất là $\sqrt2 (z + 1 - z)$, và thừa số ít nhất là $\frac{\sqrt2}2 = \frac1{\sqrt2}$. Sau $n$ bước, $\mathbb{E} f(Z_n) \ge 2^{-n/2} f(\alpha) = \sqrt{\frac{\alpha (1 - \alpha)}N}$.
2. Trung bình của $Z_n$ là $\alpha$, nên $\sum_i (1 - Z_n(i)) = N (1 - \alpha)$ khi lấy tổng trên mọi vị trí. Vì vậy
$$ N (1 - \alpha - R) = \sum_i (1 - Z_n(i)) - K = \sum_{i \notin S} (1 - Z_n(i)) - \sum_{i \in S} Z_n(i) . $$
Đặt $\varphi(z) = z (1 - z) = f(z)^2$. Hàm này không vượt quá $1 - z$ và không vượt quá $z$. Vậy tổng của tất cả các $\varphi(Z_n(i))$ không vượt quá $\sum_{i \notin S} (1 - Z_n(i)) + \sum_{i \in S} Z_n(i) \le N (1 - \alpha - R) + 2 \delta$. Điều này có nghĩa là
$$ 1 - \alpha - R \ge \mathbb{E} \varphi(Z_n) - \frac{2 \delta}N . $$
Trung bình của một bình phương ít nhất là bình phương của trung bình, nên theo phần 1, $\mathbb{E} \varphi(Z_n) \ge (\mathbb{E} f(Z_n))^2 \ge \frac{\alpha (1 - \alpha)}N$.
3. Ta tính
$$ \varphi(z^2) + \varphi(2z - z^2) = z^2 (1 - z^2) + (2z - z^2)(1 - z)^2 = z (1 - z) \big( z + z^2 + (2 - z)(1 - z) \big) . $$
Biểu thức trong ngoặc lớn là $2 - 2z + 2z^2 = 2 (1 - \varphi(z))$. Vậy trung bình của hai giá trị là $\varphi(z)(1 - \varphi(z))$. Vì $\varphi(z) \le \frac14$, một bước nhân trung bình với một số ít nhất là $\frac34$. Vậy $\mathbb{E} \varphi(Z_n) \ge (\frac34)^n \, \alpha (1 - \alpha)$. Với $N = 2^n$, ta có $(\frac34)^n = N^{- \log (4/3)}$ và $\log \frac43 = 0.41504 < 0.416$. Thay vào bất đẳng thức của phần 2.
4. Với kênh xóa, ta có $V = \alpha (1 - \alpha)$. Vậy các mã của @cor:ccth-dispersion có khe hở không vượt quá khoảng $\sqrt{\frac{\alpha (1 - \alpha)}N} \, Q^{-1}(\delta)$, tức là có cấp $N^{-0.5}$. Khe hở của một mã phân cực ít nhất có cấp $N^{-0.416}$, và khe hở này lớn hơn với các từ dài. Để có một khe hở nhỏ $g$, một mã phân cực cần độ dài ít nhất có cấp $g^{-2.40}$, vì $\frac1{0.416} = 2.40$. Với các mã của @cor:ccth-dispersion, cấp $g^{-2}$ là đủ.

   Giới hạn này đúng cho các mã của @sec:ccth-polar được chọn theo tổng các $Z$. Giới hạn này cũng nói lên điều gì đó về sai số khối thật $e$. Nếu một vị trí trong $S$ bị mất thì bộ giải mã dừng, nên $Z_n(i) \le e$ với mỗi $i$ trong $S$ và $\delta \le RN e$. Khi đó khe hở ít nhất là $\alpha (1 - \alpha) N^{-0.416} - 2 R e$, và cận này có ích nếu $e$ nhỏ hơn $N^{-0.416}$ nhiều. Giới hạn này không nói gì về một bộ giải mã tốt hơn hay một ma trận khác. Giới hạn này cũng không sát: với $\alpha = \frac12$, $n = 20$ và $\delta = 0.001$, giới hạn cho giá trị 0.00078, còn bảng trong @ex:ccth-polar-speed có khe hở 0.042. Phương pháp và thừa số $\frac34$ có trong @hassani2014. Với các đa thức bậc cao hơn thay cho $\varphi$, bài báo nhận được số mũ $\frac1{3.579} = 0.279$ thay cho 0.416.
:::

::: solution exr:ccth-polar-program
Chương trình `examples/P5/coding2/polar.go` có các hàm `Erasures`, `Best` và `LostBlocks`. Bộ sinh là PCG của gói `math/rand/v2`. Bộ sinh bắt đầu với các hạt giống 9 và 11 cho mỗi $K$, và chúng tôi dùng $2^{20} = 1048576$ khối.

| $K$ | tổng các $Z$ | $Z$ lớn nhất | tỉ lệ các khối bị mất |
| --- | --- | --- | --- |
| 300 | 0.000428 | 0.0000359 | 0.000434 |
| 350 | 0.0227 | 0.00161 | 0.0218 |
| 400 | 0.421 | 0.0195 | 0.309 |

1. Các tổng ở trong cột thứ hai.
2. Với $K = 300$, chúng tôi đếm được 455 khối bị mất, tức là tỉ lệ 0.000434. Tổng 0.000428 là một cận trên cho sai số chính xác, không phải cho tỉ lệ đo được. Tỉ lệ này có một sai số ngẫu nhiên khoảng $\sqrt{0.0004 / 2^{20}} = 0.00002$, và hai số khớp nhau trong phạm vi sai số đó.
3. Cận hợp đếm một khối hai lần nếu hai vị trí của khối bị mất. Khi tổng nhỏ, điều này hiếm xảy ra, và tổng là một ước lượng tốt. Với $K = 400$, thường có nhiều vị trí cùng bị mất, và cận lớn hơn sai số khoảng một phần ba.
:::

::: solution exr:ccth-lean-step
Đặt $\varphi = z (1 - z)$, và gọi $s$ và $t$ là hai căn. Khi đó $s^2 + t^2 = 2 - 2 \varphi$ và $s^2 t^2 = z (1 - z)(1 + z)(2 - z) = \varphi (2 + \varphi)$. Ta khẳng định rằng $s t \le \frac12 + \varphi$. Bình phương của bất đẳng thức này là $2 \varphi + \varphi^2 \le \frac14 + \varphi + \varphi^2$, tức là $\varphi \le \frac14$. Vậy $(s + t)^2 \le 2 - 2 \varphi + 1 + 2 \varphi = 3$.

```lean
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic

theorem polar_step (z : ℝ) (h0 : 0 ≤ z) (h1 : z ≤ 1) :
    √(z + z ^ 2) + √((1 - z) + (1 - z) ^ 2) ≤ √3 := by
  have hA : 0 ≤ z + z ^ 2 := by positivity
  have hB : 0 ≤ (1 - z) + (1 - z) ^ 2 := by nlinarith
  have hAB : √(z + z ^ 2) * √((1 - z) + (1 - z) ^ 2) ≤ 1 / 2 + z * (1 - z) := by
    rw [← Real.sqrt_mul hA]
    apply Real.sqrt_le_iff.mpr
    constructor
    · nlinarith
    · nlinarith [sq_nonneg (2 * z - 1)]
  apply Real.le_sqrt_of_sq_le
  nlinarith [Real.sq_sqrt hA, Real.sq_sqrt hB]
```

Bất đẳng thức đơn giản cho $(s + t)^2 \le 4 - 4 \varphi$, nên $s + t \le 2$. Khi đó thừa số của một bước chỉ bị chặn bởi 1, và chứng minh của bước 2 thất bại.
:::
