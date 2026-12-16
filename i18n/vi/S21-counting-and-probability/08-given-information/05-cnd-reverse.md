---
title: "Đảo ngược điều kiện"
source: content/S21-counting-and-probability/08-given-information/05-cnd-reverse.md
source_hash: "11dd161c"
translator: agent
reviewed_by: ""
---

Giả sử một bản tin nói: hầu hết các vụ tai nạn ô tô xảy ra gần nhà. Điều này có nghĩa là những con đường gần nhà nguy hiểm nhất không? Hoàn toàn không. Phần lớn việc lái xe diễn ra gần nhà, nên phần lớn các vụ tai nạn cũng xảy ra ở đó. Bản tin cho $P(\text{gần nhà} \mid \text{tai nạn})$. Một người lái xe muốn biết mức rủi ro của một con đường thì cần $P(\text{tai nạn} \mid \text{gần nhà})$. Đây là hai số khác nhau. Mục này chỉ ra hai số đó có thể cách xa nhau đến mức nào, và cách tìm số này từ số kia.

## Hai câu hỏi khác nhau

Ta đã gặp vài cặp kiểu này:

- Với hai con xúc xắc, $P(\text{hai số giống nhau} \mid \text{tổng } 8) = \frac{1}{5}$, nhưng $P(\text{tổng } 8 \mid \text{hai số giống nhau}) = \frac{1}{6}$, vì chỉ một trong 6 kết quả có hai số giống nhau có tổng bằng 8.
- Với một lá bài, $P(\text{lá già} \mid \text{lá hình}) = \frac{1}{3}$, nhưng $P(\text{lá hình} \mid \text{lá già}) = 1$.
- Trong @ex:cnd-revision, $P(\text{đạt} \mid \text{học ôn}) = 0.9$, nhưng $P(\text{học ôn} \mid \text{đạt}) = \frac{72}{120} = 0.6$.

Cả hai xác suất có điều kiện có cùng tử số, $P(A \cap B)$. Chúng có mẫu số khác nhau: $P(B)$ cho $P(A \mid B)$, và $P(A)$ cho $P(B \mid A)$. @fig:cnd-reverse cho thấy lý do. Giao có thể là phần lớn của một biến cố nhỏ và là một phần nhỏ của một biến cố lớn.

::: figure fig:cnd-reverse {fig=s21-cnd-reverse width=0.6}
Một biến cố nhỏ $A$ và một biến cố lớn $B$. Phần lớn của $A$ nằm trong $B$, nên $P(B \mid A)$ lớn. Cùng giao đó chỉ là một phần nhỏ của $B$, nên $P(A \mid B)$ nhỏ.
:::

::: theorem thm:cnd-swap (Đảo ngược điều kiện)
Cho $P(A) > 0$ và $P(B) > 0$. Khi đó
$$ P(A \mid B) \cdot P(B) = P(B \mid A) \cdot P(A). $$
Vì vậy $P(A \mid B) = P(B \mid A)$ khi và chỉ khi $P(A) = P(B)$, hoặc $P(A \cap B) = 0$.
:::

::: proof
Theo công thức nhân, cả hai vế đều bằng $P(A \cap B)$. Bây giờ giả sử $P(A \mid B) = P(B \mid A) = c$. Nếu $c > 0$, đẳng thức $c \cdot P(B) = c \cdot P(A)$ cho $P(B) = P(A)$. Nếu $c = 0$, thì $P(A \cap B) = c \cdot P(B) = 0$. Ngược lại, nếu $P(A) = P(B)$, hai thương $\frac{P(A \cap B)}{P(B)}$ và $\frac{P(A \cap B)}{P(A)}$ bằng nhau, và nếu $P(A \cap B) = 0$, cả hai đều bằng 0.
:::

Định lý cho xác suất có điều kiện thứ hai từ xác suất có điều kiện thứ nhất:
$$ P(B \mid A) = \frac{P(A \mid B) \cdot P(B)}{P(A)}. $$
Ta cũng cần hai xác suất $P(A)$ và $P(B)$. Không có chúng thì không thể đảo ngược.

::: example ex:cnd-which-bag (Túi nào?)
Trong @ex:cnd-two-bags, một viên bi đỏ đã được lấy ra. Xác suất để nó đến từ túi 1 là bao nhiêu?

Ta biết $P(\text{đỏ} \mid \text{túi } 1) = \frac{3}{4}$, $P(\text{túi } 1) = \frac{1}{3}$, và công thức xác suất toàn phần đã cho $P(\text{đỏ}) = \frac{17}{36}$. Vì vậy
$$ P(\text{túi } 1 \mid \text{đỏ}) = \frac{\frac{3}{4} \cdot \frac{1}{3}}{\frac{17}{36}} = \frac{\frac{1}{4}}{\frac{17}{36}} = \frac{9}{17} \approx 0.53. $$
Túi 1 chỉ được chọn với xác suất $\frac{1}{3}$, nhưng một viên bi đỏ làm tăng xác suất lên $\frac{9}{17}$, vì túi 1 có nhiều viên bi đỏ hơn.
:::

Các bước tương tự trả lời câu hỏi cho các bu lông: nếu một bu lông bị lỗi, khả năng nó đến từ máy 3 là bao nhiêu? Đường đi qua máy 3 có xác suất 0.010 trong 0.029 kết thúc ở “bị lỗi”, nên đáp số là $\frac{0.010}{0.029} \approx 0.34$. Máy 3 chỉ làm 20% số bu lông, nhưng khoảng 34% số bu lông bị lỗi.

Các câu hỏi này đi từ một kết quả ngược về nguyên nhân của nó: từ một viên bi đỏ về túi, từ một bu lông bị lỗi về máy. Chương 10 viết các bước này thành một công thức, công thức Bayes, và dùng nó cho trường hợp quan trọng nhất: một xét nghiệm y khoa.

::: pitfall pit:cnd-prosecutor (Nhóm máu hiếm)
Máu tìm thấy tại một vụ án có một nhóm mà cứ 1000 người thì có 1 người mang. Một người đàn ông có nhóm máu này. Một luật sư nói: “Xác suất để một người vô tội có nhóm máu này là $\frac{1}{1000}$. Vì vậy xác suất để người đàn ông này vô tội là $\frac{1}{1000}$.” Số thứ nhất là $P(\text{nhóm máu này} \mid \text{vô tội})$. Khẳng định thứ hai nói về $P(\text{vô tội} \mid \text{nhóm máu này})$. Trong một thành phố 200 000 dân, khoảng 200 người có nhóm máu này, và nhiều nhất một người trong số họ để lại vết máu. Vì vậy riêng nhóm máu chỉ là một bằng chứng yếu.
:::

::: check chk:cnd-reverse
1. Trong một lớp, 12 trong 30 học sinh chơi bóng đá, và 8 trong 12 em đó là nam. Lớp có 15 bạn nam. Tìm $P(\text{nam} \mid \text{bóng đá})$ và $P(\text{bóng đá} \mid \text{nam})$.
2. $P(A) = 0.2$, $P(B) = 0.5$ và $P(A \mid B) = 0.3$. Tìm $P(B \mid A)$.
3. Trong @ex:cnd-bolts, tìm xác suất để một bu lông bị lỗi đến từ máy 1.
4. Giải thích bằng lời tại sao $P(\text{có bốn chân} \mid \text{là một con chó})$ và $P(\text{là một con chó} \mid \text{có bốn chân})$ cách xa nhau.
:::
