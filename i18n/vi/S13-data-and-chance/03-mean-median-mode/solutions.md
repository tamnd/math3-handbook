---
title: Lời giải
source: content/S13-data-and-chance/03-mean-median-mode/solutions.md
source_hash: "b5f8853d"
translator: agent
reviewed_by: ""
---

::: answer chk:mid-mean
1. Tổng là $0 \times 4 + 1 \times 3 + 2 \times 2 + 3 \times 1 = 10$, và có 10 học sinh. Số trung bình cộng là $10 \div 10 = 1$ thú cưng.
2. Số trung bình cộng chia đều 36 bàn thắng cho 20 trận. Một phần chia không nhất thiết phải là một tỉ số có thể xảy ra.
3. Giá trị nhỏ nhất là 0 và giá trị lớn nhất là 4, và số trung bình cộng 1.8 nằm giữa chúng.
4. Các điểm giữa là 1 kg và 3 kg. Giá trị ước lượng là $(1 \times 4 + 3 \times 6) \div 10 = 22 \div 10 = 2.2$ kg.
:::

::: answer chk:mid-median
1. Theo thứ tự: 3, 4, 6, 8, 10. Số trung vị là 6.
2. Theo thứ tự: 3, 4, 6, 7, 8, 10. Số trung vị là $(6 + 7) \div 2 = 6.5$.
3. Có 18 học sinh, nên các vị trí ở giữa là 9 và 10. Cỡ 36 chiếm các vị trí 1 và 2, cỡ 37 chiếm các vị trí từ 3 đến 7, và cỡ 38 chiếm các vị trí từ 8 đến 13. Số trung vị là 38.
4. Có. Số trung vị của 1 và 2 là 1.5.
:::

::: answer chk:mid-mode
1. Đỏ, với tần số 3.
2. Các giá trị 4 và 7 đều có tần số 2, nên có hai mốt, 4 và 7.
3. Các cỡ áo là các loại. Ta có thể đếm chúng, nhưng không thể cộng chúng.
4. Theo @prop:mid-shift với $k = -5$, số trung bình cộng mới là 7 độ và số trung vị mới là 6 độ.
:::

::: answer chk:mid-outliers
1. Tổng là 50, nên số trung bình cộng là 10. Số trung vị là 5. Giá trị 30 là giá trị ngoại lai.
2. Dữ liệu là 3, 4, 5, 5, 6. Số trung bình cộng là $23 \div 5 = 4.6$, và số trung vị vẫn là 5.
3. Số trung bình cộng là 7, theo @prop:mid-symmetric.
4. Số trung vị. Thu nhập lệch phải: một vài gia đình kiếm được nhiều hơn hẳn phần còn lại và kéo số trung bình cộng lên.
:::

::: solution exr:mid-three
Tổng là 30, nên số trung bình cộng là $30 \div 5 = 6$. Theo thứ tự: 3, 3, 7, 8, 9, nên số trung vị là 7. Mốt là 3.
:::

::: solution exr:mid-even
Theo thứ tự: 15, 16, 18, 21, 25, 30. Số trung vị là $(18 + 21) \div 2 = 19.5$.
:::

::: solution exr:mid-table-mean
Có $12 + 5 + 2 + 1 = 20$ xe và $12 + 10 + 6 + 4 = 32$ người. Số trung bình cộng là $32 \div 20 = 1.6$ người mỗi xe. Hai vị trí ở giữa 10 và 11 đều là 1, nên số trung vị là 1. Mốt là 1.
:::

::: solution exr:mid-colours
Chỉ có mốt, vì các màu là các loại. Mốt là xanh dương.
:::

::: solution exr:mid-not-value
Ví dụ, 1, 2, 3, 5 có tổng 11 và số trung bình cộng $11 \div 4 = 2.75$. Số trung vị của nó là $(2 + 3) \div 2 = 2.5$. Cả hai câu trả lời đến từ cùng một bộ dữ liệu.
:::

::: solution exr:mid-plus
Theo @prop:mid-shift với $k = 6$: số trung bình cộng mới là 138 cm và số trung vị mới là 136 cm.
:::

::: solution exr:mid-outlier-spot
Thời gian 95 s là giá trị ngoại lai: các thời gian khác nằm từ 58 đến 64 s. Khi có nó, các thời gian theo thứ tự là 58, 59, 60, 61, 62, 63, 64, 95, và số trung vị là $(61 + 62) \div 2 = 61.5$ s. Khi không có nó, có 7 thời gian, và số trung vị là thời gian thứ tư, 61 s.
:::

::: solution exr:mid-missing
Năm điểm số có tổng $5 \times 14 = 70$. Bốn điểm số đã biết có tổng 54, nên điểm số thứ năm là $70 - 54 = 16$. Theo thứ tự: 10, 12, 15, 16, 17, nên số trung vị là 15.
:::

::: solution exr:mid-make
Tổng phải là $5 \times 6 = 30$, giá trị ở giữa là 5, và 4 phải xuất hiện nhiều lần hơn mọi giá trị khác. Thử 4, 4, 5, $a$, $b$ với $a$ và $b$ lớn hơn 5 và khác nhau. Khi đó $a + b = 30 - 13 = 17$, ví dụ $a = 8$ và $b = 9$. Danh sách 4, 4, 5, 8, 9 thỏa mãn.
:::

::: solution exr:mid-grouped
Các điểm giữa là 110, 130, 150 và 170 g. Giá trị ước lượng là
$$\frac{110 \times 6 + 130 \times 15 + 150 \times 14 + 170 \times 5}{40} = \frac{5{,}560}{40} = 139 \text{ g}.$$
Các vị trí ở giữa là 20 và 21. Khoảng thứ nhất chiếm các vị trí từ 1 đến 6, và khoảng thứ hai chiếm các vị trí từ 7 đến 21. Vậy số trung vị nằm trong khoảng từ 120 đến dưới 140 g.
:::

::: solution exr:mid-salaries
1. Tổng là $9 \times 300 + 2{,}700 = 5{,}400$, nên số trung bình cộng là 540 đồng xu. Số trung vị là 300 đồng xu, vì 9 trong 10 khoản là 300.
2. Điều đó đúng, nhưng không công bằng. Chín trong mười người kiếm được 300 đồng xu, ít hơn 540 rất nhiều. Lương của ông chủ là một giá trị ngoại lai kéo số trung bình cộng lên.
3. Số trung vị, 300 đồng xu, hoặc mốt, cũng là 300 đồng xu. Chúng mô tả số tiền một nhân viên bình thường kiếm được.
:::

::: solution exr:mid-add-one
Sáu số có tổng $6 \times 10 = 60$. Thêm 17, tổng là 77, và số trung bình cộng mới là $77 \div 7 = 11$.
:::

::: solution exr:mid-two-classes
Điểm của lớp A có tổng $20 \times 70 = 1{,}400$, và điểm của lớp B có tổng $30 \times 60 = 1{,}800$. Số trung bình cộng của cả 50 học sinh là $3{,}200 \div 50 = 64$. Ben coi hai lớp như thể chúng có cùng sĩ số. Lớp B đông hơn, nên số trung bình cộng của lớp này có trọng lượng lớn hơn.
:::

::: solution exr:mid-which
1. Số trung vị, vì giá nhà lệch phải.
2. Mốt, cỡ giày xuất hiện nhiều nhất.
3. Số trung bình cộng, vì số trung bình cộng nhân 12 là tổng của cả năm.
4. Số trung vị, vì hai thời gian ngắn là các giá trị ngoại lai kéo số trung bình cộng xuống.
:::

::: solution exr:mid-move-median
1. Bao nhiêu cũng được. Số trung vị là giá trị thứ tư, 9, và theo @prop:mid-outlier, một giá trị lớn nhất lớn hơn không làm nó dịch chuyển.
2. Ví dụ, đổi 9 thành 10. Dữ liệu theo thứ tự là 3, 5, 8, 10, 12, 14, 20, và số trung vị là 10.
3. Tổng phải là $7 \times 11 = 77$, và hiện giờ nó là 71. Đổi 20 thành 26. Số trung vị vẫn là 9.
:::

::: solution exr:mid-skew-read
Lệch phải. Số trung bình cộng lớn hơn số trung vị nhiều, nên một vài lần chờ lâu kéo số trung bình cộng lên. Thời gian chờ không thể nhỏ hơn 0, nhưng có những bệnh nhân phải chờ rất lâu.
:::

::: solution exr:mid-times
Trước khi tăng: tổng là 300, nên số trung bình cộng là 60, số trung vị là 50 và mốt là 50. Tăng 20% là nhân mỗi giá với 1.2, nên sau khi tăng, số trung bình cộng là 72, số trung vị là 60 và mốt là 60.
:::

::: hint exr:mid-sym-median
Trước hết, hãy chứng tỏ rằng số giá trị nhỏ hơn $c$ bằng số giá trị lớn hơn $c$. Rồi nhìn vào các vị trí ở giữa.
:::

::: solution exr:mid-sym-median
Ghép mỗi giá trị $c - d$ nhỏ hơn $c$ với giá trị $c + d$ lớn hơn $c$. Chúng có cùng tần số, nên số giá trị nhỏ hơn $c$ bằng số giá trị lớn hơn $c$, gọi là $b$ cho mỗi bên. Theo thứ tự, các vị trí từ 1 đến $b$ chứa các giá trị nhỏ hơn $c$, các vị trí từ $n - b + 1$ đến $n$ chứa các giá trị lớn hơn $c$, và các vị trí ở giữa chứa $c$.

Nếu $n - 2 \times b \geq 1$ và $n$ lẻ, hoặc $n - 2 \times b \geq 2$ và $n$ chẵn, thì các vị trí giữa nằm trong phần ở giữa đó, và số trung vị là $c$.

Trường hợp cuối cùng là $n$ chẵn và không có giá trị nào bằng $c$. Khi đó hai vị trí ở giữa là $b$ và $b + 1$. Giá trị ở vị trí $b$ là giá trị lớn nhất nhỏ hơn $c$, gọi là $c - d$. Theo tính đối xứng, $c + d$ cũng là một giá trị. Không có giá trị nào nằm hẳn giữa $c$ và $c + d$: nếu $c + e$ là một giá trị như vậy, với $e$ nhỏ hơn $d$, thì $c - e$ sẽ là một giá trị nhỏ hơn $c$ và lớn hơn $c - d$. Vậy vị trí $b + 1$ chứa $c + d$, và số trung vị là $\dfrac{(c - d) + (c + d)}{2} = c$.
:::

::: hint exr:mid-close
Có thể có bao nhiêu giá trị mới nhỏ hơn $x_3$?
:::

::: solution exr:mid-close
Gọi dữ liệu mới theo thứ tự là $y_1 \leq y_2 \leq \cdots \leq y_7$. Số trung vị mới là $y_4$.

Các giá trị cũ nhỏ hơn $x_3$ nhiều nhất là $x_1$ và $x_2$. Giá trị bị thay đổi có thể thêm một giá trị nữa. Vậy có nhiều nhất 3 giá trị mới nhỏ hơn $x_3$. Nếu $y_4$ nhỏ hơn $x_3$, thì $y_1, y_2, y_3, y_4$ sẽ là 4 giá trị như vậy. Vậy $y_4 \geq x_3$.

Tương tự, các giá trị cũ lớn hơn $x_5$ nhiều nhất là $x_6$ và $x_7$, và có nhiều nhất 3 giá trị mới lớn hơn $x_5$. Vậy $y_4 \leq x_5$.
:::

::: hint exr:mid-least
Với $t$ nằm giữa 2 và 6, hãy so sánh $t$ với 2: hai khoảng cách tăng lên và một khoảng cách giảm đi.
:::

::: solution exr:mid-least
Với $t = 0$: $1 + 2 + 6 = 9$. Với $t = 1$: $0 + 1 + 5 = 6$. Với $t = 2$: $1 + 0 + 4 = 5$. Với $t = 3$: $2 + 1 + 3 = 6$. Với $t = 6$: $5 + 4 + 0 = 9$. Tổng nhỏ nhất khi $t = 2$, là số trung vị của dữ liệu. Số trung bình cộng, 3, cho tổng 6.

Bây giờ lấy một $t$ bất kỳ lớn hơn 2, và đi từ 2 đến $t$ một bước $s = t - 2$. Nếu $t \leq 6$, khoảng cách đến 1 và đến 2 mỗi khoảng cách tăng thêm $s$, và khoảng cách đến 6 giảm đi $s$, nên tổng tăng thêm $s$. Nếu $t$ lớn hơn 6, cả ba khoảng cách đều tăng, và tổng còn tăng nhiều hơn nữa. Với $t$ nhỏ hơn 2, lấy $s = 2 - t$. Khoảng cách đến 2 và đến 6 mỗi khoảng cách tăng thêm $s$, và khoảng cách đến 1 giảm đi nhiều nhất $s$. Vậy tổng tăng thêm ít nhất $s$. Trong mỗi trường hợp, tổng lớn hơn 5.
:::
