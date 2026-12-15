---
title: Hệ phương trình từ các câu chuyện
source: content/S14-linear-functions/06-two-conditions/04-tcs-stories.md
source_hash: "c95f2fde"
translator: agent
reviewed_by: ""
---

Một trang trại nuôi gà và thỏ. Tất cả có 12 cái đầu và 34 cái chân. Có bao nhiêu con mỗi loại? Mỗi con gà có một đầu và hai chân, mỗi con thỏ có một đầu và bốn chân. Hai dữ kiện về hai ẩn cho ta một hệ. Trong mục này, ta chuyển các câu chuyện thành hệ phương trình, làm cho các phương trình gọn hơn trước khi giải, và thử lại đáp số trong câu chuyện.

## Phương trình gọn hơn

Số chân cho phương trình $2x + 4y = 34$. Mọi số trong đó đều chẵn, nên ta muốn chia nó cho 2. Mệnh đề sau nói rằng việc này không làm thay đổi các nghiệm.

::: proposition prop:tcs-multiply (Nhân một phương trình với một số)
Cho $k$ là một số với $k \neq 0$. Nhân cả hai vế của một phương trình trong hệ với $k$. Hệ mới có cùng các nghiệm với hệ cũ.
:::

::: proof
Gọi phương trình đó là $px + qy = r$, khi đó phương trình mới là $kpx + kqy = kr$. Phương trình kia không đổi. Giả sử một cặp $(x, y)$ làm cho $px + qy = r$ đúng. Khi đó $k(px + qy) = kr$, tức là $kpx + kqy = kr$. Ngược lại, giả sử $kpx + kqy = kr$. Chia cả hai vế cho $k$, điều này làm được vì $k \neq 0$. Ta được $px + qy = r$. Vậy một cặp là nghiệm của phương trình này khi và chỉ khi nó là nghiệm của phương trình kia, và hai hệ có cùng các nghiệm.
:::

Mệnh đề này chính là quy tắc về các phương trình tương đương của S11, dùng trong một hệ. Đồ thị của nó cũng cho thấy điều đó: hai phương trình $px + qy = r$ và $kpx + kqy = kr$ có cùng một đường thẳng. Với $k = 0$ quy tắc không còn đúng, vì phương trình nào cũng trở thành $0 = 0$.

## Từ câu chuyện đến hệ phương trình

Để giải một câu chuyện với hai ẩn, hãy làm theo bốn bước.

1. Đặt tên cho hai ẩn, kèm theo đơn vị của chúng.
2. Viết một phương trình cho mỗi dữ kiện của câu chuyện.
3. Làm cho các phương trình gọn hơn, rồi giải hệ bằng bảng, bằng đồ thị hoặc bằng @prop:tcs-steps.
4. Thử lại đáp số trong câu chuyện, không chỉ trong các phương trình.

::: example ex:tcs-chickens (Gà và thỏ)
Một trang trại nuôi gà và thỏ, tất cả có 12 cái đầu và 34 cái chân. Tìm số con mỗi loại.

Bước 1. Gọi $x$ là số con gà và $y$ là số con thỏ.

Bước 2. Số đầu cho $x + y = 12$. Số chân cho $2x + 4y = 34$.

Bước 3. Chia phương trình thứ hai cho 2, như @prop:tcs-multiply cho phép: $x + 2y = 17$. Sau đó dùng @prop:tcs-steps với $a = 1$, $b = 2$, $c = 17$ và $s = 12$: $x = \frac{17 - 2 \times 12}{1 - 2} = \frac{-7}{-1} = 7$, và $y = 12 - 7 = 5$. @fig:tcs-chickens cho thấy hai đường thẳng và giao điểm của chúng.

Bước 4. Thử lại trong câu chuyện: 7 con gà và 5 con thỏ có $7 + 5 = 12$ cái đầu và $7 \times 2 + 5 \times 4 = 14 + 20 = 34$ cái chân. Trang trại có 7 con gà và 5 con thỏ.
:::

::: figure fig:tcs-chickens {fig=s14-tcs-chickens width=0.55}
Số đầu cho đường thẳng $x + y = 12$, và số chân cho đường thẳng $x + 2y = 17$. Chúng cắt nhau tại $(7, 5)$: 7 con gà và 5 con thỏ.
:::

Bước 4 đòi hỏi nhiều hơn các phương trình. Trong một câu chuyện, các ẩn thường phải là số tự nhiên, hoặc không được âm. Một hệ có thể có một nghiệm mà câu chuyện không cho phép.

::: example ex:tcs-impossible (Một phản ví dụ: câu chuyện không có đáp số)
Một trang trại nuôi gà và thỏ, có 10 cái đầu và 25 cái chân. Hệ là $x + y = 10$, $2x + 4y = 25$. Theo @prop:tcs-steps, $x = \frac{25 - 40}{2 - 4} = \tfrac{15}{2}$ và $y = \tfrac{5}{2}$. Hệ có nghiệm, nhưng câu chuyện thì không có đáp số: không có nửa con gà. Mỗi con vật có một số chân chẵn, nên không thể có 25 cái chân.
:::

Một câu chuyện cần hai dữ kiện khác nhau. Giả sử một hình chữ nhật có chu vi 30 m, và nửa chu vi của nó là 15 m. Với chiều rộng $x$ m và chiều dài $y$ m, các dữ kiện cho $2x + 2y = 30$ và $x + y = 15$. Theo @prop:tcs-multiply, hai phương trình này có cùng các nghiệm, nên dữ kiện thứ hai không nói thêm điều gì mới. Hệ có vô số nghiệm, và câu chuyện không xác định được hình chữ nhật.

::: pitfall pit:tcs-units (Hai đơn vị trong một câu chuyện)
Một chuyến đi dài 35 km mất 2 giờ: $x$ giờ đi bộ với vận tốc 5 km một giờ, và $y$ giờ đi xe buýt với vận tốc 30 km một giờ. Bao viết $x + y = 120$ cho thời gian tính bằng phút và $5x + 30y = 35$ tính bằng giờ. Hai phương trình của bạn ấy dùng hai đơn vị khác nhau cho cùng các ẩn, nên hệ bị sai. Tính bằng giờ, $x + y = 2$, và @prop:tcs-steps cho $x = \frac{35 - 60}{5 - 30} = 1$ và $y = 1$. Hãy chọn một đơn vị cho mỗi ẩn, và giữ nguyên nó trong mọi phương trình.
:::

::: check chk:tcs-stories
1. Hai số có tổng là 25, và một số gấp 4 lần số kia. Viết một hệ và tìm hai số đó.
2. Một trang trại nuôi gà và bò, có 5 cái đầu và 16 cái chân. Có bao nhiêu con mỗi loại?
3. Làm cho phương trình $3x + 6y = 21$ gọn hơn bằng @prop:tcs-multiply. Cặp $(1, 3)$ có là nghiệm của cả hai dạng không?
4. Một cửa hàng bán bút giá 3 một cây và vở giá 5 một quyển. Hoa mua 8 món đồ hết 30. Bạn ấy mua bao nhiêu cây bút và bao nhiêu quyển vở?
:::
