---
title: "Lời giải"
source: content/P5-information-theory/01-entropy-chain-rule/solutions.md
source_hash: "1212e49b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:entr-opening
1. Hỏi về các con ngựa có xác suất $\frac12$, $\frac14$ và $\frac18$ theo thứ tự này. Số câu hỏi là 1, 2, 3 và 3, và trung bình là $\frac12 + \frac24 + \frac38 + \frac38 = 1.75$. Tổng có cùng các số hạng, nên tổng cũng bằng 1.75.

2. Phương pháp A cần đúng 3 câu hỏi cho mỗi con ngựa thắng cuộc, nên trung bình là 3. Câu trả lời đầu tiên là “có” với xác suất $\frac{15}{16}$. Câu trả lời này dễ đoán, nên câu hỏi cho biết rất ít.

3. Câu trả lời là “không” với xác suất $\frac{15}{16}$. Câu hỏi này hầu như luôn để lại bốn con ngựa từ 1 đến 4.
:::

::: answer chk:entr-variables
1. Chia hàng đầu tiên cho 0.5: các xác suất của 1, 2 và 3 là 0.6, 0.2 và 0.2.

2. Chỉ có một phân phối, với xác suất 1 cho chữ cái $x_0$. Biến này độc lập với mỗi biến khác $Y$, vì $\mathbb{P}(X = x_0, Y = y) = \mathbb{P}(Y = y)$.

3. Nếu $p(x^n) = 0$, thì một phần đầu $x^{i-1}$ của từ có thể có xác suất 0. Khi đó $p(x_i \mid x^{i-1})$ không được định nghĩa.
:::

::: answer chk:entr-entropy
1. Entropy là $\frac12 \cdot 1 + \frac14 \cdot 2 + \frac18 \cdot 3 + \frac18 \cdot 3 = 1.75$ bit.

2. Vế trái là $\log 2 = 1$. Vế phải là $\frac12 \log 4 + \frac12 \log 4 = 2$. Hai chữ cái ở ngoài giá không có mặt trong các tổng, nhưng chúng chiếm một nửa tổng của $q$.

3. Một trong các giá trị có xác suất 1.

4. Có. Một lần tung đồng xu cân đối có 1 bit. Lấy một biến có một nghìn giá trị, trong đó một giá trị có xác suất 0.999, và mỗi giá trị khác có xác suất $0.001/999$. Entropy là $0.999 \log \frac1{0.999} + 0.001 \log 999000 = 0.0014 + 0.0199 = 0.021$.
:::

::: answer chk:entr-chain-rule
1. Biến $Y$ là một hàm của $X$, nên $H(Y \mid X) = 0$ và $H(X, Y) = H(X) = \log 6 = 2.585$. Vì $H(Y) = 1$, phần 1 cho $H(X \mid Y) = 1.585 = \log 3$: khi biết $Y$, ba kết quả có xác suất bằng nhau.

2. Có, theo phần 1, vì $H(Y \mid X)$ là một trung bình của các entropy nên ít nhất là 0.

3. Khi đó $X_i$ là một hàm của $X_1$ với mỗi $i$, và $H(X^n) = 1$ với mỗi $n \ge 1$. Công thức của ví dụ cũng cho kết quả này, vì $h(1) = 0$.
:::

::: answer chk:entr-conditioning
1. Vế trái là $H(X \mid Y) = 0$, và vế phải là $H(X) = 1$.

2. Không. Nếu có, trung bình $H(X \mid Y)$ sẽ lớn hơn $H(X)$, trái với @thm:entr-conditioning.

3. Phép bình phương là đơn ánh trên giá khi và chỉ khi $-1$ và $1$ không cùng nằm trong giá. Vậy điều kiện là $p(-1) = 0$ hoặc $p(1) = 0$.

4. Không. Hai lần tung độc lập có entropy $1 + 1 = 2$ (@cor:entr-subadditivity).
:::

::: answer chk:entr-axioms
1. Lấy một chữ cái đó và tám chữ cái còn lại làm hai nhóm: $H = 1 + \frac12 \cdot 0 + \frac12 \log 8 = 2.5$.

2. Phân phối của các nhóm tập trung tại một chữ cái, và phân phối bên trong nhóm cũng vậy. Vậy giá trị $F$ này thỏa mãn $F = F + 1 \cdot F$, và $F = 0$.

3. Tính liên tục không được thỏa mãn. Phân phối $(1 - t, t)$ có giá trị $\log 2 = 1$ với mỗi $t$ thỏa mãn $0 < t < 1$, nhưng có giá trị 0 với $t = 0$. Quy tắc nhóm cũng không được thỏa mãn: với $(\frac12, \frac14, \frac14)$ giá trị là $\log 3$, nhưng hai bước cho $1 + \frac12$.
:::

::: answer chk:entr-concavity
1. Cả hai phân phối có entropy 0, nên cận dưới là 0 và cận trên là $h(\frac14) = 0.811$. Hai giá rời nhau, nên entropy của hỗn hợp bằng cận trên.

2. Hỗn hợp với $\lambda = \frac12$ là $(\frac12, \frac12)$, có entropy 1. Theo @thm:entr-concave, $1 \ge \frac12 h(p) + \frac12 h(1 - p) = h(p)$.

3. Hai chữ cái đổi xác suất cho nhau, và entropy giữ nguyên.
:::

::: answer chk:entr-coins
1. Gốc có một lá mang chữ cái thứ nhất và một nút thứ hai. Nút này có một lá mang chữ cái thứ hai và một nút thứ ba, còn nút thứ ba có hai lá mang hai chữ cái cuối. Độ sâu trung bình là $\frac12 + \frac24 + \frac38 + \frac38 = 1.75$, bằng entropy của phân phối.

2. Các chữ số của $\frac38$ cho $\frac24 + \frac38 = \frac78$, và các chữ số của $\frac58$ cho $\frac12 + \frac38 = \frac78$. Trung bình là 1.75 lần tung, trong khi entropy là 0.954.

3. Bất đẳng thức ngặt $p < 2^{-(m-1)}$ sẽ không đúng với dạng vô hạn. Với $p = \frac12 = 0.0111\ldots$, chữ số 1 đầu tiên ở vị trí $m = 2$, và $p = 2^{-(m-1)}$. Dạng vô hạn cũng cho các cây lớn hơn: với phân phối $(\frac12, \frac12)$, dạng này cần trung bình 3 lần tung, chứ không phải 1.
:::

## Bài tập

::: solution exr:entr-loaded-die
Theo định nghĩa, $H = \frac12 \log 2 + 5 \cdot \frac1{10} \log 10 = \frac12 + \frac12 \cdot 3.322 = 2.161$ bit.

Với quy tắc nhóm, lấy các nhóm $\{6\}$ và $\{1, 2, 3, 4, 5\}$. Mỗi nhóm có tổng $\frac12$, và phân phối trong nhóm thứ hai là phân phối đều trên năm chữ cái. Vậy $H = 1 + \frac12 \log 5 = 1 + 1.161 = 2.161$. Vì $\log 6 = 2.585$, nên entropy này thấp hơn $\log 6$ một lượng 0.424 bit.
:::

::: solution exr:entr-heads
Với hai lần tung, phân phối là $(\frac14, \frac12, \frac14)$, và $H(K) = \frac14 \cdot 2 + \frac12 \cdot 1 + \frac14 \cdot 2 = 1.5$.

Với ba lần tung, phân phối là $(\frac18, \frac38, \frac38, \frac18)$, và $H(K) = \frac28 \cdot 3 + \frac68 \log \frac83 = 0.75 + 0.75 \cdot 1.415 = 1.811$.

Số mặt ngửa là một hàm của từ gồm các lần tung, và hàm này không phải là đơn ánh: hai từ $HT$ và $TH$, với H là ngửa và T là sấp, có cùng số mặt ngửa. Vậy theo @prop:entr-functions, $H(K)$ nhỏ hơn entropy của từ, tức là nhỏ hơn 2 hoặc 3.
:::

::: solution exr:entr-function-equality
Phép lập phương là đơn ánh, nên $H(X^3) = H(X) = \log 5 = 2.322$.

Bình phương nhận các giá trị 0, 1 và 4 với các xác suất $\frac15$, $\frac25$, $\frac25$. Vậy $H(X^2) = \frac15 \log 5 + \frac45 \log \frac52 = 1.522$. Theo @prop:entr-functions, $H(X \mid X^2) = 2.322 - 1.522 = 0.8$. Định nghĩa cho cùng kết quả: với xác suất $\frac45$ bình phương là 1 hoặc 4, và khi đó dấu của $X$ là một bit cân đối.

Dấu bằng xảy ra khi và chỉ khi phép bình phương là đơn ánh trên giá. Vậy điều kiện là nhiều nhất một trong hai số $1$ và $-1$ có xác suất dương, và nhiều nhất một trong hai số $2$ và $-2$ có xác suất dương.
:::

::: solution exr:entr-sum-pair
Ánh xạ $(x, y) \mapsto (x, x + y)$ là đơn ánh, vì $y = (x + y) - x$. Vậy $H(X, X + Y) = H(X, Y)$ theo @prop:entr-functions, và số này bằng $H(X) + H(Y)$ do tính độc lập.

Với hai con xúc xắc, $H(X, X + Y) = 2 \log 6 = 5.170$. Quy tắc dây chuyền cho $H(X \mid X + Y) = H(X, X + Y) - H(X + Y) = 5.170 - 3.274 = 1.896$ bit.
:::

::: solution exr:entr-submodular
Theo quy tắc dây chuyền, $H(X, Y, Z) - H(Y, Z) = H(X \mid Y, Z)$ và $H(X, Y) - H(Y) = H(X \mid Y)$. Vậy khẳng định là $H(X \mid Y, Z) \le H(X \mid Y)$, tức là phần 2 của @thm:entr-conditioning.

Dấu bằng xảy ra khi và chỉ khi với mỗi $y$ có $p(y) > 0$, các biến $X$ và $Z$ độc lập dưới phân phối có điều kiện khi biết $Y = y$.
:::

::: solution exr:entr-twelve-coins
1. Gọi $X$ là trường hợp xảy ra, có phân phối đều trên 24 giá trị. Các kết quả $R_1$ và $R_2$ của hai lần cân đều có ba giá trị, kể cả khi lần cân thứ hai phụ thuộc vào kết quả thứ nhất. Vậy $H(R_1, R_2) \le \log 9$ theo @thm:entr-bounds. Nếu các kết quả này xác định $X$, thì $X$ là một hàm của $(R_1, R_2)$, và $\log 24 = H(X) \le \log 9$, điều này sai.

2. Sau lần cân đầu tiên còn lại hai lần cân. Hai lần cân này có nhiều nhất 9 cặp kết quả, nên sau mỗi kết quả của lần cân đầu tiên chỉ có thể còn nhiều nhất 9 trường hợp. Giả sử lần cân đầu tiên so sánh hai nhóm có số đồng xu khác nhau, và độ chênh lệch khối lượng nhỏ hơn khối lượng của một đồng xu thật. Khi đó bên có nhiều đồng xu hơn đi xuống trong cả 24 trường hợp. Vậy còn lại 24 trường hợp, nhiều hơn 9. Do đó cả hai nhóm có cùng số đồng xu $k$. Kết quả “bên trái nặng hơn” để lại $2k$ trường hợp: một đồng xu nặng ở bên trái, hoặc một đồng xu nhẹ ở bên phải. Kết quả “bằng nhau” để lại $2(12 - 2k)$ trường hợp của các đồng xu khác. Vậy $2k \le 9$ và $24 - 4k \le 9$. Bất đẳng thức thứ nhất cho $k \le 4$, và bất đẳng thức thứ hai cho $k \ge 3.75$. Do đó $k = 4$.

3. Đánh số các đồng xu từ 1 đến 12, và so sánh

- lần thứ nhất: 1, 2, 3, 4 với 5, 6, 7, 8;
- lần thứ hai: 1, 9, 10, 11 với 3, 4, 7, 8;
- lần thứ ba: 4, 7, 11, 12 với 2, 6, 8, 9.

Viết $+$ nếu bên trái nặng hơn, $-$ nếu bên phải nặng hơn, và 0 nếu bằng nhau. Nếu lần lượt từng đồng xu từ 1 đến 12 là đồng xu nặng, thì ba kết quả là
$$ {+}{+}0, \; {+}0{-}, \; {+}{-}0, \; {+}{-}{+}, \; {-}00, \; {-}0{-}, \; {-}{-}{+}, \; {-}{-}{-}, \; 0{+}{-}, \; 0{+}0, \; 0{+}{+}, \; 00{+} . $$
Với một đồng xu nhẹ, mọi dấu đều đảo ngược. Tổng cộng 24 từ, gồm 12 từ này và 12 từ đảo dấu của chúng, đôi một khác nhau, nên các kết quả nêu tên đồng xu giả và cho biết đồng xu đó nặng hay nhẹ. Chương trình kiểm tra danh sách này. Entropy là $\log 24 = 4.585$ bit, và ba lần cân có thể cho không quá $3 \log 3 = 4.755$. Vậy hầu như không còn chỗ cho sự lãng phí.
:::

::: solution exr:entr-given-mean
Đặt $a = \frac{\mu}{1 + \mu}$, khi đó $0 < a < 1$, và đặt $q(k) = (1 - a) a^k$ với $k = 0, 1, 2, \ldots$ Đây là một phân phối, theo chuỗi hình học. Theo @lem:entr-gibbs,
$$ H(X) \le \sum_k p(k) \Big( \log \frac1{1 - a} + k \log \frac1a \Big) = \log \frac1{1 - a} + \mu \log \frac1a . $$
Ở đây $\frac1{1 - a} = 1 + \mu$ và $\frac1a = \frac{1 + \mu}\mu$. Vậy vế phải là $\log(1 + \mu) + \mu \log(1 + \mu) - \mu \log \mu$, đúng như khẳng định. Vế phải hữu hạn, nên $H(X)$ hữu hạn, và dấu bằng xảy ra khi và chỉ khi $p = q$. Trung bình của $q$ là $\frac{a}{1 - a} = \mu$, nên $q$ là một trong các phân phối được phép.

Với $\mu = 1$, cận này là 2 bit, và $q(k) = 2^{-k-1}$ là phân phối của số mặt sấp trước mặt ngửa đầu tiên của một đồng xu cân đối.
:::

::: solution exr:entr-sum
Khi biết $Y = y$, biến $X + Y$ là $X + y$. Phân phối có điều kiện của $X$ khi biết $Y = y$ là phân phối của $X$, do tính độc lập, và việc cộng $y$ chỉ đổi tên các chữ cái. Vậy $H(X + Y \mid Y = y) = H(X)$ với mỗi $y$ có $p(y) > 0$, và $H(X + Y \mid Y) = H(X)$. Theo @thm:entr-conditioning, $H(X + Y) \ge H(X + Y \mid Y) = H(X)$. Đổi vai trò của $X$ và $Y$, ta được $H(X + Y) \ge H(Y)$.

Cho $X$ có phân phối đều trên $\{0, 1\}$, và đặt $Y = -X$. Khi đó $H(X) = H(Y) = 1$, nhưng $X + Y = 0$ là chắc chắn, nên $H(X + Y) = 0$.
:::

::: solution exr:entr-determined
1. Số $H(Y \mid X)$ là tổng của các số hạng không âm $p(x) H(Y \mid X = x)$. Tổng này bằng 0 khi và chỉ khi $H(Y \mid X = x) = 0$ với mỗi $x$ có $p(x) > 0$. Theo @thm:entr-bounds, điều này có nghĩa là khi biết $X = x$, một giá trị $f(x)$ của $Y$ có xác suất có điều kiện bằng 1. Lấy các giá trị này, và lấy một giá trị tùy ý của $f$ tại các $x$ khác. Khi đó $\mathbb{P}(Y = f(X)) = \sum_x p(x) \cdot 1 = 1$. Ngược lại, nếu $\mathbb{P}(Y = f(X)) = 1$, thì $\mathbb{P}(Y = f(x) \mid X = x) = 1$ với mỗi $x$ có $p(x) > 0$, vì nếu có một $x$ như vậy không thỏa mãn điều này thì tổng $\sum_x p(x) \, \mathbb{P}(Y = f(x) \mid X = x)$ sẽ nhỏ hơn 1. Vậy mỗi phân phối có điều kiện tập trung tại một chữ cái, và $H(Y \mid X) = 0$.

2. Độ bất định của một cặp ít nhất bằng độ bất định của phần thứ nhất, kể cả khi có điều kiện. Vậy theo phần 3 của quy tắc dây chuyền và phần 2 của @thm:entr-conditioning,
$$ H(X \mid Z) \le H(X, Y \mid Z) = H(Y \mid Z) + H(X \mid Y, Z) \le H(Y \mid Z) + H(X \mid Y) . $$

3. Khi đó $H(X \mid Z) = 0$. Nói bằng lời: nếu $X$ là một hàm của $Y$ và $Y$ là một hàm của $Z$, mỗi điều đúng với xác suất 1, thì $X$ là một hàm của $Z$ với xác suất 1.
:::

::: solution exr:entr-transpositions
1. Thứ tự $\Pi_t$ là một hàm của $t$ lựa chọn, các lựa chọn này độc lập và có phân phối đều trên $\binom n2$ cặp. Vậy $H(\Pi_t) \le t \log \binom n2$ theo @prop:entr-functions. Mỗi lần đổi chỗ làm đổi dấu của hoán vị. So với thứ tự ban đầu, các thứ tự chia thành hai lớp, gồm các hoán vị chẵn và các hoán vị lẻ. Vậy với mỗi $t$ cố định, $\Pi_t$ luôn nằm trong cùng một lớp, và mỗi lớp có $n!/2$ phần tử với $n \ge 2$. Theo @thm:entr-bounds, $H(\Pi_t) \le \log(n!/2)$.

2. Ở đây $\binom{52}2 = 1326$ với $\log 1326 = 10.373$, và $\log(52!/2) - 1 = 225.58 - 2 = 223.58$. Theo phần 1 ta cần $t \cdot 10.373 > 223.58$, nên $t > 21.55$ và $t \ge 22$. Sau 21 bước, entropy không vượt quá $21 \cdot 10.373 = 217.83$ bit. Số 22 chỉ là một cận dưới của số bước, và việc xáo bài cần nhiều bước hơn hẳn để đến gần phân phối đều.

3. Gọi $J_i$ là vị trí được chọn ở bước $i$. Có $n (n - 1) \cdots 2 = n!$ danh sách $(J_1, \ldots, J_{n-1})$, tất cả có xác suất bằng nhau. Hai danh sách khác nhau cho hai thứ tự khác nhau. Để thấy điều này, lấy bước đầu tiên $i$ mà tại đó hai danh sách khác nhau. Trước bước này, hai bộ bài giống nhau. Sau bước này, ở vị trí $i$ có hai lá bài khác nhau, và các bước sau không chạm đến vị trí này. Vậy mỗi thứ tự trong $n!$ thứ tự xuất phát từ đúng một danh sách, và thứ tự cuối cùng có phân phối đều. Các lựa chọn có entropy $\sum_{i=1}^{n-1} \log(n - i + 1) = \log n!$, bằng entropy của thứ tự. Không có lựa chọn nào bị lãng phí.
:::

::: solution exr:entr-doubly-stochastic
1. Đặt $r = pM$ và $\varphi(t) = t \log(1/t)$. Theo phần 1 của @prop:entr-transfer, $-\varphi$ là một hàm lồi trên $[0, 1]$. Với một $y$ cố định, các số $M(x, y)$ là các trọng số có tổng bằng 1, vì các cột có tổng bằng 1. Vậy theo bất đẳng thức Jensen cho tổng hữu hạn (@prop:jensen-finite),
$$ \varphi(r(y)) = \varphi\Big( \sum_x M(x, y) p(x) \Big) \ge \sum_x M(x, y) \varphi(p(x)) . $$
Lấy tổng theo $y$. Vì các hàng có tổng bằng 1, nên $H(r) \ge \sum_x \varphi(p(x)) = H(p)$.

2. Cho $p$ là phân phối tập trung tại chữ cái $x$. Khi đó $pM$ là hàng $M(x, \cdot)$, và entropy của hàng này là $H(p) = 0$. Vậy theo @thm:entr-bounds, một phần tử của hàng bằng 1, và các phần tử khác bằng 0. Điều này đúng với mỗi hàng. Mỗi cột có tổng bằng 1, và các phần tử của cột bằng 0 hoặc 1, nên cột có đúng một phần tử bằng 1.
:::

::: solution exr:entr-largest-atom
1. Với mỗi $x$ trong giá, $\log(1/p(x)) \ge \log(1/P)$. Trung bình của vế trái là $H(X)$, nên $H(X) \ge \log(1/P)$. Dấu bằng xảy ra khi và chỉ khi $p(x) = P$ với mỗi $x$ trong giá, tức là khi và chỉ khi $X$ có phân phối đều trên giá của nó.

2. Cho một chữ cái xác suất $\frac12$, và chia đều phần $\frac12$ còn lại cho $2^m$ chữ cái. Quy tắc nhóm cho $H(X) = 1 + \frac12 m$, và $P = \frac12$ với $m \ge 1$. Lấy $m \ge 2B$. Cách đoán này đúng trong một nửa số lần, nhưng $2^{-H(X)}$ nhỏ tùy ý.
:::

::: solution exr:entr-log-moment
1. Đặt $q(k) = \frac1{k(k + 1)} = \frac1k - \frac1{k + 1}$. Các tổng riêng là $1 - \frac1{k + 1}$, nên $q$ là một phân phối trên $\{1, 2, \ldots\}$. Vì $k (k + 1) \le 2 k^2$, ta có $\log(1/q(k)) \le 1 + 2 \log k$. Theo @lem:entr-gibbs,
$$ H(X) \le \sum_k p(k) \log \frac1{q(k)} \le 1 + 2 \sum_k p(k) \log k = 1 + 2 \, \mathbb{E}[\log X] . $$

2. Lấy phân phối $p(k) = \frac{c}{k (\log k)^2}$ với $k \ge 2$ của @ex:entr-infinite, có $H(X) = \infty$. Khi đó
$$ \mathbb{E}[(\log X)^s] = \sum_{k \ge 2} \frac{c}{k (\log k)^{2 - s}} . $$
Các số hạng giảm dần, nên theo @prop:ser-condensation chuỗi này hội tụ cùng với $\sum_j c \, j^{-(2 - s)}$. Vì $2 - s > 1$, có một số hữu tỉ $r$ với $1 < r < 2 - s$. Các số hạng không vượt quá $c \, j^{-r}$, và chuỗi có các số hạng này hội tụ theo @prop:p-series.

3. Nếu $p$ không tăng, thì $1 \ge p(1) + \cdots + p(k) \ge k \, p(k)$, nên $\log(1/p(k)) \ge \log k$ mỗi khi $p(k) > 0$. Lấy trung bình, ta được $H(X) \ge \mathbb{E}[\log X]$.

Khi không có điều kiện này, bất đẳng thức có thể sai. Cho $X = 2^{2^j}$ với xác suất $2^{-j}$, trong đó $j = 1, 2, \ldots$ Khi đó $H(X) = \sum j \, 2^{-j} = 2$, nhưng $\mathbb{E}[\log X] = \sum 2^{-j} \cdot 2^j = \infty$.
:::

::: solution exr:entr-two-letters
1. Lấy danh sách $(\frac12, \frac12, 0)$. Khi gộp hai số đầu, ta được $F(1, 0) + 1 \cdot F(\frac12, \frac12)$. Thứ tự không quan trọng, nên ta cũng có thể gộp $\frac12$ và 0. Cách này cho $F(\frac12, \frac12) + \frac12 F(1, 0)$. Vậy $F(1, 0) = \frac12 F(1, 0)$, và $F(1, 0) = 0$.

Cho một danh sách có ít nhất 3 số, trong đó có một số 0. Gộp số 0 này với một số dương $p_1$: khi đó $F(p_1, 0, p_3, \ldots) = F(p_1, p_3, \ldots) + p_1 F(1, 0) = F(p_1, p_3, \ldots)$. Vậy có thể bỏ các số 0 chừng nào còn lại hai số, và $F(1, 0) = 0$ cho phép ta đặt $F(1) = 0$.

Tiếp theo ta chỉ ra, theo quy nạp trên số $r$ các chữ cái trong một nhóm có tổng $s > 0$, rằng
$$ F(p_1, \ldots, p_r, p_{r+1}, \ldots, p_m) = F(s, p_{r+1}, \ldots, p_m) + s \, F\Big( \frac{p_1}s, \ldots, \frac{p_r}s \Big) . $$
Ở đây $m > r$. Trường hợp $r = 1$ đúng vì $F(1) = 0$, và $r = 2$ là giả thiết khi $m \ge 3$. Cho $r \ge 3$. Sắp thứ tự các số sao cho $u = p_1 + p_2 > 0$. Dùng giả thiết, rồi dùng giả thiết quy nạp cho nhóm $u, p_3, \ldots, p_r$ có $r - 1$ chữ cái, ta được
$$ F(p_1, \ldots, p_m) = F(s, p_{r+1}, \ldots, p_m) + s \, F\Big( \frac us, \frac{p_3}s, \ldots, \frac{p_r}s \Big) + u \, F\Big( \frac{p_1}u, \frac{p_2}u \Big) . $$
Giả thiết áp dụng cho danh sách $(\frac{p_1}s, \ldots, \frac{p_r}s)$ nói rằng tổng của hai số hạng cuối là $s \, F(\frac{p_1}s, \ldots, \frac{p_r}s)$. Đây là công thức cần chứng minh. Nếu $m = r$, thì chỉ có một nhóm, $s = 1$, và công thức là $F(p) = F(1) + F(p)$. Dùng công thức cho lần lượt từng nhóm: ta được quy tắc nhóm cho mỗi cách chia, trong đó một nhóm có tổng 0 được bỏ đi. Với phân phối đều trên $mn$ chữ cái chia thành $m$ nhóm, quy tắc này cho $A(mn) = A(m) + A(n)$, như trong chứng minh của @thm:entr-uniqueness.

2. Đặt một chữ cái của phân phối đều trên $n \ge 2$ chữ cái vào một nhóm, và các chữ cái khác vào nhóm thứ hai: $A(n) = \delta_n + \frac{n - 1}n A(n - 1)$. Vậy $n A(n) - (n - 1) A(n - 1) = n \delta_n$. Cộng các đẳng thức này, ta được $n A(n) = \sum_{k=2}^n k \delta_k$.

Theo tính liên tục tại $t = 0$, $\delta_n = F(\frac1n, 1 - \frac1n) \to F(0, 1) = F(1, 0) = 0$. Cho $\varepsilon > 0$, và giả sử $|\delta_k| < \varepsilon$ với $k > k_0$. Khi đó $\frac1{n^2} \sum_{k \le n} k |\delta_k| \le \frac{C}{n^2} + \varepsilon$, trong đó $C$ là tổng trên $k \le k_0$. Vậy $\frac1n A(n) = \frac1{n^2} \sum_{k=2}^n k \delta_k \to 0$. Cuối cùng,
$$ A(n) - A(n - 1) = \delta_n - \frac1n A(n - 1) \to 0 . $$

3. Hàm $g$ thỏa mãn $g(mn) = g(m) + g(n)$, và $g(2) = 0$ vì $A(2) = 1$. Đặt $\varepsilon_n = g(n) - g(n - 1)$ với $n \ge 2$. Khi đó $\varepsilon_n \to 0$, vì $\log n - \log(n - 1) \to 0$.

Cho $n \ge 2$ và $n' = \lfloor n/2 \rfloor$. Nếu $n$ chẵn, thì $g(n) = g(2) + g(n') = g(n')$. Nếu $n$ lẻ, thì $g(n) = \varepsilon_n + g(2n') = \varepsilon_n + g(n')$. Lặp lại việc này cho đến khi số thu được là 1, với $g(1) = 0$. Quá trình này cần nhiều nhất $\log n$ bước, với các số $n > n' > n'' > \cdots$. Vậy $|g(n)|$ không vượt quá tổng của $|\varepsilon_j|$ trên các số $j \ge 2$ khác nhau này. Cho $\varepsilon > 0$, và giả sử $|\varepsilon_j| < \varepsilon$ với $j > j_0$. Các số $j \le j_0$ đóng góp không quá $C' = \sum_{2 \le j \le j_0} |\varepsilon_j|$, và các số khác đóng góp không quá $\varepsilon \log n$. Vậy $|g(n)| \le C' + \varepsilon \log n$, và $g(n)/\log n \to 0$.

4. Cho $n \ge 2$. Với mỗi $a \ge 1$, $g(n^a) = a \, g(n)$ và $\log n^a = a \log n$. Vậy $\frac{g(n)}{\log n} = \frac{g(n^a)}{\log n^a}$, và tỉ số này dần tới 0 khi $a \to \infty$. Vế trái không phụ thuộc vào $a$, nên $g(n) = 0$.

5. Bây giờ $A(n) = \log n$. Bước 2 trong chứng minh của @thm:entr-uniqueness chỉ dùng quy tắc nhóm và công thức này, nên $F(p) = H(p)$ khi mọi xác suất đều hữu tỉ và lớn hơn 0. Với hai chữ cái, $F(t, 1 - t) = h(t)$ với mỗi số hữu tỉ $t$ trong $(0, 1)$, và cả hai vế đều liên tục trên $[0, 1]$. Vậy hai vế bằng nhau với mỗi $t$. Với nhiều chữ cái hơn, dùng quy nạp trên $m$. Cho $m \ge 3$, và sắp thứ tự danh sách sao cho $s = p_1 + p_2 > 0$. Giả thiết biểu diễn $F(p_1, \ldots, p_m)$ qua các giá trị của $F$ với $m - 1$ chữ cái và với 2 chữ cái, và @prop:entr-grouping cho cùng công thức đó với $H$. Vậy $F = H$.
:::

::: solution exr:entr-optimal-tree
1. Chữ cái $x$ đóng góp $\sum_k k \, c_k(x) 2^{-k}$, tức là tổng trên các lá mang chữ cái này. Viết $k$ thành số các $j \ge 0$ thỏa mãn $j < k$, và đổi thứ tự của các số hạng không âm:
$$ \sum_{k} k \, c_k(x) 2^{-k} = \sum_{j \ge 0} \sum_{k > j} c_k(x) 2^{-k} = \sum_{j \ge 0} t_j(x) . $$

2. Ta có $t_j(x) = p(x) - \sum_{k \le j} c_k(x) 2^{-k}$. Tổng cuối cùng là một bội của $2^{-j}$, và tổng này không vượt quá $p(x)$. Bội lớn nhất như vậy là $2^{-j} \lfloor 2^j p(x) \rfloor$. Vậy $t_j(x) \ge p(x) - 2^{-j} \lfloor 2^j p(x) \rfloor$.

Với các chữ số, $2^j \sum_{k \le j} b_k(x) 2^{-k}$ là một số nguyên, và phần còn lại $2^j \sum_{k > j} b_k(x) 2^{-k}$ nhỏ hơn 1, vì ta dùng dạng hữu hạn khi có dạng đó. Vậy số nguyên này là $\lfloor 2^j p(x) \rfloor$, và dấu bằng xảy ra với mỗi $j$.

3. Cộng theo $j$ và $x$. Số lần tung trung bình của mỗi cây ít nhất là $\sum_x \sum_j \big( p(x) - 2^{-j} \lfloor 2^j p(x) \rfloor \big)$, và cây của các chữ số có trung bình đúng bằng số này.

Cho trung bình này hữu hạn. Một cây đạt được trung bình này khi và chỉ khi $\sum_{k \le j} c_k(x) 2^{-k} = \sum_{k \le j} b_k(x) 2^{-k}$ với mọi $j$ và $x$. Lấy hiệu của các đẳng thức cho $j$ và $j - 1$: điều này có nghĩa là $c_k(x) = b_k(x)$ với mọi $k$ và $x$. Vậy các cây tốt nhất là các cây có đúng một lá cho mỗi chữ số 1. Chúng chỉ khác nhau ở thứ tự của các nút tại mỗi độ sâu.
:::

::: solution exr:entr-unknown-bias
1. Trong một vòng, ngửa rồi sấp và sấp rồi ngửa đều có xác suất $p(1 - p)$. Các vòng độc lập với nhau. Vòng đầu tiên làm phương pháp kết thúc là vòng $i$ và cho chữ cái 0 với xác suất $(1 - 2p(1-p))^{i-1} p(1-p)$, và với chữ cái 1 cũng vậy. Vậy hai chữ cái có xác suất bằng nhau, với mỗi $p$. Số vòng có phân phối hình học với xác suất thành công $2p(1 - p) > 0$ và trung bình $\frac1{2p(1-p)}$ (@prop:dl-geometric-mean-variance). Mỗi vòng có hai lần tung, nên số lần tung trung bình là $\frac1{p(1-p)}$.

2. Tung $n$ lần. Nếu có đúng một mặt ngửa, thì đưa ra chữ cái có số thứ tự bằng vị trí của mặt ngửa đó. Nếu số mặt ngửa khác 1, thì bắt đầu lại. Một từ có đúng một mặt ngửa có xác suất $p (1 - p)^{n-1}$, dù mặt ngửa ở vị trí nào. Vậy chữ cái có phân phối đều. Một vòng thành công với xác suất $n p (1-p)^{n-1} > 0$, nên số vòng có phân phối hình học, và phương pháp kết thúc với xác suất 1.

Một dạng tốt hơn dùng mọi từ. Khi biết $K = k$, tất cả $\binom Nk$ từ gồm $N$ lần tung có xác suất bằng nhau. Viết $\binom Nk = a n + r$ với $0 \le r < n$, gán mỗi chữ cái cho $a$ từ trong các từ này, và bắt đầu lại với $r$ từ cuối cùng. Với $N \ge n$ và $k = 1$ ta có $a \ge 1$, nên một vòng thành công với xác suất dương.

3. Khi biết $K = k$ và biết rằng từ nằm trong một khối có $2^j$ phần tử, từ có phân phối đều trong khối. Đánh số các từ của khối bằng $2^j$ từ gồm $j$ bit. Khi đó đầu ra có phân phối đều trên mọi từ gồm $j$ bit. Điều này đúng với mỗi $k$ và với mỗi khối có $2^j$ phần tử, nên cũng đúng khi chỉ biết $J = j$. Khi một từ gồm $j$ bit có phân phối đều, cả $j$ bit của từ đều cân đối và độc lập. Với $j = 0$, không có gì được viết ra.

4. *Cận trên.* Gọi $W$ là đầu ra. Đầu ra xác định độ dài $J$ của nó, và khi biết $J = j$, nó có phân phối đều trên $2^j$ từ. Vậy $H(W \mid J) = \sum_j \mathbb{P}(J = j) \, j = \mathbb{E}[J]$. Đầu ra là một hàm của $N$ lần tung, nên $\mathbb{E}[J] = H(W \mid J) \le H(W) \le H(X^N) = N h(p)$.

*Cận dưới.* Cho $K = k$, và viết $B = \binom Nk = \sum_i 2^{j_i}$ với các $j_i$ khác nhau. Khi đó $J = j_i$ có xác suất $2^{j_i}/B$. Lôgarit của nghịch đảo xác suất này là $\log B - j_i$, nên entropy của $J$ khi biết $K = k$ là $H_k = \log B - \mathbb{E}[J \mid K = k]$.

Ta chỉ ra rằng $H_k \le 2$. Gọi $m$ là số lớn nhất trong các $j_i$, và đặt $I = m - J \ge 0$. Theo bất đẳng thức Gibbs với $q(i) = 2^{-(i + 1)}$, ta có $H_k \le \mathbb{E}[I \mid K = k] + 1$. Đặt $b_i = 1$ nếu $2^{m - i}$ là một trong các lũy thừa trong tổng, và $b_i = 0$ trong trường hợp còn lại, nên $b_0 = 1$. Khi đó
$$ \mathbb{E}[I - 1 \mid K = k] = \frac{2^m}B \sum_{i \ge 0} (i - 1) \, b_i 2^{-i} \le \frac{2^m}B \Big( -1 + \sum_{i \ge 2} (i - 1) 2^{-i} \Big) = 0 , $$
vì tổng cuối cùng bằng 1, như trong chứng minh của @thm:entr-coins. Vậy $\mathbb{E}[I \mid K = k] \le 1$ và $H_k \le 2$.

Do đó $\mathbb{E}[J \mid K = k] \ge \log \binom Nk - 2$. Khi biết $K = k$, từ $X^N$ có phân phối đều trên $\binom Nk$ từ, nên trung bình của $\log \binom NK$ là $H(X^N \mid K)$. Số $K$ là một hàm của $X^N$ và có nhiều nhất $N + 1$ giá trị. Theo @prop:entr-functions và @thm:entr-bounds,
$$ \mathbb{E}[J] \ge H(X^N \mid K) - 2 = N h(p) - H(K) - 2 \ge N h(p) - \log(N + 1) - 2 . $$

Với $p = 0.3$, chương trình tìm được 0.210 bit cho mỗi lần tung với $N = 2$, 0.492 với $N = 10$ và 0.789 với $N = 50$, đều nhỏ hơn $h(0.3) = 0.881$.
:::

::: solution exr:entr-text
1. Văn bản có 1149 chữ cái, và 23 trong 26 chữ cái có xuất hiện. Entropy là $H(p) = 4.038$ bit, nhỏ hơn $\log 26 = 4.700$. Phần gồm 25, 100 và 400 chữ cái đầu tiên cho 3.483, 3.936 và 3.980.

2. Các hàm `Letters` và `Sampled` làm việc này, và phép thử `TestText` in ra kết quả của 4000 lần lặp. Với $n = 100$, sai số trung bình của phép thử là $-0.164$. Bảng sau cho các sai số trung bình chính xác, và các độ lệch chuẩn của phép thử:

| $n$ | 25 | 100 | 400 | 1600 |
| --- | --- | --- | --- | --- |
| sai số trung bình | $-0.63$ | $-0.17$ | $-0.04$ | $-0.01$ |
| độ lệch chuẩn | 0.22 | 0.11 | 0.05 | 0.03 |

Tính trung bình, ước lượng này quá nhỏ, và khi số chữ cái gấp bốn lần thì sai số nhỏ đi khoảng bốn lần. Một ước lượng riêng lẻ cũng dao động, với mức dao động là độ lệch chuẩn ở hàng cuối.

3. Gọi $\hat p$ là phân phối gồm các tần suất của $n$ chữ cái độc lập. Phân phối ngẫu nhiên này chỉ có thể nhận hữu hạn giá trị $r$, với các xác suất $\lambda_r$. Trung bình của $\hat p(x)$ là $p(x)$ với mỗi chữ cái $x$, vì mỗi chữ cái trong $n$ chữ cái là $x$ với xác suất $p(x)$. Vậy $\sum_r \lambda_r r = p$. Dùng dạng của @thm:entr-concave cho nhiều phân phối, ta được
$$ \mathbb{E}[H(\hat p)] = \sum_r \lambda_r H(r) \le H\Big( \sum_r \lambda_r r \Big) = H(p) . $$
Các chữ cái của một văn bản thật không độc lập, nên cần cẩn thận khi áp dụng phần 2 và phần 3 cho phần 1.
:::

::: solution exr:entr-lean-bound
Chứng minh lấy $t = \frac1{n p_i}$ trong $\ln t \le t - 1$ cho mỗi chữ cái có $p_i > 0$ rồi cộng lại. Với $p_i = 0$, cận cho một số hạng là $0 \le \frac1n$.

```lean
example (n : ℕ) (p : Fin n → ℝ) (h0 : ∀ i, 0 ≤ p i) (h1 : ∑ i, p i = 1) :
    ∑ i, Real.negMulLog (p i) ≤ Real.log n := by
  have hn : 0 < n := by
    rcases Nat.eq_zero_or_pos n with rfl | h
    · simp at h1
    · exact h
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have key : ∀ i, Real.negMulLog (p i) ≤ p i * Real.log n + ((n : ℝ)⁻¹ - p i) := by
    intro i
    rcases (h0 i).eq_or_lt with h | h
    · rw [← h]
      simp
    · have h2 := Real.log_le_sub_one_of_pos (inv_pos.mpr (mul_pos hn' h))
      rw [Real.log_inv, Real.log_mul hn'.ne' h.ne'] at h2
      have h3 := mul_le_mul_of_nonneg_left h2 h.le
      have h4 : p i * ((↑n * p i)⁻¹ - 1) = (n : ℝ)⁻¹ - p i := by
        field_simp
      rw [h4] at h3
      unfold Real.negMulLog
      linarith
  calc ∑ i, Real.negMulLog (p i)
      ≤ ∑ i, (p i * Real.log n + ((n : ℝ)⁻¹ - p i)) :=
        Finset.sum_le_sum fun i _ => key i
    _ = Real.log n := by
        have hc : ∑ _i : Fin n, (n : ℝ)⁻¹ = 1 := by
          simp [hn'.ne']
        rw [Finset.sum_add_distrib, ← Finset.sum_mul, Finset.sum_sub_distrib, h1, hc]
        ring
```
:::
