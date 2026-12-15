---
title: "Đường thẳng qua hai điểm"
source: content/S14-linear-functions/04-two-points/index.md
source_hash: "88c790f0"
translator: agent
reviewed_by: ""
---

Một hãng taxi thu một khoản cố định cho mỗi cuốc xe và cùng một khoản cho mỗi ki-lô-mét. Lan trả 14 cho một cuốc xe 3 km. Tuần sau, cô ấy trả 22 cho một cuốc xe 7 km. Cô ấy muốn biết quy tắc tính giá, để tính trước một cuốc xe 12 km. @fig:tpt-opening biểu diễn hai cuốc xe của cô ấy bằng hai điểm. Quy tắc tính giá là một hàm số bậc nhất, nên đồ thị của nó là một đường thẳng, và đường thẳng này đi qua cả hai điểm.

::: figure fig:tpt-opening {fig=s14-tpt-opening width=0.6}
Hai cuốc taxi: 3 km giá 14 và 7 km giá 22. Đường thẳng qua hai điểm là đồ thị của quy tắc tính giá. Từ cuốc xe này sang cuốc xe kia, quãng đường tăng 4 km và giá tăng 8, nên mỗi ki-lô-mét giá 2.
:::

Hai điểm là đủ. Từ cuốc xe thứ nhất sang cuốc xe thứ hai, quãng đường tăng 4 km và giá tăng 8. Vậy mỗi ki-lô-mét giá $8 \div 4 = 2$, và đây là hệ số góc. Một cuốc xe 3 km giá 14, và 3 km giá $3 \times 2 = 6$, nên khoản cố định là $14 - 6 = 8$. Quy tắc là $y = 2x + 8$, và một cuốc xe 12 km giá $2 \times 12 + 8 = 32$.

Ở Chương 3, ta viết phương trình của một đường thẳng khi biết hệ số góc của nó và điểm mà nó cắt trục thẳng đứng. Trong thực tế, ta hiếm khi biết điểm đó. Ta biết hai điểm, như Lan, hoặc một điểm và hệ số góc. Chương này tìm phương trình của đường thẳng trong mỗi trường hợp, và chứng minh rằng phương trình luôn như nhau, dù ta dùng những điểm nào của đường thẳng. Sau đó chương dùng đường thẳng qua hai điểm để ước lượng các giá trị nằm giữa chúng.

::: note {for=teachers}
Chương này chứng minh dạng điểm và hệ số góc $y - y_1 = m(x - x_1)$ của đường thẳng qua một điểm với một hệ số góc cho trước. Sau đó chương chứng minh rằng qua hai điểm có hoành độ khác nhau có đúng một đường thẳng không thẳng đứng, và cho biết hệ số góc và tung độ gốc của nó. Phép chứng minh tính duy nhất hoàn toàn là đại số: ta trừ hai phương trình cho nhau. Mục thứ ba chuyển hai dữ kiện của một câu chuyện thành một quy tắc bậc nhất. Mục cuối học nội suy tuyến tính, tức là ước lượng một giá trị nằm giữa hai giá trị đã biết, và cảnh báo về một ước lượng ở xa bên ngoài dữ liệu. Các lỗi hay gặp là mất dấu trong $y - (-3)$, tính hệ số góc với độ dời dọc và độ dời ngang lấy theo hai thứ tự khác nhau, và một công thức cho đường thẳng đứng mà lại chia cho 0. Người học cũng tin vào một ước lượng ở xa bên ngoài dữ liệu.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- viết phương trình của đường thẳng qua một điểm với một hệ số góc cho trước, ở dạng điểm và hệ số góc và ở dạng hệ số góc và tung độ gốc;
- viết phương trình của đường thẳng qua hai điểm cho trước;
- nhận ra khi nào hai điểm cho một đường thẳng đứng, và viết phương trình của nó;
- giải thích vì sao phương trình không phụ thuộc vào hai điểm của đường thẳng mà bạn dùng;
- chuyển hai dữ kiện của một câu chuyện thành một quy tắc bậc nhất, và nói ý nghĩa của hệ số góc và tung độ gốc;
- ước lượng một giá trị nằm giữa hai giá trị đã biết bằng nội suy tuyến tính;
- giải thích vì sao một ước lượng ở xa bên ngoài dữ liệu có thể sai.

## Trước khi bắt đầu

Từ Chương 2, bạn cần [[slope-of-line|hệ số góc]] giữa hai điểm. Bạn cũng cần phép thử của Chương 2 cho một điểm nằm trên một đường thẳng. Một điểm nằm trên đường thẳng qua $A$ với hệ số góc $m$ khi và chỉ khi hệ số góc từ $A$ đến điểm đó bằng $m$. Từ Chương 3, bạn cần [[slope-intercept-form|dạng hệ số góc và tung độ gốc]] $y = mx + b$, [[y-intercept|tung độ gốc]], và các phương trình $x = k$ của các đường thẳng đứng. Bạn cần giải các [[linear-equation|phương trình bậc nhất]] một ẩn, như ở S11, Chương 6 và 7, và tính toán với số âm và phân số, như ở S10.
