---
title: "Trở về điểm xuất phát"
source: content/S9-ratio-and-rate/07-percent-change/04-back-to-the-start.md
source_hash: "0ebd13e4"
translator: agent
reviewed_by: ""
---

Sau một lần tăng giá 20 %, một chiếc vé có giá 90. Trước lần tăng giá, nó có giá bao nhiêu? Ở đây bạn biết giá trị mới và phần trăm, và bạn tìm giá trị cũ. Giá trị cũ là tổng thể, và nó là số chưa biết.

## Chia cho hệ số nhân

@fig:pch-back đặt các phần trăm của giá cũ ở trên các giá tiền. 100 % nằm trên giá cũ, mà bạn chưa biết. 120 % nằm trên 90.

::: figure fig:pch-back {fig=s9-pch-back width=1}
Bước quay lại từ một giá mới. Giá mới, 90, là 120 % của giá cũ. Vậy 20 % nằm trên $90 \div 6 = 15$, và 100 % nằm trên $5 \times 15 = 75$.
:::

120 % là 6 bước 20 %. Vậy một bước 20 % nằm trên $90 \div 6 = 15$, và 100 % là 5 bước: $5 \times 15 = 75$. Giá cũ là 75. Kiểm tra: 20 % của 75 là 15, và $75 + 15 = 90$.

::: proposition prop:pch-back (Giá trị trước một sự thay đổi)
Một đại lượng thay đổi với hệ số nhân $m$, và $m$ khác 0. Nếu giá trị mới của nó là $y$, thì giá trị cũ của nó là $y \div m$.
:::

::: proof
Gọi $x$ là giá trị cũ. Khi đó $y = m \times x$. Chia cả hai vế cho $m$: $x = y \div m$.
:::

Đây lại là @prop:pct-whole: giá trị mới là $(100 \times m)$ % của giá trị cũ, và giá trị cũ là tổng thể. Với chiếc vé, $m = 1.2$ và $90 \div 1.2 = 75$.

::: example ex:pch-back-sale (Giá trước đợt giảm giá)
Trong một đợt giảm giá 25 %, một cái đèn có giá 45. Giá trước đợt giảm giá là bao nhiêu?

Hệ số nhân là $1 - 0.25 = 0.75$. Giá cũ là $45 \div 0.75 = 60$. Kiểm tra: 25 % của 60 là 15, và $60 - 15 = 45$.
:::

::: example ex:pch-back-tax (Một giá tiền có thuế)
Một cửa hàng cộng thêm một khoản thuế 10 % vào mỗi giá tiền. Có cả thuế, một cái ghế có giá 132. Giá chưa có thuế là bao nhiêu?

Hệ số nhân là 1.1. Giá chưa có thuế là $132 \div 1.1 = 120$. Tiền thuế là $132 - 120 = 12$, tức là 10 % của 120.
:::

::: pitfall pit:pch-back-wrong (Đừng lấy phần trăm của giá trị mới)
Chiếc vé có giá 90 sau một lần tăng giá 20 %. Leo bớt 20 % của 90: $90 - 18 = 72$. Nhưng 72 là sai. Lần tăng giá là 20 % của giá cũ, không phải của 90. Bước từ 90 lùi về 72 dùng 90 làm tổng thể, nên nó là một lần giảm 20 % của một tổng thể lớn hơn. Kiểm tra: 20 % của 72 nhỏ hơn 15, nên 72 tăng 20 % thì nhỏ hơn $72 + 15 = 87$, chứ không phải 90. Để quay lại, hãy chia cho hệ số nhân.
:::

Một bước quay lại xóa bỏ sự thay đổi. Hệ số nhân $m$ đưa giá trị cũ đến giá trị mới, và phép chia cho $m$ đưa giá trị mới trở về giá trị cũ. Vậy bước quay lại từ một sự thay đổi không phải là một sự thay đổi theo cùng phần trăm theo chiều ngược lại. Để xóa bỏ một lần tăng 20 %, bạn chia cho 1.2. Đó là phép nhân với $\tfrac{1}{1.2} = \tfrac{5}{6}$, tức là một lần giảm $\tfrac{1}{6}$, khoảng 16.7 %.

::: check chk:pch-back
1. Sau một lần tăng 25 %, một túi bột có khối lượng 1.5 kg. Trước đó khối lượng của nó là bao nhiêu?
2. Sau một lần giảm giá 40 %, một chiếc áo khoác có giá 72. Giá trước lần giảm giá là bao nhiêu?
3. Một thị trấn tăng 8 % lên 5400 người. Trước đó thị trấn có bao nhiêu người?
:::
