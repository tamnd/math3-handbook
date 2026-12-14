---
title: Các cặp số tạo thành 10
source: content/S1-numbers-to-100/04-make-ten/03-pairs-that-make-ten.md
source_hash: "bb4d1241"
translator: agent
reviewed_by: ""
---

Mười là một số đặc biệt. Ta có mười ngón tay, và khung mười ô có mười ô. Ở phần sau của cuốn sách, ta xếp đồ vật thành từng nhóm mười để đếm cho nhanh. Vì vậy, biết mọi cách tách mười thành hai phần là rất có ích. Hai số gộp lại được mười là một **cặp số tạo thành 10**.

Hãy nhìn các tháp ở @fig:ten-towers. Mỗi tháp có 10 khối. Các khối màu sẫm là một phần, và các khối màu nhạt là phần kia. Đi từ trái sang phải, mỗi tháp bớt một khối màu sẫm và thêm một khối màu nhạt so với tháp trước.

::: figure fig:ten-towers {fig=s1-ten-towers width=0.75}
Mười một tháp, mỗi tháp 10 khối. Số ở dưới tháp cho biết số khối màu sẫm, còn số ở trên tháp cho biết số khối màu nhạt.
:::

::: proposition prop:ten-pairs (Các cặp số tạo thành 10)
Các cặp số tạo thành 10 là 10 và 0, 9 và 1, 8 và 2, 7 và 3, 6 và 4, 5 và 5, và các cặp đó theo thứ tự ngược lại. Không có cách nào khác để tạo thành mười bằng hai số.
:::

::: proof (Vì sao lại như vậy)
Ở @fig:ten-towers, phần màu sẫm lần lượt nhận mỗi số từ 10 xuống 0, mỗi số một lần. Với mỗi số khối màu sẫm, các khối màu nhạt là phần còn lại của tháp, nên phần kia chỉ có một số. Các tháp từ tháp 5 và 5 sang bên phải cho thấy cùng những cặp như các tháp bên trái, theo thứ tự ngược lại.
:::

Khung mười ô cho thấy rõ các cặp số tạo thành 10. Đặt một số đồ đếm màu sẫm vào khung mười ô. Số ô trống là số đi cặp với nó. @fig:ten-frame-pairs vẽ năm trong số các cặp số tạo thành 10, với đồ đếm màu trắng ở các ô trống.

::: figure fig:ten-frame-pairs {fig=s1-ten-frame-pairs width=0.98}
Năm khung mười ô. Trong mỗi khung, số đồ đếm màu sẫm và số đồ đếm màu trắng là một cặp số tạo thành 10.
:::

::: example ex:partner-of-seven (Số đi cặp với 7)
Số nào với 7 được mười? Đặt 7 đồ đếm vào khung mười ô: một hàng trên đầy và thêm 2. Còn ba ô trống. Vậy 7 và 3 được 10.
:::

## Trò chơi: Lật thẻ tìm cặp 10

Trò chơi cho hai người chơi. Hãy làm mười một tấm thẻ ghi các số từ 0 đến 10, và thêm một thẻ số 5 nữa, để thẻ nào cũng có thẻ đi cặp. Vẽ thêm chấm tròn lên mỗi thẻ.

1. Trộn các thẻ và úp chúng xuống thành hàng, như ở @fig:memory-cards.
2. Lật hai thẻ lên. Nếu hai số được mười, bạn giữ hai thẻ đó, và chơi tiếp.
3. Nếu hai số không được mười, úp hai thẻ xuống lại. Đến lượt người kia chơi.
4. Khi hết thẻ, ai có nhiều thẻ hơn thì thắng.

::: figure fig:memory-cards {fig=s1-memory-cards width=0.65}
Một lượt chơi Lật thẻ tìm cặp 10. Người chơi lật được 3 và 7. Hai số đó có được mười không?
:::

::: check chk:pairs-that-make-ten
1. Số nào với 6 được mười?
2. Số nào với 1 được mười?
3. 4 và 5 có phải là một cặp số tạo thành 10 không?
:::
