---
title: Bài tập
source: content/S21-counting-and-probability/06-complements-inclusion-exclusion/exercises.md
source_hash: "a00f145f"
translator: agent
reviewed_by: ""
---

::: exercise exr:inx-codes {level=1}
Một mã có 5 chữ số, từ 00000 đến 99999. Có bao nhiêu mã (a) chứa ít nhất một chữ số 0, (b) chứa ít nhất một chữ số chẵn, (c) không có năm chữ số đều bằng nhau?
:::

::: exercise exr:inx-committee {level=1}
Một câu lạc bộ có 8 nữ và 6 nam. Người ta chọn một ban gồm 5 thành viên. Có bao nhiêu ban (a) có ít nhất một nữ, (b) có ít nhất một nữ và ít nhất một nam?
:::

::: exercise exr:inx-venn-fill {level=1}
Trong 100 học sinh, 45 em học sinh học, 38 em học vật lý, và 15 em học cả hai. Hãy vẽ biểu đồ Venn với số học sinh trong mỗi miền. Có bao nhiêu học sinh không học môn nào? Có bao nhiêu em học vật lý mà không học sinh học?
:::

::: exercise exr:inx-divisible {level=1}
Trong các số từ 1 đến 500, có bao nhiêu số chia hết cho 3 hoặc cho 7? Có bao nhiêu số không chia hết cho số nào trong hai số đó?
:::

::: exercise exr:inx-three-sets {level=1}
Các tập $A$, $B$ và $C$ có $|A| = 20$, $|B| = 15$ và $|C| = 12$. Ngoài ra $|A \cap B| = 6$, $|A \cap C| = 5$, $|B \cap C| = 4$ và $|A \cap B \cap C| = 2$. Tìm $|A \cup B \cup C|$.
:::

::: exercise exr:inx-d7 {level=1}
Dùng @thm:inx-derange để tìm $D_7$. Bao nhiêu phần của các hoán vị của 7 đối tượng là hoán vị không điểm bất động? Hãy so sánh với $\frac{1}{e}$.
:::

::: exercise exr:inx-lan {level=2}
Trong @pit:inx-double, Lan tìm được 999 600 bộ bài trên tay, còn số đếm đúng là 886 656. Hãy chứng tỏ rằng phương pháp của Lan tạo ra một bộ có đúng $k$ lá át $k$ lần. Dùng bảng của @sec:inx-complement để giải thích hiệu số 112 944.
:::

::: exercise exr:inx-dice {level=2}
Người ta gieo ba con xúc xắc đỏ, trắng và xanh. Trong $6^3 = 216$ kết quả, có bao nhiêu kết quả có (a) ít nhất một mặt 6, (b) ít nhất một mặt 6 và ít nhất một mặt 1?
:::

::: exercise exr:inx-row {level=2}
Sáu người, trong đó có Ann và Bao, ngồi vào một hàng 6 ghế. Có bao nhiêu cách để (a) Ann và Bao không ngồi cạnh nhau, (b) Ann không ngồi ghế đầu và Bao không ngồi ghế cuối?
:::

::: exercise exr:inx-bits {level=2}
Một xâu 8 bit là một xâu gồm 8 chữ số, mỗi chữ số là 0 hoặc 1. Có bao nhiêu xâu 8 bit chứa ít nhất hai chữ số 1?
:::

::: exercise exr:inx-coprime {level=2}
Số 210 bằng $2 \cdot 3 \cdot 5 \cdot 7$. Trong các số từ 1 đến 210, có bao nhiêu số không chia hết cho số nào trong 2, 3, 5 và 7? Hãy dùng nguyên lý bao hàm và loại trừ cho bốn tập.
:::

::: exercise exr:inx-toys {level=2}
Sáu món đồ chơi khác nhau được chia cho 3 em bé, và một em có thể nhận bao nhiêu món cũng được. Có bao nhiêu cách để mỗi em nhận ít nhất một món?
:::

::: exercise exr:inx-six-friends {level=2}
Sáu người bạn chơi Ông già Noel bí mật. Có bao nhiêu lần rút mà đúng 2 người nhận tên của chính mình? Có bao nhiêu lần rút mà ít nhất một người nhận tên của chính mình?
:::

::: exercise exr:inx-recurrence {level=3}
Chứng minh rằng $D_n = (n - 1)(D_{n-1} + D_{n-2})$ với $n \ge 3$, bằng một phép đếm. Kiểm tra quy tắc này bằng bảng của @sec:inx-derange.
:::

::: exercise exr:inx-exactly-one {level=3}
Chứng minh rằng số phần tử thuộc đúng một trong các tập $A$, $B$ và $C$ là
$$ |A| + |B| + |C| - 2\left(|A \cap B| + |A \cap C| + |B \cap C|\right) + 3|A \cap B \cap C|. $$
:::

::: exercise exr:inx-squares-cubes {level=3}
Trong các số từ 1 đến 1000, có bao nhiêu số không phải là bình phương và cũng không phải là lập phương của một số tự nhiên?
:::

::: exercise exr:inx-couples {level=4}
Bốn cặp vợ chồng ngồi vào một hàng 8 ghế. Có bao nhiêu cách ngồi để không người chồng nào ngồi cạnh vợ mình?
:::

::: exercise exr:inx-parity {level=4}
(a) Dùng @thm:inx-derange để chứng minh rằng $D_n = n D_{n-1} + (-1)^n$ với $n \ge 2$.

(b) Chứng minh rằng $D_n$ chẵn khi $n$ lẻ, và lẻ khi $n$ chẵn.
:::

## Cùng trao đổi

1. Phương pháp của Lan trong @pit:inx-double có vẻ tự nhiên, và nhiều người mắc cùng lỗi đó. Tại sao “trước hết chọn một lá át” có vẻ an toàn? Làm thế nào để kiểm tra một phương pháp đếm trước khi tin nó?
2. Khi nào đếm phần bù dễ hơn đếm trực tiếp? Hãy tìm một bài toán mà nó không dễ hơn.
3. Trong chứng minh của @thm:inx-three, ta đếm số lần mỗi phần tử được đếm. Hãy giải thích ý tưởng này cho một người bạn với các số từ 1 đến 30 và các tập bội của 2, 3 và 5.
4. Dự án. Chơi Ông già Noel bí mật với 5 tấm thẻ nhiều lần, hoặc yêu cầu mỗi người trong một lớp 30 người trộn 5 tấm thẻ có đánh số và chia chúng thành một hàng. Ghi lại xem có tấm thẻ nào rơi vào đúng vị trí của nó hay không. So sánh tỉ lệ các lần chia không có tấm thẻ nào ở đúng vị trí với $\frac{44}{120} \approx 0.37$. Sau đó làm tương tự với 10 tấm thẻ. Tỉ lệ có thay đổi không?
