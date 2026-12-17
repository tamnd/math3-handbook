---
title: Từ 0 đến 1
source: content/S13-data-and-chance/07-how-likely/03-prb-scale.md
source_hash: "9fc9b91f"
translator: agent
reviewed_by: ""
---

Ở S8, bạn đã đặt các biến cố lên một thang khả năng, từ không thể đến chắc chắn. Leo gieo một con xúc xắc, và bạn ấy hỏi về năm biến cố: A, ra 7; B, ra 6; C, ra một số chẵn; D, ra một số nhỏ hơn 6; E, ra một số nhỏ hơn 7. Biến cố A không bao giờ xảy ra, còn E luôn xảy ra. Ba biến cố còn lại nằm đâu đó ở giữa. Xác suất đặt cả năm biến cố lên một đường thẳng, bằng các con số.

## Biến cố không thể và biến cố chắc chắn

::: definition def:prb-impossible-certain (Biến cố không thể và biến cố chắc chắn) {lean="none: the school names for the empty event and the event of all outcomes of a finite experiment"}
Một biến cố không chứa kết quả nào của một phép thử là một **biến cố không thể**. Một biến cố chứa tất cả các kết quả là một **biến cố chắc chắn**.
:::

Với con xúc xắc, “ra 7” là một biến cố không thể, và “ra một số nhỏ hơn 7” là một biến cố chắc chắn. Định lý sau cho biết xác suất của chúng, và cho thấy mọi xác suất khác nằm giữa hai xác suất đó.

::: theorem thm:prb-zero-one (Mọi xác suất đều từ 0 đến 1)
Xét một phép thử có các kết quả đồng khả năng, và một biến cố A. Khi đó
$$0 \leq P(A) \leq 1.$$
Hơn nữa, $P(A) = 0$ khi và chỉ khi A là một biến cố không thể, và $P(A) = 1$ khi và chỉ khi A là một biến cố chắc chắn.
:::

::: proof
Gọi $n$ là số tất cả các kết quả, và $a$ là số kết quả thuộc A. Biến cố A chứa một số kết quả, nên $a$ là một số tự nhiên từ 0 đến $n$: $0 \leq a \leq n$. Chia cho số dương $n$: $0 \leq \tfrac{a}{n} \leq 1$, tức là $0 \leq P(A) \leq 1$. Phân số $\tfrac{a}{n}$ bằng 0 khi và chỉ khi $a = 0$, tức là khi A không chứa kết quả nào. Nó bằng 1 khi và chỉ khi $a = n$, tức là khi A chứa tất cả các kết quả.
:::

Vậy các xác suất nằm trên một đoạn thẳng từ 0 đến 1. @fig:prb-scale cho thấy năm biến cố của con xúc xắc của Leo trên đoạn thẳng đó. Các từ của S8 ứng với các phần của đoạn thẳng. Một biến cố ít có khả năng xảy ra có xác suất nhỏ hơn $\tfrac{1}{2}$, và một biến cố có nhiều khả năng xảy ra có xác suất lớn hơn $\tfrac{1}{2}$. Một khả năng ngang bằng là đúng $\tfrac{1}{2}$.

::: figure fig:prb-scale {fig=s13-prb-scale width=0.95}
Năm biến cố của một lần gieo con xúc xắc trên đoạn thẳng xác suất. A (ra 7) ở 0 và B (ra 6) ở $\tfrac{1}{6}$. C (ra một số chẵn) ở $\tfrac{1}{2}$, D (nhỏ hơn 6) ở $\tfrac{5}{6}$ và E (nhỏ hơn 7) ở 1.
:::

::: example ex:prb-five (Năm biến cố của con xúc xắc)
Con xúc xắc có 6 kết quả đồng khả năng. Biến cố A không chứa kết quả nào, nên $P(A) = \tfrac{0}{6} = 0$. B chứa một kết quả là 6, nên $P(B) = \tfrac{1}{6}$. C chứa 2, 4 và 6, nên $P(C) = \tfrac{3}{6} = \tfrac{1}{2}$. D chứa 1, 2, 3, 4 và 5, nên $P(D) = \tfrac{5}{6}$. E chứa cả sáu kết quả, nên $P(E) = 1$.
:::

::: example ex:prb-too-big (Một phản ví dụ: xác suất bằng 6)
Mai tìm được $P(\text{tổng bằng 7}) = \tfrac{36}{6}$ khi gieo hai con xúc xắc. Số đó bằng 6, lớn hơn 1, nên theo @thm:prb-zero-one nó không thể là một xác suất. Bạn ấy đã viết ngược phân số. Có 6 cặp có tổng bằng 7 trong 36 cặp, nên xác suất là $\tfrac{6}{36} = \tfrac{1}{6}$. Một xác suất nhỏ hơn 0 hoặc lớn hơn 1 luôn cho thấy có lỗi.
:::

## So sánh các xác suất

Xác suất càng lớn thì biến cố càng có nhiều khả năng xảy ra. Để so sánh hai xác suất, ta so sánh hai phân số, như ở S5: viết chúng với cùng một mẫu số, hoặc dưới dạng số thập phân.

::: example ex:prb-two-bags (Túi nào tốt hơn để ra màu đỏ?)
Túi 1 có 3 thẻ đỏ trong 8 thẻ. Túi 2 có 5 thẻ đỏ trong 12 thẻ. Mai muốn lấy được màu đỏ. Bạn ấy nên chọn túi nào?

Bước 1. Tìm hai xác suất: $P_1 = \tfrac{3}{8}$ và $P_2 = \tfrac{5}{12}$.

Bước 2. Viết chúng với mẫu số chung 24: $\tfrac{3}{8} = \tfrac{9}{24}$ và $\tfrac{5}{12} = \tfrac{10}{24}$.

Bước 3. So sánh: $\tfrac{10}{24} > \tfrac{9}{24}$, nên lấy từ túi 2 thì màu đỏ có nhiều khả năng hơn.

Bước 4. Kiểm tra bằng số thập phân: $3 \div 8 = 0.375$ và $5 \div 12 \approx 0.417$.
:::

::: pitfall pit:prb-more-counters (Nhiều thẻ đỏ hơn thì khả năng cao hơn?)
Túi 1 có 4 thẻ đỏ trong 10 thẻ, và túi 2 có 3 thẻ đỏ trong 6 thẻ. Leo chọn túi 1, vì nó có nhiều thẻ đỏ hơn. Nhưng $P_1 = \tfrac{4}{10} = 0.4$ và $P_2 = \tfrac{3}{6} = 0.5$, nên lấy từ túi 2 thì màu đỏ có nhiều khả năng hơn. Một xác suất phụ thuộc vào cả phần và toàn thể. Hãy so sánh các phân số, đừng so sánh các số đếm.
:::

::: check chk:prb-scale
1. Một túi chỉ có 5 thẻ xanh lam. Hãy tìm $P(\text{xanh lam})$ và $P(\text{đỏ})$. Biến cố nào là chắc chắn, và biến cố nào là không thể?
2. Hãy xếp các biến cố sau của một lần gieo con xúc xắc theo thứ tự, bắt đầu từ biến cố ít có khả năng nhất: “ra 1 hoặc 2”, “ra một số lớn hơn 1”, “ra 6”.
3. Mai tìm được một xác suất bằng $-\tfrac{1}{4}$. Bạn sẽ nói gì với bạn ấy?
4. Vòng quay 1 có 5 phần bằng nhau với 2 phần đỏ, và vòng quay 2 có 7 phần bằng nhau với 3 phần đỏ. Vòng quay nào cho màu đỏ với xác suất lớn hơn?
:::
