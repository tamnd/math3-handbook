---
title: Cùng chu vi, khác hình
source: content/S7-shapes-area-and-volume/05-perimeter/05-perim-same-perimeter.md
source_hash: "415cdd9c"
translator: agent
reviewed_by: ""
---

Bây giờ ta lật ngược câu hỏi. Bạn biết chu vi. Các cạnh có thể là bao nhiêu? Và chu vi có cho bạn biết một hàng rào bao được bao nhiêu mặt đất không?

## Nửa chu vi

Đường đi nửa vòng quanh một hình chữ nhật đi dọc theo một chiều dài và một chiều rộng, như bạn đã thấy trong @fig:perim-half-way. Vậy nửa chu vi bằng chiều dài cộng chiều rộng.

::: proposition prop:perim-half (Nửa chu vi)
Với mọi hình chữ nhật, $\text{chiều dài} + \text{chiều rộng} = \text{chu vi} \div 2$.
:::

::: proof (Vì sao điều này đúng)
Theo @prop:perim-rectangle, chu vi là hai lần chiều dài + chiều rộng. Vậy một lần chiều dài + chiều rộng là nửa chu vi, $\text{chu vi} \div 2$.
:::

Quy tắc này giúp tìm một cạnh còn thiếu. Trước hết chia đôi chu vi. Rồi trừ đi cạnh bạn đã biết.

::: example ex:perim-missing-width (Tìm chiều rộng)
Một hình chữ nhật có chu vi 30 cm và chiều dài 9 cm. Nó rộng bao nhiêu? Nửa chu vi là $30 \div 2 = 15$ cm, đó là chiều dài + chiều rộng. Vậy chiều rộng là $15 - 9 = 6$ cm. Thử lại: $2 \times (9 + 6) = 30$ cm.
:::

::: example ex:perim-missing-square (Tìm cạnh hình vuông)
Một hình vuông có chu vi 36 cm. Bốn cạnh của nó bằng nhau, nên mỗi cạnh dài $36 \div 4 = 9$ cm. Tương tự, một tam giác đều có chu vi 27 cm thì có cạnh $27 \div 3 = 9$ cm.
:::

::: pitfall pit:perim-half-first (Chia đôi trước)
Kim tìm chiều rộng của một hình chữ nhật có chu vi 30 cm và chiều dài 9 cm. Bạn ấy viết $30 - 9 = 21$ cm. Nhưng 30 cm là cả vòng quanh hình chữ nhật, trong đó có hai chiều dài chứ không phải một. Hãy trừ cả hai chiều dài, $30 - 9 - 9 = 12$ cm, và đó là hai chiều rộng, nên chiều rộng là 6 cm. Hoặc chia đôi trước, như trong @ex:perim-missing-width.
:::

## Hai mươi xăng-ti-mét hàng rào

Ben có một sợi dây dài 20 cm. Bạn ấy đặt nó trên giấy kẻ ô vuông thành một hình chữ nhật, dọc theo các đường kẻ, với các cạnh là số xăng-ti-mét nguyên. Bạn ấy có thể làm được những hình chữ nhật nào? Theo @prop:perim-half, chiều dài và chiều rộng cộng lại được $20 \div 2 = 10$ cm. Vậy các cạnh là hai số tự nhiên có tổng bằng 10. @fig:perim-same-twenty cho thấy tất cả các hình đó.

::: figure fig:perim-same-twenty {fig=s7-perim-same-twenty width=0.62}
Năm hình chữ nhật có cạnh nguyên và chu vi 20 cm, trên giấy kẻ ô vuông: 9 nhân 1, 8 nhân 2, 7 nhân 3, 6 nhân 4 và 5 nhân 5. Số trong mỗi hình chữ nhật là số ô vuông của nó.
:::

Chu vi của cả năm hình đều như nhau, 20 cm. Nhưng hãy đếm các ô vuông bên trong mỗi hình, như bạn đã làm ở S3, Chương 9: 9, 16, 21, 24 và 25.

Hình chữ nhật dài và hẹp chỉ chứa 9 ô vuông. Hình vuông chứa 25 ô vuông, gần gấp ba lần. Vậy cùng một hàng rào có thể bao những phần mặt đất rộng hẹp khác nhau. Số ô vuông bên trong là [[area|diện tích]] của hình, và ở Chương 6 bạn sẽ tìm nó bằng một phép nhân. Ở đó bạn cũng thấy vì sao hình vuông chứa được nhiều nhất.

## Mười hai ô vuông, hàng rào khác nhau

Bây giờ hãy lật ngược lại. Kim có 12 ô vuông bằng giấy cạnh 1 cm. Bạn ấy xếp chúng thành một hình chữ nhật theo ba cách. Hãy nhìn @fig:perim-same-area.

::: figure fig:perim-same-area {fig=s7-perim-same-area width=0.8}
Ba hình chữ nhật, mỗi hình được xếp từ cùng 12 ô vuông cạnh 1 cm. Chu vi của chúng là 26 cm với hình 12 nhân 1, 16 cm với hình 6 nhân 2 và 14 cm với hình 4 nhân 3.
:::

::: example ex:perim-twelve-squares (Cùng các ô vuông)
Mỗi hình chữ nhật có 12 ô vuông bên trong. Chu vi là $2 \times (12 + 1) = 26$ cm, $2 \times (6 + 2) = 16$ cm và $2 \times (4 + 3) = 14$ cm. Hình chữ nhật dài và hẹp cần gần gấp đôi hàng rào so với hình chữ nhật 4 nhân 3.
:::

Vậy chu vi và diện tích là hai đại lượng khác nhau, và biết đại lượng này không cho bạn biết đại lượng kia.

::: pitfall pit:perim-not-area (Hàng rào dài hơn, mặt đất rộng hơn?)
Ben được chọn một trong hai khu vườn. Khu thứ nhất có hàng rào 26 m và khu thứ hai có hàng rào 14 m. Bạn ấy nói: “Khu thứ nhất lớn hơn, vì hàng rào của nó dài hơn.” Nhưng hãy nhìn @fig:perim-same-area, thay xăng-ti-mét bằng mét: cả hai khu vườn đều có thể chứa cùng 12 ô vuông cạnh 1 m. Hãy so các ô vuông bên trong, chứ đừng so hàng rào. Hai nghìn năm trước người ta đã mắc lỗi này, như phần ghi chú cuối chương kể lại.
:::

## Trò chơi: Mười hai que diêm

Trò chơi cho hai người. Bạn cần 12 que diêm hoặc 12 dải giấy, tất cả dài bằng nhau, và một tờ giấy kẻ ô vuông có cạnh ô dài bằng một que. @fig:perim-game cho thấy bốn hàng rào mà bạn có thể làm.

::: figure fig:perim-game {fig=s7-perim-game width=0.8}
Bốn hình, mỗi hình có một hàng rào 12 que dọc theo các đường kẻ của giấy kẻ ô vuông. (a) Một hình vuông 3 nhân 3, với 9 ô vuông bên trong. (b) Một hình chữ nhật 4 nhân 2, với 8 ô vuông. (c) Một hình vuông 3 nhân 3 bỏ đi một ô ở góc, với 8 ô vuông. (d) Một hình chữ thập, với 5 ô vuông.
:::

1. Người chơi thứ nhất đặt cả 12 que lên các đường kẻ của tờ giấy, thành một hàng rào khép kín không có que nào bên trong. Hàng rào không được tự cắt nhau.
2. Người chơi đếm các ô vuông bên trong hàng rào. Số đó là điểm của lượt chơi.
3. Bây giờ người chơi thứ hai làm một hàng rào bằng cả 12 que. Hàng rào phải có một hình chưa ai làm trước đó.
4. Mỗi người chơi 3 lượt. Cộng điểm của bạn. Người có tổng điểm lớn hơn thắng.

Lần nào chu vi cũng là 12, vì mọi hàng rào đều dùng cả 12 que. Nhưng điểm của bốn hàng rào trong hình đi từ 5 tới 9. Có hình nào cho nhiều hơn 9 không? Muốn trò chơi khó hơn, hãy dùng 16 hoặc 18 que.

::: check chk:perim-same
1. Một hình chữ nhật có chu vi 24 cm và chiều rộng 5 cm. Nó dài bao nhiêu?
2. Một hình vuông có chu vi 6 m. Mỗi cạnh dài bao nhiêu?
3. Liệt kê tất cả các hình chữ nhật có cạnh nguyên và chu vi 16 cm. Hình nào có nhiều ô vuông bên trong nhất?
4. Hai hình chữ nhật mỗi hình có 18 ô vuông bên trong: 9 nhân 2 và 6 nhân 3. Hình nào có chu vi ngắn hơn?
:::
