---
title: Giá trị ngoại lai và quy tắc 1.5 × IQR
source: content/S13-data-and-chance/05-box-plots/03-box-outliers.md
source_hash: "5a3cd699"
translator: agent
reviewed_by: ""
---

Ở Chương 3, một [[outlier|giá trị ngoại lai]] là một giá trị nằm xa các giá trị khác. Nhưng xa bao nhiêu thì là xa? Hai người có thể nhìn cùng một biểu đồ chấm mà không đồng ý với nhau. Trong mục này, ta học một quy tắc cho mọi người cùng một câu trả lời. Quy tắc đo khoảng cách tới hộp theo những bước bằng khoảng tứ phân vị.

## Các ngưỡng

::: definition def:box-fences (Ngưỡng ngoại lai và quy tắc 1.5 × IQR) {lean="none: the school rule that marks the values more than one and a half interquartile ranges beyond the quartiles"}
Cho $Q_1$ và $Q_3$ là các tứ phân vị của dữ liệu định lượng, với khoảng tứ phân vị $Q_3 - Q_1$. **Ngưỡng ngoại lai** dưới là $Q_1 - 1.5 \times (Q_3 - Q_1)$, và ngưỡng ngoại lai trên là $Q_3 + 1.5 \times (Q_3 - Q_1)$. Theo quy tắc 1.5 × IQR, một giá trị nằm dưới ngưỡng dưới hoặc trên ngưỡng trên là một giá trị ngoại lai.
:::

Các chữ IQR là viết tắt của “interquartile range”, tức khoảng tứ phân vị. Khi dữ liệu có giá trị ngoại lai theo quy tắc, ta vẽ biểu đồ hộp theo một cách mới. Mỗi râu dừng ở giá trị cuối cùng nằm trong các ngưỡng, và mỗi giá trị ngoại lai là một chấm riêng. Các ngưỡng không được vẽ trong hình cuối cùng. @fig:box-outlier vẽ chúng chỉ để giải thích quy tắc.

::: example ex:box-puzzle (Số phút giải một câu đố)
Mười hai học sinh giải cùng một câu đố. Các bạn cần 7, 5, 22, 6, 8, 4, 10, 7, 9, 5, 6 và 8 phút. Tìm các giá trị ngoại lai theo quy tắc, và vẽ biểu đồ hộp.

Bước 1. Theo thứ tự: 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 10, 22.

Bước 2. Số trung vị là $(7 + 7) \div 2 = 7$. Nửa dưới là 4, 5, 5, 6, 6, 7, nên $Q_1 = (5 + 6) \div 2 = 5.5$. Nửa trên là 7, 8, 8, 9, 10, 22, nên $Q_3 = (8 + 9) \div 2 = 8.5$.

Bước 3. Khoảng tứ phân vị là $8.5 - 5.5 = 3$, và $1.5 \times 3 = 4.5$. Ngưỡng dưới là $5.5 - 4.5 = 1$, và ngưỡng trên là $8.5 + 4.5 = 13$.

Bước 4. Không có giá trị nào nhỏ hơn 1. Giá trị 22 lớn hơn 13, nên nó là một giá trị ngoại lai. Giá trị lớn nhất nằm trong các ngưỡng là 10, nên râu phải dừng ở 10, và 22 được vẽ thành một chấm riêng.
:::

::: figure fig:box-outlier {fig=s13-box-outlier width=1}
Thời gian giải câu đố của 12 học sinh. Các ngưỡng là 1 và 13 phút. Râu phải dừng ở 10, giá trị cuối cùng nằm trong các ngưỡng, và giá trị ngoại lai 22 là một chấm riêng.
:::

::: example ex:box-not-outlier (Một phản ví dụ: xa, nhưng nằm trong các ngưỡng)
Dữ liệu là 2, 4, 6, 8, 10, 12, 20. Trên biểu đồ chấm, 20 trông xa các giá trị còn lại. Số trung vị là 8, $Q_1 = 4$ và $Q_3 = 12$. Khoảng tứ phân vị là 8, và $1.5 \times 8 = 12$. Ngưỡng trên là $12 + 12 = 24$. Giá trị 20 nhỏ hơn 24, nên nó không phải giá trị ngoại lai theo quy tắc.
:::

## Quy tắc không phụ thuộc vào đơn vị

Leo đo thời gian giải câu đố bằng giây thay vì phút. Quy tắc có đánh dấu những giá trị khác không? Không.

::: proposition prop:box-units (Đổi đơn vị giữ nguyên các giá trị ngoại lai)
Cho $c > 0$ và $k$ là các số. Đổi mỗi giá trị $x$ của một bộ dữ liệu thành $c \times x + k$. Khi đó một giá trị là giá trị ngoại lai của dữ liệu cũ theo quy tắc 1.5 × IQR khi và chỉ khi giá trị mới của nó là giá trị ngoại lai của dữ liệu mới.
:::

::: proof
Theo @prop:box-scale, dùng hai lần, các tứ phân vị mới là $c \times Q_1 + k$ và $c \times Q_3 + k$. Khoảng tứ phân vị mới là $(c \times Q_3 + k) - (c \times Q_1 + k) = c \times (Q_3 - Q_1)$. Vậy ngưỡng dưới mới là $c \times Q_1 + k - 1.5 \times c \times (Q_3 - Q_1)$, tức là $c \times L + k$, trong đó $L$ là ngưỡng dưới cũ. Tương tự, ngưỡng trên mới là $c \times U + k$, trong đó $U$ là ngưỡng trên cũ. Vì $c > 0$, ta có $x < L$ khi và chỉ khi $c \times x + k < c \times L + k$. Tương tự, $x > U$ khi và chỉ khi $c \times x + k > c \times U + k$.
:::

Vậy tính theo giây, 22 phút trở thành 1320 giây, và nó vẫn là giá trị ngoại lai duy nhất. Quy tắc cho cùng một câu trả lời với độ dài bật xa tính bằng xăng-ti-mét hay bằng mét, và với khối lượng tính bằng gam hay bằng ki-lô-gam.

::: pitfall pit:box-delete (Giá trị ngoại lai không phải là lỗi)
Mai tìm thấy giá trị ngoại lai 22 và xóa nó đi, vì bạn ấy nghĩ nó sai. Quy tắc không nói rằng một giá trị là sai. Nó chỉ đánh dấu những giá trị cần xem lại. Nếu 22 là lỗi gõ nhầm của 2, hãy sửa nó. Nếu một học sinh thật sự cần 22 phút, hãy giữ giá trị đó. Nó là một phần câu chuyện của dữ liệu.
:::

::: check chk:box-outliers
1. Dữ liệu có $Q_1 = 10$ và $Q_3 = 16$. Tìm hai ngưỡng.
2. Với dữ liệu ở câu 1, giá trị nào trong các giá trị 0, 3, 24 và 30 sẽ là giá trị ngoại lai?
3. Tìm các ngưỡng và các giá trị ngoại lai của 3, 5, 6, 6, 7, 8, 9, 30. Râu phải dừng ở đâu?
4. Khoảng tứ phân vị của một bộ dữ liệu là 0. Những giá trị nào là giá trị ngoại lai theo quy tắc?
:::
