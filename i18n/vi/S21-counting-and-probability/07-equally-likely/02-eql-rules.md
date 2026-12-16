---
title: "Các quy tắc của xác suất"
source: content/S21-counting-and-probability/07-equally-likely/02-eql-rules.md
source_hash: "35905a63"
translator: agent
reviewed_by: ""
---

Rút một lá bài từ một cỗ bài 52 lá. Xác suất rút được một lá cơ là $\frac{13}{52}$, và xác suất rút được một lá già đen là $\frac{2}{52}$. Xác suất rút được một lá cơ hoặc một lá già đen là bao nhiêu? Không lá bài nào vừa là cả hai, nên ta có thể cộng: $\frac{15}{52}$. Xác suất rút được một lá cơ hoặc một lá già là bao nhiêu? Ở đây có một lá bài, già cơ, vừa là cả hai, và tổng của $\frac{13}{52}$ và $\frac{4}{52}$ đếm nó hai lần. Mục này biến hai trường hợp đó thành các quy tắc, và chứng minh chúng từ các số đếm.

## Các biến cố không thể cùng xảy ra

::: definition def:eql-exclusive (Các biến cố xung khắc) {lean="none: the school name for disjoint events, events whose intersection is empty"}
Hai biến cố $A$ và $B$ là **xung khắc** khi chúng không thể cùng xảy ra, tức là khi $A \cap B = \varnothing$. Các biến cố $A_1, A_2, \dots, A_k$ là xung khắc khi hai biến cố bất kỳ trong số đó là xung khắc.
:::

“Một lá cơ” và “một lá già đen” là xung khắc. “Một lá cơ” và “một lá già” thì không. Một biến cố và phần bù của nó luôn xung khắc. Một từ khác cho xung khắc là rời nhau, như với hai tập không có phần tử chung.

::: theorem thm:eql-addition (Công thức cộng)
Nếu $A$ và $B$ là các biến cố xung khắc, thì
$$ P(A \cup B) = P(A) + P(B). $$
Tổng quát hơn, nếu $A_1, \dots, A_k$ là xung khắc, thì $P(A_1 \cup \dots \cup A_k) = P(A_1) + \dots + P(A_k)$.
:::

::: proof
Các tập $A$ và $B$ không có phần tử chung, nên theo quy tắc cộng (@thm:mpr-addition), $|A \cup B| = |A| + |B|$. Chia cho $|\Omega|$:
$$ P(A \cup B) = \frac{|A| + |B|}{|\Omega|} = \frac{|A|}{|\Omega|} + \frac{|B|}{|\Omega|} = P(A) + P(B). $$
Với $k$ biến cố, quy tắc cộng cho $k$ tập không có phần tử chung cho $|A_1 \cup \dots \cup A_k| = |A_1| + \dots + |A_k|$, và ta chia cho $|\Omega|$ theo cùng cách đó.
:::

Đây là **công thức cộng xác suất**. S13 đã dùng nó cho “đỏ hoặc xanh” từ một túi. Bây giờ nó có một chứng minh cho mọi cặp biến cố xung khắc.

## Phần bù

::: theorem thm:eql-complement (Quy tắc của phần bù)
Với mọi biến cố $A$, $P(A^c) = 1 - P(A)$.
:::

::: proof
Các biến cố $A$ và $A^c$ là xung khắc, và $A \cup A^c = \Omega$. Theo công thức cộng và @thm:eql-range, $P(A) + P(A^c) = P(\Omega) = 1$.
:::

Quy tắc của phần bù là công cụ cho “ít nhất một”. Biến cố “ít nhất một mặt 6 trong bốn lần gieo một con xúc xắc” có nhiều trường hợp: một mặt 6, hai mặt 6, ba hoặc bốn. Phần bù “không có mặt 6 nào trong bốn lần gieo” của nó chỉ có một trường hợp.

::: example ex:eql-four-rolls (Ít nhất một mặt 6 trong bốn lần gieo)
Gieo một con xúc xắc bốn lần. Không gian mẫu là tập các xâu gồm 4 số từ 1 đến 6, nên $|\Omega| = 6^4 = 1296$. Biến cố “không có mặt 6” là tập các xâu gồm 4 số từ 1 đến 5, có $5^4 = 625$ phần tử. Vậy
$$ P(\text{ít nhất một mặt 6}) = 1 - \frac{625}{1296} = \frac{671}{1296} \approx 0.518. $$
Một người chơi đặt cược vào ít nhất một mặt 6 trong bốn lần gieo thắng thường hơn thua một chút. Chương 9 quay lại với ván cược này.
:::

## Các biến cố có thể cùng xảy ra

::: theorem thm:eql-union (Xác suất của một hợp)
Với hai biến cố bất kỳ $A$ và $B$,
$$ P(A \cup B) = P(A) + P(B) - P(A \cap B). $$
:::

::: proof
Theo nguyên lý bao hàm và loại trừ cho hai tập ở Chương 6, $|A \cup B| = |A| + |B| - |A \cap B|$. Chia mỗi số hạng cho $|\Omega|$.
:::

Biểu đồ Venn trong @fig:eql-venn cho thấy tại sao ta phải trừ. Tổng $P(A) + P(B)$ đếm các kết quả trong phần giao hình thấu kính $A \cap B$ hai lần, nên ta bỏ chúng đi một lần. Khi $A$ và $B$ là xung khắc, $P(A \cap B) = 0$, và định lý lại cho công thức cộng.

::: figure fig:eql-venn {fig=s21-eql-venn width=0.7}
Hai biến cố $A$ và $B$ trong không gian mẫu $\Omega$, là hai hình tròn trong một hình chữ nhật. Phần hình thấu kính ở giữa là $A \cap B$. Tổng của hai hình tròn phủ phần thấu kính hai lần.
:::

::: example ex:eql-heart-king (Một lá cơ hoặc một lá già)
Gọi $H$ là “một lá cơ” và $K$ là “một lá già” khi rút một lá từ 52 lá. Khi đó $P(H) = \frac{13}{52}$, $P(K) = \frac{4}{52}$, và $H \cap K$ là già cơ, nên $P(H \cap K) = \frac{1}{52}$. Theo @thm:eql-union,
$$ P(H \cup K) = \frac{13 + 4 - 1}{52} = \frac{16}{52} = \frac{4}{13}. $$
Kiểm tra bằng cách đếm: 13 lá cơ và 3 lá già không phải cơ là 16 lá.
:::

Hai quy tắc nữa suy ra từ các quy tắc ở trên.

::: proposition prop:eql-subset (Một biến cố nhỏ hơn thì ít khả năng hơn)
Nếu $A \subseteq B$, thì $P(A) \le P(B)$, và $P(B) - P(A)$ là xác suất để $B$ xảy ra và $A$ không xảy ra.
:::

::: proof
Các biến cố $A$ và $B \cap A^c$ là xung khắc, và hợp của chúng là $B$, vì mỗi kết quả của $B$ thuộc $A$ hoặc không thuộc $A$. Theo công thức cộng, $P(B) = P(A) + P(B \cap A^c)$, và số hạng cuối không nhỏ hơn 0.
:::

::: proposition prop:eql-at-most (Một hợp không lớn hơn tổng)
Với hai biến cố bất kỳ, $P(A \cup B) \le P(A) + P(B)$.
:::

::: proof
Theo @thm:eql-union, $P(A) + P(B) - P(A \cup B) = P(A \cap B)$, và $P(A \cap B) \ge 0$.
:::

Vậy tổng $P(A) + P(B)$ là một chặn trên nhanh cho xác suất của “$A$ hoặc $B$”. Nó chính xác khi các biến cố là xung khắc.

::: pitfall pit:eql-add-always (Cộng các xác suất chồng lên nhau)
Mai nói: “Xác suất mưa vào thứ Bảy là 0.5, và vào Chủ nhật là 0.5. Vậy chắc chắn trời sẽ mưa vào cuối tuần, vì $0.5 + 0.5 = 1$.” Các biến cố “mưa vào thứ Bảy” và “mưa vào Chủ nhật” có thể cùng xảy ra, nên công thức cộng không áp dụng được. @prop:eql-at-most chỉ nói rằng xác suất không lớn hơn 1, và giá trị thật phụ thuộc vào phần chồng lên nhau. Trước khi cộng hai xác suất, hãy hỏi: cả hai biến cố có thể cùng xảy ra không?
:::

::: check chk:eql-rules
1. Rút một lá bài từ 52 lá. Tìm xác suất rút được một lá đỏ hoặc một lá át.
2. “Một lá đỏ” và “một lá nhép” có xung khắc không? Tìm xác suất rút được một lá đỏ hoặc một lá nhép.
3. $P(A) = 0.6$, $P(B) = 0.5$ và $P(A \cup B) = 0.8$. Tìm $P(A \cap B)$.
4. Tung ba đồng xu. Dùng phần bù để tìm xác suất được ít nhất một mặt ngửa.
:::
