---
title: "Lời giải"
source: content/P5-information-theory/08-fano-converse/solutions.md
source_hash: "7a9ca187"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cnvs-opening
1. Dung lượng là $1 - 0.4 = 0.6$, nên 1000 lần dùng kênh mang không quá 600 bit về thông điệp. Còn lại ít nhất $700 - 600 = 100$ bit.
2. Một bộ giải mã luôn trả lời $00 \ldots 0$ cũng vượt qua phép thử này. Sai số của một mã là một phát biểu về mọi thông điệp, chẳng hạn là trung bình trên các thông điệp có xác suất như nhau.
3. Không nói gì cả. Tốc độ 0.5 nhỏ hơn 0.531, và các định lý chỉ nói về những tốc độ lớn hơn dung lượng. Các định lý không hứa rằng mã này tốt.
:::

::: answer chk:cnvs-inequality
1. Cận là $1 - \frac{2 + 1}{\log 32} = 1 - \frac35 = 0.4$.
2. Nhiều nhất là $h(\frac14) = 0.811$, vì $\log (2 - 1) = 0$. Một bản sao của bit, sai với xác suất $\frac14$, đạt được giá trị này.
3. Phép đoán không nhất thiết phải tốt. Phép đoán có thể sai thường xuyên hơn một phép đoán ngẫu nhiên. Với $k = 2$, hãy chọn chữ cái kia, khi đó sai số là $1 - e < \frac12$.
4. Hai phân phối chênh nhau $\frac12$ tại hai vị trí, nên $t = \frac12$. Cận là $h(\frac12) + \frac12 \log 2 = 1.5$. Cả hai entropy đều bằng 1, nên hiệu của chúng bằng 0. Hai phân phối cách xa nhau có thể có cùng entropy.
:::

::: answer chk:cnvs-codes
1. Số thông điệp là $M = 2^{10} = 1024$.
2. Ba bit đầu là $a = b = c = 1$. Khi đó $a + b$ và $a + c$ bằng 0 theo modulo 2, nhưng hai bit cuối là 1. Cả hai phép kiểm tra đều không thỏa mãn, nên bộ giải mã đảo bit $a$ và trả lời $(0, 1, 1)$.
3. Các sai số có tổng $100 \cdot 0.01 = 1$. Vậy sai số lớn nhất có thể bằng 1, nếu một thông điệp luôn sai và mọi thông điệp khác luôn đúng.
4. Bây giờ bộ giải mã chỉ đúng nếu không có bit nào sai, nên sai số là $1 - 0.9^5 = 0.410$. Câu trả lời là một thông điệp sai nếu mẫu các bit bị thay đổi là một trong 7 từ mã khác. Các từ mã này có trọng số 2, 2, 3, 3, 3, 3, 4. Xác suất là $2 \cdot 0.1^2 \cdot 0.9^3 + 4 \cdot 0.1^3 \cdot 0.9^2 + 0.1^4 \cdot 0.9 = 0.018$.
:::

::: answer chk:cnvs-converse
1. Cận còn lại là $1 - \frac{0.5}{0.8} = 0.375$.
2. Với $M = 2$, cận là $1 - 0 - 1 = 0$, nên cận không cho biết gì. Với $M = 1024$, cận là $1 - \frac1{10} = 0.9$. Mọi hàng của kênh bằng nhau, nên đầu ra không phụ thuộc vào thông điệp. Khi đó mỗi bộ giải mã đúng với xác suất trung bình cao nhất là $\frac1M$, và sai số nhỏ nhất là $1 - \frac1M$. Với hai giá trị của $M$, số này lần lượt là 0.5 và 0.999.
3. Trong bước $I(X^n; Y^n) \le nC$. Trong @ex:cpty-one-noise, bước này không đúng: ta có $C = 0$ cho một lần dùng kênh, nhưng một từ có thể mang $n - 1$ bit.
4. Mệnh đề cho $2C (1 - h(b)) \le C$, nên $h(b) \ge \frac12$. Mặt khác $h(0.11) = 0.49992 < \frac12$. Hàm $h$ tăng cho đến $\frac12$, nên $b > 0.11$.
:::

::: answer chk:cnvs-feedback
1. Bây giờ $Y_1 = X_1$ và $Y_2 = X_2 = Y_1$, nên $I(X^2; Y^2) = H(Y^2) = 1$, còn $2C = 2$. Bên gửi lãng phí lần dùng thứ hai, vì lần dùng này lặp lại điều mà bên nhận đã biết.
2. “Không”. Mọi hàng bằng nhau, nên $C = 0$, và khi có phản hồi, cận vẫn là $1 - \frac1{nR}$. Từ đầu ra hoàn toàn không phụ thuộc vào thông điệp.
3. Cần hơn ba lần dùng nếu chữ cái bị mất trong cả ba lần đầu. Xác suất là $0.4^3 = 0.064$.
4. “Có”. Các hàm $f_i$ có thể bỏ qua những đầu ra cuối cùng, nên phản hồi đến muộn là một trường hợp đặc biệt.
:::

::: answer chk:cnvs-strong-converse
1. Xác suất thành công không vượt quá $\frac{13^{10}}M = 2^{-10 \cdot 0.5} = \frac1{32}$.
2. Đó là bước dùng việc các số $Q(D_m)$ có tổng không vượt quá 1. Với các danh sách, tổng này có thể lớn đến $L$.
3. Cận là $2^{-10000 \cdot 0.1} + \frac1{10000 \cdot 0.01}$, bằng 0.01 sai khác một số rất nhỏ.
4. “Không”, định lý nói về trung bình. Một bộ giải mã luôn trả lời 1 thì luôn đúng với thông điệp 1. Nhưng chỉ một tỉ lệ nhỏ các thông điệp có thể có xác suất thành công lớn.
:::

::: answer chk:cnvs-minimax
1. Ở đây $s = 0.1$ và $\log M = 10$, nên cận là $0.1 \cdot (1 - \frac5{10}) = 0.05$.
2. Khi đó $I = 0$, và cận là $s (1 - \frac1{\log M})$. Dữ liệu không nói gì về chỉ số. Dù $T(Z)$ là gì, trong $M$ điểm cũng chỉ có nhiều nhất một điểm cách giá trị này một khoảng nhỏ hơn $s$. Vậy với mọi $j$, trừ nhiều nhất một giá trị, khoảng cách ít nhất là $s$, kể cả với một hàm ước lượng hằng.
3. Trong cận $\frac1{128} \cdot \frac d{\sqrt n}$, số $n$ trở thành $4n$. Vậy cận giảm đi một nửa.
:::

## Bài tập

::: solution exr:cnvs-fair-bit
1. Theo @thm:cnvs-fano với $k = 2$, ta có $H(X \mid Y) \le h(0.1) = 0.469$. Vậy $I(X; Y) \ge 1 - 0.469 = 0.531$.
2. Đó là đầu ra của kênh nhị phân đối xứng với nhiễu 0.1. Phép đoán tốt nhất là chính $Y$, và $H(X \mid Y) = h(0.1)$.
3. Nếu bit bị mất, phép đoán sai với xác suất $\frac12$. Vậy sai số là $\frac\alpha2$, và $\alpha = 0.2$. Khi đó $H(X \mid Y) = 0.2$, nhỏ hơn 0.469 rất nhiều. Ở đây bên nhận biết những phép đoán nào là không chắc chắn.
:::

::: solution exr:cnvs-hundred-words
1. Ta có $R = \frac{\log 100}{20} = \frac{6.644}{20} = 0.332$.
2. Số từ mã là $2^{10} = 1024$.
3. Ta cần $\frac{\log 100}n \ge \frac12$, nên $n \le 13.29$. Độ dài lớn nhất là 13.
:::

::: solution exr:cnvs-table-decoder
1. Theo @prop:cnvs-ml, lấy phần tử lớn nhất trong mỗi cột. Với $a$, đó là thông điệp 1 với 0.5, với $b$ là thông điệp 2 với 0.5, và với $c$ là thông điệp 3 với 0.4. Xác suất thành công là $\frac13 (0.5 + 0.5 + 0.4) = 0.467$, và sai số là 0.533.
2. Bây giờ ta so sánh tích của xác suất của thông điệp và phần tử tương ứng. Với $a$, các tích là 0.30, 0.04, 0.06. Với $b$, các tích là 0.18, 0.10, 0.06, và với $c$ là 0.12, 0.06, 0.08. Thông điệp 1 thắng trong mọi trường hợp. Bộ giải mã tốt nhất bỏ qua đầu ra, và đúng với xác suất 0.6.
:::

::: solution exr:cnvs-erasure-bound
1. Ta có $C = 0.6$, nên cận là $1 - \frac{0.6}{0.75} - \frac1{750} = 0.1987$.
2. Ở đây $M = 2^{10}$ và $R = 1$, và cận là $1 - 0.6 - 0.1 = 0.3$. Tính chính xác: một bit đến nơi thì đúng, và một bit bị mất được đoán đúng với xác suất $\frac12$. Vậy mỗi bit đúng với xác suất $1 - \frac\alpha2 = 0.8$, và cả khối đúng với xác suất $0.8^{10} = 0.107$. Sai số là 0.893.
:::

::: solution exr:cnvs-equality
1. Chứng minh của @thm:cnvs-fano có hai đánh giá. Đánh giá thứ nhất là $H(E \mid \hat X) \le H(E)$. Ở đây có đẳng thức khi và chỉ khi $E$ và $\hat X$ độc lập với nhau (@thm:entr-conditioning), tức là khi và chỉ khi sai số khi biết $\hat X = \hat x$ bằng $e$ với mỗi $\hat x$ có xác suất dương. Vì $0 < e$, biến cố $E = 1$ khi đó có xác suất dương với mỗi $\hat x$ như vậy. Đánh giá thứ hai là một đẳng thức khi và chỉ khi phân phối của $X$ khi biết $E = 1$ và $\hat X = \hat x$ có entropy $\log (k - 1)$ với mỗi $\hat x$ như vậy. Theo @thm:entr-bounds, phân phối này khi đó là phân phối đều trên $k - 1$ chữ cái khác. Hai điều kiện cùng nhau chính là khẳng định.
2. Cho $Y$ nhận giá trị $X$ với xác suất $1 - e$ và nhận mỗi chữ cái khác với xác suất $\frac e{k - 1}$, và cho $\hat X = Y$. Khi đó $H(X \mid Y) = H(X \mid \hat X)$. Cả $X$ và $Y$ đều có phân phối đều, nên khi biết $Y = y$, phân phối của $X$ là một hàng có cùng dạng, và ta áp dụng được phần 1.
:::

::: solution exr:cnvs-list
1. Theo @thm:mutu-data-processing, ta có $H(X \mid Y) \le H(X \mid \Lambda)$. Đặt $E = 1$ nếu $X \notin \Lambda$ và $E = 0$ trong trường hợp ngược lại. Như trong bài, ta có $H(X \mid \Lambda) = H(E \mid \Lambda) + H(X \mid E, \Lambda)$ và $H(E \mid \Lambda) \le h(e)$. Nếu $E = 0$, thì $X$ là một trong $L$ chữ cái của danh sách. Nếu $E = 1$, thì $X$ là một trong $k - L$ chữ cái khác. Vậy $H(X \mid E, \Lambda) \le (1 - e) \log L + e \log (k - L)$.
2. Ta dùng $h(e) \le 1$ và $k - L \le M$. Khi đó $\log M - I(X; Y) \le 1 + \log L + e (\log M - \log L)$. Giải theo $e$.
3. Cận là $1 - \frac{3 + 1}{\log 100} = 1 - \frac4{6.644} = 0.398$.
:::

::: solution exr:cnvs-best-error
1. Cố định một giá trị $y$ có xác suất dương, và gọi $\mu$ là xác suất lớn nhất của một chữ cái khi biết $Y = y$. Mỗi chữ cái có xác suất dương thỏa mãn $\log \frac1{p(x \mid y)} \ge \log \frac1\mu$, nên $H(X \mid Y = y) \ge \log \frac1\mu$. Mặt khác $-\ln \mu \ge 1 - \mu$, nên $\log \frac1\mu \ge (1 - \mu) \log e$. Ở đây $1 - \mu$ là sai số của phép đoán tốt nhất với $y$ này. Lấy trung bình theo $y$, ta được $H(X \mid Y) \ge e^* \log e$. Chứng minh không hề đếm số chữ cái. Với một bảng chữ cái đếm được, xác suất lớn nhất $\mu$ vẫn tồn tại, vì với mỗi số dương, chỉ có hữu hạn chữ cái có thể có xác suất lớn hơn số đó.
2. Đặt $X_1 = 0$. Với $n \ge 2$, cho $X_n = 0$ với xác suất $1 - \frac1n$, và trong trường hợp ngược lại cho $X_n$ có phân phối đều trên $\{1, \ldots, 2^{n^2}\}$. Phép đoán 0 có sai số $\frac1n$. Các chữ cái khác 0 đóng góp $\frac1n \log (n \, 2^{n^2}) \ge \frac1n \cdot n^2 = n$ vào entropy. Vậy $H(X_n) \ge n$.
3. Cận của định lý chứa $\log (k - 1)$, và ở đây $k = 2^{n^2} + 1$ tăng theo $n$. Phân phối của $X_n$ có khoảng cách $\frac1n$ đến phân phối tập trung tại chữ cái 0. Vậy trên một bảng chữ cái vô hạn, các phân phối có thể hội tụ theo biến phân toàn phần trong khi các entropy của chúng dần tới $\infty$.
:::

::: solution exr:cnvs-average-maximal
1. Nếu $a = 0$, thì mọi sai số bằng 0, và ta giữ lại $\lceil \frac M2 \rceil$ thông điệp bất kỳ. Cho $a > 0$. Nếu có $M'$ thông điệp có sai số lớn hơn $2a$, thì tổng của các sai số là $Ma \ge M' \cdot 2a$, và bất đẳng thức là ngặt nếu $M' > 0$. Vậy $M' < \frac M2$, và hơn $\frac M2$ thông điệp có sai số không vượt quá $2a$. Giữ lại $\lceil \frac M2 \rceil$ thông điệp trong số đó cùng với các từ mã của chúng. Nếu bộ giải mã cũ nêu một thông điệp đã bị bỏ, thì bộ giải mã mới trả lời 0. Sai số của các thông điệp được giữ lại không thay đổi.
2. Cho các mã $(n, M_n)$ với $M_n \ge 2^{nR}$ có các sai số trung bình $a_n \to 0$, và cho $0 \le R' < R$. Theo phần 1, có các mã với ít nhất $2^{nR - 1}$ thông điệp và sai số lớn nhất không vượt quá $2a_n \to 0$. Với $n \ge \frac1{R - R'}$, ta có $nR - 1 \ge nR'$. Với hữu hạn giá trị $n$ nhỏ hơn, lấy một mã bất kỳ có đủ thông điệp. Vậy $R'$ đạt được. Ngược lại, một tốc độ đạt được có các sai số trung bình dần tới 0, vì trung bình không vượt quá giá trị lớn nhất.
:::

::: solution exr:cnvs-source
1. Gọi $F$ là tệp. Phép đoán được tạo ra từ $F$, nên $X^n \to F \to \hat X^n$ là một bộ ba Markov. Bảng chữ cái của $X^n$ có $k^n$ chữ cái. Theo @thm:cnvs-fano, ta có $H(X^n \mid F) \le 1 + e \, n \log k$. Ta cũng có $H(X^n) = nH$ và $I(X^n; F) \le H(F) \le nR$. Vậy $nH \le nR + 1 + e \, n \log k$.
2. Ta có $h(0.11) = 0.4999$ và $\log k = 1$. Cận là $0.4999 - 0.4 - 0.001 = 0.0989$.
:::

::: solution exr:cnvs-erasure-feedback
1. Biến $S_k$ là tổng của $k$ biến hình học độc lập với tham số $1 - \alpha$. Mỗi biến có trung bình $\frac1{1 - \alpha}$ và phương sai $\frac\alpha{(1 - \alpha)^2}$. Vậy trung bình của tổng là $\frac k{1 - \alpha}$ và phương sai là $\frac{k \alpha}{(1 - \alpha)^2}$.
2. Truyền sai có nghĩa là $S_k > n$. Khi đó khoảng cách đến trung bình lớn hơn $n - \frac k{1 - \alpha} \ge \frac{n (1 - \alpha - R)}{1 - \alpha} > 0$. Theo @thm:chebyshev-inequality, xác suất này không vượt quá
$$ \frac{k \alpha}{(1 - \alpha)^2} \cdot \frac{(1 - \alpha)^2}{n^2 (1 - \alpha - R)^2} \le \frac{\alpha R}{n (1 - \alpha - R)^2} . $$
Vậy khi có phản hồi, mọi tốc độ nhỏ hơn dung lượng $1 - \alpha$ đều đạt được bằng kế hoạch đơn giản này.
3. Cận là $\frac{0.4 \cdot 0.5}{1000 \cdot 0.01} = 0.02$. Với $R = 0.7 > C = 0.6$, mỗi mã có phản hồi có sai số ít nhất là $1 - \frac{0.6}{0.7} - \frac1{700} = 0.141$.
:::

::: solution exr:cnvs-uniform-gap
1. Ta có $D(p \,\Vert\, u) = \sum_x p(x) \log (k \, p(x)) = \log k - H(p)$. Cận dưới là @thm:mutu-pinsker. Cận trên là @thm:cnvs-continuity, vì $H(u) = \log k$.
2. Trong phần 2 của @exr:mutu-chi-square, lấy $q = u$ và $q_0 = \frac1k$.
3. Cận dưới là $\frac{0.0002}{\ln 2} = 0.00029$. Các cận trên là $h(0.01) + 0.01 \log 3 = 0.0966$ và $\frac{8 \cdot 0.0001}{\ln 2} = 0.00115$. Gần phân phối đều, cận trên thứ hai tốt hơn nhiều, vì entropy bằng phẳng tại giá trị lớn nhất của nó. Cận của định lý về tính liên tục còn phải dùng được cho các phân phối gần một phân phối tập trung tại một chữ cái, nơi entropy dốc.
:::

::: solution exr:cnvs-noisy-scale
1. Thông điệp $m$ là số thứ tự của đồng xu nặng, nên $M = N$. Kế hoạch và các kết quả trước đó quyết định đồng xu nào nằm trên đĩa nào. Vậy cùng với $m$, chúng quyết định câu trả lời đúng: “trái”, “phải” hoặc “bằng nhau”. Đây là chữ cái đầu vào $x_i = f_i(m, y^{i-1})$. Chữ cái đầu ra là kết quả mà cân cho thấy.
2. Kênh có ba chữ cái, và mỗi hàng có các phần tử $1 - \varepsilon, \frac\varepsilon2, \frac\varepsilon2$ theo một thứ tự nào đó. Entropy của mỗi hàng là $h(\varepsilon) + \varepsilon$. Kênh này đối xứng, nên $C = \log 3 - h(\varepsilon) - \varepsilon$ theo @thm:cpty-symmetric. Với $\varepsilon = 0.1$, số này là $1.585 - 0.469 - 0.1 = 1.016$.
3. Theo @thm:cnvs-feedback, ta có $0.1 \ge 1 - \frac{nC + 1}{\log 1000}$. Vậy $n \ge \frac{0.9 \cdot 9.966 - 1}{1.016} = 7.84$, và cần ít nhất 8 lần cân. Khi cân không có sai số, $n$ kết quả phân biệt được không quá $3^n$ đồng xu, và $3^6 = 729 < 1000$. Vậy cần ít nhất 7 lần cân nếu câu trả lời phải luôn đúng.
:::

::: solution exr:cnvs-good-bits
1. Nếu bit thứ $j$ sai, thì khối sai, nên $b_j \le e$, và trung bình thỏa mãn $b \le e$. Theo @thm:union-bound, ta có $e \le \sum_j b_j = kb$.
2. Ta có $e = 1 - 0.999^{1000} = 0.632$. Cận $kb$ là 1.
3. Sai số bit vẫn là $b$, vì tính trung bình, mỗi phần có cùng tỉ lệ bit sai. Các phần dùng kênh một cách độc lập, nên tất cả đều đúng với xác suất $(1 - e)^N$. Sai số khối là $1 - (1 - e)^N$, và dần tới 1 nếu $e > 0$. Vậy câu trả lời là “có”. Một sai số khối gần 1 có thể chỉ có nghĩa là các thông điệp dài có một vài bit sai. Với tốc độ lớn hơn dung lượng, @prop:cnvs-bit-error nói nhiều hơn, vì khi đó chính các bit cũng sai nhiều.
:::

::: solution exr:cnvs-strong-feedback
Cố định thông điệp $m$. Khi đó $X_i = f_i(m, Y^{i-1})$ là một hàm của các đầu ra trước đó, và từ đầu ra có phân phối $P(y^n \mid m)$ của @eq:cnvs-feedback-law. Cho $g$ là một hàm bất kỳ của $y^{i-1}$. Khi biết $Y^{i-1} = y^{i-1}$, chữ cái $x = X_i$ là cố định và $Y_i$ có phân phối $W_x$, nên
$$ \mathbb{E}[g(Y^{i-1}) U_i] = \sum_{y^{i-1}} \mathbb{P}(Y^{i-1} = y^{i-1}) \, g(y^{i-1}) \sum_y W(y \mid x) \big( i(x; y) - D(W_x \,\Vert\, q^*) \big) = 0 , $$
vì tổng bên trong là trung bình của $i(x; Y)$ trừ đi chính nó. Các số hạng với $W(y \mid x) = 0$ được bỏ đi. Với $g = 1$, đẳng thức này nói rằng $\mathbb{E}[U_i] = 0$. Với $j < i$, biến $U_j$ là một hàm của $Y^{i-1}$, nên $g = U_j$ cho $\mathbb{E}[U_j U_i] = 0$. Cùng tổng đó với bình phương cho $\mathbb{E}[U_i^2] \le V$. Vậy $U_1 + \cdots + U_n$ có trung bình 0 và phương sai không vượt quá $nV$.

Gọi $B_m$ là tập các từ có $P(y^n \mid m) > 2^{n (C + \delta)} Q(y^n)$. Trên tập này $\sum_i i(X_i; Y_i) > n (C + \delta)$. Vì $D(W_{X_i} \,\Vert\, q^*) \le C$ với mỗi $i$, nên $\sum_i U_i > n \delta$. Theo @thm:chebyshev-inequality, xác suất của $B_m$ không vượt quá $\frac V{n \delta^2}$. Ngoài $B_m$, lập luận cũ vẫn dùng được: tổng trên $D_m$ không vượt quá $2^{n (C + \delta)} Q(D_m)$, và các số $Q(D_m)$ có tổng không vượt quá 1.
:::

::: solution exr:cnvs-exponent
1. Trong chứng minh của @thm:cnvs-strong-converse, các biến $i(x_i; Y_i)$ độc lập với nhau, và mỗi biến nằm trong một đoạn có độ dài $c$. Theo @thm:hoeffding, xác suất để tổng của chúng lớn hơn trung bình của tổng ít nhất $n \delta$ không vượt quá $e^{-2 (n \delta)^2 / (n c^2)} = e^{-2 n \delta^2 / c^2}$. Cận này thay cho cận Chebyshev, và không có gì khác thay đổi.
2. Lấy một $\delta$ bất kỳ với $0 < \delta < R - C$, và gọi $E$ là số nhỏ hơn trong hai số $R - C - \delta$ và $\frac{2 \delta^2 \log e}{c^2}$. Cả hai số đều dương. Với nhiễu 0.1, hai giá trị của $i$ chênh nhau $c = \log 9 = 3.170$. Với $R = 0.75$, khe hở là $R - C = 0.219$. Hai số trên bằng nhau khi $\delta = 0.2067$, và khi đó $E = 0.01227$. Với $n = 1000$, cận là $2 \cdot 2^{-12.27} = 0.00041$. Bảng trong bài cho 0.0214, lớn hơn khoảng 50 lần.
3. Cho mã có $M_0 = 2^{n R_0}$ thông điệp. Thêm các thông điệp với những từ mã bất kỳ cho đến khi có $M = 2^{nR}$ thông điệp (làm tròn lên thành số nguyên, với $R$ là tốc độ chính xác). Bộ giải mã giữ nguyên và không bao giờ nêu một thông điệp mới. Mỗi thông điệp cũ có xác suất thành công ít nhất là $\frac12$. Vậy xác suất thành công trung bình ít nhất là $\frac{M_0}M \cdot \frac12 = \frac12 \cdot 2^{-n (R - R_0)}$. Chương 9 cho các mã như vậy với mỗi $R_0 < C$ và mọi $n$ lớn.
:::

::: solution exr:cnvs-state-feedback
1. Cho thông điệp $m$ có phân phối đều và gọi $X_i$ là chữ cái đầu vào thứ $i$. Gọi $\lambda_i$ là xác suất để $X_i$ là 0 hoặc 1. Giả sử trạng thái là $A$. Đầu ra là một hàm của từ đầu vào, nên $I(m; Y^n) \le H(Y^n) \le \sum_i H(Y_i)$. Chữ cái $Y_i$ là ? với xác suất $1 - \lambda_i$, và trong trường hợp ngược lại là một trong hai chữ cái, nên $H(Y_i) \le h(\lambda_i) + \lambda_i$. Trong trạng thái $B$, theo cùng cách đó, ta được $h(\lambda_i) + 1 - \lambda_i$. Mã không phụ thuộc vào trạng thái, nên các số $\lambda_i$ là như nhau. Gọi $I_A$ và $I_B$ là hai giá trị của $I(m; Y^n)$. Khi đó
$$ \frac{I_A + I_B}2 \le \sum_{i=1}^n \Big( h(\lambda_i) + \frac12 \Big) \le \frac32 n . $$
Gọi $e_A$ và $e_B$ là các sai số trung bình trong hai trạng thái. Theo @cor:cnvs-uniform-guess trong mỗi trạng thái, sai số trung bình thỏa mãn $\frac12 (e_A + e_B) \ge 1 - \frac{3n/2 + 1}{nR}$. Với $R > \frac32$, sai số này không dần tới 0.
2. Cho $n$ chẵn. Chọn một mẫu gồm $\frac n2$ vị trí cho các chữ cái 0, 1 và $\frac n2$ vị trí cho các chữ cái 2, 3. Chọn thêm một từ $w$ gồm $\frac n2$ bit. Gửi $w$ tại các vị trí loại thứ nhất dưới dạng 0 và 1, và gửi cũng từ $w$ đó tại các vị trí loại thứ hai dưới dạng 2 và 3. Trong mỗi trạng thái, bên nhận thấy những vị trí nào bị mất, nên biết được mẫu, và $w$ đến nơi tại các vị trí kia. Không có sai số nào. Số thông điệp là $\binom n{n/2} 2^{n/2}$. Số lớn nhất trong $n + 1$ hệ số nhị thức ít nhất là $\frac{2^n}{n + 1}$, nên tốc độ ít nhất là $\frac32 - \frac1n \log (n + 1)$. Với $n$ lẻ, không dùng chữ cái cuối cùng. Vậy mỗi tốc độ nhỏ hơn $\frac32$ đều đạt được. (Với $n$ nhỏ, lấy một mã bất kỳ có đủ thông điệp.)
3. *Một mã.* Trước hết gửi chữ cái 0. Phản hồi là 0 trong trạng thái $A$ và ? trong trạng thái $B$, nên từ đó cả hai bên biết trạng thái. Trong trạng thái $A$, các chữ cái 0, 1, 2 cho các đầu ra 0, 1, ?, và trong trạng thái $B$, các chữ cái 2, 3, 0 cho 2, 3, ?. Đây là ba chữ cái không có sai số. Vậy có thể có $3^{n - 1}$ thông điệp, và tốc độ là $\frac{n - 1}n \log 3$. *Cận.* Trong mỗi trạng thái, đầu ra chỉ có ba chữ cái có thể có trong mỗi lần dùng, nên $I(m; Y^n) \le H(Y^n) \le n \log 3$, kể cả khi có phản hồi. @cor:cnvs-uniform-guess trong mỗi trạng thái chỉ ra rằng không tốc độ nào lớn hơn $\log 3$ đạt được.

Đối với một bên gửi không có phản hồi, chữ cái thứ ba ? bị mất tác dụng, vì bên gửi không biết những chữ cái nào tạo ra ký hiệu này.
:::

::: solution exr:cnvs-random-codes
Chúng tôi dùng bộ sinh PCG của gói `math/rand/v2` trong Go với hạt giống $(8, 10)$, khởi động lại với mỗi $M$. Các số được kiểm tra trong `examples/P5/converse/`.

1. Các tốc độ là 0.5, 0.6 và 0.8. Bảng sau cho các sai số trung bình và các cận dưới.

| $M$ | sai số trung bình | cận của @cor:cnvs-bsc |
| --- | --- | --- |
| 32 | 0.256 | $-0.262$ |
| 64 | 0.358 | $-0.052$ |
| 256 | 0.581 | 0.211 |

2. Cận chỉ cho biết điều gì đó với tốc độ cuối cùng, và ngay cả khi đó cận cũng nhỏ hơn sai số thật rất nhiều. Với một mã ngắn như vậy, số hạng $\frac1{nR}$ làm cận giảm quá nhiều.
3. Độ dài 10 là ngắn. Xác suất để có hai bit trở lên bị thay đổi là $1 - 0.9^{10} - 10 \cdot 0.1 \cdot 0.9^9 = 0.264$. Với $M = 32$, tính trung bình một tập $D_m$ có 32 từ. Một từ mã có 10 từ ở khoảng cách 1 và 45 từ ở khoảng cách 2. Một tập gồm 32 từ chứa từ mã và 10 từ này chỉ còn chỗ cho nhiều nhất 21 trong số 45 từ kia. Dung lượng là một phát biểu về các mã dài.
:::

::: solution exr:cnvs-lean-converse
Ba giả thiết cho $nR \le 1 + e \, nR + nC$. Ta chia cho $nR > 0$.

```lean
import Mathlib.Tactic

theorem weak_converse_arith (n R C H I e : ℝ) (hn : 0 < n) (hR : 0 < R)
    (hsplit : n * R ≤ H + I) (hfano : H ≤ 1 + e * (n * R))
    (hinfo : I ≤ n * C) : 1 - C / R - 1 / (n * R) ≤ e := by
  have hnR : 0 < n * R := mul_pos hn hR
  have h : 1 - C / R - 1 / (n * R) = (n * R - n * C - 1) / (n * R) := by
    field_simp
  rw [h, div_le_iff₀ hnR]
  linarith
```
:::
