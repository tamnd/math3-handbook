---
title: Lời giải
source: content/S21-counting-and-probability/08-given-information/solutions.md
source_hash: "3daa0452"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cnd-restrict
1. Không gian mẫu mới là $\{3, 4, 5, 6\}$, và 4 và 6 là số chẵn: $\frac{2}{4} = \frac{1}{2}$.
2. Tin này giữ lại HH, HT và TH, nên xác suất là $\frac{1}{3}$.
3. Trong 120 học sinh đạt, 72 em đã học khóa ôn tập: $\frac{72}{120} = 0.6$.
4. Con xúc xắc xanh phải ra 4, 5 hoặc 6: $\frac{3}{6} = \frac{1}{2}$.
:::

::: answer chk:cnd-definition
1. $P(A \mid B) = \frac{0.2}{0.5} = 0.4$ và $P(B \mid A) = \frac{0.2}{0.6} = \frac{1}{3}$.
2. $P(\text{không đạt} \mid \text{không học ôn}) = \frac{72}{120} = 0.6$ và $P(\text{không học ôn} \mid \text{không đạt}) = \frac{72}{80} = 0.9$.
3. $P(\text{lẻ}) = 0.5 + 0.2 = 0.7$, nên $P(1 \mid \text{lẻ}) = \frac{0.5}{0.7} = \frac{5}{7}$.
4. Định nghĩa chia cho $P(B)$, và ta không thể chia cho 0. Ngoài ra, ta không thể biết rằng một biến cố có xác suất 0 đã xảy ra.
:::

::: answer chk:cnd-product
1. $\frac{26}{52} \cdot \frac{25}{51} = \frac{25}{102} \approx 0.25$.
2. $P(\mathrm{RR}) + P(\mathrm{BB}) = \frac{20}{56} + \frac{6}{56} = \frac{13}{28}$.
3. $\frac{8}{10} \cdot \frac{7}{9} \cdot \frac{6}{8} = \frac{7}{15}$.
4. $0.4 \cdot 0.25 = 0.1$.
:::

::: answer chk:cnd-total
1. $0.6 \cdot 0.1 + 0.4 \cdot 0.3 = 0.06 + 0.12 = 0.18$.
2. $\frac{1}{2} \cdot \frac{1}{6} + \frac{1}{2} \cdot \frac{11}{36} = \frac{6 + 11}{72} = \frac{17}{72}$.
3. Bây giờ túi 1 có xác suất $\frac{1}{2}$: $\frac{1}{2} \cdot \frac{3}{4} + \frac{1}{2} \cdot \frac{1}{3} = \frac{13}{24}$.
4. $0.4 \cdot 0.75 + 0.6 \cdot 0.5 = 0.6$, nên 60% của lớp.
:::

::: answer chk:cnd-reverse
1. $P(\text{nam} \mid \text{bóng đá}) = \frac{8}{12} = \frac{2}{3}$ và $P(\text{bóng đá} \mid \text{nam}) = \frac{8}{15}$.
2. $P(B \mid A) = \frac{0.3 \cdot 0.5}{0.2} = 0.75$.
3. $\frac{0.010}{0.029} \approx 0.34$.
4. Hầu như con chó nào cũng có bốn chân, nên số thứ nhất gần bằng 1. Nhiều con vật có bốn chân không phải là chó, nên số thứ hai nhỏ. Hai số này chia cùng một giao cho số con chó và cho số con vật có bốn chân.
:::

## Bài tập

::: solution exr:cnd-die
Không gian mẫu mới là $\{4, 5, 6\}$. (a) $\frac{2}{3}$. (b) $\frac{1}{3}$. Các số chẵn là 2, 4 và 6, và hai số trong đó lớn hơn 3, nên đáp số cuối cũng là $\frac{2}{3}$.
:::

::: solution exr:cnd-cards
(a) $\frac{13}{26} = \frac{1}{2}$. (b) 1. (c) Có 40 lá không phải lá hình, và 4 lá trong số đó là lá át: $\frac{1}{10}$. (d) Có 48 lá không phải lá át, và 12 lá trong số đó là lá hình: $\frac{1}{4}$.
:::

::: solution exr:cnd-numbers
$P(A \mid B) = \frac{0.3}{0.5} = 0.6$, $P(B \mid A) = \frac{0.3}{0.6} = 0.5$ và $P(A^{c} \mid B) = 1 - 0.6 = 0.4$. Ngoài ra $P(A \cap B^{c}) = 0.6 - 0.3 = 0.3$ và $P(B^{c}) = 0.5$, nên $P(A \mid B^{c}) = 0.6$. Tin về $B$ không thay đổi xác suất của $A$. Chương 9 gọi các biến cố như vậy là độc lập.
:::

::: solution exr:cnd-pets
| | Nữ | Nam | Tổng |
|---|---:|---:|---:|
| Có thú cưng | 8 | 4 | 12 |
| Không có thú cưng | 7 | 11 | 18 |
| Tổng | 15 | 15 | 30 |

$P(\text{thú cưng} \mid \text{nữ}) = \frac{8}{15}$, $P(\text{nữ} \mid \text{thú cưng}) = \frac{8}{12} = \frac{2}{3}$ và $P(\text{thú cưng} \mid \text{nam}) = \frac{4}{15}$.
:::

::: solution exr:cnd-two-cards
(a) $\frac{26}{52} \cdot \frac{25}{51} = \frac{25}{102}$. (b) $\frac{13}{52} \cdot \frac{12}{51} = \frac{1}{17}$. (c) $\frac{26}{52} \cdot \frac{26}{51} = \frac{13}{51}$.
:::

::: solution exr:cnd-sum-ten
Khi biết xúc xắc đỏ ra 6, xúc xắc xanh phải ra 4: $\frac{1}{6}$. Tổng 10 có các kết quả $(4, 6)$, $(5, 5)$ và $(6, 4)$, và một trong số đó có xúc xắc đỏ ra 6: $\frac{1}{3}$.
:::

::: solution exr:cnd-firms
Cây có các nhánh 0.7 và 0.3, rồi đến “bị lỗi” với 0.01 và 0.04. Vì vậy $P(\text{bị lỗi}) = 0.7 \cdot 0.01 + 0.3 \cdot 0.04 = 0.007 + 0.012 = 0.019$.
:::

::: solution exr:cnd-boys
(a) Tin này giữ lại BB, BG và GB: $\frac{1}{3}$. (b) Với con lớn viết trước, tin này giữ lại BB và GB: $\frac{1}{2}$. (c) Tin này giữ lại BG, GB và GG, và hai trong số đó có một con trai và một con gái: $\frac{2}{3}$.
:::

::: solution exr:cnd-hearts-again
Khi có hoàn lại, $\left(\frac{1}{4}\right)^3 = \frac{1}{64}$. Khi không hoàn lại, không có lá cơ nào có xác suất $\frac{39}{52} \cdot \frac{38}{51} \cdot \frac{37}{50} = \frac{703}{1700}$, nên có ít nhất một lá cơ có xác suất $\frac{997}{1700} \approx 0.59$.
:::

::: solution exr:cnd-blue
Cả ba viên xanh: $\frac{6}{10} \cdot \frac{5}{9} \cdot \frac{4}{8} = \frac{1}{6}$. Bằng cách đếm, $\frac{\binom{6}{3}}{\binom{10}{3}} = \frac{20}{120} = \frac{1}{6}$. Đúng một viên đỏ là RBB, BRB hoặc BBR. Mỗi đường đi có xác suất $\frac{4 \cdot 6 \cdot 5}{10 \cdot 9 \cdot 8} = \frac{1}{6}$, nên đáp số là $\frac{1}{2}$. Bằng cách đếm, $\frac{4 \cdot \binom{6}{2}}{120} = \frac{60}{120}$.
:::

::: solution exr:cnd-firm-back
$P(\text{công ty } 2 \mid \text{bị lỗi}) = \frac{0.012}{0.019} = \frac{12}{19} \approx 0.63$. Công ty 2 bán 30% số bóng đèn nhưng chiếm khoảng 63% số bóng đèn bị lỗi, vì bóng đèn của nó hỏng thường xuyên gấp bốn lần.
:::

::: solution exr:cnd-raise
$P(A \mid B) > P(A)$ có nghĩa là $\frac{P(A \cap B)}{P(B)} > P(A)$, tức là $P(A \cap B) > P(A) \cdot P(B)$. Chia cho $P(A)$: $\frac{P(A \cap B)}{P(A)} > P(B)$, tức là $P(B \mid A) > P(B)$. Nói bằng lời: nếu tin về $B$ làm cho $A$ có khả năng cao hơn, thì tin về $A$ làm cho $B$ có khả năng cao hơn.
:::

::: solution exr:cnd-subset
Nếu $A \subseteq B$, thì $A \cap B = A$, nên $P(A \mid B) = \frac{P(A)}{P(B)}$ và $P(B \mid A) = \frac{P(A)}{P(A)} = 1$. Với con xúc xắc, $P(6 \mid \text{ít nhất } 5) = \frac{1/6}{2/6} = \frac{1}{2}$.
:::

::: solution exr:cnd-product-even
Tích là số lẻ chỉ khi cả hai số đều lẻ, trong 9 kết quả, nên tích là số chẵn trong 27 kết quả. Cả hai số đều chẵn trong $3 \cdot 3 = 9$ kết quả, và các kết quả này đều có tích chẵn. Đáp số là $\frac{9}{27} = \frac{1}{3}$.
:::

::: hint exr:cnd-simpson
Hãy viết tỉ lệ đạt chung của mỗi trường dưới dạng một trung bình có trọng số của tỉ lệ đạt ở hai khóa. Hãy nhìn vào các trọng số.
:::

::: solution exr:cnd-simpson
Trường A có tỉ lệ đạt 80% và 50%, trường B có 85% và 60%, nên B tốt hơn ở mỗi khóa. Tính chung, A có $\frac{90}{120} = 75\%$ đạt và B có $\frac{77}{120} \approx 64\%$ đạt. Chọn ngẫu nhiên một học sinh từ một trường. Theo công thức xác suất toàn phần, tỉ lệ đạt là
$$ P(\text{cơ bản}) \cdot P(\text{đạt} \mid \text{cơ bản}) + P(\text{nâng cao}) \cdot P(\text{đạt} \mid \text{nâng cao}). $$
Ở trường A, các trọng số là $\frac{100}{120}$ và $\frac{20}{120}$, nên phần lớn học sinh ở khóa dễ. Ở trường B, các trọng số là $\frac{20}{120}$ và $\frac{100}{120}$, nên phần lớn học sinh ở khóa khó. Tỉ lệ chung của B gần với tỉ lệ của khóa nâng cao, 60%, và tỉ lệ chung của A gần với tỉ lệ của khóa cơ bản, 80%. Việc so sánh các tỉ lệ chung che giấu sự khác nhau trong cách phân bố học sinh giữa các khóa.
:::

::: hint exr:cnd-three-cards
Đừng đếm các tấm thẻ. Hãy đếm sáu mặt: mỗi mặt có khả năng hướng lên như nhau.
:::

::: solution exr:cnd-three-cards
Ba tấm thẻ có sáu mặt, và mỗi mặt có khả năng hướng lên như nhau. Ba mặt màu đỏ: hai mặt của tấm thẻ đỏ và mặt đỏ của tấm thẻ hai màu. Khi biết một mặt đỏ hướng lên, ba mặt này là đồng khả năng. Với hai trong số đó, mặt úp xuống màu đỏ. Vì vậy xác suất là $\frac{2}{3}$, chứ không phải $\frac{1}{2}$. Tấm thẻ đỏ cho màu đỏ với xác suất 1, còn tấm thẻ hai màu chỉ với xác suất $\frac{1}{2}$, nên một mặt đỏ làm cho tấm thẻ đỏ có khả năng cao hơn.
:::

::: hint exr:cnd-urn
Chia theo màu của viên bi thứ nhất, và dùng công thức xác suất toàn phần. Sau lần rút thứ nhất ra màu đỏ, túi có $r + c$ viên bi đỏ trong tổng số $r + b + c$ viên.
:::

::: solution exr:cnd-urn
Theo công thức xác suất toàn phần,
$$ P(\text{viên thứ hai đỏ}) = \frac{r}{r + b} \cdot \frac{r + c}{r + b + c} + \frac{b}{r + b} \cdot \frac{r}{r + b + c} = \frac{r(r + c + b)}{(r + b)(r + b + c)} = \frac{r}{r + b}. $$
Với $c = 0$, viên bi chỉ được trả lại, và với $c = -1$, nó ở ngoài túi, tức là một lần rút không hoàn lại. Vì vậy kết quả này cũng bao gồm @ex:cnd-bag.
:::

::: hint exr:cnd-chain
Với bước từ $n$ đến $n + 1$, hãy áp dụng công thức nhân cho hai biến cố $A_1 \cap \dots \cap A_n$ và $A_{n + 1}$.
:::

::: solution exr:cnd-chain
Với $n = 1$, quy tắc nói rằng $P(A_1) = P(A_1)$. Giả sử nó đúng với $n$ biến cố, và đặt $C = A_1 \cap \dots \cap A_n$ với $P(C) > 0$. Mỗi giao ngắn hơn $A_1 \cap \dots \cap A_k$ chứa $C$, nên xác suất của nó cũng dương, và mọi xác suất có điều kiện đều được xác định. Theo công thức nhân, $P(C \cap A_{n+1}) = P(C) \cdot P(A_{n+1} \mid C)$. Theo quy tắc cho $n$ biến cố, $P(C)$ là tích của $n$ thừa số đầu tiên. Vì vậy quy tắc đúng với $n + 1$ biến cố.

Đặt $A_i$ là “lá bài thứ $i$ không phải lá át”. Khi đó
$$ P(\text{không có lá át trong năm lá}) = \frac{48}{52} \cdot \frac{47}{51} \cdot \frac{46}{50} \cdot \frac{45}{49} \cdot \frac{44}{48} = \frac{35\,673}{54\,145} \approx 0.659. $$
Bằng cách đếm, $\frac{\binom{48}{5}}{\binom{52}{5}} = \frac{1\,712\,304}{2\,598\,960}$, cùng một số. Chương 7 đã tìm phần bù, có ít nhất một lá át, khoảng 0.341.
:::
