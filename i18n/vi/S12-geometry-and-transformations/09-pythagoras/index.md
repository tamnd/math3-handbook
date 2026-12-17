---
title: Định lý Pythagore
source: content/S12-geometry-and-transformations/09-pythagoras/index.md
source_hash: "504c3ddc"
translator: agent
reviewed_by: ""
---

Một công viên có dạng hình chữ nhật, dài 40 m và rộng 30 m. Một lối đi chạy dọc theo hai cạnh của nó, từ cổng $A$ đến cổng $C$, như trong @fig:pyth-opening. Quãng đường theo lối đi là $40 + 30 = 70$ m. Thay vào đó, nhiều người đi thẳng qua bãi cỏ. Quãng đường đi tắt dài bao nhiêu? Nó là 50 m, 60 m, hay một độ dài khác?

::: figure fig:pyth-opening {fig=s12-pyth-opening width=0.55}
Một công viên 40 m nhân 30 m. Lối đi chạy dọc cạnh dưới rồi đi lên theo cạnh phải, tổng cộng 70 m. Đường nét đứt đi qua bãi cỏ từ $A$ đến $C$ có độ dài chưa biết.
:::

Bạn có thể vẽ công viên theo tỉ lệ và đo đường chéo. Hình vẽ cho khoảng 50 m, nhưng hình vẽ không thể cho biết độ dài có đúng bằng 50 m hay không. Trong chương này, bạn chứng minh một quy tắc cho độ dài chính xác từ hai cạnh. Quy tắc đó là định lý Pythagore, một trong những định lý cổ nhất của hình học. Nó nối các bình phương của Chương 7 với các tam giác vuông của S7.

::: note {for=teachers}
Chương này chứng minh định lý Pythagore bằng bốn bản sao của một tam giác vuông đặt trong một hình vuông, một chứng minh mà học sinh có thể cắt ra từ giấy. Sau đó chương kiểm tra rằng hình ở giữa là một hình vuông, bằng tổng các góc của một tam giác; nhiều sách bỏ qua bước này. Định lý đảo được chứng minh bằng trường hợp cạnh cạnh cạnh, và cách nhận biết góc nhọn và góc tù dùng định lý hai lần. Có hai lỗi thường gặp: học sinh dùng quy tắc trong một tam giác không có góc vuông, và viết $\sqrt{a^2 + b^2}$ thành $a + b$. Mỗi lỗi có một khung cảnh báo. Kodaira [@kodaira1992b] đặt định lý ở lớp 9 của chương trình Nhật Bản.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- gọi tên các cạnh góc vuông và cạnh huyền của một tam giác vuông, cả khi tam giác bị xoay;
- tìm diện tích của một hình vuông nằm nghiêng trên giấy kẻ ô vuông;
- phát biểu và chứng minh định lý Pythagore, và giải thích từng bước của chứng minh;
- tìm cạnh thứ ba của một tam giác vuông từ hai cạnh kia, và viết đáp số chính xác bằng một căn;
- dựa vào ba cạnh của một tam giác, quyết định tam giác đó có một góc vuông, một góc tù hay chỉ có các góc nhọn;
- tạo ra các bộ ba Pythagore, và vẽ $\sqrt{n}$ thành một độ dài với mỗi số tự nhiên $n$.

## Những gì bạn cần

Bạn cần [[right-triangle|tam giác vuông]] và [[area|diện tích]] của hình chữ nhật và tam giác từ S7. Một tam giác vuông có các cạnh góc vuông $a$ và $b$ là một nửa của hình chữ nhật $a$ nhân $b$, nên diện tích của nó là $\frac{1}{2}ab$. Bạn cần [[square-number|số chính phương]] và [[square-root|căn bậc hai]] từ Chương 7 (@sec:sqr-roots). Theo @thm:sqr-one-root, hai độ dài có cùng bình phương thì bằng nhau. Chương 8 đã chỉ ra rằng một số căn, như $\sqrt{2}$, không phải là phân số (@thm:irr-root-two). Từ Chương 2, bạn cần [[angle-sum-of-triangle|tổng các góc của một tam giác]], $180^\circ$ (@thm:asum-triangle-sum). Từ Chương 5, bạn cần trường hợp cạnh cạnh cạnh (@thm:cng-sss): hai tam giác có ba cạnh tương ứng bằng nhau thì bằng nhau.
