---
title: Lời giải
source: content/S21-counting-and-probability/01-multiplication-principle/solutions.md
source_hash: "f8abf5e7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mpr-lists
1. 56, 57, 58, 65, 67, 68, 75, 76, 78, 85, 86, 87. Có 12 số, gồm 4 nhóm, mỗi nhóm 3 số.
2. HHH, HHT, HTH, HTT, THH, THT, TTH, TTT.
3. Hai kết quả, AAA và BBB.
:::

::: answer chk:mpr-product
1. $5 \cdot 4 \cdot 3 = 60$.
2. $10^4 = 10\,000$ mã, và $10 \cdot 9 \cdot 8 \cdot 7 = 5040$ mã có bốn chữ số khác nhau.
3. Lớp trưởng có 25 phương án, và với mỗi lớp trưởng, lớp phó có 24 phương án. Vậy có $25 \cdot 24 = 600$ cách.
4. Sau AA và BB, cây dừng lại, còn sau AB và BA, cây có thêm hai nhánh. Số phương án ở ván thứ ba phụ thuộc vào hai ván đầu.
:::

::: answer chk:mpr-addition
1. Mỗi cuốn sách thuộc đúng một loại, nên có $6 + 4 + 5 = 15$ cách.
2. Qua $B$ bây giờ có $3 \cdot 3 = 9$ lộ trình, và cùng với 2 lộ trình đi thẳng thì có 11 lộ trình.
3. Chữ số thứ nhất có 9 phương án, từ 1 đến 9, và chữ số thứ hai có 9 phương án, là mọi chữ số trừ chữ số thứ nhất. Vậy có 81 số. Mặt khác, có 90 số từ 10 đến 99, và 9 số trong đó có hai chữ số bằng nhau, nên có $90 - 9 = 81$ số.
4. Chữ số cuối là 1, 3, 5, 7 hoặc 9: 5 phương án. Chữ số đầu khác 0 và khác chữ số cuối: 8 phương án. Chữ số giữa: 8 phương án. Vậy có $5 \cdot 8 \cdot 8 = 320$ số. Ở đây không cần chia trường hợp, vì chữ số cuối không bao giờ là 0.
:::

::: answer chk:mpr-words
1. $3^5 = 243$.
2. $10^6 = 1\,000\,000$ và $26^6 = 308\,915\,776$.
3. $\{\ \}$ cho NN, $\{1\}$ cho YN, $\{2\}$ cho NY, và $\{1, 2\}$ cho YY.
4. $1024 = 2^{10}$, nên tập hợp đó có 10 phần tử.
:::

## Bài tập

::: solution exr:mpr-list-coins
Có $6 \cdot 6 = 36$ kết quả. Viết con xúc xắc đỏ trước: $(1, 4)$, $(2, 3)$, $(3, 2)$, $(4, 1)$.
:::

::: solution exr:mpr-menu
Bước chọn nước sốt có $3 + 1 = 4$ phương án, nên có $4 \cdot 6 \cdot 4 = 96$ loại bánh mì kẹp.
:::

::: solution exr:mpr-quiz
Mỗi câu hỏi có 2 phương án, nên có $2^{10} = 1024$ cách. Nếu được bỏ trống, mỗi câu hỏi có 3 phương án, và có $3^{10} = 59\,049$ cách.
:::

::: solution exr:mpr-officers
$12 \cdot 11 \cdot 10 = 1320$.
:::

::: solution exr:mpr-strings-count
(a) $5^4 = 625$. (b) $5 \cdot 4 \cdot 3 \cdot 2 = 120$. (c) Chữ cái đầu và chữ cái cuối mỗi chữ có 2 phương án, và hai chữ cái ở giữa mỗi chữ có 5 phương án: $2 \cdot 5 \cdot 5 \cdot 2 = 100$.
:::

::: solution exr:mpr-subsets-count
$2^6 = 64$ tập con. Một tập con chứa 1 được xác định bởi cách chọn các phần tử trong các số từ 2 đến 6, nên có $2^5 = 32$ tập con như vậy. Một tập con không chứa cả 1 lẫn 2 là một tập con của $\{3, 4, 5, 6\}$, nên có $2^4 = 16$ tập con như vậy.
:::

::: solution exr:mpr-odd-even
Có bốn chữ số khác nhau: $9 \cdot 9 \cdot 8 \cdot 7 = 4536$. Số chẵn có chữ số cuối là 0: $9 \cdot 8 \cdot 7 = 504$. Số chẵn có chữ số cuối là 2, 4, 6 hoặc 8: chữ số cuối có 4 phương án, chữ số đầu có 8, rồi chữ số thứ hai có 8 và chữ số thứ ba có 7, nên có $4 \cdot 8 \cdot 8 \cdot 7 = 1792$. Tổng cộng có $504 + 1792 = 2296$ số.
:::

::: solution exr:mpr-routes
Một chiều có $4 \cdot 3 + 2 = 14$ lộ trình, nên có $14 \cdot 14 = 196$ chuyến khứ hồi. Không dùng con đường nào hai lần: nếu đường đi qua $Q$ (12 lộ trình), đường về có $3 \cdot 2 + 2 = 8$ lộ trình. Nếu đường đi là đường thẳng (2 lộ trình), đường về có $4 \cdot 3 + 1 = 13$ lộ trình. Vậy có $12 \cdot 8 + 2 \cdot 13 = 122$ chuyến khứ hồi.
:::

::: solution exr:mpr-divisors-count
(a) $4 \cdot 3 \cdot 2 = 24$. (b) $10^6 = 2^6 \cdot 5^6$ có $7 \cdot 7 = 49$ ước. Một ước lẻ của 360 không có thừa số 2, nên nó có dạng $3^b \cdot 5^c$, và có $3 \cdot 2 = 6$ ước như vậy.
:::

::: solution exr:mpr-flags
Sọc thứ nhất có 4 phương án, sọc thứ hai có 3 (khác màu sọc thứ nhất), và sọc thứ ba có 3 (khác màu sọc thứ hai). Vậy có $4 \cdot 3 \cdot 3 = 36$ lá cờ. Với ba màu khác nhau, có $4 \cdot 3 \cdot 2 = 24$ lá cờ.
:::

::: solution exr:mpr-plates-safe
$26^3 \cdot 10^3 = 17\,576\,000$, nên là đủ. Với 3 chữ cái và 2 chữ số chỉ có $1\,757\,600$ biển số, nên 3 chữ cái cần 3 chữ số. Với 3 chữ số và 2 chữ cái có $676\,000$ biển số, và với 3 chữ cái có $17\,576\,000$, nên 3 chữ số cần 3 chữ cái.
:::

::: solution exr:mpr-at-least-one
Có $10^5$ xâu, và $9^5 = 59\,049$ xâu trong số đó không có chữ số 7. Mỗi xâu hoặc không có chữ số 7, hoặc có ít nhất một chữ số 7, nên $100\,000 - 59\,049 = 40\,951$ xâu có ít nhất một chữ số 7.
:::

::: hint exr:mpr-palindromes
Một số đối xứng có năm chữ số được xác định bởi ba chữ số đầu của nó.
:::

::: solution exr:mpr-palindromes
Một số đối xứng $abcba$ được xác định bởi $a$, $b$ và $c$, trong đó $a$ khác 0. Vậy có $9 \cdot 10 \cdot 10 = 900$ số. Một số đối xứng $abccba$ có sáu chữ số cũng được xác định bởi $a$, $b$ và $c$, nên lại có 900 số.
:::

::: hint exr:mpr-dominoes
Viết mỗi quân đôminô với số nhỏ hơn đứng trước. Đếm các quân đôminô theo từng số nhỏ hơn.
:::

::: solution exr:mpr-dominoes
Viết một quân đôminô dưới dạng $(a, b)$ với $a \le b$. Với $a = 0$, $b$ có 7 phương án; với $a = 1$, nó có 6; và cứ thế, đến 1 phương án với $a = 6$. Mỗi quân đôminô thuộc đúng một trong các trường hợp này, nên có $7 + 6 + 5 + 4 + 3 + 2 + 1 = 28$ quân đôminô.
:::

::: hint exr:mpr-rectangles
Một hình chữ nhật được xác định bởi đường kẻ trên và đường kẻ dưới, và bởi đường kẻ trái và đường kẻ phải của nó.
:::

::: solution exr:mpr-rectangles
Chọn đường kẻ trên và đường kẻ dưới. Nếu coi đó là một cặp có thứ tự gồm hai đường kẻ khác nhau, ta có $6 \cdot 5 = 30$ phương án, và mỗi cặp đường kẻ xuất hiện hai lần, mỗi lần theo một thứ tự. Vậy có 15 cặp đường kẻ ngang, và tương tự có 15 cặp đường kẻ dọc. Mỗi cách chọn hai cặp cho đúng một hình chữ nhật, nên có $15 \cdot 15 = 225$ hình chữ nhật.
:::

::: hint exr:mpr-pairs-of-subsets
Hãy xét một phần tử của $A$. Nó có thể nằm ở đâu?
:::

::: solution exr:mpr-pairs-of-subsets
Mỗi phần tử $x$ của $A$ có đúng 3 phương án: $x$ thuộc $B$ (và do đó cũng thuộc $C$), hoặc $x$ thuộc $C$ nhưng không thuộc $B$, hoặc $x$ không thuộc $C$. Các lựa chọn cho $n$ phần tử xác định $B$ và $C$, và mỗi danh sách lựa chọn cho một cặp. Vậy có $3^n$ cặp. Với $n = 1$, các cặp là $(\{\ \}, \{\ \})$, $(\{\ \}, \{1\})$ và $(\{1\}, \{1\})$: có 3 cặp. Với $n = 2$, danh sách có 9 cặp.
:::
