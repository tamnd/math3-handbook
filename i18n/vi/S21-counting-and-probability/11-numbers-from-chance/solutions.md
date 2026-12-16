---
title: "Lời giải"
source: content/S21-counting-and-probability/11-numbers-from-chance/solutions.md
source_hash: "8e158f0d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rvr-numbers
1. $D(2, 5) = 3$, $D(4, 4) = 0$ và $D(6, 1) = 5$. Biến cố $D = 4$ là $\{(1, 5), (5, 1), (2, 6), (6, 2)\}$.
2. Với $h$ mặt ngửa thì có $3 - h$ mặt sấp, nên $X = 2h - 3$ nhận các giá trị $-3$, $-1$, 1 và 3. Biến cố $X = 1$ là biến cố có 2 mặt ngửa, gồm 3 trong 8 kết quả, nên $P(X = 1) = \frac{3}{8}$.
3. Đặt tên các quả bóng là $R_1$, $R_2$, $R_3$, $B_1$ và $B_2$. Có $5 \cdot 4 = 20$ cặp có thứ tự gồm hai quả bóng khác nhau. Một quả bóng đỏ và một quả bóng xanh xuất hiện trong $3 \cdot 2 = 6$ cặp có quả bóng đỏ trước và 6 cặp có quả bóng xanh trước. Vậy $P(X = 1) = \frac{12}{20} = \frac{3}{5}$.
4. $G = 1 \cdot W - 3$, nên $a = 1$ và $b = -3$. $G > 0$ đúng khi $W = 10$, nên $P(G > 0) = \frac{6}{36} = \frac{1}{6}$.
:::

::: answer chk:rvr-distribution
1. Không có mặt 6 trong $5 \cdot 5 = 25$ trong 36 kết quả, có hai mặt 6 trong 1 kết quả, và có một mặt 6 trong $36 - 25 - 1 = 10$ kết quả còn lại. Vậy $P(N = 0) = \frac{25}{36}$, $P(N = 1) = \frac{10}{36}$ và $P(N = 2) = \frac{1}{36}$, và $25 + 10 + 1 = 36$.
2. $p = 1 - 0.1 - 0.3 - 0.4 = 0.2$, và $P(X \ge 2) = 0.3 + 0.4 + 0.2 = 0.9$.
3. Các số nguyên tố từ 2 đến 12 là 2, 3, 5, 7 và 11. Vậy xác suất là $\frac{1 + 2 + 4 + 6 + 2}{36} = \frac{15}{36} = \frac{5}{12}$.
4. $L \ge m$ nói rằng cả hai số đều ít nhất là $m$, nên $P(L \ge m) = \frac{(7 - m)^2}{36}$. Khi đó $P(L = m) = \frac{(7 - m)^2 - (6 - m)^2}{36} = \frac{13 - 2m}{36}$: các xác suất là $\frac{11}{36}, \frac{9}{36}, \frac{7}{36}, \frac{5}{36}, \frac{3}{36}$ và $\frac{1}{36}$.
:::

::: answer chk:rvr-expected
1. $E(N) = 0 \cdot \frac{25}{36} + 1 \cdot \frac{10}{36} + 2 \cdot \frac{1}{36} = \frac{12}{36} = \frac{1}{3}$.
2. $E(X) = -2 \cdot 0.5 + 0 \cdot 0.3 + 5 \cdot 0.2 = 0$, và $E(4X - 1) = 4 \cdot 0 - 1 = -1$.
3. Số tiền thắng kỳ vọng là $100 \cdot 0.01 + 10 \cdot 0.05 = 1.5$, nên tiền lãi kỳ vọng là $1.5 - 2 = -0.5$.
4. $E(A) = \frac{0 \cdot 1128 + 1 \cdot 192 + 2 \cdot 6}{1326} = \frac{204}{1326} = \frac{2}{13}$.
:::

::: answer chk:rvr-linearity
1. $4 \cdot 3.5 = 14$.
2. Mỗi câu trả lời đúng với xác suất $\frac{1}{4}$, nên số kỳ vọng là $20 \cdot \frac{1}{4} = 5$.
3. Có 9 vị trí, từ lần tung thứ hai đến lần tung thứ mười. Ở mỗi vị trí, lần tung khác lần tung ngay trước nó với xác suất $\frac{1}{2}$. Vậy số lần đổi kỳ vọng là $9 \cdot \frac{1}{2} = 4.5$.
4. $\frac{265}{720} \approx 0.368$. Số kỳ vọng là 1, như trong @ex:rvr-own-cards.
:::

::: answer chk:rvr-spread
1. Trung bình là 3, và khoảng cách đến 3 luôn là 2. Vậy phương sai là 4 và độ lệch chuẩn là 2.
2. $E(N) = \frac{1}{3}$ và $E(N^2) = \frac{10 + 4}{36} = \frac{7}{18}$, nên $\operatorname{Var}(N) = \frac{7}{18} - \frac{1}{9} = \frac{5}{18}$. Ngoài ra, $N$ là tổng các biến chỉ thị của một mặt 6 ở lần gieo thứ nhất và ở lần gieo thứ hai. Chúng độc lập, và mỗi biến có phương sai $\frac{1}{6} \cdot \frac{5}{6} = \frac{5}{36}$. Vậy $\operatorname{Var}(N) = \frac{10}{36} = \frac{5}{18}$.
3. $E(Y) = 2 \cdot 10 - 5 = 15$, và $Y$ có độ lệch chuẩn $2 \cdot 3 = 6$. $E(Z) = 100 - 10 = 90$, và $Z$ có độ lệch chuẩn $|-1| \cdot 3 = 3$.
4. Không có một câu trả lời đúng duy nhất. Ba trò chơi có cùng số tiền thắng kỳ vọng, nên giá trị kỳ vọng không thể giúp bạn chọn. Một người chơi không muốn rủi ro chọn trò chơi A. Một người chơi mong một số tiền thắng lớn chọn trò chơi C, và chấp nhận rằng mình không thắng gì 9 lần trong 10 lần.
:::

## Bài tập

::: solution exr:rvr-diff
Số kết quả là 6 với $D = 0$, 10 với $D = 1$, 8 với $D = 2$, 6 với $D = 3$, 4 với $D = 4$ và 2 với $D = 5$, trong 36 kết quả. Ví dụ, $D = 5$ chỉ đến từ $(1, 6)$ và $(6, 1)$. Vậy
$$ E(D) = \frac{0 \cdot 6 + 1 \cdot 10 + 2 \cdot 8 + 3 \cdot 6 + 4 \cdot 4 + 5 \cdot 2}{36} = \frac{70}{36} = \frac{35}{18} \approx 1.94. $$
:::

::: solution exr:rvr-missing
$p = 1 - 0.1 - 0.3 - 0.2 = 0.4$, và $P(X \ge 2) = 0.4 + 0.2 = 0.6$. Khi đó $E(X) = 0.3 + 0.8 + 0.6 = 1.7$ và $E(X^2) = 0.3 + 1.6 + 1.8 = 3.7$. Vậy $\operatorname{Var}(X) = 3.7 - 1.7^2 = 3.7 - 2.89 = 0.81$, và độ lệch chuẩn là $0.9$.
:::

::: solution exr:rvr-spinner
Số tiền thắng kỳ vọng là $1 \cdot \frac{1}{2} + 3 \cdot \frac{1}{3} + 12 \cdot \frac{1}{6} = 0.5 + 1 + 2 = 3.5$. Tiền lãi là số tiền thắng trừ 4, nên trung bình của nó là $3.5 - 4 = -0.5$ theo @prop:rvr-linear. Trung bình một người chơi mất 0.5 mỗi ván.
:::

::: solution exr:rvr-scale
$E(3X - 2) = 3 \cdot 4 - 2 = 10$ và $\operatorname{Var}(3X - 2) = 9 \cdot 9 = 81$, nên độ lệch chuẩn là 9. Theo @thm:rvr-shortcut, $E(X^2) = \operatorname{Var}(X) + E(X)^2 = 9 + 16 = 25$.
:::

::: solution exr:rvr-four-faces
Trung bình là $\frac{1 + 2 + 3 + 4}{4} = 2.5$. $E(X^2) = \frac{1 + 4 + 9 + 16}{4} = 7.5$, nên phương sai là $7.5 - 6.25 = 1.25$, và độ lệch chuẩn là $\sqrt{1.25} \approx 1.12$.
:::

::: solution exr:rvr-red
Có $5 \cdot 4 = 20$ cặp quả bóng có thứ tự. Hai quả bóng xanh xuất hiện trong $2 \cdot 1 = 2$ cặp, hai quả bóng đỏ trong $3 \cdot 2 = 6$ cặp, và mỗi màu một quả trong 12 cặp còn lại. Vậy $P(X = 0) = \frac{1}{10}$, $P(X = 1) = \frac{3}{5}$ và $P(X = 2) = \frac{3}{10}$, và $E(X) = \frac{3}{5} + 2 \cdot \frac{3}{10} = \frac{6}{5}$.

Bằng các biến chỉ thị: gọi $A_1$ và $A_2$ là các biến cố quả bóng thứ nhất và quả bóng thứ hai màu đỏ. Khi đó $P(A_1) = \frac{3}{5}$, và $P(A_2) = \frac{3}{5}$ cũng vậy, vì mỗi quả bóng là quả thứ hai trong cùng số cặp như khi nó là quả thứ nhất. Vậy $E(X) = \frac{3}{5} + \frac{3}{5} = \frac{6}{5}$.
:::

::: solution exr:rvr-max-var
$E(M^2) = \frac{1 \cdot 1 + 4 \cdot 3 + 9 \cdot 5 + 16 \cdot 7 + 25 \cdot 9 + 36 \cdot 11}{36} = \frac{791}{36}$. Vậy
$$ \operatorname{Var}(M) = \frac{791}{36} - \left(\frac{161}{36}\right)^2 = \frac{28\,476 - 25\,921}{1296} = \frac{2555}{1296} \approx 1.97, $$
và độ lệch chuẩn là khoảng 1.40.
:::

::: solution exr:rvr-insurance
Gọi $I$ là biến chỉ thị của một lần chi trả. Lợi nhuận là $50 - 2000 I$. Trung bình của nó là $50 - 2000 \cdot 0.02 = 10$. Theo @prop:rvr-var-linear, phương sai của nó là $2000^2 \cdot 0.02 \cdot 0.98 = 78\,400$, nên độ lệch chuẩn của nó là 280. Với 1000 hợp đồng độc lập, trung bình của tổng lợi nhuận là $1000 \cdot 10 = 10\,000$. Phương sai của nó là $1000 \cdot 78\,400$, nên độ lệch chuẩn của nó là $280 \sqrt{1000} \approx 8854$. Trung bình tăng 1000 lần, nhưng độ lệch chuẩn chỉ tăng khoảng 32 lần.
:::

::: solution exr:rvr-same-mean
Với trò chơi A, $E(A) = 10 \cdot \frac{1}{2} = 5$ và $E(A^2) = 100 \cdot \frac{1}{2} = 50$, nên $\operatorname{Var}(A) = 25$ và độ lệch chuẩn là 5. Với trò chơi B, $E(B) = 100 \cdot \frac{1}{20} = 5$ và $E(B^2) = 10\,000 \cdot \frac{1}{20} = 500$, nên $\operatorname{Var}(B) = 475$ và độ lệch chuẩn là khoảng 21.8. Trò chơi B trải rộng xa hơn bốn lần.
:::

::: solution exr:rvr-heads-pairs
Với $k = 2, \dots, 10$, gọi $A_k$ là biến cố lần tung $k - 1$ và lần tung $k$ đều là mặt ngửa. Khi đó $P(A_k) = \frac{1}{4}$. Số vị trí là $I_{A_2} + \dots + I_{A_{10}}$, nên trung bình của nó là $9 \cdot \frac{1}{4} = 2.25$. Các biến cố chồng lên nhau, ví dụ trong HHH, nhưng tính tuyến tính không bị ảnh hưởng bởi điều đó.
:::

::: solution exr:rvr-birthday
Có $\binom{23}{2} = 253$ cặp học sinh. Mỗi cặp có cùng ngày sinh với xác suất $\frac{1}{365}$. Vậy số cặp kỳ vọng là $\frac{253}{365} \approx 0.69$. Theo @thm:eql-birthday, xác suất có ít nhất một cặp là khoảng 0.51. Trung bình lớn hơn, vì một số lớp có hai cặp trở lên.
:::

::: solution exr:rvr-bridge
Mỗi lá trong 13 lá của bộ bài là một lá át với xác suất $\frac{4}{52}$, một lá cơ với xác suất $\frac{13}{52}$, và một lá hình với xác suất $\frac{12}{52}$. Vậy các số kỳ vọng là $13 \cdot \frac{4}{52} = 1$ lá át, $13 \cdot \frac{13}{52} = 3.25$ lá cơ và $13 \cdot \frac{12}{52} = 3$ lá hình.
:::

::: solution exr:rvr-boxes
Một hộp cho trước bị trống khi mỗi quả bóng trong 5 quả bóng đều không rơi vào nó, với xác suất $\left(\frac{4}{5}\right)^5 = \frac{1024}{3125}$. Vậy số hộp trống kỳ vọng là $5 \cdot \frac{1024}{3125} = \frac{1024}{625} \approx 1.64$.
:::

::: hint exr:rvr-own-var
Viết $X = I_1 + \dots + I_n$ và khai triển $X^2$. Một tích $I_i I_j$ với $i \ne j$ là biến chỉ thị của biến cố cả hai học sinh $i$ và $j$ đều nhận được thẻ của mình.
:::

::: solution exr:rvr-own-var
Gọi $I_i$ là biến chỉ thị của việc học sinh $i$ nhận được thẻ của mình. Khi đó
$$ X^2 = \sum_i I_i^2 + 2 \sum_{i < j} I_i I_j = X + 2 \sum_{i < j} I_i I_j, $$
vì $I_i^2 = I_i$. Cả hai học sinh $i$ và $j$ đều nhận được thẻ của mình trong $(n - 2)!$ trong $n!$ cách phát, nên $E(I_i I_j) = \frac{1}{n(n - 1)}$. Có $\binom{n}{2} = \frac{n(n - 1)}{2}$ cặp, nên $E(X^2) = 1 + 2 \cdot \frac{n(n - 1)}{2} \cdot \frac{1}{n(n - 1)} = 2$. Theo @thm:rvr-shortcut, $\operatorname{Var}(X) = 2 - 1^2 = 1$. Với $n = 5$: $E(X^2) = \frac{45 \cdot 1 + 20 \cdot 4 + 10 \cdot 9 + 0 \cdot 16 + 1 \cdot 25}{120} = \frac{240}{120} = 2$.
:::

::: hint exr:rvr-best-guess
Viết $X - c = (X - m) + (m - c)$ với $m = E(X)$, và khai triển bình phương.
:::

::: solution exr:rvr-best-guess
Gọi $m = E(X)$. Khi đó $(X - c)^2 = (X - m)^2 + 2(m - c)(X - m) + (m - c)^2$. Trung bình của $X - m$ bằng 0, nên trung bình của số hạng ở giữa bằng 0. Vậy $E\big((X - c)^2\big) = \operatorname{Var}(X) + (m - c)^2$. Số hạng thứ nhất không phụ thuộc vào $c$, và số hạng thứ hai nhỏ nhất, bằng 0, tại $c = m$. Vậy trung bình $E(X)$ là số có trung bình của bình phương khoảng cách đến $X$ nhỏ nhất.
:::

::: hint exr:rvr-two-indicators
Dùng dòng cuối cùng của chứng minh của @thm:rvr-independent; nó không dùng tính độc lập cho đến bước cuối. Ngoài ra $I_A I_B = I_{A \cap B}$.
:::

::: solution exr:rvr-two-indicators
Chứng minh của @thm:rvr-independent cho thấy, với mọi biến ngẫu nhiên $X$ và $Y$, rằng $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\big(E(XY) - E(X)E(Y)\big)$. Lấy $X = I_A$ và $Y = I_B$. Khi đó $\operatorname{Var}(I_A) = p(1 - p)$ và $\operatorname{Var}(I_B) = q(1 - q)$. Tích $I_A I_B$ bằng 1 đúng khi cả hai biến cố xảy ra, nên $I_A I_B = I_{A \cap B}$ và $E(I_A I_B) = P(A \cap B)$. Điều này cho quy tắc cần chứng minh. Với một đồng xu, $p = q = \frac{1}{2}$ và $P(A \cap B) = 0$, nên quy tắc cho $\frac{1}{4} + \frac{1}{4} + 2\left(0 - \frac{1}{4}\right) = 0$. Kết quả này đúng, vì $I_A + I_B = 1$ tại mỗi kết quả.
:::

::: hint exr:rvr-records
Số ở vị trí $k$ là một kỷ lục đúng khi nó là số lớn nhất trong $k$ số đầu tiên. Chứng minh rằng điều này có xác suất $\frac{1}{k}$.
:::

::: solution exr:rvr-records
Gọi $A_k$ là biến cố số ở vị trí $k$ là một kỷ lục, tức là số lớn nhất trong $k$ số đầu tiên. Chia các thứ tự thành các nhóm. Hai thứ tự cùng một nhóm khi chúng có cùng tập các số ở $k$ vị trí đầu tiên. Chúng cũng phải có cùng các số theo cùng thứ tự sau vị trí $k$. Mỗi nhóm có $k!$ thứ tự, mỗi thứ tự ứng với một cách xếp $k$ số đầu tiên, và trong $(k - 1)!$ thứ tự trong số đó, số lớn nhất trong $k$ số nằm ở vị trí $k$. Vậy $P(A_k) = \frac{(k - 1)!}{k!} = \frac{1}{k}$. Số kỷ lục là $I_{A_1} + \dots + I_{A_n}$, và trung bình của nó là $1 + \frac{1}{2} + \dots + \frac{1}{n}$.

Với $n = 3$, các thứ tự 123, 132, 213, 231, 312 và 321 có 3, 2, 2, 2, 1 và 1 kỷ lục. Trung bình là $\frac{11}{6}$, và $1 + \frac{1}{2} + \frac{1}{3} = \frac{11}{6}$.
:::

::: hint exr:rvr-chebyshev
Với (a), so sánh $X$ với $a I_A$, trong đó $A$ là biến cố $X \ge a$, tại mỗi kết quả.
:::

::: solution exr:rvr-chebyshev
(a) Gọi $A$ là biến cố $X \ge a$. Tại một kết quả thuộc $A$, $X \ge a = a I_A$. Tại một kết quả không thuộc $A$, $X \ge 0 = a I_A$. Vậy $X \ge a I_A$ tại mỗi kết quả, và theo @thm:rvr-outcomes, các trung bình thỏa mãn $E(X) \ge a E(I_A) = a P(X \ge a)$. Chia cho $a$.

(b) Gọi $Y = \big(X - E(X)\big)^2$. Nó không có giá trị âm, và $E(Y) = \operatorname{Var}(X) = \sigma^2$. Biến cố $|X - E(X)| \ge k\sigma$ là biến cố $Y \ge k^2 \sigma^2$. Theo (a), xác suất của nó nhiều nhất là $\frac{\sigma^2}{k^2 \sigma^2} = \frac{1}{k^2}$.

(c) $E(S) = 7$ và $\sigma = \sqrt{35/6} \approx 2.42$, nên $2\sigma \approx 4.83$. Biến cố $|S - 7| \ge 4.83$ là biến cố $S = 2$ hoặc $S = 12$, với xác suất $\frac{2}{36} \approx 0.056$. Cận của (b) là $\frac{1}{4}$. Nó đúng, nhưng ở đây còn xa mới chặt.
:::
