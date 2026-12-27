---
title: "Một bài toán trả lời bằng số nguyên"
source: content/C7-combinatorial-optimization/07-total-unimodularity/01-tuni-opening.md
source_hash: "f8b83afc"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại @fig:tuni-opening. Bạn có thấy được rằng kế hoạch này là rẻ nhất không? Các ca có tên từ A đến F. Kế hoạch thuê 2, 1, 1, 0, 2, 2 người, và trả $2 \cdot 9 + 8 + 9 + 2 \cdot 4 + 2 \cdot 7 = 57$. Trước khi đọc tiếp, hãy thử tiết kiệm một euro.

## Giá cho các giờ

Hãy tưởng tượng một đối thủ bán từng giờ làm việc lẻ. Bà ta đòi 3 cho giờ 1, 4 cho giờ 3, 2 cho giờ 4, 2 cho giờ 5 và 7 cho giờ 7, còn các giờ khác thì không lấy tiền. Bà chủ nên thuê một ca, hay mua lẻ từng giờ của ca đó? Các giờ của A có giá $3 + 0 + 4 + 2 = 9$, đúng bằng tiền công của A. Các giờ của B có giá $4 + 2 + 2 + 0 = 8$, của C là $2 + 0 + 7 + 0 = 9$, của D là 3, của E là 4, và của F là 7. Vậy không ca nào có tiền công thấp hơn giá các giờ của nó.

Bây giờ lấy một kế hoạch bất kỳ. Tiền công của nó ít nhất bằng giá của mọi giờ trong kế hoạch. Trong mỗi giờ, kế hoạch có ít nhất số người cần, nên giá này ít nhất bằng
$$ 2 \cdot 3 + 3 \cdot 4 + 5 \cdot 2 + 4 \cdot 2 + 3 \cdot 7 = 57 . $$
Vậy không kế hoạch nào tốn ít hơn 57. Các giá là một chứng minh mà ai cũng kiểm tra được. Chúng là nghiệm của bài toán đối ngẫu.

## Ma trận của các ca

Gọi $x_j$ là số người của ca $j$. Gọi $M$ là ma trận có một hàng cho mỗi giờ và một cột cho mỗi ca, với số 1 ở nơi mà ca có giờ đó:
$$ M = \begin{pmatrix} 1 & 0 & 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & 1 & 0 & 0 \\ 1 & 1 & 0 & 0 & 0 & 0 \\ 1 & 1 & 0 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 & 0 & 1 \end{pmatrix} . $$ {#eq:tuni-shifts}
Với số người cần $d = (2, 2, 3, 5, 4, 3, 3, 2)$ và tiền công $c = (9, 8, 9, 5, 4, 7)$, bài toán quy hoạch tuyến tính là
$$ \min cx \quad \text{với điều kiện} \quad Mx \ge d, \quad x \ge 0 . $$ {#eq:tuni-staff}
Trong mỗi cột của $M$, các số 1 đứng liền nhau, vì một ca không có giờ nghỉ. Ta gọi một ma trận như thế là một *ma trận khoảng* (interval matrix).

Phương pháp đơn hình đã tìm ra kế hoạch ở trên. Đó có phải là may mắn không? Chúng tôi cho chương trình 300 bộ số người cần ngẫu nhiên, với các số từ 0 đến 9. Lần nào kế hoạch và các giá cũng chỉ gồm số nguyên. Mục 7.4 chứng minh rằng với mỗi ma trận khoảng, điều này phải xảy ra. Số người cần nguyên cho một kế hoạch nguyên với mọi tiền công $c \ge 0$, và tiền công nguyên cho các giá nguyên.

::: example ex:tuni-by-hand (Tính tay một góc)
Hãy chỉ lấy các giờ 3, 4, 5 và các ca A, B, E. Với dấu bằng trong ba hàng, ta được
$$ x_A + x_B = 3, \qquad x_A + x_B + x_E = 5, \qquad x_B + x_E = 4 . $$
Lấy phương trình thứ hai trừ phương trình thứ nhất: $x_E = 2$. Khi đó $x_B = 2$ và $x_A = 1$. Ta chỉ cộng và trừ, không chia lần nào. Phép chia cho 2 mới là chỗ mà một phần hai có thể lọt vào. Định thức của ba phương trình là $-1$, và quy tắc Cramer chia cho nó.
:::

## Quanh nửa đêm

Nếu cửa hàng không bao giờ đóng cửa thì sao? Chia ngày thành ba khối, và cho mỗi ca gồm hai khối. Một trong các ca đi qua nửa đêm: nó gồm khối cuối và khối đầu. Mỗi khối cần một người. Ma trận và định thức của nó là
$$ \det \begin{pmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix} = 2 . $$
Nửa người cho mỗi ca là đủ cho mọi khối, và bài toán quy hoạch tuyến tính trả tiền cho 1.5 người. Với số người nguyên thì cần hai ca. Các số 1 trong cột cuối không đứng liền nhau, và chừng ấy đủ để làm mất góc nguyên.

## Một bài toán không có may mắn này

::: example ex:tuni-plane (Bàn và kệ)
Mỗi tuần, một xưởng làm $x$ cái bàn và $y$ cái kệ. Một cái bàn mang về 5 và một cái kệ mang về 8. Mỗi món cần một ngày máy, và có 6 ngày. Một cái bàn cần 5 tấm ván, một cái kệ cần 9 tấm ván, và có 45 tấm ván. Vậy ta tìm
$$ \max 5x + 8y \quad \text{với điều kiện} \quad x + y \le 6, \quad 5x + 9y \le 45, \quad x, y \ge 0 . $$ {#eq:tuni-plane}
Hai đường thẳng cắt nhau tại $(\frac94, \frac{15}{4})$. Tại đó giá trị là $\frac{45}{4} + 30 = 41.25$, và đây là giá trị tốt nhất của bài toán quy hoạch tuyến tính. Nhưng không ai mua một phần tư cái bàn.
:::

Ta có thể làm tròn góc này không? Điểm nguyên gần nhất là $(2, 4)$, và nó cần $10 + 36 = 46$ tấm ván, tức là vượt giới hạn một tấm. Làm tròn xuống cho $(2, 3)$ với giá trị 34. Đa giác có 25 điểm nguyên, ít đến mức có thể thử từng điểm một. Điểm tốt nhất là $(0, 5)$ với giá trị 40. Khi đó xưởng không làm cái bàn nào cả, và điểm này nằm xa góc kia.

Vậy hai bài toán quy hoạch tuyến tính cư xử khác nhau. Trong bài toán thứ nhất, mọi góc đều nguyên. Trong bài toán thứ hai, góc tốt nhất không nguyên, và thậm chí nó không cho ta biết phải tìm ở đâu. Định thức của hai hàng của bài toán này là $1 \cdot 9 - 1 \cdot 5 = 4$, và các phân số của góc là những phần tư.

::: pitfall pit:tuni-rounding (Làm tròn một nghiệm)
Một góc đã làm tròn có thể vi phạm một điều kiện, và cũng có thể ở xa nghiệm tốt nhất. Khi có nhiều ẩn thì còn thêm tin xấu. Nếu ta làm tròn lên hoặc xuống từng tọa độ, một điểm có $n$ tọa độ không nguyên có $2^n$ điểm nguyên bên cạnh. Tất cả các điểm này đều có thể không chấp nhận được, dù ở nơi khác vẫn có nghiệm nguyên.
:::

::: check chk:tuni-opening
1. Bà chủ cần 6 người trong giờ 4 thay vì 5. Dùng các giá của các giờ để tìm một cận dưới cho tổng tiền công. Cận này có đạt được không?
2. Những hàng nào và những cột nào của ma trận @eq:tuni-shifts bằng nhau? Điều này nói gì về số người cần trong hai giờ đầu?
3. Trong bài toán của xưởng, giả sử một cái bàn mang về 7 và một cái kệ mang về 8. Giá trị của bài toán quy hoạch tuyến tính tại góc $(\frac94, \frac{15}{4})$ là bao nhiêu? Vì sao $(3, 3)$ là một điểm nguyên tốt nhất?
4. Trong cửa hàng không bao giờ đóng cửa, mỗi khối cần $k$ người. Giá trị tốt nhất của bài toán quy hoạch tuyến tính là bao nhiêu, và của một kế hoạch nguyên là bao nhiêu?
:::
