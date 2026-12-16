---
title: "Lập danh sách"
source: content/S21-counting-and-probability/01-multiplication-principle/01-mpr-lists.md
source_hash: "0f0bbd27"
translator: agent
reviewed_by: ""
---

Trước khi đếm bằng một quy tắc, ta đếm bằng một danh sách. Danh sách cho thấy ta đếm cái gì, và cho phép ta thử một quy tắc trên một trường hợp nhỏ. Nhưng danh sách chỉ có ích nếu nó đầy đủ và không có phần tử lặp. Một danh sách theo thứ tự cố định đảm bảo cả hai điều đó.

## Danh sách có thứ tự

Mai có ba tấm thẻ ghi các chữ số 1, 2 và 3. Bạn ấy đặt hai tấm thẻ cạnh nhau để tạo một số có hai chữ số. Mai có thể tạo được những số nào?

Một danh sách theo thứ tự lộn xộn, chẳng hạn 21, 13, 32, 12, 31, rất khó kiểm tra. Có thiếu số nào không? Có số nào được viết hai lần không? Thay vào đó, hãy sắp danh sách theo thứ tự. Trước hết lấy các số bắt đầu bằng 1, rồi các số bắt đầu bằng 2, rồi các số bắt đầu bằng 3:
$$ 12, \ 13, \qquad 21, \ 23, \qquad 31, \ 32. $$
Mỗi nhóm có 2 số, vì sau tấm thẻ thứ nhất còn lại hai tấm thẻ. Bây giờ ta thấy danh sách đầu thiếu số 23, và có 6 số.

Thứ tự này là thứ tự của từ điển. Ta so sánh các ký hiệu đầu tiên trước, và chỉ khi chúng bằng nhau ta mới so sánh các ký hiệu thứ hai. Một danh sách theo thứ tự từ điển cho thấy cấu trúc của nó: ở đây nó có 3 nhóm, mỗi nhóm 2 số.

::: example ex:mpr-outfits (Áo và quần)
Leo có 4 cái áo: trắng, xanh dương, xanh lá và đỏ, và 3 cái quần: đen, xám và nâu. Một bộ trang phục gồm một cái áo và một cái quần. Một bảng liệt kê các bộ trang phục, với một hàng cho mỗi cái áo và một cột cho mỗi cái quần:

| | đen | xám | nâu |
| --- | --- | --- | --- |
| trắng | trắng, đen | trắng, xám | trắng, nâu |
| xanh dương | xanh dương, đen | xanh dương, xám | xanh dương, nâu |
| xanh lá | xanh lá, đen | xanh lá, xám | xanh lá, nâu |
| đỏ | đỏ, đen | đỏ, xám | đỏ, nâu |

Mỗi bộ trang phục nằm trong đúng một ô, và mỗi ô là một bộ trang phục. Bảng có 4 hàng, mỗi hàng 3 ô, nên có 12 bộ trang phục.
:::

## Sơ đồ cây

Một bảng chỉ có chỗ cho hai lựa chọn. Với ba lựa chọn trở lên, ta vẽ một sơ đồ cây, như ở S13. Mỗi tầng của cây là một lựa chọn, và mỗi đường đi từ gốc đến một lá là một kết quả. Các bữa ăn ở @fig:mpr-opening là một cây có ba tầng.

Sơ đồ cây vẫn dùng được khi các lựa chọn sau phụ thuộc vào các lựa chọn trước. Với các số của Mai, tấm thẻ thứ hai phụ thuộc vào tấm thẻ thứ nhất. Sau 1, các nhánh là 2 và 3; sau 2, các nhánh là 1 và 3; sau 3, các nhánh là 1 và 2. Tên của các nhánh thay đổi, nhưng số nhánh luôn là 2.

::: example ex:mpr-games (Một trận đấu ba ván)
Anna và Ben chơi cho đến khi một người thắng hai ván. Không ván nào hòa. Trận đấu có thể có những kết quả nào?

Viết A khi Anna thắng một ván và B khi Ben thắng ván đó. Sau AA hoặc BB, trận đấu kết thúc. Sau AB hoặc BA, có ván thứ ba. Sơ đồ cây cho danh sách
$$ \text{AA}, \ \text{ABA}, \ \text{ABB}, \ \text{BAA}, \ \text{BAB}, \ \text{BB}. $$
Có 6 kết quả. Ở đây cây không có cùng số nhánh ở mọi chỗ, nên số đếm không phải là một tích đơn giản. Lập danh sách là cách an toàn.
:::

::: pitfall pit:mpr-random-list (Một danh sách không có thứ tự)
Tom liệt kê các số có hai chữ số khác nhau lấy từ 1, 2, 3 và 4: “12, 21, 34, 43, 13, 31, 24, 42, 14, 41.” Bạn ấy tìm được 10 số. Bạn ấy quên 23 và 32. Theo thứ tự từ điển, danh sách có 4 nhóm, mỗi nhóm ứng với một chữ số đầu, và mỗi nhóm có 3 số. Vậy có 12 số, và rất dễ thấy một nhóm bị thiếu phần tử.
:::

::: check chk:mpr-lists
1. Liệt kê theo thứ tự từ điển mọi số có hai chữ số khác nhau lấy từ 5, 6, 7 và 8. Có bao nhiêu số?
2. Tung một đồng xu ba lần. Liệt kê các kết quả, chẳng hạn HTH, theo thứ tự từ điển với H đứng trước T.
3. Trong @ex:mpr-games, giả sử trận đấu kết thúc khi một người thắng ba ván. Có bao nhiêu kết quả kết thúc sau đúng ba ván?
:::
