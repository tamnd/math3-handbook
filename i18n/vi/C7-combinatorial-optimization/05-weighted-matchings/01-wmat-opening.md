---
title: "Bốn con đường cho tám thị trấn"
source: content/C7-combinatorial-optimization/05-weighted-matchings/01-wmat-opening.md
source_hash: "37a116c3"
translator: agent
reviewed_by: ""
---

Hãy nhìn bản đồ một lần nữa. Các con đường là BE, BH, DE, DG và EH dài 4 km, AB, AH, BC, CD và CF dài 5 km, AC và FG dài 6 km. Hai người của một cặp có thể sống ở hai thị trấn bất kỳ. Nếu không có con đường nào nối hai thị trấn ấy, họ lái xe theo một đường đi ngắn nhất qua các thị trấn khác. Vậy khoảng cách giữa A và F là 11, theo đường đi qua C. Đây là các khoảng cách của câu hỏi 3 trong @sec:gopt-opening.

Trước khi đọc tiếp, hãy tìm một cách ghép cặp tốt, và một lý do vì sao không thể có cách nào tốt hơn nhiều.

Có $7 \cdot 5 \cdot 3 \cdot 1 = 105$ cách ghép cặp. Thị trấn A có thể ghép với 7 thị trấn, thị trấn đầu tiên còn lại có thể ghép với 5 thị trấn, và cứ thế. Sau đây là một lập luận ngắn giúp ta khỏi phải viết danh sách. Bạn cặp của A sống cách đó ít nhất 5 km, và bạn cặp của F cũng vậy. Nếu A và F là một cặp thì họ đi 11 km. Nếu không, có hai cặp mà mỗi cặp đi ít nhất 5 km. Các cặp khác đi ít nhất 4 km mỗi cặp, vì không có con đường nào ngắn hơn. Tổng nhỏ nhất là $5 + 5 + 4 + 4 = 18$, hoặc $11 + 3 \cdot 4 = 23$ nếu A và F là một cặp. Các cặp AB, CF, DG và EH đạt được 18.

## Các hình tròn

Lập luận trên phải chia trường hợp, và với tám mươi thị trấn, nó sẽ có nhiều trường hợp hơn hẳn. Ta muốn một chứng minh mà một cái máy hay một người bạn có thể kiểm tra mà không cần chia trường hợp. Hãy cho mỗi thị trấn $v$ một số $y_v$, là bán kính hình tròn của nó. Quy tắc là
$$ y_u + y_v \le d(u, v) \qquad \text{với mọi cặp thị trấn } u \ne v . $$ {#eq:wmat-circles}
Bây giờ, lấy một cách ghép cặp bất kỳ và cộng quy tắc này trên bốn cặp của nó. Mỗi thị trấn nằm trong đúng một cặp. Vậy độ dài của cách ghép cặp ít nhất bằng tổng của cả tám số.

::: example ex:wmat-towns (Tám thị trấn)
Lấy $y_A = y_F = 3$ và $y_v = 2$ cho sáu thị trấn còn lại. Trước hết ta kiểm tra quy tắc cho các con đường.

| đường | độ dài | tổng hai bán kính |
| --- | --- | --- |
| BE, BH, DE, DG, EH | 4 | $2 + 2 = 4$ |
| AB, AH, CF | 5 | $3 + 2 = 5$ |
| BC, CD | 5 | $2 + 2 = 4$ |
| AC, FG | 6 | $3 + 2 = 5$ |

Hai thị trấn không có con đường nối thẳng thì được nối bằng một đường đi ngắn nhất qua các thị trấn khác. Hãy cộng quy tắc trên các con đường của đường đi này. Bán kính ở hai đầu được tính một lần, bán kính ở các thị trấn khác được tính hai lần, và không có bán kính nào âm. Vậy quy tắc cũng đúng cho các cặp này. Thật ra, bất đẳng thức ở đó là nghiêm ngặt, vì ở giữa có ít nhất một thị trấn với bán kính dương.

Tổng các bán kính là $2 \cdot 3 + 6 \cdot 2 = 18$. Vậy 18 km là độ dài nhỏ nhất.
:::

Chính các hình tròn này còn cho biết nhiều hơn. Một cách ghép cặp chỉ có độ dài 18 khi quy tắc là một đẳng thức cho mỗi cặp của nó. Ta gọi một cặp như thế là *chặt*. Các cặp chặt là tám con đường ở hai hàng đầu của bảng. Thị trấn F chỉ có một cặp chặt, nên F đi với C. Khi đó D còn lại cho G. Thị trấn A đi với B hoặc với H, rồi E đi với thị trấn kia. Vậy có đúng hai cách ghép cặp dài 18 km: AB, CF, DG, EH và AH, BE, CF, DG. Một bộ hình tròn chứng minh cho cả hai, và nó chứng minh rằng không có cách thứ ba.

## Bài toán

::: definition def:wmat-problem (Cặp ghép hoàn hảo rẻ nhất) {lean="none: Mathlib có cặp ghép hoàn hảo, nhưng không có chi phí trên chúng"}
Cho $G = (V, E)$ là một đồ thị và $c \in \mathbb{R}^E$ là chi phí của các cạnh. Một cặp ghép hoàn hảo $M$ có chi phí $c(M) = \sum_{e \in M} c_e$ nhỏ nhất là một **cặp ghép hoàn hảo có chi phí nhỏ nhất**, hay cặp ghép hoàn hảo rẻ nhất.
:::

Trong chương này, đồ thị có thể có cạnh song song nhưng không có khuyên, vì không có cặp ghép nào chứa khuyên. Các chi phí có thể âm. Một đồ thị có số lẻ đỉnh thì không có cặp ghép hoàn hảo. Các đồ thị khác cũng có thể không có, và một thuật toán phải nhận ra điều này.

Ta viết $n$ cho số đỉnh và $m$ cho số cạnh. Trong ví dụ, $G$ là đồ thị đầy đủ trên tám thị trấn, với $n = 8$ và $m = 28$. Các số $y_v$ là một nghiệm của đối ngẫu của một bài toán quy hoạch tuyến tính. Ta trở lại cách nhìn này trong mục sau.

::: pitfall pit:wmat-greedy (Ghép cặp gần nhất trước)
Ta dễ muốn ghép hai thị trấn gần nhau nhất, rồi đến hai thị trấn gần nhau nhất trong số còn lại, và cứ thế. Hãy lấy bốn thị trấn trên một con đường thẳng ở các kilômét 0, 3, 5 và 8. Cặp gần nhất là 3 và 5, dài 2 km. Khi đó còn lại 0 và 8, dài 8 km, và tổng là 10. Các cặp 0, 3 và 5, 8 có tổng 6. Lựa chọn đầu tiên trông có vẻ rẻ nhưng làm cho lựa chọn thứ hai trở nên đắt.
:::

Có phải lúc nào cũng có một chứng minh bằng các hình tròn không? Với các thị trấn trên một đường thẳng thì có: các bán kính 2, 1, 1 và 2 thỏa quy tắc và có tổng 6. Trong @exr:wmat-four-towns, bạn sẽ tìm các hình tròn cho bốn thị trấn khác. Nhưng hãy nhìn hai nhóm ba thị trấn nằm cách xa nhau. Một cặp phải vượt qua khoảng trống lớn giữa hai nhóm, mà các hình tròn nhỏ không thấy khoảng trống này. Ta trở lại chuyện này trong @sec:wmat-dual.

::: check chk:wmat-opening
1. Cho A bán kính 4 và mọi thị trấn khác bán kính 2, trừ F có bán kính 3. Quy tắc sai ở những cặp nào?
2. Giả sử con đường AB dài thêm 1 km. Các hình tròn trong ví dụ có còn chứng minh được điều gì không? Bây giờ những cách ghép cặp nào dài 18 km?
3. Mười thị trấn có bao nhiêu cách ghép cặp?
4. Vì sao một bán kính có thể âm trong lập luận cộng quy tắc trên các cặp của một cách ghép cặp? Ví dụ đã dùng ở đâu điều kiện rằng không có bán kính nào âm?
:::
