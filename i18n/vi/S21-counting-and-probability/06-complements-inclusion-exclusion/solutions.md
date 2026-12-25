---
title: Lời giải
source: content/S21-counting-and-probability/06-complements-inclusion-exclusion/solutions.md
source_hash: "f4e71844"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:inx-complement
1. Các mã không có 0 và không có 1 có 8 lựa chọn cho mỗi chữ số, nên có $8^4 = 4096$ mã như vậy. Vậy $10\,000 - 4096 = 5904$ mã có chữ số 0 hoặc 1.
2. $26^5 - 21^5 = 11\,881\,376 - 4\,084\,101 = 7\,797\,275$.
3. $\binom{22}{5} - \binom{10}{5} = 26\,334 - 252 = 26\,082$.
4. Một đội gồm hai nữ và một nam, chẳng hạn Ann, Bea và Cal, xuất hiện hai lần: một lần với Ann là bạn nữ đầu tiên và một lần với Bea. Một đội gồm ba nữ xuất hiện ba lần. Đáp số đúng là $\binom{10}{3} - \binom{5}{3} = 120 - 10 = 110$.
:::

::: answer chk:inx-two
1. $32 + 21 - 10 = 43$ người nuôi mèo hoặc chó, nên $50 - 43 = 7$ người không nuôi con nào. Các miền chứa 22 (chỉ nuôi mèo), 10 (cả hai), 11 (chỉ nuôi chó) và 7 (không nuôi con nào).
2. Có 50 bội của 4 và 33 bội của 6. Một số chia hết cho cả 4 và 6 khi và chỉ khi nó chia hết cho 12, và có 16 bội của 12. Vậy $50 + 33 - 16 = 67$.
3. $|A \cap B| = |A| + |B| - |A \cup B| = 12 + 9 - 17 = 4$.
4. $5 \cdot 26 \cdot 26 = 3380$ xâu bắt đầu bằng một nguyên âm, 3380 xâu kết thúc bằng một nguyên âm, và $5 \cdot 26 \cdot 5 = 650$ xâu có cả hai. Vậy $3380 + 3380 - 650 = 6110$.
:::

::: answer chk:inx-three
1. Có 60, 40 và 24 bội của 2, 3 và 5, rồi 20, 12 và 8 bội của 6, 10 và 15, và 4 bội của 30. Vậy $60 + 40 + 24 - 20 - 12 - 8 + 4 = 88$ số chia hết cho 2, 3 hoặc 5, và $120 - 88 = 32$ số không chia hết cho số nào.
2. $30 + 25 + 20 - 10 - 8 - 6 + 3 = 54$ người nói ít nhất một thứ tiếng, nên $60 - 54 = 6$ người không nói thứ tiếng nào.
3. $3^4 - 3 \cdot 2^4 + 3 \cdot 1^4 = 81 - 48 + 3 = 36$.
4. $|A \cup B \cup C \cup D| = |A| + |B| + |C| + |D| - |A \cap B| - |A \cap C| - |A \cap D| - |B \cap C| - |B \cap D| - |C \cap D| + |A \cap B \cap C| + |A \cap B \cap D| + |A \cap C \cap D| + |B \cap C \cap D| - |A \cap B \cap C \cap D|$. Nó có $4 + 6 + 4 + 1 = 15$ số hạng.
:::

::: answer chk:inx-derange
1. $D_6 = 720 - 720 + 360 - 120 + 30 - 6 + 1 = 265$.
2. Các hoán vị là 1 2 3, 1 3 2, 2 1 3, 2 3 1, 3 1 2 và 3 2 1. Chỉ có 2 3 1 và 3 1 2 di chuyển mọi đối tượng.
3. Chọn học sinh đó, có 6 cách. 5 bài kiểm tra còn lại tạo thành một hoán vị không điểm bất động, có $D_5 = 44$ cách. Vậy có $6 \cdot 44 = 264$ cách.
4. Tổng trong ngoặc của @thm:inx-derange gần với $\frac{1}{e}$, nên $D_n$ gần với $\frac{n!}{e}$. Ở đây $\frac{720}{e} \approx 264.87$, và $D_6 = 265$ là số tự nhiên gần nhất.
:::

## Bài tập

::: solution exr:inx-codes
(a) $10^5 - 9^5 = 100\,000 - 59\,049 = 40\,951$. (b) Các mã không có chữ số chẵn chỉ dùng 1, 3, 5, 7 và 9, nên có $5^5 = 3125$ mã như vậy, và $100\,000 - 3125 = 96\,875$ mã có một chữ số chẵn. (c) Chỉ có 10 mã có năm chữ số bằng nhau, nên $100\,000 - 10 = 99\,990$ mã không như vậy.
:::

::: solution exr:inx-committee
Có $\binom{14}{5} = 2002$ ban. (a) Chỉ có $\binom{6}{5} = 6$ ban không có nữ, nên $2002 - 6 = 1996$ ban có ít nhất một nữ. (b) Ngoài ra $\binom{8}{5} = 56$ ban không có nam. Một ban không thể vừa không có nữ vừa không có nam, nên hai loại ban mà ta không muốn không chồng lên nhau, và $2002 - 6 - 56 = 1940$ ban có cả nữ và nam.
:::

::: solution exr:inx-venn-fill
Cả hai: 15. Chỉ sinh học: $45 - 15 = 30$. Chỉ vật lý: $38 - 15 = 23$. Ít nhất một môn: $45 + 38 - 15 = 68$, nên $100 - 68 = 32$ em không học môn nào. Vậy 23 học sinh học vật lý mà không học sinh học.
:::

::: solution exr:inx-divisible
Có 166 bội của 3, 71 bội của 7 và 23 bội của 21. Vậy $166 + 71 - 23 = 214$ số chia hết cho 3 hoặc cho 7, và $500 - 214 = 286$ số không chia hết cho số nào trong hai số đó.
:::

::: solution exr:inx-three-sets
$|A \cup B \cup C| = 20 + 15 + 12 - 6 - 5 - 4 + 2 = 34$.
:::

::: solution exr:inx-d7
$D_7 = 5040 - 5040 + 2520 - 840 + 210 - 42 + 7 - 1 = 1854$. Tỉ lệ là $\frac{1854}{5040} \approx 0.367857$, và $\frac{1}{e} \approx 0.367879$. Chúng chênh nhau khoảng 0.00002.
:::

::: solution exr:inx-lan
Lấy một bộ bài trên tay có đúng $k$ lá át. Bước đầu tiên của Lan chọn một lá át, và 4 lá còn lại là phần còn lại của bộ. Mỗi lá trong $k$ lá át của bộ đều có thể là lá át đầu tiên, và mỗi lựa chọn cho bộ đó một lần, nên phương pháp tạo ra bộ đó $k$ lần. Vậy số đếm của Lan là
$$ 1 \cdot 778\,320 + 2 \cdot 103\,776 + 3 \cdot 4512 + 4 \cdot 48 = 999\,600. $$
Số đếm đúng lấy mỗi bộ một lần. Hiệu số là $1 \cdot 103\,776 + 2 \cdot 4512 + 3 \cdot 48 = 112\,944$, tức là các bản sao thừa của các bộ có 2, 3 và 4 lá át.
:::

::: solution exr:inx-dice
(a) $216 - 5^3 = 216 - 125 = 91$. (b) Gọi $A$ là các kết quả không có mặt 6 và $B$ là các kết quả không có mặt 1. Khi đó $|A| = |B| = 125$ và $|A \cap B| = 4^3 = 64$, nên $|A \cup B| = 125 + 125 - 64 = 186$. Các kết quả có một mặt 6 và một mặt 1 là phần bù: $216 - 186 = 30$.
:::

::: solution exr:inx-row
Có tất cả $6! = 720$ cách. (a) Nếu Ann và Bao ngồi cạnh nhau, hãy coi họ là một khối. Khối đó và 4 người còn lại có thể sắp xếp theo $5! = 120$ cách, và khối có 2 thứ tự, nên có 240 cách như vậy. Vậy $720 - 240 = 480$ cách giữ họ không ngồi cạnh nhau. (b) Ann ngồi đầu theo $5! = 120$ cách, Bao ngồi cuối theo 120 cách, và cả hai xảy ra theo $4! = 24$ cách. Vậy $120 + 120 - 24 = 216$ cách là không mong muốn, và $720 - 216 = 504$ cách là mong muốn.
:::

::: solution exr:inx-bits
Có $2^8 = 256$ xâu. Một xâu không có chữ số 1, và 8 xâu có đúng một chữ số 1. Vậy $256 - 1 - 8 = 247$ xâu có ít nhất hai chữ số 1.
:::

::: solution exr:inx-coprime
Gọi $A_2$, $A_3$, $A_5$ và $A_7$ là các bội của 2, 3, 5 và 7 từ 1 đến 210. Khi đó $S_1 = 105 + 70 + 42 + 30 = 247$. Các giao của hai tập là các bội của 6, 10, 14, 15, 21 và 35, nên $S_2 = 35 + 21 + 15 + 14 + 10 + 6 = 101$. Các giao của ba tập là các bội của 30, 42, 70 và 105, nên $S_3 = 7 + 5 + 3 + 2 = 17$. Cuối cùng, $S_4 = 1$, cho số 210. Vậy hợp có $247 - 101 + 17 - 1 = 162$ phần tử, và $210 - 162 = 48$ số không chia hết cho số nào trong bốn số nguyên tố đó.
:::

::: solution exr:inx-toys
Gọi $A_i$ là các cách mà em bé $i$ không nhận được đồ chơi nào. Mỗi món đồ chơi có tất cả 3 lựa chọn, 2 lựa chọn nếu một em cho trước không nhận gì, và 1 lựa chọn nếu hai em cho trước không nhận gì. Vậy đáp số là $3^6 - 3 \cdot 2^6 + 3 \cdot 1^6 - 0 = 729 - 192 + 3 = 540$.
:::

::: solution exr:inx-six-friends
Theo @prop:inx-fixed, đúng 2 người nhận tên của chính mình trong $\binom{6}{2} D_4 = 15 \cdot 9 = 135$ lần rút. Ít nhất một người nhận tên của chính mình trong $6! - D_6 = 720 - 265 = 455$ lần rút.
:::

::: hint exr:inx-recurrence
Trong một hoán vị không điểm bất động, đối tượng 1 đi đến một vị trí $j \ne 1$ nào đó. Hãy phân loại các hoán vị không điểm bất động theo việc đối tượng $j$ có đi đến vị trí 1 hay không.
:::

::: solution exr:inx-recurrence
Trong một hoán vị không điểm bất động của $1, \dots, n$, đối tượng 1 đi đến một vị trí $j \ne 1$, có $n - 1$ cách. Cố định $j$. Có hai loại hoán vị không điểm bất động.

Nếu đối tượng $j$ đi đến vị trí 1, thì 1 và $j$ đổi chỗ cho nhau. $n - 2$ đối tượng còn lại điền vào $n - 2$ vị trí còn lại, không đối tượng nào ở đúng vị trí của nó. Có $D_{n-2}$ hoán vị không điểm bất động như vậy.

Nếu đối tượng $j$ không đi đến vị trí 1, thì $n - 1$ đối tượng khác 1 điền vào $n - 1$ vị trí khác $j$. Mỗi đối tượng $i \ne j$ phải tránh vị trí $i$, và đối tượng $j$ phải tránh vị trí 1. Hãy coi vị trí 1 là vị trí của chính $j$. Khi đó đây là các hoán vị không điểm bất động của $n - 1$ đối tượng, và có $D_{n-1}$ hoán vị như vậy.

Vậy với mỗi $j$ có $D_{n-1} + D_{n-2}$ hoán vị không điểm bất động, và tổng cộng có $(n - 1)(D_{n-1} + D_{n-2})$. Kiểm tra: $D_5 = 4(9 + 2) = 44$ và $D_6 = 5(44 + 9) = 265$.
:::

::: hint exr:inx-exactly-one
Đếm số lần biểu thức đếm một phần tử thuộc đúng một, hai hoặc ba trong các tập.
:::

::: solution exr:inx-exactly-one
Một phần tử thuộc đúng một tập được đếm một lần trong $|A| + |B| + |C|$ và không thuộc giao nào, nên nó được đếm 1 lần. Một phần tử thuộc đúng hai tập được đếm 2 lần trong tổng đầu tiên và thuộc một giao của hai tập, nên nó được đếm $2 - 2 \cdot 1 = 0$ lần. Một phần tử thuộc cả ba tập được đếm $3 - 2 \cdot 3 + 3 \cdot 1 = 0$ lần. Vậy biểu thức đếm đúng các phần tử thuộc một tập.
:::

::: hint exr:inx-squares-cubes
Một số vừa là bình phương vừa là lập phương là một lũy thừa bậc sáu.
:::

::: solution exr:inx-squares-cubes
Các số chính phương là $1^2, \dots, 31^2$, vì $31^2 = 961$ và $32^2 = 1024$: 31 số. Các lập phương là $1^3, \dots, 10^3$: 10 số. Một số vừa là bình phương vừa là lập phương là một lũy thừa bậc sáu, và các lũy thừa bậc sáu đến 1000 là 1, 64 và 729. Vậy $31 + 10 - 3 = 38$ số là bình phương hoặc lập phương, và $1000 - 38 = 962$ số không phải cả hai.
:::

::: hint exr:inx-couples
Gọi $A_i$ là các cách ngồi mà cặp $i$ ngồi cạnh nhau. Gộp mỗi cặp như vậy thành một khối, và nhớ hai thứ tự bên trong một khối.
:::

::: solution exr:inx-couples
Với $k$ cặp cho trước ngồi cạnh nhau, gộp mỗi cặp thành một khối. Khi đó $8 - k$ khối và người ngồi thành một hàng theo $(8 - k)!$ cách, và mỗi khối có 2 thứ tự. Vậy $N_k = 2^k (8 - k)!$. Theo nguyên lý bao hàm và loại trừ, số cách ngồi có ít nhất một cặp ngồi cạnh nhau là
$$ 4 \cdot 2 \cdot 5040 - 6 \cdot 4 \cdot 720 + 4 \cdot 8 \cdot 120 - 1 \cdot 16 \cdot 24 = 40\,320 - 17\,280 + 3840 - 384 = 26\,496. $$
Có $8! = 40\,320$ cách ngồi, nên $40\,320 - 26\,496 = 13\,824$ cách ngồi giữ mọi cặp không ngồi cạnh nhau.
:::

::: hint exr:inx-parity
Với (a), tổng trong @thm:inx-derange cho $n$ bằng tổng cho $n - 1$ cộng thêm một số hạng. Với (b), dùng (a) và quy nạp theo $n$.
:::

::: solution exr:inx-parity
(a) Theo @thm:inx-derange,
$$ D_n = n \cdot (n - 1)!\left(1 - \frac{1}{1!} + \dots + (-1)^{n-1}\frac{1}{(n-1)!}\right) + n!\,(-1)^n\frac{1}{n!} = n D_{n-1} + (-1)^n. $$

(b) Với $n = 1$, $D_1 = 0$ là số chẵn. Giả sử khẳng định đúng với $n - 1$. Nếu $n$ chẵn thì $n D_{n-1}$ chẵn, nên $D_n = n D_{n-1} + 1$ lẻ. Nếu $n$ lẻ thì $n - 1$ chẵn, nên $D_{n-1}$ lẻ, $n D_{n-1}$ lẻ, và $D_n = n D_{n-1} - 1$ chẵn. Theo quy nạp, khẳng định đúng với mỗi $n \ge 1$.
:::
