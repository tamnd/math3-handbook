---
title: Lời giải
source: content/S21-counting-and-probability/07-equally-likely/solutions.md
source_hash: "68f7fb58"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eql-space
1. $\Omega = \{\mathrm{HHH}, \mathrm{HHT}, \mathrm{HTH}, \mathrm{HTT}, \mathrm{THH}, \mathrm{THT}, \mathrm{TTH}, \mathrm{TTT}\}$, với $2^3 = 8$ kết quả.
2. $\{\mathrm{HHT}, \mathrm{HTH}, \mathrm{THH}\}$, với xác suất $\frac{3}{8}$.
3. $A \cap B = \{(1, 6)\}$. Ngoài ra $|A| = 6$ và $|B| = 6$, nên $|A \cup B| = 6 + 6 - 1 = 11$.
4. “Con xúc xắc đỏ ra một số và con xúc xắc xanh ra một số khác.” Xác suất của nó là $\frac{30}{36} = \frac{5}{6}$.
:::

::: answer chk:eql-rules
1. 26 lá đỏ và 2 lá át đen: $\frac{28}{52} = \frac{7}{13}$.
2. Có, không lá nhép nào màu đỏ. Xác suất là $\frac{26 + 13}{52} = \frac{3}{4}$.
3. $P(A \cap B) = 0.6 + 0.5 - 0.8 = 0.3$.
4. $1 - P(\mathrm{TTT}) = 1 - \frac{1}{8} = \frac{7}{8}$.
:::

::: answer chk:eql-counting
1. $\frac{\binom{13}{5}}{\binom{52}{5}} = \frac{1287}{2\,598\,960} \approx 0.0005$.
2. Có $26 \cdot 25 \cdot 24 = 15\,600$ hàng đồng khả năng, và một trong số đó là CAT. Xác suất là $\frac{1}{15\,600}$.
3. $\frac{\binom{5}{2}}{\binom{8}{2}} = \frac{10}{28} = \frac{5}{14}$.
4. $\frac{365 \cdot 364 \cdot 363 \cdot 362}{365^4} \approx 0.984$.
:::

::: answer chk:eql-model
1. $\{\mathrm{HT}, \mathrm{TH}\}$ trong 4 kết quả: $\frac{1}{2}$.
2. Tổng 4 có 3 cặp, nên $\frac{3}{36} = \frac{1}{12}$. Các tổng 10, 11 và 12 có $3 + 2 + 1 = 6$ cặp, nên $\frac{6}{36} = \frac{1}{6}$.
3. $0.5 + 0.2 = 0.7$.
4. Theo tính đối xứng, lá thứ mười giống như lá thứ nhất: $\frac{13}{52} = \frac{1}{4}$.
:::

## Bài tập

::: solution exr:eql-coin-die
$\Omega = \{(\mathrm{H}, 1), \dots, (\mathrm{H}, 6), (\mathrm{T}, 1), \dots, (\mathrm{T}, 6)\}$, với $2 \cdot 6 = 12$ kết quả. Biến cố là $\{(\mathrm{H}, 2), (\mathrm{H}, 4), (\mathrm{H}, 6)\}$, và xác suất của nó là $\frac{3}{12} = \frac{1}{4}$.
:::

::: solution exr:eql-banana
$P(\mathrm{A}) = \frac{3}{6} = \frac{1}{2}$, $P(\mathrm{N}) = \frac{2}{6} = \frac{1}{3}$ và $P(\mathrm{B}) = \frac{1}{6}$. Ba chữ cái khác nhau không đồng khả năng, nên đáp số không phải là $\frac{1}{3}$. Các kết quả đồng khả năng là sáu tấm thẻ.
:::

::: solution exr:eql-card-rules
(a) Xung khắc: $\frac{4 + 4}{52} = \frac{2}{13}$. (b) 26 lá đỏ và 12 lá hình, trong đó 6 lá màu đỏ: $\frac{26 + 12 - 6}{52} = \frac{32}{52} = \frac{8}{13}$. (c) $1 - \frac{13}{52} = \frac{3}{4}$. (d) Một lá cơ hoặc một lá át có xác suất $\frac{13 + 4 - 1}{52} = \frac{16}{52}$, nên đáp số là $\frac{36}{52} = \frac{9}{13}$.
:::

::: solution exr:eql-two-dice
(a) Các tổng 2, 3 và 4 có $1 + 2 + 3 = 6$ cặp: $\frac{6}{36} = \frac{1}{6}$. (b) Không có mặt 6 có $5 \cdot 5 = 25$ cặp, nên $1 - \frac{25}{36} = \frac{11}{36}$. (c) Tích là số lẻ chỉ khi cả hai số đều lẻ, có $3 \cdot 3 = 9$ cặp. Vậy đáp số là $1 - \frac{9}{36} = \frac{3}{4}$.
:::

::: solution exr:eql-numbers
(a) $0.45 + 0.3 - 0.1 = 0.65$. (b) $1 - 0.65 = 0.35$. (c) $P(A) - P(A \cap B) = 0.45 - 0.1 = 0.35$, theo @prop:eql-subset với các biến cố $A \cap B \subseteq A$.
:::

::: solution exr:eql-red-hand
(a) $\frac{\binom{26}{5}}{\binom{52}{5}} = \frac{65\,780}{2\,598\,960} \approx 0.025$. (b) Lá thứ năm là một trong 48 lá còn lại, nên $\frac{48}{2\,598\,960} \approx 0.000\,018$.
:::

::: solution exr:eql-teachers
Chỉ có học sinh: $\frac{\binom{7}{3}}{\binom{12}{3}} = \frac{35}{220} = \frac{7}{44} \approx 0.16$. Ít nhất một giáo viên: $1 - \frac{7}{44} = \frac{37}{44}$.
:::

::: solution exr:eql-full-house
Chọn giá trị của ba lá theo 13 cách và ba lá đó theo $\binom{4}{3} = 4$ cách. Sau đó chọn giá trị của đôi trong 12 giá trị còn lại và hai lá của đôi theo $\binom{4}{2} = 6$ cách. Vậy có $13 \cdot 4 \cdot 12 \cdot 6 = 3744$ bộ cù lũ, và xác suất là $\frac{3744}{2\,598\,960} \approx 0.0014$.
:::

::: solution exr:eql-two-pairs
Chọn hai giá trị của các đôi dưới dạng một tập, theo $\binom{13}{2} = 78$ cách, hai lá của mỗi đôi theo $\binom{4}{2}^2 = 36$ cách, và lá thứ năm từ 44 lá có giá trị khác. Ta được $78 \cdot 36 \cdot 44 = 123\,552$ bộ, và xác suất $\frac{123\,552}{2\,598\,960} \approx 0.048$. Cách đếm trong câu hỏi chọn một đôi thứ nhất và một đôi thứ hai. Nó đếm bộ có hai lá già và hai lá 5 một lần với đôi già trước và một lần với đôi 5 trước, nên nó lớn gấp hai lần.
:::

::: solution exr:eql-letter
Đặt tên cho các chữ cái để tất cả đều khác nhau: có $6! = 720$ thứ tự. Gộp $\mathrm{T}_1$ và $\mathrm{T}_2$ thành một khối. Khối đó và 4 chữ cái còn lại có $5!$ thứ tự, và khối có 2 thứ tự, nên 240 thứ tự có hai chữ T cạnh nhau. Xác suất là $\frac{240}{720} = \frac{1}{3}$. Cùng đáp số đến từ 15 cặp vị trí cho hai chữ T, trong đó 5 cặp cạnh nhau.
:::

::: solution exr:eql-round-table
Cho Ana ngồi trước. Ben ngồi vào một trong 7 ghế còn lại, mỗi ghế đồng khả năng, và 2 ghế trong số đó ở cạnh Ana. Xác suất là $\frac{2}{7} \approx 0.29$. Trong hàng 6 ghế của @ex:eql-seats, xác suất là $\frac{1}{3}$. Trong một hàng 8 ghế, nó là $\frac{7}{28} = \frac{1}{4}$, nhỏ hơn $\frac{2}{7}$, vì ở bàn tròn mỗi ghế có hai ghế bên cạnh, còn trong một hàng thì hai ghế ở đầu chỉ có một.
:::

::: solution exr:eql-months
Cả năm tháng đều khác nhau với xác suất $\frac{12 \cdot 11 \cdot 10 \cdot 9 \cdot 8}{12^5} = \frac{95\,040}{248\,832} \approx 0.382$. Vậy ít nhất hai người nói cùng một tháng với xác suất khoảng 0.618.
:::

::: solution exr:eql-divisible
Gọi $A$, $B$ và $C$ là các bội của 2, 3 và 5. Khi đó $|A| = 50$, $|B| = 33$, $|C| = 20$, $|A \cap B| = 16$, $|A \cap C| = 10$, $|B \cap C| = 6$ và $|A \cap B \cap C| = 3$. Theo nguyên lý bao hàm và loại trừ cho ba tập, hợp có $50 + 33 + 20 - 16 - 10 - 6 + 3 = 74$ số. Xác suất là 0.74.
:::

::: solution exr:eql-lower-bound
Theo @thm:eql-union, $P(A \cap B) = P(A) + P(B) - P(A \cup B)$, và $P(A \cup B) \le 1$. Vậy $P(A \cap B) \ge P(A) + P(B) - 1$. Với cuộc khảo sát, ít nhất là $0.7 + 0.6 - 1 = 0.3$, nên ít nhất 30% thích cả hai. Điều này có thể xảy ra: nếu mọi học sinh đều thích âm nhạc hoặc thể thao, thì đúng 30% thích cả hai.
:::

::: hint exr:eql-socks
Đếm phần bù: bốn chiếc tất có bốn màu khác nhau. Trước hết chọn bốn màu, rồi chọn một chiếc tất của mỗi màu.
:::

::: solution exr:eql-socks
Có $\binom{12}{4} = 495$ tập 4 chiếc tất. Khi không có đôi nào, chọn 4 trong 6 màu theo $\binom{6}{4} = 15$ cách và một trong 2 chiếc tất của mỗi màu theo $2^4 = 16$ cách: 240 tập. Vậy xác suất có ít nhất một đôi là $1 - \frac{240}{495} = \frac{255}{495} = \frac{17}{33} \approx 0.52$.
:::

::: hint exr:eql-your-birthday
Với $n$ người khác, không ai trùng ngày sinh nhật với bạn với xác suất $\left(\frac{364}{365}\right)^n$. Hãy thử các giá trị của $n$ bằng máy tính.
:::

::: solution exr:eql-your-birthday
Ta cần $1 - \left(\frac{364}{365}\right)^n > \frac{1}{2}$, tức là $\left(\frac{364}{365}\right)^n < \frac{1}{2}$. Máy tính cho $\left(\frac{364}{365}\right)^{252} \approx 0.5009$ và $\left(\frac{364}{365}\right)^{253} \approx 0.4995$, nên cần $n = 253$ người khác. Trong bài toán ngày sinh nhật, hai người bất kỳ đều có thể trùng ngày sinh nhật, và 23 người tạo thành 253 cặp. Ở đây chỉ các cặp có bạn mới được tính, và bạn cần 253 cặp như vậy. Trong cả hai trường hợp, ta cần khoảng 253 cơ hội để có một lần trùng.
:::

::: hint exr:eql-ranks
Chọn 5 giá trị khác nhau dưới dạng một tập, rồi chọn một trong 4 lá của mỗi giá trị.
:::

::: solution exr:eql-ranks
Có $\binom{13}{5} = 1287$ tập 5 giá trị, và $4^5 = 1024$ cách chọn một lá của mỗi giá trị. Vậy $1287 \cdot 1024 = 1\,317\,888$ bộ có 5 giá trị khác nhau. Số này lớn hơn một nửa của $2\,598\,960$, vì $2 \cdot 1\,317\,888 = 2\,635\,776 > 2\,598\,960$. Xác suất khoảng 0.507.
:::

::: hint exr:eql-more-heads
Ann có nhiều hơn Bob một đồng xu. Hãy chứng tỏ rằng đúng một trong hai biến cố “Ann có nhiều mặt ngửa hơn Bob” và “Ann có nhiều mặt sấp hơn Bob” xảy ra. Sau đó đổi mặt ngửa và mặt sấp trên tất cả các đồng xu.
:::

::: solution exr:eql-more-heads
Giả sử Ann có $a$ mặt ngửa và Bob có $b$ mặt ngửa. Khi đó Ann có $n + 1 - a$ mặt sấp và Bob có $n - b$ mặt sấp. Ann có nhiều mặt sấp hơn khi và chỉ khi $n + 1 - a > n - b$, tức là khi $a \le b$. Vậy “nhiều mặt ngửa hơn” ($a > b$) và “nhiều mặt sấp hơn” ($a \le b$) là phần bù của nhau: đúng một trong hai xảy ra. Bây giờ đổi mỗi mặt ngửa thành mặt sấp và mỗi mặt sấp thành mặt ngửa, trên cả $2n + 1$ đồng xu. Phép đổi này ghép các kết quả một đối một, và các đồng xu cân đối, nên các kết quả được ghép với nhau có cùng xác suất. Nó đưa mỗi kết quả mà Ann có nhiều mặt ngửa hơn đến một kết quả mà Ann có nhiều mặt sấp hơn, và ngược lại. Vậy hai biến cố có cùng xác suất, và vì chúng là phần bù của nhau, mỗi biến cố có xác suất $\frac{1}{2}$.
:::
