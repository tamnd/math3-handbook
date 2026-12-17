---
title: Lời giải
source: content/S13-data-and-chance/07-how-likely/solutions.md
source_hash: "5342d76c"
translator: agent
reviewed_by: ""
---

::: answer chk:prb-outcomes
1. M, A, T, H và S. Năm tấm thẻ giống nhau, nên năm kết quả này đồng khả năng.
2. Không. Tổng 2 xảy ra theo 1 trong 36 cách, còn tổng 7 theo 6 cách.
3. Hãy cắt nó thành 4 phần bằng nhau. Khi đó 3 phần màu trắng.
4. Số 6 nằm trong “lớn” và cũng nằm trong “sáu”, nên nó được đếm hai lần. Danh sách đúng là 1, 2, 3, 4, 5 và 6, mỗi số một lần.
:::

::: answer chk:prb-ratio
1. Các kết quả 5 và 6 lớn hơn 4, nên xác suất là $\tfrac{2}{6} = \tfrac{1}{3}$, hay $33\tfrac{1}{3}\%$.
2. Túi có 10 thẻ. $P(\text{trắng}) = \tfrac{5}{10} = \tfrac{1}{2}$ và $P(\text{đen}) = \tfrac{1}{10}$.
3. $P(\text{xanh lam}) = \tfrac{4}{8} = 0.5$.
4. Leo đã chia số bạn nữ cho số bạn nam, một tỉ số phần với phần. Lớp có $12 + 18 = 30$ học sinh, nên $P(\text{nữ}) = \tfrac{12}{30} = \tfrac{2}{5}$.
:::

::: answer chk:prb-scale
1. $P(\text{xanh lam}) = \tfrac{5}{5} = 1$, nên màu xanh lam là chắc chắn. $P(\text{đỏ}) = \tfrac{0}{5} = 0$, nên màu đỏ là không thể.
2. “Ra 6” có xác suất $\tfrac{1}{6}$, “ra 1 hoặc 2” có xác suất $\tfrac{2}{6}$, và “ra một số lớn hơn 1” có xác suất $\tfrac{5}{6}$.
3. Theo @thm:prb-zero-one, một xác suất không bao giờ nhỏ hơn 0. Bạn ấy đã nhầm, nên bạn ấy cần đếm lại.
4. $\tfrac{2}{5} = \tfrac{14}{35}$ và $\tfrac{3}{7} = \tfrac{15}{35}$. Màu đỏ có nhiều khả năng hơn với vòng quay 2.
:::

::: answer chk:prb-not
1. $P(\text{không đen}) = 1 - \tfrac{2}{7} = \tfrac{5}{7}$.
2. Các cặp (2, 6), (3, 5), (4, 4), (5, 3) và (6, 2) có tổng 8. Vậy $P(\text{tổng } 8) = \tfrac{5}{36}$ và $P(\text{không tổng } 8) = \tfrac{31}{36}$.
3. Câu thứ nhất: có. “Ra 1” và “ra 2” không có kết quả chung, và $\tfrac{1}{6} + \tfrac{1}{6} = \tfrac{2}{6}$. Câu thứ hai: không. Cả hai biến cố đều chứa số 1. Biến cố “lẻ hoặc nhỏ hơn 3” chứa 1, 2, 3 và 5, nên xác suất của nó là $\tfrac{4}{6}$, nhưng $\tfrac{3}{6} + \tfrac{2}{6} = \tfrac{5}{6}$.
4. Sáu cặp (1, 1), (2, 2), ..., (6, 6) ra cùng một số, nên xác suất là $\tfrac{6}{36} = \tfrac{1}{6}$.
:::

::: solution exr:prb-list
1. Các kết quả 1, 2, 3, 4 và 5 đồng khả năng, vì các phần bằng nhau.
2. Sáu tấm thẻ là các kết quả đồng khả năng. Các chữ cái thì không đồng khả năng: chữ C có trên hai tấm thẻ, nên khả năng ra C gấp đôi khả năng ra H.
3. Các kết quả là các màu như trắng, đen, xám, đỏ và xanh lam. Chúng không đồng khả năng: một số màu ô tô phổ biến hơn hẳn các màu khác.
:::

::: solution exr:prb-die
$P(\text{ra 3}) = \tfrac{1}{6}$, $P(\text{một số lẻ}) = \tfrac{3}{6} = \tfrac{1}{2}$, $P(\text{một số lớn hơn 2}) = \tfrac{4}{6} = \tfrac{2}{3}$ và $P(\text{ra 9}) = 0$.
:::

::: solution exr:prb-bag
Túi có 10 thẻ. $P(\text{đỏ}) = \tfrac{5}{10} = \tfrac{1}{2} = 0.5 = 50\%$, $P(\text{xanh lá}) = \tfrac{3}{10} = 0.3 = 30\%$ và $P(\text{vàng}) = \tfrac{2}{10} = \tfrac{1}{5} = 0.2 = 20\%$.
:::

::: solution exr:prb-cards
Các bội của 5 là 5, 10, 15 và 20, nên xác suất là $\tfrac{4}{20} = \tfrac{1}{5}$. Các số nguyên tố là 2, 3, 5, 7, 11, 13, 17 và 19, nên xác suất là $\tfrac{8}{20} = \tfrac{2}{5}$. Các số từ 16 đến 20 lớn hơn 15, nên xác suất là $\tfrac{5}{20} = \tfrac{1}{4}$.
:::

::: solution exr:prb-line
$P(\text{xanh lam}) = \tfrac{4}{8} = \tfrac{1}{2}$, $P(\text{trắng}) = \tfrac{3}{8}$, $P(\text{đen}) = \tfrac{1}{8}$, $P(\text{đỏ}) = 0$ và $P(\text{không đỏ}) = 1$. Trên đoạn thẳng, màu đỏ ở 0, màu đen ở $\tfrac{1}{8}$, màu trắng ở $\tfrac{3}{8}$, màu xanh lam ở $\tfrac{1}{2}$ và “không đỏ” ở 1.
:::

::: solution exr:prb-not1
1. $P(\text{không } A) = 1 - 0.35 = 0.65$.
2. $P(B) = 1 - \tfrac{3}{8} = \tfrac{5}{8}$.
3. $100\% - 70\% = 30\%$.
:::

::: solution exr:prb-shares
Với mẫu số 6: $\tfrac{1}{2} = \tfrac{3}{6}$, $\tfrac{1}{3} = \tfrac{2}{6}$ và $\tfrac{1}{6}$. Hãy cắt vòng quay thành 6 phần bằng nhau: màu đỏ chiếm 3 phần, màu xanh lam 2 phần và màu trắng 1 phần. Vậy $P(\text{đỏ}) = \tfrac{3}{6}$, $P(\text{xanh lam}) = \tfrac{2}{6}$ và $P(\text{trắng}) = \tfrac{1}{6}$, và $\tfrac{3}{6} + \tfrac{2}{6} + \tfrac{1}{6} = 1$.
:::

::: solution exr:prb-compare
Dưới dạng số thập phân: $\tfrac{7}{20} = 0.35$, $\tfrac{9}{25} = 0.36$ và $\tfrac{4}{12} \approx 0.333$. Lấy từ hộp 2 thì khả năng trúng thưởng cao nhất.
:::

::: solution exr:prb-word
Các chữ cái là P, R, O, B, A, B, I, L, I, T và Y. Chữ B có trên 2 tấm thẻ, nên $P(\text{B}) = \tfrac{2}{11}$. Các nguyên âm là O, A, I và I, trên 4 tấm thẻ, nên $P(\text{một nguyên âm}) = \tfrac{4}{11}$ và $P(\text{không phải nguyên âm}) = 1 - \tfrac{4}{11} = \tfrac{7}{11}$.
:::

::: solution exr:prb-sums
Tổng 6 đến từ (1, 5), (2, 4), (3, 3), (4, 2) và (5, 1), nên $P(\text{tổng } 6) = \tfrac{5}{36}$. Các tổng 10, 11 và 12 đến từ 3, 2 và 1 cặp, nên $P(\text{tổng từ } 10 \text{ trở lên}) = \tfrac{6}{36} = \tfrac{1}{6}$. Một tổng là số lẻ khi một con xúc xắc ra số lẻ và con kia ra số chẵn. Điều đó xảy ra ở $3 \times 3 = 9$ cặp có con xúc xắc thứ nhất ra số lẻ và ở 9 cặp có con xúc xắc thứ nhất ra số chẵn, nên $P(\text{tổng lẻ}) = \tfrac{18}{36} = \tfrac{1}{2}$.
:::

::: solution exr:prb-difference
Trong bảng, hiệu 0 xuất hiện 6 lần, 1 xuất hiện 10 lần, 2 xuất hiện 8 lần, 3 xuất hiện 6 lần, 4 xuất hiện 4 lần và 5 xuất hiện 2 lần. Kiểm tra: $6 + 10 + 8 + 6 + 4 + 2 = 36$. Vậy các xác suất là $\tfrac{6}{36}$, $\tfrac{10}{36}$, $\tfrac{8}{36}$, $\tfrac{6}{36}$, $\tfrac{4}{36}$ và $\tfrac{2}{36}$. Hiệu có nhiều khả năng xảy ra nhất là 1, với xác suất $\tfrac{10}{36} = \tfrac{5}{18}$.
:::

::: solution exr:prb-add-red
1. Thêm 2 thẻ đỏ. Khi đó túi có 5 thẻ đỏ trong 10 thẻ, và $\tfrac{5}{10} = \tfrac{1}{2}$.
2. Với $x$ thẻ đỏ thêm vào, $P(\text{đỏ}) = \dfrac{3 + x}{8 + x}$. Ta cần $4 \times (3 + x) = 3 \times (8 + x)$, nên $12 + 4x = 24 + 3x$ và $x = 12$. Kiểm tra: 15 thẻ đỏ trong 20 thẻ cho $\tfrac{15}{20} = \tfrac{3}{4}$.
:::

::: solution exr:prb-missing
$P(\text{xanh lá}) = 1 - \tfrac{1}{4} - \tfrac{1}{3} = \tfrac{12}{12} - \tfrac{3}{12} - \tfrac{4}{12} = \tfrac{5}{12}$. Vậy 10 thẻ là $\tfrac{5}{12}$ của túi, và $\tfrac{1}{12}$ của túi là 2 thẻ. Túi có 24 thẻ: 6 thẻ đỏ, 8 thẻ xanh lam và 10 thẻ xanh lá.
:::

::: solution exr:prb-two-coins
Ba kết quả của Leo không đồng khả năng. Với một đồng xu đỏ và một đồng xu xanh lam, bốn kết quả là HH, HT, TH và TT, trong đó chữ cái thứ nhất là của đồng xu đỏ. Bốn kết quả này đồng khả năng. Một mặt ngửa và một mặt sấp xảy ra ở hai kết quả trong số đó, HT và TH. Vậy $P(\text{hai mặt ngửa}) = \tfrac{1}{4}$, $P(\text{hai mặt sấp}) = \tfrac{1}{4}$ và $P(\text{một mặt ngửa và một mặt sấp}) = \tfrac{2}{4} = \tfrac{1}{2}$.
:::

::: solution exr:prb-class
$30 - 14 - 9 = 7$ học sinh đi ô tô, nên $P(\text{ô tô}) = \tfrac{7}{30}$. $P(\text{không đi bộ}) = 1 - \tfrac{14}{30} = \tfrac{16}{30} = \tfrac{8}{15}$. $P(\text{xe buýt hoặc ô tô}) = \tfrac{9}{30} + \tfrac{7}{30} = \tfrac{16}{30} = \tfrac{8}{15}$. Hai biến cố sau cùng là một biến cố.
:::

::: solution exr:prb-or-not
Theo @prop:prb-or, $P(A \text{ hoặc } B) = 0.3 + 0.45 = 0.75$. “Cả A và B đều không xảy ra” là biến cố “không (A hoặc B)”, nên theo @thm:prb-not, xác suất của nó là $1 - 0.75 = 0.25$.
:::

::: solution exr:prb-design
Các phần là $\tfrac{1}{2}$, $\tfrac{1}{3}$ và $\tfrac{1}{6}$ của $360^\circ$: màu đỏ $180^\circ$, màu xanh lam $120^\circ$ và màu xanh lá $60^\circ$. Với túi, hãy viết các phân số với mẫu số chung nhỏ nhất 6: $\tfrac{3}{6}$, $\tfrac{2}{6}$ và $\tfrac{1}{6}$. Túi nhỏ nhất có 3 thẻ đỏ, 2 thẻ xanh lam và 1 thẻ xanh lá.
:::

::: hint exr:prb-seven
Với một tổng $s$, số $a$ của con xúc xắc thứ nhất quyết định số $s - a$ của con xúc xắc thứ hai. Hãy tìm các giá trị của $a$ sao cho cả hai số đều từ 1 đến 6.
:::

::: solution exr:prb-seven
Một cặp $(a, b)$ có tổng $s$ khi $b = s - a$. Vậy ta đếm các giá trị của $a$ từ 1 đến 6 sao cho $s - a$ cũng từ 1 đến 6.

Xét $s$ từ 2 đến 7. Khi đó $a$ có thể là $1, 2, \ldots, s - 1$, vì khi đó $b = s - a$ từ 1 đến $s - 1$, và $s - 1 \leq 6$. Một số $a$ lớn hơn cho $b \leq 0$. Vậy có $s - 1$ cặp.

Xét $s$ từ 7 đến 12. Ta cần $s - a \leq 6$, tức là $a \geq s - 6$, và $a \leq 6$. Vậy $a$ là một trong các số $s - 6, s - 5, \ldots, 6$, và có $6 - (s - 6) + 1 = 13 - s$ số như vậy. Với mỗi số đó, $b = s - a$ từ $s - 6$ đến 6, nên nó là một mặt của con xúc xắc.

Với $s \leq 7$, số $s - 1$ nhiều nhất là 6, và với $s \geq 7$, số $13 - s$ nhiều nhất là 6. Cả hai chỉ bằng 6 khi $s = 7$. Vậy 7 có nhiều cặp nhất, và nó là tổng có nhiều khả năng xảy ra nhất.
:::

::: hint exr:prb-pour
Hãy nhân chéo mỗi bất đẳng thức giữa hai phân số. Cả hai bất đẳng thức đều trở thành $a \times m < b \times n$.
:::

::: solution exr:prb-pour
Mọi số ở đây đều là số đếm, và $n$ và $m$ là số dương. Điều kiện $\tfrac{a}{n} < \tfrac{b}{m}$ có nghĩa là $a \times m < b \times n$, sau khi ta nhân cả hai vế với $n \times m$.

Túi mới có $a + b$ thẻ đỏ trong $n + m$ thẻ. Bất đẳng thức $\dfrac{a}{n} < \dfrac{a + b}{n + m}$ có nghĩa là $a \times (n + m) < (a + b) \times n$, tức là $a \times n + a \times m < a \times n + b \times n$. Đây là $a \times m < b \times n$, và điều này đúng.

Bất đẳng thức $\dfrac{a + b}{n + m} < \dfrac{b}{m}$ có nghĩa là $(a + b) \times m < b \times (n + m)$, tức là $a \times m + b \times m < b \times n + b \times m$. Đây lại là $a \times m < b \times n$, và điều này đúng.
:::

::: hint exr:prb-share
Giả sử không có kết quả nào thuộc cả A và B, và hãy dùng @prop:prb-or và @thm:prb-zero-one.
:::

::: solution exr:prb-share
Giả sử không có kết quả nào thuộc cả A và B. Khi đó @prop:prb-or cho $P(A \text{ hoặc } B) = P(A) + P(B)$, và số này lớn hơn 1. Nhưng “A hoặc B” là một biến cố, nên theo @thm:prb-zero-one, xác suất của nó nhiều nhất là 1. Điều này không thể xảy ra. Vậy có một kết quả thuộc cả A và B.
:::
