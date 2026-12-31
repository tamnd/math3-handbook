---
title: Bài tập
source: content/S22-statistics/03-standard-deviation/exercises.md
source_hash: "0dc9a2ce"
translator: agent
reviewed_by: ""
---

::: exercise exr:sdv-rms-list {level=1}
Tìm căn bậc hai của trung bình bình phương của các số $-2$, 2, $-2$, 2 và của các số 0, 0, 0, 4. Dãy nào có căn bậc hai của trung bình bình phương lớn hơn, và dãy nào có trung bình của các giá trị tuyệt đối lớn hơn?
:::

::: exercise exr:sdv-small {level=1}
Tìm trung bình và độ lệch chuẩn của mỗi dãy.

(a) 5, 5, 5, 5. (b) 4, 6, 8, 10, 12. (c) 0, 10.
:::

::: exercise exr:sdv-guess {level=1}
Học sinh của một trường tiểu học từ 6 đến 11 tuổi. Con số nào có khả năng nhất là độ lệch chuẩn của tuổi các em: 0.2 năm, 2 năm hay 20 năm? Giải thích mà không cần tính toán.
:::

::: exercise exr:sdv-bonus {level=1}
Một bài kiểm tra có điểm trung bình 58 và độ lệch chuẩn 11. Cho biết trung bình và độ lệch chuẩn mới trong mỗi trường hợp.

(a) Mỗi điểm được cộng thêm 7 điểm. (b) Mỗi điểm được nhân với 1.5. (c) Mỗi điểm $x$ trở thành $100 - x$.
:::

::: exercise exr:sdv-cheb-read {level=1}
Theo bất đẳng thức Chebyshev, nhiều nhất bao nhiêu phần trăm của một dãy bất kỳ nằm cách trung bình từ 3 độ lệch chuẩn trở lên? Ít nhất bao nhiêu phần trăm nằm trong phạm vi 1.5 độ lệch chuẩn?
:::

::: exercise exr:sdv-buttons {level=1}
Tìm $\sigma$ và $s$ cho dãy 2, 4, 6. Phím nào trên máy tính cầm tay cho số lớn hơn?
:::

::: exercise exr:sdv-table {level=2}
Một cuộc khảo sát 20 gia đình cho số con: 5 gia đình không có con, 8 gia đình có một con, 5 gia đình có hai con và 2 gia đình có ba con. Dùng công thức rút gọn để tìm trung bình và độ lệch chuẩn của số con mỗi gia đình.
:::

::: exercise exr:sdv-add-mean {level=2}
Một dãy 9 giá trị có trung bình 30 và độ lệch chuẩn 4. Ta thêm một giá trị thứ mười, bằng 30. Tìm trung bình mới và độ lệch chuẩn mới.
:::

::: exercise exr:sdv-cheb-count {level=2}
Một dãy 200 giá trị có trung bình 50 và độ lệch chuẩn 10.

(a) Nhiều nhất bao nhiêu giá trị nằm ngoài khoảng từ 30 đến 70, với hai đầu mút được tính là nằm ngoài?

(b) Nhiều nhất bao nhiêu giá trị nằm cách trung bình từ 15 trở lên?
:::

::: exercise exr:sdv-q-min {level=2}
Với dãy 3, 5, 10, hãy tính trực tiếp $\frac13 \sum (x_i - c)^2$ với $c = 0$, 5 và 6. Sau đó kiểm tra ba đáp số bằng @prop:sdv-min.
:::

::: exercise exr:sdv-sample-est {level=2}
Một mẫu 5 quả táo có khối lượng 152, 160, 147, 171 và 155 g. Tìm trung bình mẫu và $s$. Sau đó tìm $\sigma$, và cho biết con số nào ước lượng độ lệch chuẩn của khối lượng tất cả các quả táo trong vụ thu hoạch.
:::

::: exercise exr:sdv-ozone-k {level=2}
Các số đo ozone có trung bình 42.13 ppb và độ lệch chuẩn 32.85 ppb. Số đo cao nhất là 168 ppb. Nó nằm trên trung bình bao nhiêu độ lệch chuẩn? Bất đẳng thức Chebyshev nói gì về số các số đo nằm cách trung bình ít nhất xa như vậy, trong 116 số đo?
:::

::: exercise exr:sdv-two-groups {level=3}
Hai lớp, mỗi lớp 10 học sinh, có điểm trung bình 60 và 70, và cả hai đều có độ lệch chuẩn 5. Tìm trung bình và độ lệch chuẩn của cả 20 điểm.
:::

::: exercise exr:sdv-range {level=3}
Cho một dãy có giá trị nhỏ nhất $a$ và giá trị lớn nhất $b$. Chứng minh rằng $\sigma \leq \frac{b - a}{2}$. Cho một dãy mà tại đó đẳng thức xảy ra.
:::

::: exercise exr:sdv-sharp {level=3}
Cho $k \geq 1$ là một số sao cho $2k^2$ là số tự nhiên. Tìm một dãy mà phần các giá trị cách trung bình ít nhất $k$ độ lệch chuẩn đúng bằng $\frac{1}{k^2}$.
:::

::: exercise exr:sdv-largest {level=3}
Chứng minh rằng trong mỗi dãy có một giá trị nằm cách trung bình ít nhất một độ lệch chuẩn, tức là $|x_i - \bar{x}| \geq \sigma$ với một $i$ nào đó.
:::

::: exercise exr:sdv-bienayme {level=4 source=bienayme1853}
Bienaymé phát biểu bất đẳng thức với một khoảng cách $t$ thay cho $k\sigma$.

(a) Chứng minh rằng nhiều nhất là phần $\frac{\sigma^2}{t^2}$ của một dãy nằm cách trung bình từ khoảng cách $t > 0$ trở lên.

(b) 299 thời gian chờ của mạch nước phun có phương sai 192.3. Phần (a) cho gì về các thời gian chờ khác trung bình 72.3 từ 30 phút trở lên? Các thời gian chờ chạy từ 43 đến 108 phút; thực tế có bao nhiêu thời gian chờ như vậy?

(c) Giải thích vì sao cận trong (a) yếu đối với dữ liệu này.
:::

## Cùng trao đổi

1. Giải thích cho một người bạn vì sao độ lệch chuẩn bình phương các độ lệch, và vì sao sau đó nó lại lấy căn bậc hai. Dùng dãy 1, 2, 4, 7, 11 và @fig:sdv-squares.
2. Tìm hai phím độ lệch chuẩn trên máy tính cầm tay của bạn hoặc trong một bảng tính. Thử chúng trên dãy 1, 2, 3, và giải thích cho cả lớp phím nào cho 0.816 và vì sao.
3. Một dự án nhỏ với dữ liệu thật. Lấy nhiệt độ cao nhất hằng ngày của một tháng, tính bằng độ C, cho hai thành phố từ một cơ quan khí tượng quốc gia. Tính trung bình và độ lệch chuẩn cho mỗi thành phố. Cho biết thành phố nào có thời tiết ổn định hơn, và kiểm tra xem bao nhiêu phần trăm số ngày nằm trong phạm vi một và hai độ lệch chuẩn quanh trung bình.
