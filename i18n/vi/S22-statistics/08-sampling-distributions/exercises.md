---
title: Bài tập
source: content/S22-statistics/08-sampling-distributions/exercises.md
source_hash: "cac2fd7f"
translator: agent
reviewed_by: ""
---

::: exercise exr:sdi-name {level=1}
Với mỗi số in nghiêng, hãy nói nó là tham số hay thống kê. (a) Trong tất cả 640 học sinh của một trường, *35%* đi học bằng xe buýt. (b) Một mẫu gồm 80 học sinh trong số đó có thời gian đi đường trung bình là *18.5* phút. (c) Trong một lần kiểm tra 200 quả trứng của một trang trại, *4%* bị vỡ.
:::

::: exercise exr:sdi-phat {level=1}
Một cuộc khảo sát hỏi ngẫu nhiên 1500 người lớn xem tháng trước họ có đọc một cuốn sách không, và 840 người trả lời có. Hãy nêu tổng thể, tham số và thống kê, và tính $\hat{p}$.
:::

::: exercise exr:sdi-se-calc {level=1}
Tìm $\operatorname{SE}(\hat{p})$ với $p = 0.3$ và (a) $n = 100$, (b) $n = 400$. So sánh hai đáp số với luật căn bậc hai.
:::

::: exercise exr:sdi-se-mean {level=1}
Một tổng thể có độ lệch chuẩn $\sigma = 15$. Tìm sai số chuẩn của $\bar{x}$ cho các mẫu ngẫu nhiên gồm (a) 25, (b) 100 phần tử.
:::

::: exercise exr:sdi-four {level=1}
Một mẫu cỡ 50 cho sai số chuẩn 0.07 đối với $\hat{p}$. Mẫu phải lớn khoảng bao nhiêu để có sai số chuẩn 0.035? Để có 0.0175?
:::

::: exercise exr:sdi-var-sum {level=1}
Các biến ngẫu nhiên $X$, $Y$ và $Z$ độc lập, với các phương sai 1, 4 và 4. Tìm phương sai và độ lệch chuẩn của $X + Y + Z$.
:::

::: exercise exr:sdi-exact-small {level=2}
Cho $p = 0.2$ và $n = 4$. Hãy cho phân phối mẫu của $\hat{p}$ dưới dạng một bảng, và kiểm tra rằng $E(\hat{p}) = 0.2$.
:::

::: exercise exr:sdi-four-rolls {level=2}
Tìm giá trị kỳ vọng và sai số chuẩn của trung bình 4 lần gieo một con xúc xắc cân đối. So sánh với @fig:sdi-dice.
:::

::: exercise exr:sdi-poll-normal {level=2}
Một cuộc thăm dò hỏi ngẫu nhiên 400 cử tri, và tỉ lệ thật ủng hộ một đảng là 0.5. Hãy dùng đường cong chuẩn để tìm xác suất để cuộc thăm dò cho 55% trở lên. Dùng $\Phi(2) \approx 0.977$.
:::

::: exercise exr:sdi-bags {level=2}
Một máy đóng các túi gạo với trung bình 500 g và độ lệch chuẩn 6 g. Một người kiểm tra cân ngẫu nhiên 9 túi và tính trung bình của chúng. Tìm sai số chuẩn của trung bình, và dùng đường cong chuẩn để tìm xác suất để trung bình nhỏ hơn 497 g. Dùng $\Phi(1.5) \approx 0.933$.
:::

::: exercise exr:sdi-rule {level=2}
Hãy dùng quy tắc 10 lần thành công và 10 lần thất bại. Trong các trường hợp sau, với trường hợp nào đường cong chuẩn là một xấp xỉ tốt cho $\hat{p}$? (a) $n = 30$, $p = 0.2$. (b) $n = 200$, $p = 0.1$. (c) $n = 1000$, $p = 0.005$.
:::

::: exercise exr:sdi-total {level=2}
Táo của một trang trại có khối lượng trung bình 150 g và độ lệch chuẩn 20 g. Một thùng chứa 25 quả táo được rút ngẫu nhiên. Tìm giá trị kỳ vọng và độ lệch chuẩn của tổng khối lượng của thùng.
:::

::: exercise exr:sdi-town-country {level=2}
Một cuộc thăm dò hỏi 1000 cử tri ở một thị trấn có 20000 cử tri. Một cuộc khác hỏi 1000 cử tri ở một nước có 80 triệu cử tri. Ở cả hai nơi, tỉ lệ thật vào khoảng 0.5. Cuộc thăm dò nào có sai số chuẩn nhỏ hơn? Hãy giải thích.
:::

::: exercise exr:sdi-margin {level=2}
Một cuộc thăm dò hỏi ngẫu nhiên 2500 cử tri, và tỉ lệ thật là 0.5. Tìm $\operatorname{SE}(\hat{p})$. Trong khoảng 95% tất cả các cuộc thăm dò như vậy, $\hat{p}$ nằm giữa hai giá trị nào? So sánh với cuộc thăm dò 1000 cử tri ở Mục 5.
:::

::: exercise exr:sdi-product-fail {level=3}
Cho $X$ nhận các giá trị $-1$, 0 và 1, mỗi giá trị với xác suất $\frac13$, và cho $Y = X^2$. Chứng minh rằng $E(XY) = E(X)E(Y)$, nhưng $X$ và $Y$ không độc lập. Điều này nói gì về mệnh đề đảo của @lem:sdi-product?
:::

::: exercise exr:sdi-difference {level=3}
Cho $X$ và $Y$ là các biến ngẫu nhiên độc lập có hữu hạn giá trị. Chứng minh rằng $\operatorname{Var}(X - Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$.
:::

::: exercise exr:sdi-max-pq {level=3}
Chứng minh rằng $p(1 - p) \le \frac14$ với mọi $p$, và dấu bằng chỉ xảy ra khi $p = \frac12$. Suy ra rằng $\operatorname{SE}(\hat{p}) \le \frac{1}{2\sqrt{n}}$ với mọi $p$.
:::

::: exercise exr:sdi-sample-size {level=3}
Một mẫu phải lớn bao nhiêu để $\operatorname{SE}(\hat{p}) \le 0.01$ với mọi giá trị của $p$? Hãy dùng @exr:sdi-max-pq.
:::

::: exercise exr:sdi-two-groups {level=3}
Hai mẫu ngẫu nhiên độc lập cho $\hat{p}_1$ từ một tổng thể với $p_1$ và $n_1$, và $\hat{p}_2$ từ một tổng thể với $p_2$ và $n_2$. Chứng minh rằng độ lệch chuẩn của $\hat{p}_1 - \hat{p}_2$ là $\sqrt{\frac{p_1(1 - p_1)}{n_1} + \frac{p_2(1 - p_2)}{n_2}}$. Tính nó với $p_1 = 0.5$, $n_1 = 400$, $p_2 = 0.4$, $n_2 = 600$.
:::

::: exercise exr:sdi-sim-check {level=3}
Trong @fig:sdi-simulate, độ lệch chuẩn của 1000 giá trị mô phỏng của $\hat{p}$ với $n = 25$ là 0.095, nhưng @thm:sdi-proportion cho 0.098. Có gì sai không? Hãy giải thích sự chênh lệch đến từ đâu, và điều gì xảy ra với nó khi có 100000 mẫu mô phỏng.
:::

::: exercise exr:sdi-de-moivre {level=4 source=demoivre1756}
Một đồng xu cân đối được tung 3600 lần. (a) Tìm giá trị kỳ vọng và độ lệch chuẩn của số lần ngửa. (b) Hãy dùng đường cong chuẩn để tìm xác suất để số lần ngửa từ 1770 đến 1830. (c) Bằng máy tính, hãy tìm xác suất nhị thức chính xác và so sánh.
:::

::: exercise exr:sdi-without {level=4 source=freedman2007}
Một tổng thể có $N \ge 2$ phần tử, và $M$ phần tử trong đó có một tính chất, nên $p = \frac{M}{N}$. Rút ngẫu nhiên 2 phần tử không hoàn lại, và gọi $\hat{p}$ là tỉ lệ các phần tử có tính chất. Chứng minh rằng $E(\hat{p}) = p$ và
$$ \operatorname{Var}(\hat{p}) = \frac{p(1 - p)}{2} \cdot \frac{N - 2}{N - 1} . $$
Giải thích vì sao giá trị này gần với giá trị $\frac{p(1 - p)}{2}$ khi rút có hoàn lại, nếu $N$ lớn.
:::

## Cùng trao đổi

1. Hãy giải thích cho một người bạn bằng lời của bạn vì sao trung bình của 25 lần gieo một con xúc xắc dao động ít hơn một lần gieo đơn lẻ. Hãy dùng các từ “phân phối mẫu” và “sai số chuẩn”.
2. Một cuộc thăm dò 1000 người có sai số gần như nhau ở một thị trấn nhỏ và ở một nước lớn. Nhiều người thấy điều này khó tin. Bạn sẽ thuyết phục họ thế nào?
3. Dự án. Mỗi học sinh đứng gần trường trong mười phút, ghi lại màu của 25 chiếc ô tô tiếp theo, và tính tỉ lệ ô tô màu trắng. Hãy biểu diễn tất cả các tỉ lệ của cả lớp trên một biểu đồ chấm. Dùng tỉ lệ của tất cả các ô tô gộp lại làm $p$, tính $\operatorname{SE}(\hat{p})$ với $n = 25$, và so sánh nó với độ phân tán của biểu đồ chấm.
