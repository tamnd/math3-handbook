---
title: Kiểm tra đáp án, và chơi
source: content/S4-big-numbers/05-long-multiplication/05-lmul-check.md
source_hash: "cc883cf9"
translator: agent
reviewed_by: ""
---

Một phép nhân nhiều chữ số có nhiều bước, và chỉ một bước sai là cho đáp án sai. Vì vậy hãy kiểm tra mỗi tích. Đây là hai cách kiểm tra nhanh. Chương 11 nói thêm về cách thứ nhất.

## Đáp án có xấp xỉ đúng không?

Lan thấy ngay rằng 322 của Ben là quá nhỏ. Bạn ấy không tính $46 \times 25$. Bạn ấy nhìn các số tròn chục ở dưới và ở trên mỗi số. 46 nằm giữa 40 và 50, và 25 nằm giữa 20 và 30. Vậy sàn nhà lớn hơn một sàn 40 nhân 20 viên gạch, và nhỏ hơn một sàn 50 nhân 30 viên gạch. @fig:s4-lmul-estimate cho thấy hai tích này trên một tia số.

::: figure fig:s4-lmul-estimate {fig=s4-lmul-estimate width=1}
Tích $46 \times 25 = 1150$ nằm giữa $40 \times 20 = 800$ và $50 \times 30 = 1500$. Đáp án 322 của Ben nằm rất xa bên ngoài khoảng này.
:::

::: example ex:lmul-band (Tìm khoảng)
Ben tính được $38 \times 52 = 1976$. Đáp án đó có xấp xỉ đúng không? 38 nằm giữa 30 và 40, và 52 nằm giữa 50 và 60. Vậy tích nằm giữa $30 \times 50 = 1500$ và $40 \times 60 = 2400$. Đáp án 1976 nằm trong khoảng, nên nó có thể đúng. Kim kiểm tra lại theo cột: $38 \times 2 = 76$, $38 \times 50 = 1900$, và $76 + 1900 = 1976$.
:::

## Đổi chỗ các thừa số

Bạn có thể đổi chỗ hai thừa số của một tích (S3, Chương 4). Vậy $25 \times 46$ cũng bằng $46 \times 25$. Nhưng phép nhân nhiều chữ số của $25 \times 46$ có các dòng khác: $25 \times 6 = 150$ và $25 \times 40 = 1000$. Hãy nhìn @fig:s4-lmul-turn. Nếu cả hai cách cho cùng một đáp án, thì rất có thể đáp án đó đúng.

::: figure fig:s4-lmul-turn {fig=s4-lmul-turn width=0.85}
Cùng một tích theo hai cách. (a) $46 \times 25$ có các dòng 230 và 920. (b) $25 \times 46$ có các dòng 150 và 1000. Cả hai đều cho 1150.
:::

::: pitfall pit:lmul-band-not-enough (Một khoảng không tìm ra mọi lỗi)
Có lần Kim tính được $46 \times 25 = 1140$. Đáp án này nằm trong khoảng từ 800 đến 1500, nhưng nó sai. Một khoảng tìm ra những lỗi lớn, như thiếu một chữ số 0. Nó không tìm ra một lỗi nhỏ ở một chữ số. Với một lỗi nhỏ, hãy tính lại tích đó sau khi đổi chỗ các thừa số.
:::

## Trò chơi: Tích lớn nhất

Trò chơi cho hai người, với các tấm thẻ ghi các chữ số từ 1 đến 9.

1. Lấy 4 tấm thẻ từ chồng thẻ. Cả hai người chơi dùng cùng 4 tấm thẻ đó.
2. Mỗi người chơi ghép 4 tấm thẻ thành hai số có hai chữ số, và nhân hai số đó bằng phép nhân nhiều chữ số.
3. Người chơi có tích lớn hơn được 1 điểm. Mỗi người chơi kiểm tra bài làm của người kia.
4. Đặt các tấm thẻ trở lại, trộn chúng, và chơi tiếp. Người đầu tiên được 5 điểm thì thắng.

@fig:s4-lmul-game cho thấy hai lần thử với các tấm thẻ 7, 3, 5 và 2.

::: figure fig:s4-lmul-game {fig=s4-lmul-game width=1}
Hai lần thử với các tấm thẻ 7, 3, 5 và 2. (a) $73 \times 52 = 3796$. (b) $72 \times 53 = 3816$. Đây là tích lớn nhất mà bốn tấm thẻ có thể tạo ra.
:::

Hãy đặt hai chữ số lớn nhất ở hàng chục, vì các chục có giá trị lớn nhất. Nhưng chữ số nhỏ nào đi với chữ số lớn nào? Hãy thử cả hai cách. Rồi chơi lại, và lần này hãy tạo ra tích nhỏ nhất.

::: check chk:lmul-check
1. $67 \times 34$ nằm giữa hai tích nào của các số tròn chục? Ben tính được $67 \times 34 = 469$. Đáp án này có xấp xỉ đúng không?
2. Tính $27 \times 34$. Rồi kiểm tra lại bằng $34 \times 27$.
3. Trong trò chơi, các tấm thẻ là 1, 4, 6 và 8. Hãy tìm tích lớn nhất.
:::
