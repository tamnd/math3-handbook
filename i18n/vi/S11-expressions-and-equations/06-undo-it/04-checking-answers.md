---
title: Thử lại đáp số
source: content/S11-expressions-and-equations/06-undo-it/04-checking-answers.md
source_hash: "93a61978"
translator: agent
reviewed_by: ""
---

Nghiệm của một phương trình là một số làm cho phương trình đúng. Vì vậy có một cách thử chắc chắn cho một đáp số: [[substitution|thay số]] đó vào phương trình ban đầu và tính cả hai vế. Nếu hai vế có cùng giá trị thì đáp số là một nghiệm. Nếu chúng khác nhau thì đáp số sai. @fig:und-check thử hai đáp số của $2x + 7 = 19$ trên một cân đĩa. Lúc này mỗi hộp chứa đáp số.

::: figure fig:und-check {fig=s11-und-check width=0.8}
(a) Với 6 trong mỗi hộp, đĩa cân bên trái chứa $2 \cdot 6 + 7 = 19$, và cân thăng bằng. (b) Với 13 trong mỗi hộp, đĩa cân bên trái chứa $33$, và cân bị nghiêng.
:::

Đáp số 13 đến từ một lỗi: người học đã cộng 7 vào 19 thay vì trừ đi, và được $2x = 26$. Phép thử lại tìm ra lỗi ngay.

## Viết phép thử lại thành hai phần

Viết vế trái và vế phải thành hai phép tính riêng. Đừng bắt đầu bằng một đẳng thức mà bạn chưa chứng tỏ là đúng.

::: example ex:und-check (Thử lại hai đáp số)
$x = 6$ có phải là nghiệm của $2x + 7 = 19$ không? Còn $x = 13$ thì sao?

Với $x = 6$: vế trái là $2 \cdot 6 + 7 = 12 + 7 = 19$. Vế phải là $19$. Hai vế bằng nhau, nên $6$ là một nghiệm.

Với $x = 13$: vế trái là $2 \cdot 13 + 7 = 26 + 7 = 33$. Vế phải là $19$. Vì $33 \ne 19$ nên số $13$ không phải là nghiệm.
:::

Phép thử lại không chỉ dùng để tìm lỗi. Khi phép thử lại đúng, bạn biết số đó là một nghiệm, dù nó có được từ những bước nào. Mỗi bước của phương pháp cân bằng giữ nguyên [[solution-set]], nên phương pháp này tìm được mọi nghiệm. Phép thử lại xác nhận rằng bạn đã làm các bước mà không mắc lỗi.

::: example ex:und-check-fraction (Thử lại một phân số)
Hãy kiểm tra rằng $x = \frac{3}{2}$ thỏa mãn $4x + 1 = 7$. Vế trái là $4 \cdot \frac{3}{2} + 1 = 6 + 1 = 7$. Vế phải là $7$. Vậy $\frac{3}{2}$ là một nghiệm.
:::

## Đoán, thử rồi điều chỉnh theo tỉ lệ

Phép thử lại còn giúp bạn giải một số phương trình bằng cách đoán. Các viên thư lại ở Ai Cập đã dùng cách này từ hơn 3500 năm trước. Bài toán 24 của cuộn giấy cói Rhind hỏi một lượng mà cộng với một phần tư của chính nó thì được 15 (xem phần Ghi chú). Viết bằng ký hiệu của chúng ta, bài toán là $x + \frac{x}{4} = 15$.

::: example ex:und-false-position (Đoán rồi điều chỉnh theo tỉ lệ)
Giải $x + \frac{x}{4} = 15$ bằng cách đoán.

1. Đoán một số dễ chia cho 4: đoán $4$.
2. Thử số đó: $4 + \frac{4}{4} = 4 + 1 = 5$. Ta muốn được $15$, tức là gấp $3$ lần $5$.
3. Nhân số đã đoán với $3$: $x = 3 \cdot 4 = 12$.
4. Thử lại trong phương trình ban đầu: $12 + \frac{12}{4} = 12 + 3 = 15$.

Cách điều chỉnh này đúng vì mỗi hạng tử của $x + \frac{x}{4}$ đều là một số nhân với $x$. Nếu bạn nhân $x$ với 3, cả vế trái được nhân với 3. Phương pháp này gọi là phương pháp giả định sai, vì lần đoán đầu tiên được cố ý chọn sai.
:::

Phương pháp giả định sai cần một vế trái mà mọi hạng tử đều là một số nhân với $x$. Với $2x + 7 = 19$, phương pháp không dùng được: đoán $x = 1$ cho $9$, nhưng $x = 2$ cho $11$, không phải $18$. Hạng tử $7$ không thay đổi theo tỉ lệ.

::: pitfall pit:und-check-last (Thử lại ở dòng cuối)
Có người học thử lại đáp số ở dòng cuối cùng của bài làm. Nếu lỗi xảy ra trước dòng đó, phép thử vẫn đúng và lỗi vẫn còn. Trong lỗi ở trên, $2x = 26$ cho $x = 13$, và $2 \cdot 13 = 26$ là đúng. Chỉ phương trình ban đầu mới cho thấy $13$ sai. Luôn thử lại trong phương trình ban đầu.
:::

::: example ex:und-check-nonexample (Không phải ví dụ: phép thử không chứng tỏ điều gì)
Một người học thử $x = 13$ trong $2x + 7 = 19$ và viết $2 \cdot 13 + 7 = 19$, rồi $33 = 19$, rồi dừng lại. Dòng đầu tiên không phải là một câu đúng, nên đó không phải là phép thử lại. Hãy viết riêng hai vế, như trong ví dụ ở trên, rồi so sánh giá trị của chúng.
:::

::: check chk:und-check
1. $x = 4$ có phải là nghiệm của $5x - 6 = 14$ không? Còn $x = 2$ thì sao?
2. Một người học giải $3x - 4 = 11$ và được $x = \frac{7}{3}$. Hãy thử lại đáp số và tìm lỗi.
3. Giải $x + \frac{x}{2} = 12$ bằng cách đoán rồi điều chỉnh theo tỉ lệ. Bắt đầu với số đoán $2$.
:::
