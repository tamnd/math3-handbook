---
title: Khoảng tứ phân vị
source: content/S13-data-and-chance/04-range-quartiles/03-spr-iqr.md
source_hash: "6e506b4e"
translator: agent
reviewed_by: ""
---

Khoảng biến thiên của thời gian làm bài tập về nhà là $44 - 20 = 24$ phút. Nó chỉ phụ thuộc vào hai học sinh: bạn nhanh nhất và bạn chậm nhất. Các tứ phân vị mô tả nửa ở giữa của lớp, và khoảng cách giữa chúng là một số đo độ phân tán thứ hai. @fig:spr-iqr cho thấy cả hai.

::: figure fig:spr-iqr {fig=s13-spr-iqr width=1}
Thời gian làm bài tập về nhà của 12 học sinh. Khoảng biến thiên, 24 phút, trải trên toàn bộ dữ liệu. Khoảng tứ phân vị, 10 phút, trải trên nửa ở giữa được tô màu, từ $Q_1 = 26$ đến $Q_3 = 36$.
:::

## Độ phân tán của nửa ở giữa

::: definition def:spr-iqr (Khoảng tứ phân vị) {lean="none: the school name for the upper quartile minus the lower quartile of data"}
**Khoảng tứ phân vị** của dữ liệu định lượng là tứ phân vị trên trừ tứ phân vị dưới: $Q_3 - Q_1$.
:::

Với thời gian làm bài tập về nhà, khoảng tứ phân vị là $36 - 26 = 10$ phút. Theo @prop:spr-order, nó không bao giờ âm, và nó không bao giờ lớn hơn khoảng biến thiên.

Điều gì xảy ra khi một học sinh làm bài lâu hơn nhiều? @fig:spr-outlier đổi thời gian dài nhất từ 44 thành 80 phút. Khoảng biến thiên tăng từ 24 lên 60, nhưng khoảng tứ phân vị vẫn là 10.

::: figure fig:spr-outlier {fig=s13-spr-outlier width=1}
Trên: 12 thời gian làm bài tập về nhà, với khoảng biến thiên 24 và khoảng tứ phân vị 10. Dưới: thời gian dài nhất là 80 thay vì 44. Khoảng biến thiên tăng lên 60, còn khoảng tứ phân vị vẫn là 10.
:::

::: proposition prop:spr-iqr-resists (Khoảng tứ phân vị chống lại một giá trị ngoại lai)
Dữ liệu có $n \geq 6$ giá trị. Khi giá trị lớn nhất tăng thêm $d$, khoảng biến thiên tăng thêm $d$, còn các tứ phân vị, số trung vị và khoảng tứ phân vị không thay đổi.
:::

::: proof
Giá trị nhỏ nhất giữ nguyên, và giá trị lớn nhất tăng thêm $d$, nên khoảng biến thiên tăng thêm $d$. Giá trị lớn nhất vẫn là lớn nhất, nên mọi giá trị giữ nguyên vị trí của mình trong thứ tự. Nửa dưới và số trung vị không dùng vị trí cuối, nên $Q_1$ và số trung vị không thay đổi. Nửa trên có ít nhất 3 giá trị, vì $n \geq 6$. Giá trị lớn nhất của nó tăng thêm $d$, và số trung vị của nửa trên chỉ dùng các vị trí ở giữa của nó. Với 3 giá trị trở lên, các vị trí ở giữa không phải vị trí cuối. Vậy $Q_3$ không thay đổi, và $Q_3 - Q_1$ cũng vậy.
:::

Cùng chứng minh đó dùng được khi giá trị nhỏ nhất trở nên nhỏ hơn. Vậy khoảng tứ phân vị, giống như số trung vị, vững trước các giá trị ngoại lai. Đây là lý do số trung vị và khoảng tứ phân vị là một cặp tốt: chúng mô tả điểm giữa của dữ liệu và độ phân tán của phần giữa, và một vài giá trị lạ không làm chúng dịch chuyển.

::: example ex:spr-compare (So sánh hai lớp)
Trong một bài kiểm tra bật xa, lớp A có các tứ phân vị 142 cm và 168 cm, và khoảng biến thiên 70 cm. Lớp B có các tứ phân vị 150 cm và 162 cm, và khoảng biến thiên 80 cm. Lớp nào bật đồng đều hơn?

Bước 1. Khoảng tứ phân vị của lớp A là $168 - 142 = 26$ cm. Với lớp B, nó là $162 - 150 = 12$ cm.

Bước 2. Nửa ở giữa của lớp B được dồn trong 12 cm, chưa bằng một nửa của 26 cm của lớp A.

Bước 3. Lớp B có khoảng biến thiên lớn hơn, nhưng điều đó có thể đến từ một hoặc hai học sinh. Các nửa ở giữa cho thấy lớp B bật đồng đều hơn.
:::

::: example ex:spr-not-half-range (Một phản ví dụ: một nửa khoảng biến thiên)
Kim nói rằng khoảng tứ phân vị bằng một nửa khoảng biến thiên, vì nó bao một nửa dữ liệu. Với thời gian làm bài tập về nhà, một nửa khoảng biến thiên là 12, nhưng khoảng tứ phân vị là 10. Sau khi đổi thành 80 phút, một nửa khoảng biến thiên là 30, và khoảng tứ phân vị vẫn là 10. Nửa ở giữa của các giá trị không phải là nửa ở giữa của trục số.
:::

::: pitfall pit:spr-iqr-two-numbers (Khoảng tứ phân vị là một con số)
Leo viết: “Khoảng tứ phân vị là từ 26 đến 36.” Đây là hai tứ phân vị. Khoảng tứ phân vị là hiệu của chúng, 10 phút. Cũng như với khoảng biến thiên, hãy đưa ra một con số kèm đơn vị của nó.
:::

::: check chk:spr-iqr
1. Tìm khoảng tứ phân vị của 4, 7, 8, 10, 12, 15, 16, 19.
2. Dữ liệu có $Q_1 = 35$ và khoảng tứ phân vị 18. Tìm $Q_3$.
3. Trong dữ liệu 2, 3, 5, 6, 7, 9, 10, giá trị 10 thành 50. Khoảng biến thiên và khoảng tứ phân vị, cái nào thay đổi?
4. Vì sao khoảng tứ phân vị không bao giờ lớn hơn khoảng biến thiên?
:::
