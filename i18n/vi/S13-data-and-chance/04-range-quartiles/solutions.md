---
title: Lời giải
source: content/S13-data-and-chance/04-range-quartiles/solutions.md
source_hash: "6d9b14c1"
translator: agent
reviewed_by: ""
---

::: answer chk:spr-range
1. Giá trị lớn nhất là 19 và giá trị nhỏ nhất là 3, nên khoảng biến thiên là $19 - 3 = 16$.
2. Giá trị lớn nhất bằng giá trị nhỏ nhất, nên tất cả các giá trị bằng nhau.
3. Mỗi khối lượng tăng thêm 1 kg, nên theo @prop:spr-range-shift, khoảng biến thiên vẫn là 4 kg.
4. Ví dụ 1, 4, 7 và 2, 3, 3, 5, 6, 8.
:::

::: answer chk:spr-quartiles
1. Có 8 giá trị, nên số trung vị là $(10 + 12) \div 2 = 11$. Nửa dưới là 4, 7, 8, 10, nên $Q_1 = (7 + 8) \div 2 = 7.5$. Nửa trên là 12, 15, 16, 19, nên $Q_3 = (15 + 16) \div 2 = 15.5$.
2. Có 9 giá trị, nên số trung vị là giá trị thứ năm, 6. Nửa dưới là 2, 3, 3, 5, nên $Q_1 = 3$. Nửa trên là 8, 9, 11, 14, nên $Q_3 = (9 + 11) \div 2 = 10$.
3. Có. Dữ liệu 1, 1, 1, 1, 5 có số trung vị 1, và nửa dưới 1, 1 có số trung vị 1.
4. Khoảng một nửa dữ liệu.
:::

::: answer chk:spr-iqr
1. Từ câu thứ nhất của phần kiểm tra trước, $Q_1 = 7.5$ và $Q_3 = 15.5$, nên khoảng tứ phân vị là $15.5 - 7.5 = 8$.
2. $Q_3 = 35 + 18 = 53$.
3. Khoảng biến thiên đổi từ 8 thành 48. Các tứ phân vị vẫn là 3 và 9, nên khoảng tứ phân vị vẫn là 6.
4. Theo @prop:spr-order, $Q_1$ lớn hơn hoặc bằng giá trị nhỏ nhất và $Q_3$ nhỏ hơn hoặc bằng giá trị lớn nhất.
:::

::: answer chk:spr-mad
1. Số trung bình cộng là 7. Các khoảng cách là 4, 2, 0, 2, 4, có tổng 12. Độ lệch tuyệt đối trung bình là $12 \div 5 = 2.4$.
2. Số trung bình cộng là 10, và tất cả các khoảng cách đều bằng 0, nên độ lệch tuyệt đối trung bình là 0.
3. Nhóm có 1.5. Trung bình, các giá trị của nhóm này cách số trung bình cộng 1.5.
4. Các hiệu có dấu luôn có tổng bằng 0, nên số trung bình cộng của chúng luôn bằng 0. Nó không cho ta biết gì về độ phân tán.
:::

::: solution exr:spr-range-find
Giá trị lớn nhất là 52 và giá trị nhỏ nhất là 18. Khoảng biến thiên là $52 - 18 = 34$.
:::

::: solution exr:spr-quart-odd
Có 7 giá trị, nên số trung vị là giá trị thứ tư, 6. Nửa dưới là 1, 3, 4, nên $Q_1 = 3$. Nửa trên là 7, 9, 12, nên $Q_3 = 9$. Khoảng tứ phân vị là $9 - 3 = 6$.
:::

::: solution exr:spr-quart-even
Có 8 giá trị, nên số trung vị là $(12 + 14) \div 2 = 13$. Nửa dưới là 5, 8, 9, 12, nên $Q_1 = (8 + 9) \div 2 = 8.5$. Nửa trên là 14, 15, 18, 21, nên $Q_3 = (15 + 18) \div 2 = 16.5$. Khoảng tứ phân vị là $16.5 - 8.5 = 8$.
:::

::: solution exr:spr-unsorted
Theo thứ tự: 3, 4, 6, 8, 9, 11, 12, 15, 17, 20. Khoảng biến thiên là $20 - 3 = 17$. Số trung vị là $(9 + 11) \div 2 = 10$. Nửa dưới là 3, 4, 6, 8, 9, nên $Q_1 = 6$. Nửa trên là 11, 12, 15, 17, 20, nên $Q_3 = 15$.
:::

::: solution exr:spr-mad-small
Tổng là 35, nên số trung bình cộng là 7. Các khoảng cách đến 7 là 4, 2, 1, 2, 5, có tổng 14. Độ lệch tuyệt đối trung bình là $14 \div 5 = 2.8$.
:::

::: solution exr:spr-bonus
1. Cộng 5 vào mỗi điểm số làm mọi giá trị dịch chuyển 5, nên theo @prop:spr-range-shift, khoảng biến thiên vẫn là 35. Các tứ phân vị cũng dịch chuyển 5, nên khoảng tứ phân vị vẫn là 14.
2. Nhân đôi mỗi điểm số thì nhân đôi khoảng cách giữa hai điểm số bất kỳ. Khoảng biến thiên mới là $2 \times 35 = 70$, và khoảng tứ phân vị mới là $2 \times 14 = 28$.
:::

::: solution exr:spr-which-more
Cả hai tổng đều là 72, nên cả hai số trung bình cộng đều là $72 \div 6 = 12$. Khoảng biến thiên của nhóm A là $14 - 10 = 4$, và khoảng biến thiên của nhóm B là $18 - 6 = 12$. Nhóm B phân tán hơn, dù các số trung bình cộng bằng nhau.
:::

::: solution exr:spr-make
Ví dụ 2, 5, 7, 9, 12. Số trung vị là giá trị thứ ba, 7, và khoảng biến thiên là $12 - 2 = 10$.
:::

::: solution exr:spr-same-range
Ví dụ 0, 10, 10, 10, 12, 12, 12, 20. Khoảng biến thiên là 20, $Q_1 = 10$ và $Q_3 = 12$, nên khoảng tứ phân vị là 2.

Ví dụ 0, 0, 0, 0, 20, 20, 20, 20. Khoảng biến thiên là 20, $Q_1 = 0$ và $Q_3 = 20$, nên khoảng tứ phân vị là 20.
:::

::: solution exr:spr-table
Có 20 học sinh. Cỡ 35 chiếm các vị trí từ 1 đến 3, cỡ 36 các vị trí từ 4 đến 7, cỡ 37 các vị trí từ 8 đến 13, cỡ 38 các vị trí từ 14 đến 18, và cỡ 39 các vị trí 19 và 20.

Khoảng biến thiên là $39 - 35 = 4$. Số trung vị dùng các vị trí 10 và 11, đều là cỡ 37, nên số trung vị là 37.

Nửa dưới là các vị trí từ 1 đến 10. Số trung vị của nó dùng các vị trí 5 và 6, đều là cỡ 36, nên $Q_1 = 36$. Nửa trên là các vị trí từ 11 đến 20. Số trung vị của nó dùng các vị trí 15 và 16, đều là cỡ 38, nên $Q_3 = 38$. Khoảng tứ phân vị là $38 - 36 = 2$.
:::

::: solution exr:spr-outlier-effect
1. Tổng là 148, nên số trung bình cộng là $148 \div 8 = 18.5$. Khoảng biến thiên là $25 - 12 = 13$. Nửa dưới là 12, 15, 16, 18 với $Q_1 = 15.5$, và nửa trên là 19, 21, 22, 25 với $Q_3 = 21.5$. Khoảng tứ phân vị là 6.
2. Bây giờ tổng là 184, nên số trung bình cộng là 23. Khoảng biến thiên là $61 - 12 = 49$. Các tứ phân vị vẫn là 15.5 và 21.5, nên khoảng tứ phân vị vẫn là 6.
3. Số trung bình cộng và khoảng biến thiên đã thay đổi. Giá trị lớn nhất tăng thêm 36, nên khoảng biến thiên tăng thêm 36, như @prop:spr-iqr-resists nói. Có 8 giá trị, ít nhất là 6, nên khoảng tứ phân vị không thay đổi. Như ở Chương 3, số trung bình cộng dịch chuyển về phía một giá trị ngoại lai: ở đây là $36 \div 8 = 4.5$.
:::

::: solution exr:spr-players
Kim: tổng là 50, nên số trung bình cộng là 10. Các khoảng cách là 2, 0, 2, 0, 0, nên độ lệch tuyệt đối trung bình là $4 \div 5 = 0.8$.

Ben: tổng là 50, nên số trung bình cộng là 10. Các khoảng cách là 8, 8, 4, 4, 0, nên độ lệch tuyệt đối trung bình là $24 \div 5 = 4.8$.

Các số trung bình cộng bằng nhau, nhưng điểm của Kim nằm gần số trung bình cộng của bạn ấy hơn nhiều. Kim là người chơi ổn định hơn.
:::

::: solution exr:spr-five
1. Khoảng biến thiên là $48 - 12 = 36$, và khoảng tứ phân vị là $31 - 20 = 11$.
2. Khoảng một nửa dữ liệu nằm từ 20 đến 31, và khoảng một phần tư nằm trên 31.
3. Có. Một phần tư trên trải từ 31 đến 48, bề rộng 17. Một phần tư dưới trải từ 12 đến 20, bề rộng 8.
:::

::: solution exr:spr-fourth
Nếu bưu kiện thứ tư nặng hơn 8 kg, khoảng biến thiên là khối lượng của nó trừ 3, nên khối lượng của nó là $3 + 9 = 12$ kg. Nếu khối lượng của nó từ 3 kg đến 8 kg, khoảng biến thiên là $8 - 3 = 5$ kg, không phải 9 kg. Nếu nó nhẹ hơn 3 kg, khoảng biến thiên là 8 trừ khối lượng của nó, nên nó sẽ nặng $8 - 9 = -1$ kg. Một khối lượng không thể âm. Vậy bưu kiện thứ tư nặng 12 kg.
:::

::: solution exr:spr-mad-shift
Với 2, 4, 6, 8, 10, số trung bình cộng là 6 và các khoảng cách là 4, 2, 0, 2, 4. Độ lệch tuyệt đối trung bình là $12 \div 5 = 2.4$.

Với 6, 8, 10, 12, 14, số trung bình cộng là 10 và các khoảng cách là 4, 2, 0, 2, 4. Độ lệch tuyệt đối trung bình lại là 2.4.

Cộng $k$ vào mỗi giá trị thì cộng $k$ vào số trung bình cộng, như ở Chương 3. Mỗi hiệu $(x + k) - (m + k)$ bằng $x - m$, nên mọi khoảng cách giữ nguyên, và số trung bình cộng của chúng cũng vậy.
:::

::: solution exr:spr-choose
1. Khoảng tứ phân vị. Giá nhà thường lệch, với vài mức giá cao vượt xa phần còn lại, và khoảng tứ phân vị không bị chúng làm dịch chuyển. Nó cũng đi cùng tốt với số trung vị.
2. Độ lệch tuyệt đối trung bình. Nó đo các khoảng cách đến số trung bình cộng, và khi không có giá trị ngoại lai, nó dùng mọi điểm số một cách công bằng.
3. Khoảng biến thiên. Hiệu giữa nhiệt độ cao nhất và thấp nhất dễ tìm và dễ hiểu.
:::

::: solution exr:spr-quarter
Có 7 giá trị, nên số trung vị là 4 và nửa dưới là 1, 2, 3. Vậy $Q_1 = 2$. Chỉ một giá trị, 1, nằm dưới 2, và đó là một phần bảy dữ liệu, không phải một phần tư. Một phần tư của 7 giá trị là 1.75 giá trị, không phải một số tự nhiên. Các tứ phân vị cắt dữ liệu thành bốn phần có số giá trị gần bằng nhau, nhưng không phải lúc nào mỗi phần cũng đúng một phần tư.
:::

::: hint exr:spr-quartile-shift
Cộng $k$ không làm thay đổi thứ tự của các giá trị. Những giá trị nào tạo thành nửa dưới?
:::

::: solution exr:spr-quartile-shift
Cộng $k$ vào mỗi giá trị giữ các giá trị theo cùng thứ tự, nên nửa dưới gồm cùng các vị trí như trước, và nửa trên cũng vậy. Mỗi giá trị của nửa dưới đã tăng thêm $k$. Số trung vị của các giá trị này là giá trị ở giữa, hoặc số trung bình cộng của hai giá trị ở giữa. Trong cả hai trường hợp, nó cũng tăng thêm $k$, như ở Chương 3. Vậy tứ phân vị dưới mới là $Q_1 + k$, và tương tự, tứ phân vị trên mới là $Q_3 + k$. Khoảng tứ phân vị mới là $(Q_3 + k) - (Q_1 + k) = Q_3 - Q_1$, bằng như trước.
:::

::: hint exr:spr-small-n
Với 5 giá trị, nửa trên có bao nhiêu giá trị? Số trung vị của nó dùng những vị trí nào?
:::

::: solution exr:spr-small-n
Lấy 1, 2, 3, 4, 5. Nửa trên là 4, 5, nên $Q_3 = 4.5$. Nếu giá trị lớn nhất thành 15, nửa trên là 4, 15, và $Q_3 = 9.5$. Tứ phân vị trên đã thay đổi.

Với 5 giá trị, nửa trên chỉ có 2 giá trị, và số trung vị của nó dùng vị trí cuối. Với 6 giá trị trở lên, nửa trên có ít nhất 3 giá trị. Số trung vị của nó chỉ dùng vị trí hoặc các vị trí ở giữa của nó, và chúng không bao giờ là vị trí cuối. Vậy giá trị lớn nhất không bao giờ được dùng, và $Q_3$ không thay đổi.
:::

::: hint exr:spr-two-values
Trước hết, hãy tìm số trung bình cộng $m$. Rồi tìm khoảng cách từ $a$ đến $m$ và từ $b$ đến $m$.
:::

::: solution exr:spr-two-values
Có $p + q$ giá trị với tổng $p \times a + q \times b$, nên số trung bình cộng là
$$
m = \frac{p \times a + q \times b}{p + q}.
$$
Số trung bình cộng nằm giữa $a$ và $b$. Khoảng cách từ $a$ đến $m$ là $m - a = \dfrac{q \times (b - a)}{p + q}$, và khoảng cách từ $m$ đến $b$ là $b - m = \dfrac{p \times (b - a)}{p + q}$. Tổng của tất cả các khoảng cách là $p \times (m - a) + q \times (b - m) = \dfrac{2 \times p \times q \times (b - a)}{p + q}$. Chia cho số giá trị $p + q$ ta được công thức.

Với $p + q = 10$ và $b - a = 1$, độ lệch tuyệt đối trung bình là $\dfrac{2 \times p \times q}{100}$. Các tích $p \times q$ với $p = 1, 2, 3, 4, 5$ là 9, 16, 21, 24, 25, và các $p$ lớn hơn lại cho những tích đó. Vậy $p = 5$ làm nó lớn nhất, với giá trị 0.5. Một nửa số giá trị ở mỗi đầu là phân tán nhất.
:::
