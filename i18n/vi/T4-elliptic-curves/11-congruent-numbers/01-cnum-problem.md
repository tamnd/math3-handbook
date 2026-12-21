---
title: "Bài toán"
source: content/T4-elliptic-curves/11-congruent-numbers/01-cnum-problem.md
source_hash: "db183c54"
translator: agent
reviewed_by: ""
---

Một số nguyên dương $n$ là một [[congruent-number|số đồng dư]] nếu nó là diện tích của một tam giác vuông có ba cạnh hữu tỉ (T1, Chương 9). Tam giác có các cạnh 3, 4 và 5 có diện tích 6, nên 6 là số đồng dư. Câu hỏi của chương này là những số nguyên nào là số đồng dư.

Ta viết $a$ và $b$ cho các cạnh góc vuông và $c$ cho cạnh huyền. Vậy một tam giác có diện tích $n$ là một bộ ba số hữu tỉ dương với
$$ a^2 + b^2 = c^2 , \qquad \frac{ab}{2} = n . $$ {#eq:cnum-triangle}

## Chỉ cần xét các số không có ước chính phương

Nhân các cạnh với một số hữu tỉ $k > 0$ thì diện tích được nhân với $k^2$. Vậy $n$ và $nk^2$ cùng là số đồng dư hoặc cùng không là số đồng dư (@exr:dio-congruent). Mọi số nguyên dương đều có dạng $n = mk^2$ với $m$ không có ước chính phương, nên chỉ cần quyết định cho các $m$ không có ước chính phương. Chẳng hạn 24 là số đồng dư, vì $24 = 6 \cdot 2^2$ và tam giác 6, 8, 10 có diện tích 24. Và 45 là số đồng dư, vì $45 = 5 \cdot 3^2$.

## Các ví dụ đầu tiên

::: proposition prop:cnum-five-six-seven (Các số 5, 6 và 7)
Các tam giác vuông có các cạnh
$$ \left( \frac32, \frac{20}{3}, \frac{41}{6} \right) , \qquad (3, 4, 5) , \qquad \left( \frac{24}{5}, \frac{35}{12}, \frac{337}{60} \right) $$
có diện tích 5, 6 và 7. Vậy 5, 6 và 7 là các số đồng dư.
:::

::: proof
Với tam giác thứ nhất, $(3/2)^2 + (20/3)^2 = 9/4 + 400/9 = (81 + 1600)/36 = 1681/36 = (41/6)^2$, và $\frac12 \cdot \frac32 \cdot \frac{20}{3} = 5$. Với tam giác thứ hai, $9 + 16 = 25$ và $3 \cdot 4/2 = 6$. Với tam giác thứ ba, $(24/5)^2 + (35/12)^2 = (82944 + 30625)/3600 = 113569/3600 = (337/60)^2$, và $\frac12 \cdot \frac{24}{5} \cdot \frac{35}{12} = 7$.
:::

@fig:cnum-opening vẽ ba tam giác này. Những tam giác như vậy đến từ đâu? Mọi tam giác vuông hữu tỉ đều là một bội $q(A, B, C)$ của một bộ ba Pythagore nguyên thủy. Các bộ ba nguyên thủy là $A = u^2 - v^2$, $B = 2uv$, $C = u^2 + v^2$ với $u > v \geq 1$ nguyên tố cùng nhau và khác tính chẵn lẻ (@thm:dio-pythagorean). Diện tích của $(A, B, C)$ là
$$ \frac{AB}{2} = uv(u - v)(u + v) . $$
Khi đó $n$ là số đồng dư đúng khi có một giá trị của tích này bằng $n$ nhân một số chính phương. Cặp $(u, v) = (5, 4)$ cho bộ ba $(9, 40, 41)$ có diện tích $180 = 5 \cdot 6^2$, và chia cho 6 ta được tam giác có diện tích 5. Cặp $(16, 9)$ cho $(175, 288, 337)$ có diện tích $25200 = 7 \cdot 60^2$, và chia cho 60 ta được tam giác có diện tích 7.

Bảng sau liệt kê các cặp với $u \leq 8$, cùng phần không có ước chính phương $m$ của diện tích, sao cho diện tích bằng $m$ nhân một số chính phương.

| $(u, v)$ | Bộ ba | Diện tích | $m$ | $(u, v)$ | Bộ ba | Diện tích | $m$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $(2, 1)$ | 3, 4, 5 | 6 | 6 | $(7, 2)$ | 45, 28, 53 | 630 | 70 |
| $(3, 2)$ | 5, 12, 13 | 30 | 30 | $(7, 4)$ | 33, 56, 65 | 924 | 231 |
| $(4, 1)$ | 15, 8, 17 | 60 | 15 | $(7, 6)$ | 13, 84, 85 | 546 | 546 |
| $(4, 3)$ | 7, 24, 25 | 84 | 21 | $(8, 1)$ | 63, 16, 65 | 504 | 14 |
| $(5, 2)$ | 21, 20, 29 | 210 | 210 | $(8, 3)$ | 55, 48, 73 | 1320 | 330 |
| $(5, 4)$ | 9, 40, 41 | 180 | 5 | $(8, 5)$ | 39, 80, 89 | 1560 | 390 |
| $(6, 1)$ | 35, 12, 37 | 210 | 210 | $(8, 7)$ | 15, 112, 113 | 840 | 210 |
| $(6, 5)$ | 11, 60, 61 | 330 | 330 | | | | |

Vậy 5, 6, 14, 15 và 21 xuất hiện trong mười lăm cặp đầu tiên, nhưng 7 thì không, và các giá trị của $m$ nằm rải rác. Phép tìm kiếm này tìm ra một tam giác mỗi khi có tam giác như vậy, nhưng nó có thể chạy rất lâu, và nó không bao giờ chứng tỏ được rằng một số không là số đồng dư. Mục 11.3 đưa ra một tam giác có diện tích 157 mà không phép tìm kiếm nào kiểu này có thể chạm tới.

## Ba số chính phương lập thành cấp số cộng

Cái tên đến từ một dạng cổ hơn của bài toán. Nếu $(a, b, c)$ thỏa mãn @eq:cnum-triangle, thì
$$ \left( \frac{a + b}{2} \right)^2 - \left( \frac{c}{2} \right)^2 = \frac{2ab}{4} = n , \qquad \left( \frac{c}{2} \right)^2 - \left( \frac{a - b}{2} \right)^2 = n . $$ {#eq:cnum-progression}
Vậy ba bình phương hữu tỉ $((a - b)/2)^2$, $(c/2)^2$ và $((a + b)/2)^2$ lập thành một cấp số cộng với công sai $n$. Với $n = 5$, chúng là
$$ \left( \frac{31}{12} \right)^2 , \quad \left( \frac{41}{12} \right)^2 , \quad \left( \frac{49}{12} \right)^2 , $$
vì $1681 - 961 = 2401 - 1681 = 720 = 5 \cdot 144$. Fibonacci tìm ra ba số chính phương này vào năm 1225. Công sai của một cấp số cộng như vậy được gọi là một *congruum*, và đó là nguồn gốc của cái tên. Ngược lại, ba bình phương hữu tỉ lập thành cấp số cộng với công sai $n$ cho một tam giác có diện tích $n$ (@exr:cnum-progression).

## Các số không là số đồng dư

::: proposition prop:cnum-one-two-three (Các số 1, 2 và 3)
Các số 1, 2 và 3 không là số đồng dư. Không số chính phương nào là số đồng dư.
:::

::: proof
Không số chính phương nào là số đồng dư, theo định lý tam giác vuông của Fermat (@thm:dio-right-triangle). Với 1, 2 và 3, Chương 5 đã chứng tỏ bằng phép xuống thang 2 rằng $y^2 = x^3 - n^2x$ chỉ có các điểm $O$, $(0, 0)$, $(\pm n, 0)$ (@prop:tdsc-x3-minus-x, @prop:tdsc-n2-n3). Một tam giác có diện tích $n$ sẽ cho một điểm với $y \neq 0$ trên đường cong đó, qua ánh xạ của @sec:tdsc-examples.
:::

Chứng minh của Fermat cho số 1 là một phép xuống thang trên $x^4 - y^4 = z^2$ (@lem:dio-four-minus). Mục 11.2 biến bài toán, với mọi $n$, thành một câu hỏi về các điểm hữu tỉ của một đường cong eliptic, chính là đường cong trong chứng minh vừa rồi. Khi đó 1, 2 và 3 là các trường hợp đầu tiên của một phương pháp tổng quát.

## Lược sử

Các bài toán về tam giác vuông có các cạnh hữu tỉ có từ thời Diophantus. Hai bản thảo tiếng Ả Rập của thế kỷ thứ mười đã hỏi những số nào là diện tích của các tam giác như vậy, như lịch sử của Dickson ghi lại [@dickson1920, Chapter XVI]. Cuốn *Liber quadratorum* năm 1225 của Fibonacci tìm ra rằng $(41/12)^2 - 5$ và $(41/12)^2 + 5$ là các số chính phương, và phát biểu rằng không số chính phương nào là số đồng dư, mà không có chứng minh đầy đủ. Fermat chứng minh khẳng định đó trong một ghi chú trên cuốn Diophantus của ông, được in năm 1670 [@fermat1670].

Câu chuyện hiện đại bắt đầu với đường cong eliptic của Mục 11.2. Năm 1952, Heegner chứng minh rằng nhiều số nguyên tố là số đồng dư [@heegner1952]. Năm 1983, Tunnell đưa ra một tiêu chuẩn quyết định câu hỏi cho từng $n$ nếu giả thuyết Birch và Swinnerton-Dyer đúng [@tunnell1983]. Mục 11.6 trình bày toàn bộ câu chuyện trong @fig:cnum-history.

::: check chk:cnum-problem
1. 54 có là số đồng dư không? Hãy dùng tam giác có diện tích 6.
2. Cặp $(u, v)$ nào cho tam giác 3, 4, 5, và với cặp đó $uv(u - v)(u + v)$ bằng bao nhiêu?
3. Hãy tìm ba số chính phương của @eq:cnum-progression cho tam giác 3, 4, 5.
:::
