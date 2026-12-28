---
title: "Lời giải"
source: content/P5-information-theory/11-rate-distortion/solutions.md
source_hash: "0b719df3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ratd-opening
1. Do tính đối xứng, mỗi vị trí sai với cùng một xác suất. Bốn bit còn lại quyết định ngược với $x_1$ nếu ít nhất 3 bit trong đó khác $x_1$. Xác suất của điều này là $\frac{4 + 1}{16} = 0.3125$. Cách lưu bit đầu tiên có tỉ lệ sai $\frac{4}{5} \cdot \frac12 = 0.4$.
2. Phép đoán tốt nhất là luôn đoán mặt sấp. Phép đoán này sai với xác suất 0.1.
3. Ta có $V_0 = \frac14$ và $V_1 = \frac34$. Tổng là $(\frac34)^2 + (\frac14)^2 = \frac{10}{16} = 0.625$ bit sai.
:::

::: answer chk:ratd-function
1. Các câu trả lời gần nhất có các độ méo 0, 1, 0, nên $D_{\min} = \frac13$. Câu trả lời 1 có trung bình $\frac{0 + 1 + 4}3 = \frac53$, và câu trả lời 3 có cùng trung bình đó. Vậy $D_{\max} = \frac53$.
2. Ta có $D_{\min} = D_{\max} = 0$, nên $R(D) = 0$ với mọi $D \ge 0$.
3. Điều kiện $2 d(p, W) \le D$ là $d(p, W) \le \frac D2$. Vậy $R_{\text{mới}}(D) = R(\frac D2)$.
4. Câu trả lời không đổi $\hat x$ có độ méo trung bình $\sum_x p(x) \min_a d(x, a) = D_{\min}$. Câu trả lời này được phép với $D_{\min}$, và không có thông tin nào về $X$.
:::

::: answer chk:ratd-examples
1. Với $p = \frac12$: $1 - h(\frac14) = 0.189$. Với $p = \frac14$, ta có $D = p$, nên $R = 0$.
2. Ta có $r = p$ và nhiễu bằng 0, nên $\hat X = X$. Thông tin là $h(p)$.
3. Theo @eq:ratd-uniform với $m = 4$: $2 - 1 - \frac12 \log 3 = 0.208$ bit.
4. “Không”. Mỗi hình cầu có $1 + 5 = 6$ từ, và $3 \cdot 6 = 18 < 32$.
:::

::: answer chk:ratd-converse
1. Tốc độ là 0.5, nên tỉ lệ nhỏ nhất $D$ là nghiệm của $\log 6 - h(D) - D \log 5 = 0.5$.
2. Trong đẳng thức thứ hai của công thức đầu tiên: $H(X^n) = \sum_i H(X_i)$. Cho $X_1 = X_2$ là cùng một bit cân đối và $\hat X = (X_1, X_1)$. Khi đó $I(X^2; \hat X^2) = 1$, nhưng tổng của hai thông tin riêng lẻ là 2.
3. “Không”. Ta có $R(D_{\max}) = 0$.
:::

::: answer chk:ratd-coding
1. Trong cách chọn $\varepsilon > 0$ với $I + 3 \varepsilon < R$. Khi đó $bM$ tăng như $2^{n (R - I - 3 \varepsilon)}$, và gần như luôn có một hàng khớp.
2. Vế trái là $(\frac34)^2 = 0.5625$. Vế phải là $\frac12 + e^{-1} = 0.868$.
3. Không có gì tệ hơn. Với mỗi bảng và mỗi từ nguồn, độ méo nhỏ nhất không vượt quá độ méo của hàng đầu tiên khớp. Vậy cận cũ vẫn đúng.
4. Các hàng phải trông giống đầu ra của kênh thử tốt nhất. Với đồng xu có $p = 0.2$ và với $D = 0.1$, các hàng tốt nhất có tỉ lệ số một là 12.5 phần trăm chứ không phải 20 phần trăm. Ngoài ra, các câu trả lời có thể là những chữ cái khác với các chữ cái của nguồn.
:::

::: answer chk:ratd-gaussian
1. Cần $\frac12 \log \frac{64}1 = 3$ bit.
2. Số $D$ được chia cho 4, nên căn bậc hai của $D$ giảm một nửa.
3. Ta có $a = \frac34$, và $V$ có phân phối chuẩn với phương sai $a \sigma^2 = \frac34$.
4. @thm:ratd-coding chỉ được chứng minh cho các bảng chữ cái hữu hạn. Phép làm tròn tạo ra một nguồn hữu hạn và hữu hạn câu trả lời, và @eq:ratd-gaussian-distortion chỉ ra rằng mức thay đổi của sai số có thể nhỏ tùy ý.
:::

::: answer chk:ratd-computing
1. Với $z = \frac19$: $Z_r(0) = 0.875 + \frac{0.125}9 = \frac89$ và $Z_r(1) = \frac{0.875}9 + 0.125 = \frac29$. Vậy $c_r(0) = 0.8 \cdot \frac98 + 0.2 \cdot \frac19 \cdot \frac92 = 0.9 + 0.1 = 1$ và $c_r(1) = 0.8 \cdot \frac19 \cdot \frac98 + 0.2 \cdot \frac92 = 0.1 + 0.9 = 1$.
2. Theo @eq:ratd-stop, số $A(s)$ nằm giữa $0.8132 - \log 1.0007 = 0.8122$ và 0.8132.
3. Bất đẳng thức $\frac{\log 256}t \le 0.01$ đúng với $t \ge 800$. Trong thực tế, @eq:ratd-stop thường kết thúc một lần chạy sớm hơn.
4. Bây giờ ta so sánh $1 + z^2$ với $2z$. Hiệu là $(1 - z)^2 > 0$ với $s > 0$. Vậy thừa số của “?” nhỏ hơn thừa số của các bit, và phân phối tốt nhất ứng với một độ dốc $s > 0$ không bao giờ dùng “?”.
:::

::: answer chk:ratd-quantizers
1. Cần khoảng $H_\Delta \approx h(X) + \log \frac1\Delta = 2.047 + 3.322 = 5.37$ bit.
2. Các ô là $[0, \frac14)$ và $[\frac14, 1]$, với các trung bình $\frac18$ và $\frac58$. Cả hai điểm di chuyển một đoạn $\frac18$, nên theo @eq:ratd-lloyd, sai số giảm $\frac1{64}$.
3. Chia $X$ và lưới cho $\sigma$. Các số hiệu của ô không thay đổi, nên entropy vẫn như cũ. Sai số bình phương được chia cho $\sigma^2$, và $\frac{\sigma^2}{D_\Delta}$ không thay đổi.
:::

::: answer chk:ratd-separation
1. Ta có $R(0.1) = 0.531 > 0.5$, nên không thể đạt được tỉ lệ 0.1 với bất kỳ độ dài nào. Mặt khác, $R(0.12) = 0.471 < 0.5$. Do tính liên tục, một $D$ nào đó nhỏ hơn 0.12 một chút cũng có $R(D) < \frac12$, và phần 1 với $\delta = 0.12 - D$ cho tỉ lệ 0.12 với các từ dài.
2. Điều kiện là $R(D) < 2C$. Trong phần 1, mã kênh có $2n$ lần dùng kênh, và trong phần 2, cận cuối cùng là $2nC$.
3. Mã nguồn cho ra một vài số thường xuyên hơn các số khác. Nếu chỉ sai số trung bình trên mọi số là nhỏ thì các số thường xuất hiện có thể chính là các số xấu.
:::

## Bài tập

::: solution exr:ratd-quarter
1. Tốc độ là $\frac12$. Một nửa số lần tung được trả lời đúng, và các lần còn lại sai với xác suất $\frac12$. Vậy tỉ lệ sai là $\frac14$.
2. Ta có $R(\frac14) = 1 - h(\frac14) = 0.1887$, nên khoảng 188700 bit là đủ cho một triệu lần tung, nếu cho phép tốc độ lớn hơn một lượng nhỏ tùy ý. Cách làm của phần 1 dùng 500000 bit. Ta chỉ cần 38 phần trăm số bit đó.
3. Theo @eq:ratd-backward, $r = \frac12$, nên $\hat X$ là một bit cân đối và $X = \hat X \oplus Z$ với $\mathbb{P}(Z = 1) = \frac14$. Đọc theo chiều thuận, đây là kênh đối xứng lật mỗi bit với xác suất $\frac14$. Thông tin của kênh này là $H(X) - H(X \mid \hat X) = 1 - h(\frac14)$.
:::

::: solution exr:ratd-dmin
1. Các số nhỏ nhất của các hàng là 1, 1, 0. Vậy $D_{\min} = \frac12 + \frac14 = \frac34$. Ba câu trả lời không đổi có các trung bình $\frac12 + \frac34 + \frac24 = \frac74$, $1 + \frac14 + \frac34 = 2$ và $2 + \frac14 + 0 = \frac94$. Vậy $D_{\max} = \frac74$.
2. Với mỗi kênh thử, ta có $d(p, W) = d'(p, W) + \sum_x p(x) \min_a d(x, a) = d'(p, W) + D_{\min}$. Vậy $d(p, W) \le D$ và $d'(p, W) \le D - D_{\min}$ là cùng một điều kiện, và hai giá trị nhỏ nhất bằng nhau.
:::

::: solution exr:ratd-zero
1. Đẳng thức $\mathbb{E} \, d(X, \hat X) = \mathbb{P}(\hat X \ne X) = 0$ có nghĩa là $\hat X = X$ với xác suất một. Vậy $I(X; \hat X) = H(X)$ với mỗi kênh được phép.
2. Cho các câu trả lời là $a$ và $b$, với $d(1, a) = d(2, a) = d(3, b) = 0$ và mọi số còn lại của bảng bằng 1. Câu trả lời không gây thiệt hại cho biết $X = 3$ hay không. Vậy $R(0) = h(\frac13) = 0.918 < \log 3 = 1.585$.
3. Điều kiện là: không có câu trả lời nào có độ méo 0 cho hai chữ cái khác nhau. Nếu điều kiện này đúng và $D = 0$ thì câu trả lời xác định chữ cái, nên $H(X \mid \hat X) = 0$ và $R(0) = H(X)$. Nếu điều kiện này sai, gọi $a$ là một câu trả lời không gây thiệt hại cho cả $x_1$ lẫn $x_2$. Gửi cả hai chữ cái này đến $a$, và gửi mỗi chữ cái khác đến một câu trả lời không gây thiệt hại. Khi đó $H(X \mid \hat X) > 0$, và $R(0) \le I(X; \hat X) < H(X)$.
:::

::: solution exr:ratd-hamming
1. Các từ có đúng một số một nằm trong các cột, nên $r$ hàng của $H$ độc lập tuyến tính. Vậy tập nghiệm của $Hx = 0$ có số chiều $n - r$. Cho $x$ là một từ bất kỳ. Nếu $Hx = 0$ thì $x$ thuộc $K$. Nếu không, $Hx$ là cột thứ $i$ với đúng một $i$. Lật bit thứ $i$ của $x$ thì từ mới thuộc $K$. Hai từ khác nhau của $K$ cách $x$ không quá 1 sẽ có tổng $z \ne 0$ với $Hz = 0$ và với nhiều nhất hai số một. Khi đó có một cột bằng không, hoặc có hai cột bằng nhau. Cả hai điều này đều sai.
2. Tốc độ là $\frac{n - r}n$. Trong $n + 1$ từ của một hình cầu, có $n$ từ nhận một bit sai. Tỉ lệ sai là $\frac1n \cdot \frac n{n+1} = \frac1{n + 1} = 2^{-r}$.
3. Phần vượt là $n - r - n (1 - h(2^{-r})) = n h(2^{-r}) - r$. Viết $N = 2^r = n + 1$. Khi đó
$$ n h \Big( \frac1N \Big) = \frac nN \log N + \frac{n^2}N \log \frac Nn = r - \frac rN + \frac nN \cdot n \log \Big( 1 + \frac1n \Big) . $$
Vậy phần vượt dần tới $\log e = 1.443$ bit cho cả một khối. Với $r = 3$, phần vượt là 0.805, và với $r = 10$ là 1.431.
:::

::: solution exr:ratd-erasure-sign
1. Nếu $\hat X = x$ thì ta biết chữ cái. Vậy $H(X \mid \hat X) = \mathbb{P}(\hat X = {?}) \, H(X \mid \hat X = {?}) \le D \log m$, và $I(X; \hat X) \ge (1 - D) \log m$. Để có đẳng thức, giấu mỗi chữ cái với xác suất $D$, dù đó là chữ cái nào. Khi biết “?”, chữ cái vẫn có phân phối đều.
2. Khi biết “?”, entropy không vượt quá 1. Vậy $I \ge h(0.2) - 0.4 = 0.3219$. Để có đẳng thức, chữ cái phải cân đối khi biết “?”. Luôn giấu chữ cái 1, và giấu chữ cái 0 với xác suất $\frac14$. Khi đó “?” có xác suất $0.2 + 0.2 = 0.4$, và hai chữ cái chiếm hai phần bằng nhau trong đó. Cái giá kia là $0.6 \cdot 0.7219 = 0.4332$. Chọn những lần tung để giấu thì rẻ hơn.
:::

::: solution exr:ratd-shift
1. Ta có $D_{\min} = \min g$, và một câu trả lời không đổi có $g$ nhỏ nhất đạt được số này. Vậy $R(D) = 0$ với mọi $D \ge \min g$.
2. Với mỗi kênh thử, ta có $d'(p, W) = d(p, W) + G$, trong đó $G = \sum_x p(x) g(x)$. Vậy $R'(D) = R(D - G)$ với $D \ge D_{\min} + G$.
3. Bảng mới có các hàng $(0, 2)$ và $(1, 1)$. Với cả hai chữ cái, câu trả lời 0 là một câu trả lời gần nhất. Vậy $D_{\min} = \frac12$, và câu trả lời không đổi 0 đạt được số này. Vậy $R(D) = 0$ với mọi $D \ge \frac12$, trong khi hàm cũ có các giá trị dương trên $[0, \frac12)$. Không có phép tịnh tiến nào biến hàm này thành hàm kia.
:::

::: solution exr:ratd-dmax
Nếu $D \ge D_{\max}$ thì một câu trả lời không đổi được phép, và $R(D) = 0$. Ngược lại, giả sử $R(D) = 0$. Giá trị nhỏ nhất tồn tại, nên có một $W$ với $d(p, W) \le D$ và $I(p, W) = 0$. Khi đó $X$ và $\hat X$ độc lập, theo @thm:mutu-nonnegative và @def:mutu-information. Gọi $r$ là phân phối của $\hat X$. Vậy
$$ D \ge \mathbb{E} \, d(X, \hat X) = \sum_{\hat x} r(\hat x) \sum_x p(x) d(x, \hat x) \ge D_{\max} . $$
Vậy $R$ bằng 0 tại mọi điểm khi và chỉ khi $D_{\max} = D_{\min}$. Điều này có nghĩa là một câu trả lời $\hat x$ nào đó có $\sum_x p(x) \big( d(x, \hat x) - \min_a d(x, a) \big) = 0$. Mọi số hạng đều không âm. Vậy phải có một câu trả lời chung là câu trả lời gần nhất cho mọi chữ cái có $p(x) > 0$.
:::

::: solution exr:ratd-two-sources
1. Cho $W$ là một kênh thử cho cặp, với các câu trả lời $\hat X_1, \hat X_2$ và $D_i = \mathbb{E} \, d_i(X_i, \hat X_i)$, nên $D_1 + D_2 \le D$. Như trong @lem:ratd-words, tính độc lập của $X_1$ và $X_2$ cho $I(X_1, X_2; \hat X_1, \hat X_2) \ge I(X_1; \hat X_1) + I(X_2; \hat X_2) \ge R_1(D_1) + R_2(D_2)$. Ta có thể tăng $D_1$ cho đến khi tổng bằng $D$, vì $R_1$ không tăng. Với chiều kia, dùng song song các kênh tốt nhất ứng với $D_1$ và $D_2$, độc lập với nhau. Thông tin của hai kênh được cộng lại. Giá trị nhỏ nhất tồn tại, vì $R_1$ và $R_2$ liên tục và $D_1$ chạy trên một khoảng đóng.
2. Với $D = 0.3$, trước hết cho $D_1 \le \frac12$ và $D_2 \le 0.2$. Tổng là $1 + h(0.2) - h(D_1) - h(D_2)$. Hàm $h$ lõm, nên $h(D_1) + h(D_2) \le 2 h(0.15)$, với đẳng thức khi $D_1 = D_2 = 0.15$. Nếu $D_2 > 0.2$ thì $R_2 = 0$ và $D_1 < 0.1$, và tổng lớn hơn $1 - h(0.1) = 0.531$. Vậy $R(0.3) = 1 + h(0.2) - 2 h(0.15) = 0.5022$, và hai đồng xu nhận cùng một tỉ lệ sai.

Với $D = 0.5$, không thể có hai tỉ lệ bằng nhau với $D_2 \le 0.2$. Với $D_2 \le 0.2$, ta có $D_2 < D_1 = 0.5 - D_2$. Khi $D_2$ tăng, $h(D_2) + h(0.5 - D_2)$ tăng, vì $h'$ giảm. Vậy trong miền này, $D_2 = 0.2$ là tốt nhất. Một $D_2$ lớn hơn không làm giảm $R_2 = 0$, nhưng làm tăng $R_1$. Vậy $D_2 = 0.2$, $D_1 = 0.3$ và $R(0.5) = 1 - h(0.3) = 0.1187$. Đồng xu thứ hai không nhận được bit nào.
:::

::: solution exr:ratd-lower-bound
1. Gọi $f_c$ là mật độ của $\mathcal{N}(c, D)$, và đặt $s(x, c) = \log \frac{f_c(x)}{f(x)}$ tại các điểm có $f(x) > 0$. Khi đó $\mathbb{E} \, 2^{s(X_1, c)} = \int_{f > 0} f_c \le 1$. Như trong định lý, tổng $Y$ của các số $2^{S(X, c)}$ trên $M$ từ có trung bình không vượt quá $M$. Tiếp tuyến của lôgarit tại $M$ cho $\mathbb{E} \, S(X, c(X)) \le \log M$. Ở đây
$$ s(x, c) = \log \frac1{f(x)} - \frac12 \log (2 \pi D) - \frac{\log e}{2D} (x - c)^2 . $$
Gọi $D' \le D$ là sai số bình phương trung bình. Vậy trung bình của $S$ là
$$ n h(X_1) - \frac n2 \log (2 \pi D) - \frac{n \log e}2 \cdot \frac{D'}D \ge n h(X_1) - \frac n2 \log (2 \pi e D) . $$
2. Ở đây $h(X_1) = 0$. Với các trung điểm, sai số là $D = \frac1{12 k^2}$, và tốc độ là $\log k$. Cận là $\frac12 \log \frac{12 k^2}{2 \pi e} = \log k - \frac12 \log \frac{2 \pi e}{12}$. Vậy khoảng cách là 0.2546 bit với *mỗi* $k$, tức là con số của @prop:ratd-quarter-bit.
:::

::: solution exr:ratd-uniform-cells
1. Cho các ô có các độ rộng $w_1, \ldots, w_k$ với tổng 1. Với một ô có độ rộng $w$, tích phân của $(x - c)^2$ nhỏ nhất khi $c$ là trung điểm, và khi đó bằng $\frac{w^3}{12}$. Hàm $w^3$ lồi ngặt trên $[0, 1]$, nên bất đẳng thức của @prop:jensen-finite là ngặt trừ khi mọi $w_i$ bằng nhau. Trung bình của các số $w_i^3$ ít nhất là $\frac1{k^3}$, nên sai số ít nhất là $\frac k{12} \cdot \frac1{k^3} = \frac1{12 k^2}$. Có đẳng thức khi và chỉ khi mọi độ rộng bằng $\frac1k$ và mọi điểm là trung điểm.
2. Các điểm là $\frac t2$ và $\frac{1 + t}2$. Điểm chính giữa hai điểm này là $t' = \frac{1 + 2t}4$, nên $t' - \frac12 = \frac12 (t - \frac12)$. Mỗi vòng lặp làm khoảng cách đến $\frac12$ giảm một nửa. Vậy phương pháp dần tới bộ lượng tử hóa tốt nhất có hai ô, từ mỗi điểm xuất phát có $0 < t < 1$.
:::

::: solution exr:ratd-laplace
1. Ta có $\mathbb{E} \lvert X \rvert = 2 \int_0^\infty \frac x{2b} e^{-x/b} \, dx = b$. Đặt $f_c(x) = \frac1{2D} e^{-\lvert x - c \rvert / D}$. Đây là một mật độ, nên $s(x, c) = \log \frac{f_c(x)}{f(x)}$ có $\mathbb{E} \, 2^{s(X, c)} = 1$. Chứng minh của định lý cho $\mathbb{E} \, S(X, c(X)) \le \log M$. Ở đây $s(x, c) = \log \frac bD + \big( \frac{\lvert x \rvert}b - \frac{\lvert x - c \rvert}D \big) \log e$. Với sai số tuyệt đối trung bình $D' \le D$, vế trái là $n \log \frac bD + n (1 - \frac{D'}D) \log e \ge n \log \frac bD$.
2. Gọi $g$ là mật độ của tổng hai biến Laplace độc lập với các tham số tỉ lệ $b$ và $D$. Với $x \ge 0$, @thm:convolution-density cho $g(x) = \frac1{4bD} \int e^{-\lvert v \rvert / b - \lvert x - v \rvert / D} \, dv$. Ta cắt tích phân tại 0 và tại $x$. Với $A = e^{-x/b}$ và $B = e^{-x/D}$, ba phần là
$$ \frac{bD}{b + D} B , \qquad \frac{bD}{b - D} (A - B) , \qquad \frac{bD}{b + D} A . $$
Vậy $g(x) = \frac14 \Big( \frac{2b}{b^2 - D^2} A - \frac{2D}{b^2 - D^2} B \Big) = \frac{b A - D B}{2 (b^2 - D^2)}$. Mật độ của $V + Z$ tại $x$ là
$$ \frac{D^2}{b^2} \cdot \frac1{2D} B + \Big( 1 - \frac{D^2}{b^2} \Big) g(x) = \frac{D B}{2 b^2} + \frac{b A - D B}{2 b^2} = \frac1{2b} e^{-x/b} . $$
Do tính đối xứng, điều này cũng đúng với $x$ âm. Cặp này thay thế kênh ngược: $V$ là câu trả lời, $X = V + Z$ là chữ cái của nguồn, và $\mathbb{E} \lvert X - V \rvert = \mathbb{E} \lvert Z \rvert = D$.
:::

::: solution exr:ratd-iteration
1. Ta có $Z_{r_1}(x) = \frac12 (1 + \frac14) = \frac58$ với cả hai $x$. Các thừa số là $\frac85 (\frac23 + \frac13 \cdot \frac14) = \frac65$ và $\frac85 (\frac23 \cdot \frac14 + \frac13) = \frac45$. Vậy $r_2 = (\frac35, \frac25)$. Ngoài ra $F(r_1) = \log \frac85 = 0.6781$, và cận dưới là $\log \frac85 - \log \frac65 = \log \frac43 = 0.4150$.
2. Ta có $Z_{r_2}(0) = 0.6 + 0.1 = 0.7$ và $Z_{r_2}(1) = 0.15 + 0.4 = 0.55$. Vậy $F(r_2) = - \frac23 \log 0.7 - \frac13 \log 0.55 = 0.6305$.
3. Độ dốc của $h(p) - h(D)$ là $- \log \frac{1 - D}D$. Độ dốc này bằng $-2$ khi $D = \frac15$. Khi đó @eq:ratd-backward cho trọng số $r(1) = \frac{1/3 - 1/5}{3/5} = \frac29$. Với $r = (\frac79, \frac29)$, ta được $Z_r(0) = \frac79 + \frac1{18} = \frac56$ và $Z_r(1) = \frac7{36} + \frac29 = \frac5{12}$. Các thừa số là $\frac23 \cdot \frac65 + \frac13 \cdot \frac14 \cdot \frac{12}5 = 0.8 + 0.2 = 1$ và $\frac23 \cdot \frac14 \cdot \frac65 + \frac13 \cdot \frac{12}5 = 0.2 + 0.8 = 1$. Vậy $r$ là tốt nhất. Giá trị là $A(2) = \frac23 \log \frac65 + \frac13 \log \frac{12}5 = 0.5964$. Số này cũng bằng $h(\frac13) - h(\frac15) + 2 \cdot \frac15$.
:::

::: solution exr:ratd-over-erasure
1. Ta có $C = 0.7$. Phương trình $1 - h(D^*) = 0.7$ cho $D^* = 0.0532$.
2. Tỉ lệ sai là $0.3 \cdot \frac12 = 0.15$. Trong @ex:ccth-uncoded, một bit bị mất tốn 1, một bit sai bị cấm, và kênh xóa là kênh thử tốt nhất cho mức thiệt hại đó. Đối với tỉ lệ sai, kênh thử tốt nhất rải các sai số nhỏ lên mọi bit. Kênh xóa dồn toàn bộ thiệt hại vào 30 phần trăm số bit, và tại các bit đó, phép đoán không có giá trị gì.
3. Bây giờ hai lần dùng kênh mang được đến $1.4 \ge 1 = R(0)$ bit. Vậy với mỗi $\delta > 0$, các mã dài đạt được tỉ lệ sai không vượt quá $\delta$. Cách làm với hai bản sao làm mất một bit với xác suất 0.09, nên tỉ lệ sai của cách này là 0.045.
:::

::: solution exr:ratd-water
1. Số mũ là $\frac{\log e}{2 \theta} (2xc - c^2)$. Với một biến chuẩn, ta có $\mathbb{E} \, e^{tX} = e^{\sigma^2 t^2 / 2}$, bằng cách tách ra một bình phương đủ. Với $t = \frac c\theta$, ta được $\mathbb{E} \, 2^{s(X, c)} = \exp \big( \frac{\sigma^2 c^2}{2 \theta^2} - \frac{c^2}{2 \theta} \big) \le 1$, vì $\sigma^2 \le \theta$.
2. Gọi số thứ $i$ là *hoạt động* nếu $\sigma_i^2 > \theta$. Nếu số thứ $i$ hoạt động, lấy hàm $s_i(x, c) = \frac12 \log \frac{\sigma_i^2}\theta + \frac{\log e}2 \big( \frac{x^2}{\sigma_i^2} - \frac{(x - c)^2}\theta \big)$ của @eq:ratd-gaussian-score, với $\mathbb{E} \, 2^{s_i} = 1$. Với các số còn lại, lấy hàm của phần 1. Gọi $S$ là tổng trên cả $kn$ số. Mọi số đều độc lập, nên $\mathbb{E} \, 2^{S(X, c)} \le 1$ với mỗi từ $c$ của bảng. Như trong @thm:ratd-gaussian, điều này cho $\mathbb{E} \, S(X, c(X)) \le \log M$.

Gọi $E_i$ là sai số bình phương trung bình của số thứ $i$ trên các lần đo, nên $\sum_i E_i = E$. Trung bình của $s_i$ trên các lần đo là $\frac12 \log \frac{\sigma_i^2}\theta + \frac{\log e}{2 \theta} (\theta - E_i)$ nếu số thứ $i$ hoạt động, và là $\frac{\log e}{2 \theta} (\sigma_i^2 - E_i)$ với các số còn lại. Trong cả hai trường hợp, trung bình này là $\frac12 \log \frac{\sigma_i^2}{D_i} + \frac{\log e}{2 \theta} (D_i - E_i)$. Cộng theo $i$. Vì $\sum_i D_i = E = \sum_i E_i$, các số hạng cuối triệt tiêu, và $\frac{\log M}n \ge \sum_i \frac12 \log \frac{\sigma_i^2}{D_i}$.

3. Với mỗi số thứ $i$ hoạt động, cho số đó một tốc độ lớn hơn $\frac12 \log \frac{\sigma_i^2}\theta$ một chút, sao cho tổng các tốc độ không vượt quá tốc độ đã cho. Theo @thm:ratd-gaussian, có các mã với sai số $\theta = D_i$ với mọi $n$ đủ lớn. Với các số còn lại, trả lời 0, với sai số $\sigma_i^2 = D_i$ và không tốn bit nào. Lưu $n$ giá trị của mỗi số bằng mã riêng của số đó. Tổng các sai số không vượt quá $E$.
4. Ta có $\theta = \frac12$, vì $\frac12 + \frac12 + \frac14 = \frac54$. Số thứ nhất nhận $\frac12 \log 8 = 1.5$ bit, số thứ hai nhận $\frac12 \log 2 = 0.5$ bit, và số thứ ba không nhận bit nào. Tổng cộng là 2 bit cho mỗi lần đo.
:::

::: solution exr:ratd-two-steps
*Số thứ nhất.* Ta có $R(D_1) = 1 - h(D_1)$ và $D_1 > 0 = D_{\min}$. Vậy @cor:ratd-achievable cho một độ dài $m$ và một mã có không quá $m (1 - h(D_1) + \delta)$ bit và có tỉ lệ sai trung bình không vượt quá $D_1$. Gọi $c(X^m)$ là câu trả lời của mã này.

*Từ lỗi.* Đặt $Z^m = X^m \oplus c(X^m)$. Đặt $p_i = \mathbb{P}(Z_i = 1)$ và $\bar p = \frac1m \sum_i p_i \le D_1$. Nếu $\bar p \le D_2$ thì số thứ nhất là đủ cho cả hai khẳng định. Vậy giả sử $\bar p > D_2$.

*Một kênh thử cho cả khối.* Ta xem $Z^m$ là một chữ cái có $2^m$ giá trị, với thiệt hại là tỉ lệ bit sai. Cho $W$ là kênh thử tốt nhất của @thm:ratd-binary cho đồng xu có xác suất $\bar p \le \frac12$ và cho độ méo $D_2$. Gửi $m$ bit của $Z^m$ qua $m$ lần dùng độc lập của $W$. Với vị trí $i$, độ méo trung bình là một hàm bậc nhất của $p_i$. Vậy trung bình trên các vị trí chính là độ méo ứng với $\bar p$, tức là $D_2$. Theo @thm:cpty-n-letters, và vì thông tin là hàm lõm của phân phối đầu vào (@thm:mutu-concave-convex), ta có
$$ I(Z^m; \hat Z^m) \le \sum_{i=1}^m I(p_i, W) \le m \, I(\bar p, W) = m (h(\bar p) - h(D_2)) \le m (h(D_1) - h(D_2)) . $$
Bước cuối cùng dùng $\bar p \le D_1 \le \frac12$. Vậy hàm tốc độ theo độ méo của chữ cái khối, tại $D_2$, không vượt quá $m (h(D_1) - h(D_2))$.

*Số thứ hai.* Lấy $N$ khối. Các từ lỗi của chúng độc lập và có cùng một phân phối. Theo @thm:ratd-coding, với $N$ đủ lớn, có một mã có không quá $Nm (h(D_1) - h(D_2) + \delta)$ bit và có tỉ lệ khác nhau trung bình giữa $Z$ và câu trả lời $\hat Z$ không vượt quá $D_2 + \delta$. Bây giờ số thứ nhất là danh sách $N$ số của mã thứ nhất. Bộ giải mã có cả hai số trả lời $c(X) \oplus \hat Z$. Từ này khác $X$ tại đúng những vị trí mà $\hat Z$ khác $Z$. Vậy tỉ lệ sai của từ này không vượt quá $D_2 + \delta$. Độ dài là $n = Nm$.

*Chi phí.* Hai tốc độ có tổng $1 - h(D_2) + 2 \delta$. Tổng này là $R(D_2)$, sai khác $2 \delta$. Vậy trong giới hạn, đường vòng không tốn thêm gì. Với $D_1 = \frac14$ và $D_2 = 0.1$, các tốc độ là $0.189 + 0.342 = 0.531$.
:::

::: solution exr:ratd-linear
Bài tập này được soạn cho chương này, không lấy từ một cuốn sách nào.

1. Cho $a$ và $a'$ là hai từ $k$ bit khác nhau và đều khác từ toàn số 0, và gọi $aG$ là tổng của các $g_i$ có $a_i = 1$. Khi đó $aG$ có phân phối đều. Ta có thể đổi chỗ hai từ này, nên giả sử $a_i = 0$ và $a'_i = 1$ với một $i$ nào đó. Khi đó $a'G$ có phân phối đều với mỗi giá trị cố định của mọi $g_j$ còn lại, còn $aG$ chỉ phụ thuộc vào các $g_j$ còn lại này. Vậy $aG$ và $a'G$ độc lập. Gọi $N$ là số các $a \ne 0$ mà $aG$ cách $x$ không quá $Dn$. Số $N$ là tổng của $2^k - 1$ biến chỉ thị độc lập từng đôi, mỗi biến có trung bình $V$. Vậy $\mathbb{E} N = \mu$ và $\operatorname{Var} N \le \mu$. Theo @thm:chebyshev-inequality, $\mathbb{P}(N = 0) \le \frac{\operatorname{Var} N}{\mu^2} \le \frac1\mu$.
2. Đặt $t = \lfloor Dn \rfloor$ và $k = \lfloor nR \rfloor$. Theo @lem:aepr-type-class, $V \ge \frac{2^{n h(t/n) - n}}{(n + 1)^2}$. Vì $\frac tn \to D$ và $h$ liên tục, số $\mu \ge \frac12 \cdot 2^{k} V$ tăng không bị chặn. Với mỗi từ $x$, từ mã gần nhất có tỉ lệ sai không vượt quá $D$ nếu $N > 0$, và không vượt quá 1 trong trường hợp còn lại. Vậy tỉ lệ sai trung bình, lấy theo cả mã lẫn $x$, không vượt quá $D + \frac1\mu$. Có ít nhất một mã không vượt quá trung bình này.
3. Gọi $U$ là tập các từ không có từ mã nào ở gần. Mã mới là $K \cup (K + g)$. Một từ $y$ ở gần $K + g$ khi và chỉ khi $y + g$ ở gần $K$. Vậy $y$ là từ xấu đối với mã mới khi và chỉ khi $y \in U$ và $y + g \in U$. Với $g$ có phân phối đều, từ $y + g$ có phân phối đều. Vậy trung bình của tỉ lệ mới là $2^{-n} \sum_{y \in U} Q = Q^2$.
4. Gọi $j$ là số nguyên nhỏ nhất với $2^j > n$, và trước hết dùng $k_0 = \lfloor nR \rfloor - j$ từ ngẫu nhiên. Vì $j \le \log n + 1$, số $\mu$ vẫn tăng không bị chặn. Theo phần 1, trung bình của $Q$ không vượt quá $\frac1\mu \le \frac12$ với mọi $n$ đủ lớn. Vậy có một mã với $Q \le \frac12$. Theo phần 3, ta có thể thêm một từ sinh sao cho tỉ lệ mới không vượt quá $Q^2$. Sau $j$ bước như vậy, tỉ lệ không vượt quá $2^{-2^j} < 2^{-n}$. Tỉ lệ này là một bội của $2^{-n}$, nên bằng 0.
5. Với $k_0 = 506$, ta có $\mu \approx 2^{1.5} = 2.8$, nên có thể đạt được $Q \le 0.37$. Vì $2^{10} = 1024 > 1000$, thêm mười từ sinh là đủ. Vậy 516 từ sinh cho mỗi từ trong $2^{1000}$ từ một từ mã với nhiều nhất 110 bit sai. Theo phần đảo, không có mã nào có tính chất này mà dùng ít hơn $1000 (1 - h(0.11)) = 500.1$ bit.
:::

::: solution exr:ratd-die
1. Các câu trả lời 3 và 4 có trung bình $\frac{2 + 1 + 0 + 1 + 2 + 3}6 = 1.5$. Các câu trả lời 2 và 5 có trung bình $\frac{11}6$, còn 1 và 6 có trung bình $\frac{15}6$. Vậy $D_{\max} = 1.5$.
2. Ta dừng khi hai cận của $A(s)$ khác nhau không quá $10^{-7}$. Các điểm $(D, R)$ là $(1.4142, 0.0213)$, $(1.0000, 0.3333)$ và $(0.4222, 1.1419)$. Với độ dốc $-1$, phân phối hội tụ chậm, và các số $D$ và $R$ kém chính xác hơn $A(s)$. Chúng đúng đến khoảng ba chữ số. Với độ dốc $-\frac12$, chỉ có các câu trả lời 3 và 4 xuất hiện.
3. Cho $r = (0, \frac13, \frac16, \frac16, \frac13, 0)$ và $2^{-s} = \frac12$. Với $x = 1$, ta được $Z_r = \frac16 + \frac1{24} + \frac1{48} + \frac1{48} = \frac14$, với $x = 2$, ta được $\frac13 + \frac1{12} + \frac1{24} + \frac1{24} = \frac12$, và với $x = 3$, ta được $\frac16 + \frac16 + \frac1{12} + \frac1{12} = \frac12$. Ba giá trị còn lại suy ra từ tính đối xứng. Các thừa số là
$$ \begin{aligned} c_r(1) &= \frac16 \Big( 4 + 1 + \frac12 + \frac14 + \frac18 + \frac18 \Big) = 1 , \\ c_r(2) &= \frac16 \Big( 2 + 2 + 1 + \frac12 + \frac14 + \frac14 \Big) = 1 , \\ c_r(3) &= \frac16 \Big( 1 + 1 + 2 + 1 + \frac12 + \frac12 \Big) = 1 . \end{aligned} $$
Do tính đối xứng, mọi thừa số đều bằng 1, nên $r$ là tốt nhất (@thm:ratd-kkt). Khi đó $A(1) = \frac{2 \cdot 2 + 4 \cdot 1}6 = \frac43$. Kênh $W^r$ có các độ méo trung bình $\frac{19}{12}$, $\frac7{12}$, $\frac56$ với $x = 1, 2, 3$. Trung bình của ba số này bằng 1. Vậy $R(1) = \frac43 - 1 = \frac13$.
:::

::: solution exr:ratd-lean
Ta chứng minh $(1 - ab)^m \le 1 - a + a (1 - b)^m$ bằng quy nạp. Ở bước quy nạp, đặt $t = (1 - b)^m \in [0, 1]$ và nhân với $1 - ab \ge 0$. Vế phải mới $1 - a + a t (1 - b)$ không nhỏ hơn tích $(1 - ab)(1 - a + at)$, vì hiệu là $ab (1 - a)(1 - t) \ge 0$.

```lean
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic

theorem many_trials (a b : ℝ) (ha0 : 0 ≤ a) (ha1 : a ≤ 1)
    (hb0 : 0 ≤ b) (hb1 : b ≤ 1) (M : ℕ) :
    (1 - a * b) ^ M ≤ 1 - a + Real.exp (-b * M) := by
  have hb : 0 ≤ 1 - b := by linarith
  have hab : 0 ≤ 1 - a * b := by nlinarith
  have line : ∀ m : ℕ, (1 - a * b) ^ m ≤ 1 - a + a * (1 - b) ^ m := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
      have ht : (1 - b) ^ m ≤ 1 := pow_le_one₀ hb (by linarith)
      have hc : 0 ≤ a * b * (1 - a) :=
        mul_nonneg (mul_nonneg ha0 hb0) (by linarith)
      have h1 := mul_le_mul_of_nonneg_right ih hab
      rw [pow_succ, pow_succ]
      nlinarith [mul_nonneg hc (sub_nonneg.mpr ht)]
  have tail : (1 - b) ^ M ≤ Real.exp (-b * M) := by
    calc (1 - b) ^ M ≤ Real.exp (-b) ^ M :=
          pow_le_pow_left₀ hb (Real.one_sub_le_exp_neg b) M
      _ = Real.exp (-b * M) := by rw [← Real.exp_nat_mul, mul_comm]
  have h0 : 0 ≤ (1 - b) ^ M := pow_nonneg hb M
  nlinarith [line M, mul_nonneg (sub_nonneg.mpr ha1) h0]
```

Với $M = 0$, khẳng định nói rằng $1 \le 1 - a + 1$, và điều này đúng. Chứng minh không cần $M \ge 1$.
:::
