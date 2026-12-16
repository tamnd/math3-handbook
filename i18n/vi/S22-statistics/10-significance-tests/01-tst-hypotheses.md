---
title: "Một khẳng định và một phép kiểm định"
source: content/S22-statistics/10-significance-tests/01-tst-hypotheses.md
source_hash: "96d1273a"
translator: agent
reviewed_by: ""
---

Một phép kiểm định ý nghĩa bắt đầu từ một khẳng định về một tổng thể hay về một quá trình ngẫu nhiên. Ta không tìm cách chứng minh trực tiếp khẳng định đó. Ta đứng ở quan điểm ngược lại, rằng không có gì đặc biệt xảy ra, và ta hỏi xem dữ liệu có khớp với quan điểm đó không.

## Hai giả thuyết

::: definition def:tst-hypotheses (Giả thuyết không và giả thuyết đối)
**Giả thuyết không** $H_0$ là một phát biểu rằng hiệu ứng mà ta tìm kiếm không có mặt: kết quả đến từ ngẫu nhiên và không gì khác. **Giả thuyết đối** $H_a$ là phát biểu mà ta hy vọng tìm được bằng chứng ủng hộ. Cả hai đều là phát biểu về một tham số hay một quá trình ngẫu nhiên, không phải về mẫu.
:::

Trong phép thử trà của @fig:tst-opening, các giả thuyết là:

- $H_0$: người nếm không phân biệt được các tách và chọn ngẫu nhiên 4 tách;
- $H_a$: người nếm phân biệt được các tách, ít nhất là một phần.

Giả thuyết không là giả thuyết cho ra các xác suất chính xác. Dưới $H_0$, ta tính được mỗi kết quả xuất hiện thường xuyên đến đâu. Dưới $H_a$ thì không, vì “ít nhất là một phần” cho phép nhiều mức độ tài nghệ.

::: proposition prop:tst-tea (Phép thử trà bằng phép đếm)
Giả sử người nếm chọn ngẫu nhiên 4 trong 8 tách, sao cho mỗi tập 4 tách có cùng xác suất. Khi đó xác suất để người nếm tìm được đúng $k$ trong 4 tách cho sữa trước là
$$ \frac{\binom{4}{k}\binom{4}{4 - k}}{\binom{8}{4}} = \frac{\binom{4}{k}\binom{4}{4 - k}}{70}, \qquad k = 0, 1, 2, 3, 4 . $$
Đặc biệt, xác suất để tìm được cả 4 tách là $\frac{1}{70}$.
:::

::: proof
Có $\binom{8}{4} = \frac{8 \cdot 7 \cdot 6 \cdot 5}{4 \cdot 3 \cdot 2 \cdot 1} = 70$ tập 4 tách, và mỗi tập có xác suất $\frac{1}{70}$. Một tập có đúng $k$ tách cho sữa trước thì chứa $k$ trong 4 tách cho sữa trước và $4 - k$ trong 4 tách cho trà trước. Theo quy tắc nhân, có $\binom{4}{k}\binom{4}{4 - k}$ tập như vậy. Chia cho 70. Với $k = 4$, số tập là $\binom{4}{4}\binom{4}{0} = 1$.
:::

Năm số đếm là 1, 16, 36, 16 và 1, và tổng của chúng là 70, đúng như phải thế.

## Thống kê kiểm định

Để đánh giá dữ liệu, ta cần một con số đo xem dữ liệu cách điều mà $H_0$ dự đoán bao xa.

::: definition def:tst-statistic (Thống kê kiểm định)
Một **thống kê kiểm định** là một thống kê, tính từ dữ liệu, mà phân phối mẫu của nó dưới $H_0$ đã biết. Các giá trị lớn, hoặc các giá trị xa tâm, được tính là bằng chứng chống lại $H_0$.
:::

Trong phép thử trà, thống kê kiểm định là số tách cho sữa trước được tìm ra. Phân phối của nó dưới $H_0$ là phân phối của @prop:tst-tea. Một số đếm lớn là bằng chứng chống lại $H_0$, và số đếm 4 là bằng chứng mạnh nhất mà 8 tách có thể cho.

::: example ex:tst-coin-claim (Một đồng xu)
Một người bạn nói rằng một đồng xu ra mặt ngửa nhiều hơn mặt sấp. Ta tung nó 100 lần và đếm số lần ngửa. Tham số là xác suất $p$ ra mặt ngửa. Các giả thuyết là $H_0\colon p = 0.5$ và $H_a\colon p > 0.5$. Một thống kê kiểm định tự nhiên là số lần ngửa, hoặc tỉ lệ mẫu $\hat{p}$. Dưới $H_0$, số lần ngửa có [[binomial-distribution-school|phân phối nhị thức]] với $n = 100$ và $p = 0.5$.
:::

::: example ex:tst-school-claim (Một tỉ lệ đỗ)
Một trường nói rằng 80% học sinh của trường đỗ một kỳ thi quốc gia. Một phóng viên nghĩ rằng tỉ lệ đó thấp hơn. Các giả thuyết là $H_0\colon p = 0.8$ và $H_a\colon p < 0.8$, trong đó $p$ là tỉ lệ đỗ của tất cả học sinh của trường. Phóng viên lấy một mẫu ngẫu nhiên học sinh và tính $\hat{p}$.
:::

Giả thuyết không luôn nêu một giá trị của tham số, như $p = 0.5$ hay $p = 0.8$. Giá trị này cho ra phân phối mẫu mà phép kiểm định cần. Giả thuyết đối thường cho phép nhiều giá trị.

::: pitfall
Các giả thuyết là về tổng thể, không bao giờ về mẫu. “$H_0\colon \hat{p} = 0.5$” là sai: ta biết $\hat{p}$ sau khi có mẫu, và không còn gì để kiểm định. Hãy viết $H_0\colon p = 0.5$. Cũng hãy chọn các giả thuyết trước khi nhìn vào dữ liệu. Nếu bạn chọn chúng sau, dữ liệu đã bị dùng hai lần.
:::

::: check chk:tst-hypotheses
1. Một nhà máy nói rằng bóng đèn của họ dùng được trung bình 1000 giờ. Một người mua nghĩ rằng chúng dùng được ít hơn. Hãy viết $H_0$ và $H_a$.
2. Sáu tách trà, mỗi loại 3 tách, được đưa theo một thứ tự ngẫu nhiên, và người nếm chọn 3 tách. Có bao nhiêu tập 3 tách?
3. Trong câu 2, xác suất dưới $H_0$ để người nếm tìm được cả 3 tách cho sữa trước là bao nhiêu?
:::
