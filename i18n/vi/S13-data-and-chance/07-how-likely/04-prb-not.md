---
title: Không A, và tổng số chấm của hai con xúc xắc
source: content/S13-data-and-chance/07-how-likely/04-prb-not.md
source_hash: "fbb6375c"
translator: agent
reviewed_by: ""
---

Leo cần ra 5 hoặc 6 để thắng một trò chơi. Xác suất để bạn ấy thắng là $\tfrac{2}{6} = \tfrac{1}{3}$. Xác suất để bạn ấy không thắng là bao nhiêu? Bạn ấy không thắng khi ra 1, 2, 3 hoặc 4, nên xác suất đó là $\tfrac{4}{6} = \tfrac{2}{3}$. Hai xác suất cộng lại bằng 1. Trong mục này, ta chứng minh rằng điều đó luôn đúng.

## Biến cố “không A”

::: definition def:prb-complement (Biến cố đối) {lean="none: the school name for the complement of an event in the finite set of outcomes"}
Xét một biến cố A của một phép thử. Biến cố “không A” chứa các kết quả không thuộc A. Nó là **biến cố đối** của A.
:::

Mỗi kết quả thuộc A hoặc thuộc “không A”, và không bao giờ thuộc cả hai. @fig:prb-not cho thấy điều này với trò chơi của Leo.

::: figure fig:prb-not {fig=s13-prb-not width=0.9}
Sáu mặt của một con xúc xắc. Biến cố A, ra 5 hoặc 6, chứa hai mặt được tô màu. Biến cố đối, không A, chứa bốn mặt còn lại. Cùng nhau chúng chứa cả sáu mặt, và chúng không có mặt nào chung.
:::

::: theorem thm:prb-not (Xác suất của không A)
Với mọi biến cố A của một phép thử có các kết quả đồng khả năng,
$$P(\text{không } A) = 1 - P(A).$$
:::

::: proof
Gọi $n$ là số tất cả các kết quả, và $a$ là số kết quả thuộc A. $n - a$ kết quả còn lại thuộc “không A”. Vậy
$$P(\text{không } A) = \frac{n - a}{n} = \frac{n}{n} - \frac{a}{n} = 1 - P(A).$$
:::

Định lý này có ích khi “không A” dễ đếm hơn A. Nó cũng cho ta một cách kiểm tra: $P(A) + P(\text{không } A)$ phải bằng 1.

::: example ex:prb-not-six (Không ra 6)
Với một lần gieo con xúc xắc, $P(\text{ra 6}) = \tfrac{1}{6}$. Vậy $P(\text{không ra 6}) = 1 - \tfrac{1}{6} = \tfrac{5}{6}$. Ta có thể kiểm tra bằng cách đếm: các kết quả 1, 2, 3, 4 và 5 không phải là 6, và có 5 kết quả như vậy.
:::

## Các biến cố không có kết quả chung

Cùng cách đếm đó cho phép cộng các xác suất. Xét con xúc xắc, biến cố “ra 1” và biến cố “ra 5 hoặc 6”. Chúng không có kết quả nào chung. Biến cố “ra 1, 5 hoặc 6” chứa $1 + 2 = 3$ kết quả, nên xác suất của nó là $\tfrac{1}{6} + \tfrac{2}{6} = \tfrac{3}{6}$.

::: proposition prop:prb-or (Cộng các xác suất)
Cho A và B là các biến cố của một phép thử có các kết quả đồng khả năng, và giả sử không kết quả nào thuộc cả A và B. Khi đó
$$P(A \text{ hoặc } B) = P(A) + P(B).$$
:::

::: proof
Gọi $n$ là số tất cả các kết quả, và $a$ và $b$ là số kết quả thuộc A và thuộc B. Biến cố “A hoặc B” chứa các kết quả của A và các kết quả của B. Không kết quả nào bị đếm hai lần, vì không kết quả nào thuộc cả hai. Vậy “A hoặc B” chứa $a + b$ kết quả, và $P(A \text{ hoặc } B) = \dfrac{a + b}{n} = \dfrac{a}{n} + \dfrac{b}{n} = P(A) + P(B)$.
:::

::: example ex:prb-overlap (Một phản ví dụ: chẵn, hoặc lớn hơn 3)
Với con xúc xắc, $P(\text{chẵn}) = \tfrac{3}{6}$ và $P(\text{lớn hơn 3}) = \tfrac{3}{6}$. Mai cộng chúng lại và được $P(\text{chẵn hoặc lớn hơn 3}) = 1$. Nhưng 1 không chẵn và cũng không lớn hơn 3, nên biến cố này không chắc chắn. Hai biến cố có chung các kết quả 4 và 6, và Mai đã đếm chúng hai lần. Biến cố chứa 2, 4, 5 và 6, nên xác suất của nó là $\tfrac{4}{6} = \tfrac{2}{3}$. @prop:prb-or cần các biến cố không có kết quả chung.
:::

## Tổng số chấm của hai con xúc xắc

Khi bạn gieo hai con xúc xắc, tổng có thể là mọi số tự nhiên từ 2 đến 12. Mười một tổng này không đồng khả năng. Để tìm xác suất của chúng, ta dùng các kết quả đồng khả năng: 36 cặp của S8. Hãy nghĩ đến một con xúc xắc đỏ và một con xúc xắc xanh lam. Cặp (2, 5) nghĩa là con đỏ ra 2 và con xanh lam ra 5, và đó là một kết quả khác với (5, 2). @fig:prb-two-dice cho thấy 36 cặp cùng với tổng của chúng.

::: figure fig:prb-two-dice {fig=s13-prb-two-dice width=1}
(a) 36 cặp đồng khả năng của hai con xúc xắc, với con thứ nhất ở cột bên trái và con thứ hai ở hàng trên cùng. Mỗi ô ghi tổng. Sáu ô có tổng bằng 7 được tô màu. (b) Số cặp của mỗi tổng, từ 1 cặp cho tổng 2 tăng lên 6 cặp cho tổng 7, rồi giảm lại còn 1 cặp cho tổng 12.
:::

Tổng 7 xảy ra ở 6 cặp, nên $P(\text{tổng } 7) = \tfrac{6}{36} = \tfrac{1}{6}$. Tổng 2 chỉ xảy ra với (1, 1), nên $P(\text{tổng } 2) = \tfrac{1}{36}$. Tổng 7 có khả năng xảy ra gấp sáu lần tổng 2.

::: example ex:prb-at-least-4 (Tổng ít nhất là 4)
Gieo hai con xúc xắc. Hãy tìm $P(\text{tổng ít nhất là } 4)$.

Bước 1. Biến cố chứa các tổng 4, 5, ..., 12. Có rất nhiều ô phải đếm. Biến cố đối, tổng bằng 2 hoặc 3, nhỏ hơn.

Bước 2. Đếm biến cố đối: tổng 2 có 1 cặp là (1, 1), và tổng 3 có 2 cặp là (1, 2) và (2, 1). Theo @prop:prb-or, $P(\text{tổng 2 hoặc 3}) = \tfrac{1}{36} + \tfrac{2}{36} = \tfrac{3}{36}$.

Bước 3. Dùng @thm:prb-not: $P(\text{tổng ít nhất là } 4) = 1 - \tfrac{3}{36} = \tfrac{33}{36} = \tfrac{11}{12}$.
:::

::: pitfall pit:prb-eleven-sums (Mười một tổng, nên mỗi tổng có xác suất 1 phần 11)
Leo nói: “Hai con xúc xắc cho mười một tổng, từ 2 đến 12. Vậy $P(\text{tổng } 7) = \tfrac{1}{11}$.” Nhưng mười một tổng không đồng khả năng: tổng 7 đến từ 6 cặp, còn tổng 12 chỉ đến từ một cặp. Quy tắc của Leo cũng sẽ cho $P(\text{tổng } 2) = \tfrac{1}{11}$, và con số đó quá lớn. Hãy dùng 36 cặp, vì chúng đồng khả năng.
:::

::: check chk:prb-not
1. Một túi có 7 thẻ, và 2 thẻ trong số đó màu đen. Hãy tìm $P(\text{không đen})$.
2. Gieo hai con xúc xắc. Hãy tìm $P(\text{tổng } 8)$ và $P(\text{không tổng } 8)$.
3. Với một con xúc xắc, có đúng là $P(\text{ra 1 hoặc 2}) = P(\text{ra 1}) + P(\text{ra 2})$ không? Có đúng là $P(\text{lẻ hoặc nhỏ hơn 3}) = P(\text{lẻ}) + P(\text{nhỏ hơn 3})$ không?
4. Gieo hai con xúc xắc. Hãy tìm xác suất để hai con xúc xắc ra cùng một số.
:::
