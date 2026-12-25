---
title: Hai tập và ba tập
source: content/D1-discrete-mathematics/05-inclusion-exclusion/01-two-and-three-sets.md
source_hash: "59042c1e"
translator: agent
reviewed_by: ""
---

Quy tắc cộng của Chương 1 đếm hợp của các tập rời nhau: $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert$ khi $A \cap B = \varnothing$. Khi các tập chồng lên nhau, tổng $\lvert A \rvert + \lvert B \rvert$ đếm mỗi phần tử của $A \cap B$ hai lần, một lần trong $A$ và một lần trong $B$. Mục này sửa lại tổng đó, trước hết cho hai tập, sau đó cho ba tập.

## Hai tập

::: proposition prop:ie-two-sets (Hai tập)
Cho $A$ và $B$ là các tập hữu hạn. Khi đó
$$ \lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert . $$ {#eq:ie-two}
:::

::: proof
Hợp $A \cup B$ là hợp rời nhau của $A$ và $B \setminus A$, nên theo @thm:sum-rule, $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \setminus A \rvert$. Tập $B$ là hợp rời nhau của $B \setminus A$ và $A \cap B$, nên $\lvert B \rvert = \lvert B \setminus A \rvert + \lvert A \cap B \rvert$. Rút $\lvert B \setminus A \rvert$ từ đẳng thức thứ hai rồi thay vào đẳng thức thứ nhất.
:::

::: lean prop:ie-two-sets
:::

Câu hỏi thường hỏi về các phần tử nằm ngoài cả hai tập. Cho $U$ là một tập hữu hạn chứa $A$ và $B$; ta gọi nó là tập vũ trụ. Các phần tử của $U$ không thuộc $A$ và cũng không thuộc $B$ tạo thành phần bù của $A \cup B$ trong $U$, nên số các phần tử đó là
$$ \lvert U \rvert - \lvert A \rvert - \lvert B \rvert + \lvert A \cap B \rvert . $$ {#eq:ie-two-none}
Với lớp học ở @fig:ie-venn-two, số này là $30 - 18 - 15 + 8 = 5$.

::: example ex:ie-two-or-three (Chia hết cho 2 hoặc cho 3)
Trong các số $1, 2, \dots, 100$, có bao nhiêu số chia hết cho 2 hoặc cho 3? Với một số nguyên dương $d$, các bội của $d$ trong $[N]$ là $d, 2d, \dots, qd$ với $qd \le N < (q + 1) d$, nên có $\lfloor N / d \rfloor$ bội như thế, trong đó $\lfloor x \rfloor$ là số nguyên lớn nhất không vượt quá $x$. Gọi $A$ là tập các bội của 2 trong $[100]$ và $B$ là tập các bội của 3. Một số thuộc $A \cap B$ khi cả 2 và 3 đều chia hết nó, tức là khi 6 chia hết nó. Vậy
$$ \lvert A \cup B \rvert = \lfloor 100/2 \rfloor + \lfloor 100/3 \rfloor - \lfloor 100/6 \rfloor = 50 + 33 - 16 = 67 , $$
và có $100 - 67 = 33$ số không chia hết cho số nào trong hai số đó.
:::

## Ba tập

Với ba tập $A$, $B$, $C$, tổng $\lvert A \rvert + \lvert B \rvert + \lvert C \rvert$ đếm một phần tử thuộc đúng hai tập hai lần, và một phần tử thuộc cả ba tập ba lần. Trừ đi ba giao từng đôi thì sửa được loại thứ nhất, nhưng lại trừ loại thứ hai đi ba lần, nên phải cộng nó trở lại thêm một lần.

::: proposition prop:ie-three-sets (Ba tập)
Cho $A$, $B$ và $C$ là các tập hữu hạn. Khi đó
$$ \lvert A \cup B \cup C \rvert = \lvert A \rvert + \lvert B \rvert + \lvert C \rvert - \lvert A \cap B \rvert - \lvert A \cap C \rvert - \lvert B \cap C \rvert + \lvert A \cap B \cap C \rvert . $$ {#eq:ie-three}
:::

::: proof
Áp dụng @eq:ie-two cho hai tập $A \cup B$ và $C$:
$$ \lvert A \cup B \cup C \rvert = \lvert A \cup B \rvert + \lvert C \rvert - \lvert (A \cup B) \cap C \rvert . $$
Theo @eq:ie-two, số hạng thứ nhất bằng $\lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$. Giao $(A \cup B) \cap C$ là hợp của $A \cap C$ và $B \cap C$, và giao của hai tập này là $A \cap B \cap C$. Vậy @eq:ie-two cho $\lvert (A \cup B) \cap C \rvert = \lvert A \cap C \rvert + \lvert B \cap C \rvert - \lvert A \cap B \cap C \rvert$. Ghép hai kết quả lại.
:::

::: lean prop:ie-three-sets
:::

Chứng minh thứ hai xét các miền của hình vẽ, như ở @fig:ie-venn-three. Mỗi phần tử của $A \cup B \cup C$ nằm trong đúng một trong bảy miền, và vế phải của @eq:ie-three đếm các phần tử của mỗi miền đúng một lần.

::: figure fig:ie-venn-three {fig=d1-venn-three width=0.7}
Bảy miền của ba tập và số lần vế phải của @eq:ie-three đếm một phần tử của mỗi miền. Một phần tử thuộc một tập được đếm một lần; thuộc hai tập thì được các tập đơn lẻ đếm hai lần và được các cặp trừ đi một lần; thuộc cả ba tập thì được đếm ba lần, rồi bị trừ ba lần, rồi được cộng thêm một lần.
:::

::: example ex:ie-none-of-three (Không chia hết cho 2, 3, 5)
Trong các số $1, \dots, 100$, có bao nhiêu số không chia hết cho số nào trong ba số 2, 3 và 5? Gọi $A$, $B$, $C$ là các tập bội của 2, 3 và 5 trong $[100]$. Một số chia hết cho hai trong các số nguyên tố này thì chia hết cho tích của chúng, nên các giao từng đôi là các tập bội của 6, 10 và 15, còn giao của cả ba là tập các bội của 30. Theo @eq:ie-three,
$$ \lvert A \cup B \cup C \rvert = (50 + 33 + 20) - (16 + 10 + 6) + 3 = 74 , $$
và có $100 - 74 = 26$ số không chia hết cho số nào trong ba số đó.
:::

::: pitfall pit:ie-intersections (Tính các giao một cách cẩn thận)
Các bội chung của 4 và 6 là các bội của 12, [[least-common-multiple|bội chung nhỏ nhất]] của chúng, chứ không phải các bội của $4 \cdot 6 = 24$. Chẳng hạn, 12 là bội của cả 4 và 6. Phép lấy tích dùng được cho 2, 3 và 5 trong @ex:ie-none-of-three vì chúng không có thừa số chung. Nói chung, hãy viết ra điều kiện mà một phần tử của giao phải thỏa mãn, rồi đếm trực tiếp tập đó.
:::

::: check chk:ie-two-three
1. Trong một nhóm 40 người, 25 người thích trà, 20 người thích cà phê và 10 người thích cả hai. Có bao nhiêu người không thích thứ nào?
2. Trong các số $1, \dots, 60$, có bao nhiêu số chia hết cho 4 hoặc cho 6?
3. Ba tập có $\lvert A \rvert = \lvert B \rvert = \lvert C \rvert = 10$, mỗi giao từng đôi có 4 phần tử, và $\lvert A \cap B \cap C \rvert = 2$. Tìm $\lvert A \cup B \cup C \rvert$.
:::
