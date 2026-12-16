---
title: Bảng lôgarit và thước trượt
source: content/S18-exponentials-and-logarithms/08-laws-of-logarithms/05-logl-tables.md
source_hash: "3c6a45ea"
translator: agent
reviewed_by: ""
---

Trong 350 năm, các quy tắc lôgarit là một công cụ cho công việc hằng ngày. Người đi biển, nhà thiên văn, kỹ sư và chủ ngân hàng nhân những số lớn bằng một cuốn sách bảng hoặc bằng một cái thước. Mục này cho thấy họ đã làm điều đó như thế nào.

## Nhân bằng cách cộng

Quy tắc tích biến một tích thành một tổng: $\log(xy) = \log x + \log y$. Một bảng lôgarit cho lôgarit của nhiều số, và bảng đó cũng có thể đọc theo chiều ngược lại. Vậy một phép nhân cần ba bước:

1. Tìm $\log x$ và $\log y$ trong bảng.
2. Cộng chúng lại.
3. Tìm số có lôgarit bằng tổng này.

Phép cộng nhanh hơn nhiều so với phép nhân nhiều chữ số, và ít gây lỗi hơn. Phép chia dùng một phép trừ, và phép khai căn dùng một phép chia: $\log \sqrt[n]{x} = \frac{1}{n} \log x$.

## Vì sao một bảng ngắn là đủ

Một bảng [[common-logarithm|lôgarit thập phân]] chỉ cho lôgarit của các số từ 1 đến 10. Mọi số dương khác đều bằng một số từ 1 đến 10 nhân với một lũy thừa của 10. Theo quy tắc tích, lôgarit của nó bằng một số nguyên cộng với một lôgarit trong bảng:
$$ \log 28.6 = \log(10 \cdot 2.86) = 1 + \log 2.86 \approx 1 + 0.4564 = 1.4564. $$
Số nguyên cho biết số chữ số, và bảng cho các chữ số thập phân. Sách cũ gọi số nguyên đó là đặc số và phần thập phân là định trị. Với một số nhỏ hơn 1, đặc số âm: $\log 0.0286 = -2 + 0.4564$. Briggs chọn cơ số 10 vì lý do này. Với một cơ số khác, mỗi số sẽ cần phần thập phân riêng của nó. @fig:logl-table cho thấy một phần của một bảng như vậy.

::: figure fig:logl-table {fig=s18-logl-table width=1}
Một phần của một bảng lôgarit thập phân với bốn chữ số thập phân. Hàng 2.4 và cột 7 cho $\log 2.47 \approx 0.3927$. Hàng 2.8 và cột 6 cho $\log 2.86 \approx 0.4564$.
:::

::: example ex:logl-table-product (Một phép nhân bằng bảng)
Tính $2.47 \cdot 28.6$ bằng bảng của @fig:logl-table.

Bảng cho $\log 2.47 \approx 0.3927$ và $\log 28.6 \approx 1.4564$. Tổng là $1.8491$. Vậy tích là $10^{1.8491} = 10 \cdot 10^{0.8491}$. Bảng của các số bắt đầu bằng 7 cho $\log 7.06 \approx 0.8488$ và $\log 7.07 \approx 0.8494$, nên $10^{0.8491} \approx 7.065$. Tích vào khoảng $70.65$. Tích chính xác là $70.642$.
:::

::: example ex:logl-table-root (Một căn bậc ba bằng bảng)
Tính $\sqrt[3]{5}$.

Một bảng cho $\log 5 \approx 0.6990$. Một phần ba của số này là $0.2330$, và bảng cho $\log 1.71 \approx 0.2330$. Vậy $\sqrt[3]{5} \approx 1.71$. Kiểm tra: $1.71^3 \approx 5.000$.
:::

## Napier và Briggs

John Napier, một điền chủ người Scotland, xuất bản bảng lôgarit đầu tiên năm 1614, trong một cuốn sách có tên tiếng Latinh Mirifici logarithmorum canonis descriptio [@oconnor1998na]. Các lôgarit của ông không theo bất kỳ cơ số nào mà ta dùng ngày nay, và chúng nhỏ đi khi các số lớn lên. Henry Briggs, một giáo sư ở London, đọc cuốn sách và đến Edinburgh để gặp Napier năm 1615. Briggs đề xuất cơ số 10, và Napier đề xuất $\log 1 = 0$ [@oconnor1999bg]. Hai điều này cùng cho $\log 10 = 1$: đó là lôgarit thập phân của ta. Napier mất năm 1617. Cùng năm đó Briggs in lôgarit của các số từ 1 đến 1000. Năm 1624 cuốn Arithmetica logarithmica của ông cho lôgarit của các số từ 1 đến 20 000 và từ 90 000 đến 100 000, với 14 chữ số thập phân [@oconnor1999bg]. Năm 1628 nhà in người Hà Lan Adriaan Vlacq lấp khoảng trống từ 20 000 đến 90 000. Những bảng dựa trên công trình này được dùng trong hơn ba thế kỷ.

## Cái thước của Gunter

Một thang lôgarit đặt mỗi số $x$ ở khoảng cách $k \log x$ tính từ vạch 1, như trong @sec:logl-product. Trên thang này, quy tắc tích trở thành một quy tắc về độ dài: độ dài từ 1 đến $xy$ bằng độ dài từ 1 đến $x$ cộng độ dài từ 1 đến $y$. Khoảng năm 1620 nhà thiên văn người Anh Edmund Gunter làm một cái thước có thang như vậy, và ông mô tả nó năm 1623 [@oconnor2017gu]. Với một cái compa đo, người dùng lấy độ dài từ 1 đến $y$ và đặt thêm nó vào vạch $x$ (@fig:logl-gunter).

::: figure fig:logl-gunter {fig=s18-logl-gunter width=1}
Cách của Gunter cho $2 \cdot 3$. Compa đo lấy độ dài từ 1 đến 3 và đặt nó vào vạch 2. Đầu cuối của độ dài đó ở vạch 6, vì $\log 2 + \log 3 = \log 6$.
:::

## Thước trượt

William Oughtred, một giáo viên toán người Anh, đặt hai thang lôgarit cạnh nhau, sao cho một thang có thể trượt dọc theo thang kia. Không cần compa đo nữa. Richard Delamain mô tả một thước trượt hình tròn năm 1630, và cuốn sách The Circles of Proportion năm 1632 của Oughtred mô tả một thước hình tròn và một cặp thước thẳng [@oconnor2017o]. Hai người tranh cãi trong nhiều năm về việc ai có ý tưởng trước.

Trên một thước trượt hiện đại, thang cố định là thang D và thang trượt là thang C. Cả hai đều chạy từ 1 đến 10. Để nhân $x$ với $y$, hãy dịch thang C sao cho số 1 của nó nằm trên vạch $x$ của thang D. Rồi đọc thang D ở dưới vạch $y$ của thang C (@fig:logl-slide).

::: figure fig:logl-slide {fig=s18-logl-slide width=1}
Một thước trượt được đặt cho $2 \cdot 3.5 = 7$. Số 1 của thang C (ở trên) nằm trên số 2 của thang D (ở dưới). Dưới số 3.5 của thang C, thang D chỉ 7. Ở cùng vị trí đó thước cho $2 \cdot 2 = 4$, $2 \cdot 3 = 6$ và $2 \cdot 4.5 = 9$.
:::

::: proposition prop:logl-slide (Thước trượt làm phép nhân)
Trên hai thang có cùng đơn vị $k$, đặt vạch 1 của thang C tại vạch $x$ của thang D. Khi đó vạch $y$ của thang C nằm tại vạch $xy$ của thang D, với mọi $y$ sao cho $xy \le 10$.
:::

::: proof
Vạch $y$ của thang C ở khoảng cách $k \log x + k \log y$ tính từ vạch 1 của thang D. Theo quy tắc tích, khoảng cách này bằng $k \log(xy)$, chính là vị trí của vạch $xy$ trên thang D.
:::

Một thước trượt cho ba chữ số, và người dùng tự đặt dấu thập phân vào đúng chỗ. Với $20 \cdot 350$, thước chỉ 7, và một phép ước lượng thô cho 7000. Cùng cách đặt đó cũng làm phép chia: thang D chỉ $7$ dưới $3.5$, nên $\frac{7}{3.5} = 2$, là số nằm dưới số 1 của thang C. Các kỹ sư dùng thước trượt cho đến những năm 1970, khi máy tính điện tử thay thế chúng. Một máy tính bỏ túi không dùng bảng, nhưng các chương trình của nó vẫn dùng các quy tắc lôgarit.

::: check chk:logl-tables
1. Dùng @fig:logl-table để tìm $\log 2.93$ và $\log 0.0293$.
2. Dùng bảng để tính $\log 2.2 + \log 2.5$. So sánh tổng với $\log 5.5 \approx 0.7404$, và giải thích kết quả.
3. Trên một thước trượt, số 1 của thang C nằm trên số 3 của thang D. Số nào của thang D nằm dưới số 2.5 của thang C?
4. Vì sao thang của một thước trượt không đều, với khoảng từ vạch 1 đến vạch 2 rộng hơn khoảng từ vạch 9 đến vạch 10?
:::
