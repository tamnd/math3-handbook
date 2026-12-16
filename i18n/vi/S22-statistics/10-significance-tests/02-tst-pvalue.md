---
title: "Giá trị p"
source: content/S22-statistics/10-significance-tests/02-tst-pvalue.md
source_hash: "aa8a9092"
translator: agent
reviewed_by: ""
---

Người nếm đã tìm được cả 4 tách. Một người đoán làm được điều đó với xác suất $\frac{1}{70}$. Xác suất này là thước đo bằng chứng mà mọi phép kiểm định đều dùng. Nó có một cái tên.

## Định nghĩa

::: definition def:tst-pvalue (Giá trị p)
Giả sử $H_0$ đúng. **Giá trị p** của dữ liệu là xác suất, tính dưới $H_0$, để thống kê kiểm định nhận một giá trị ít nhất cũng cực đoan như giá trị mà ta đã quan sát. “Cực đoan” nghĩa là xa điều mà $H_0$ dự đoán, theo hướng của $H_a$.
:::

Một giá trị p nhỏ nghĩa là dữ liệu sẽ hiếm gặp nếu $H_0$ đúng. Vậy dữ liệu là bằng chứng chống lại $H_0$. Một giá trị p lớn nghĩa là các kết quả như của ta là thường gặp dưới $H_0$, nên dữ liệu không cho lý do nào để nghi ngờ nó.

Đây là cách hiểu đúng của một giá trị p trong một câu.

> Giá trị p là xác suất nhận được một kết quả ít nhất cũng cực đoan như kết quả của ta, nếu giả thuyết không đúng.

Trước khi đọc tiếp, hãy nói câu này bằng lời của bạn với một bạn cùng lớp. Rồi kiểm tra rằng phiên bản của bạn vẫn chứa đủ hai phần: “ít nhất cũng cực đoan như kết quả của ta” và “nếu giả thuyết không đúng”. Phần lớn các cách hiểu sai đánh mất phần thứ hai.

::: example ex:tst-tea-three (Ba tách trong bốn)
Giả sử người nếm chỉ tìm được 3 trong 4 tách cho sữa trước. Các kết quả ít nhất cũng cực đoan như 3 là 3 và 4. Theo @prop:tst-tea, giá trị p là
$$ \frac{16}{70} + \frac{1}{70} = \frac{17}{70} \approx 0.243 . $$
Một người đoán làm tốt được như vậy xấp xỉ một lần trong 4 lần thử. Vậy 3 tách trong 4 là bằng chứng yếu về tài nghệ. Khi tìm được cả 4 tách, giá trị p là $\frac{1}{70} \approx 0.014$, một bằng chứng mạnh hơn nhiều.
:::

## Mức ý nghĩa

Giá trị p phải nhỏ đến đâu? Ở đây không có quy luật tự nhiên nào. Một lựa chọn phổ biến là vạch sẵn một ngưỡng từ trước.

::: definition def:tst-level (Mức ý nghĩa)
**Mức ý nghĩa** $\alpha$ của một phép kiểm định là một số, cố định trước khi ta thấy dữ liệu, chẳng hạn 0.05 hay 0.01. Một kết quả **có ý nghĩa thống kê** ở mức $\alpha$ khi giá trị p của nó nhỏ hơn $\alpha$. Khi đó ta bác bỏ $H_0$. Nếu không, ta không bác bỏ $H_0$.
:::

Với $\alpha = 0.05$, phép thử trà tìm được cả 4 tách là có ý nghĩa, vì $0.014 < 0.05$. Khi tìm được 3 tách thì không có ý nghĩa, vì $0.243 > 0.05$. Với 8 tách, không có kết quả nào khác có ý nghĩa ở mức 5%: giá trị p nhỏ nhất sau 4 tách là 0.243.

Mức 0.05 đến từ Ronald Fisher, người gọi 1 trên 20 là một ngưỡng tiện lợi (xem phần Ghi chú). Nó là một thói quen, không phải một định lý. Một nghiên cứu cần bằng chứng mạnh hơn thì dùng một mức nhỏ hơn, như 0.01.

::: example ex:tst-arbuthnot (Bé trai và bé gái ở London)
Năm 1710, John Arbuthnot xem xét các ca sinh được ghi lại ở London trong 82 năm từ 1629 đến 1710. Trong mỗi năm của 82 năm đó, số bé trai sinh ra đều nhiều hơn số bé gái. Hãy lấy làm $H_0$ giả thuyết rằng mỗi năm, nhiều bé trai hơn và nhiều bé gái hơn là đồng khả năng, với xác suất $\frac12$, và rằng các năm là độc lập. Dưới $H_0$, xác suất để bé trai nhiều hơn trong cả 82 năm là
$$ \left(\frac12\right)^{82} \approx 2.07 \times 10^{-25} . $$
Đây là giá trị p, vì không có kết quả nào cực đoan hơn “bé trai nhiều hơn mọi năm”. Nó xấp xỉ 1 trên $4.8 \times 10^{24}$. Arbuthnot kết luận rằng không phải ngẫu nhiên quyết định giới tính của một đứa trẻ. Nói theo ngôn ngữ hiện đại: $H_0$ bị bác bỏ ở mọi mức thông dụng, và xác suất sinh bé trai không phải là $\frac12$.
:::

## Giá trị p không phải là gì

::: pitfall
Một giá trị p bằng 0.03 không có nghĩa là $H_0$ có xác suất 3% để đúng. Giá trị p được tính với giả định rằng $H_0$ đúng, nên nó không thể là xác suất để $H_0$ đúng. Nó là xác suất của dữ liệu khi biết $H_0$, không phải xác suất của $H_0$ khi biết dữ liệu. Trong S21, đó là $P(A \mid B)$ và $P(B \mid A)$, và chúng có thể khác nhau rất xa. Chương 11 cho thấy điều này với một xét nghiệm y khoa.
:::

::: pitfall
Một giá trị p lớn không chứng minh $H_0$. Nó chỉ nói rằng dữ liệu không cho bằng chứng chống lại nó. Một người nếm tìm được 3 tách trong 4 có thể có tài nghệ thật; 8 tách là quá ít để cho thấy điều đó. “Không có ý nghĩa” nghĩa là “chưa được chứng tỏ”, không phải “đã được chứng tỏ là sai”.
:::

::: check chk:tst-pvalue
1. Một nghiên cứu báo cáo $p = 0.002$. Hãy nói trong một câu con số này có nghĩa là gì.
2. Ở mức $\alpha = 0.01$, phép thử trà tìm được cả 4 tách có ý nghĩa không?
3. Một học sinh nói: “Giá trị p là 0.04, nên có xác suất 96% để $H_a$ đúng.” Sai ở đâu?
:::
