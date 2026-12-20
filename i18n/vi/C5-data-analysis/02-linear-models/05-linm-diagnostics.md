---
title: "Chẩn đoán trên dữ liệu thực"
source: content/C5-data-analysis/02-linear-models/05-linm-diagnostics.md
source_hash: "02bfd4b4"
translator: agent
reviewed_by: ""
---

P2 Chương 10 đã cho ba công cụ để kiểm tra một mô hình khớp: biểu đồ phần dư (@fig:ols-residual-plot), các [[hat-value|giá trị mũ]] (@def:ols-hat-value) và [[cooks-distance|khoảng cách Cook]] (@def:ols-cooks-distance). Ở đây ta dùng chúng trên 392 xe.

## Một đường cong trong các phần dư

Khớp mức tiết kiệm nhiên liệu bằng đường thẳng theo mã lực, $\hat y = 39.936 - 0.1578\, \text{hp}$. Nếu mô hình đúng, các phần dư phân tán quanh 0 và không có hình mẫu nào theo các giá trị khớp. @fig:linm-residuals cho thấy rằng chúng không như vậy.

::: figure fig:linm-residuals {fig=c5-linm-residuals width=0.85}
Các phần dư của đường thẳng của mức tiết kiệm nhiên liệu theo mã lực, vẽ theo các giá trị khớp, chạy từ 3.6 đến 32.7 dặm trên một galông. Các điểm phần lớn nằm trên 0 ở cả hai đầu và dưới 0 ở giữa. Đường cong màu nhấn là mô hình khớp bậc hai trừ đi đường thẳng. Nó giảm từ 11.1 ở đầu trái xuống $-2.35$ gần giá trị khớp 20.2 và tăng lên 5.4 ở đầu phải.
:::

Hình mẫu là một chữ U. Phần dư trung bình là $+2.82$ cho 85 xe dưới 75 mã lực, $-1.33$ cho 240 xe từ 75 đến 149, và $+1.17$ cho 67 xe từ 150 trở lên. Đây là chỗ uốn của @sec:linm-basis, ở đây dễ thấy hơn vì xu hướng đã bị loại bỏ.

Có hai cách sửa. Một khai triển cơ sở thêm độ cong: mô hình bậc hai cho $R^2 = 0.688$ và spline của @fig:linm-spline-fit cho 0.702, so với 0.606 của đường thẳng. Một phép biến đổi biến dự báo cũng có ích: đường thẳng $\hat y = 108.70 - 18.582 \log \text{hp}$ có $R^2 = 0.668$, và mỗi lần mã lực tăng gấp đôi làm mất 12.9 dặm trên một galông.

## Một độ phân tán tăng dần

@fig:linm-residuals cho thấy một hình mẫu thứ hai. Các phần dư phân tán nhiều hơn ở bên phải, nơi mức tiết kiệm nhiên liệu khớp được cao. Với đường thẳng theo khối lượng, sắp xếp các xe theo giá trị khớp và chia chúng thành ba phần gồm 131, 130 và 131 xe. Độ lệch chuẩn mẫu của các phần dư là 2.67, 4.34 và 5.35 từ phần ba thấp nhất đến cao nhất, và phép kiểm thử `TestThirds` kiểm tra chúng.

Một độ phân tán tăng theo kỳ vọng vi phạm giả thiết phương sai bằng nhau. Ước lượng vẫn không chệch, nhưng các sai số chuẩn của nó lấy từ P2 là sai. [[weighted-least-squares|Bình phương tối thiểu có trọng số]] với các phương sai đã biết là một cách chữa (@def:nlm-gls). Một phép đổi thang của biến đáp ứng là một cách khác.

## Các phép biến đổi biến đáp ứng

Mức tiết kiệm nhiên liệu $y$ là một quãng đường trên mỗi galông. Mức tiêu thụ nhiên liệu $100/y$, tính bằng galông trên 100 dặm, là nghịch đảo của nó. Vật lý gợi ý rằng mức tiêu thụ nhiên liệu xấp xỉ tuyến tính theo khối lượng, vì lực cản lăn và công để tăng tốc xe tăng theo khối lượng của nó. Lôgarit $\log y$ nằm giữa hai thang này. Bảng sau khớp mỗi biến đáp ứng theo khối lượng, theo mã lực hoặc theo cả hai.

| biến đáp ứng | $R^2$ theo khối lượng | $R^2$ theo hp | $R^2$ theo cả hai |
| --- | --- | --- | --- |
| $y$ | 0.693 | 0.606 | 0.706 |
| $\log y$ | 0.767 | 0.689 | 0.788 |
| $100/y$ | 0.783 | 0.731 | 0.815 |

Các giá trị $R^2$ này đo những biến đáp ứng khác nhau. Khi đổi ngược về dặm trên một galông, mô hình khớp của $\log y$ theo khối lượng cho $R^2 = 0.711$ và mô hình khớp của $100/y$ cho 0.697, so với 0.693. Độ phân tán có tính quyết định hơn. Với các xe chia thành ba phần theo giá trị khớp của mỗi mô hình, theo cùng một cách, các phần dư có các độ lệch chuẩn sau.

| biến đáp ứng | phần ba thấp nhất | phần ba giữa | phần ba cao nhất | lớn nhất chia nhỏ nhất |
| --- | --- | --- | --- | --- |
| $y$ | 2.67 | 4.34 | 5.35 | 2.0 |
| $\log y$ | 0.141 | 0.178 | 0.172 | 1.3 |
| $100/y$ | 0.591 | 0.777 | 0.916 | 1.5 |

Mức tiêu thụ nhiên liệu đảo ngược hình mẫu: bây giờ các xe nặng phân tán nhiều nhất. Lôgarit cho độ phân tán đều nhất. Đường thẳng của nó là $\log y = 4.142 - 0.3505\, x$, với $x$ tính bằng 1000 pound, nên mỗi 1000 pound thêm vào làm mức tiết kiệm nhiên liệu giảm khoảng 29.6 phần trăm. Mức tiêu thụ nhiên liệu có đường thẳng $100/y = -0.380 + 1.734\, x$, với hệ số chặn gần 0, như vật lý gợi ý. Ta giữ chính $y$, vì các mô hình khớp vững và khớp phân vị xử lý một độ phân tán thay đổi theo cách riêng của chúng.

## Giá trị mũ và khoảng cách Cook

Với đường thẳng của $y$ theo khối lượng, các giá trị mũ có tổng bằng $p = 2$ và nằm giữa 0.0026 và 0.0191 (@prop:ols-hat-value-bounds). Giá trị lớn nhất là của chiếc xe station wagon Pontiac Safari, nặng 5140 pound, chiếc xe nặng nhất. Một quy tắc thông dụng đánh dấu các xe có $h_{ii} > 2p/n = 0.0102$, và 23 xe vượt ngưỡng này, tất cả ở đầu nặng, từ 4456 đến 5140 pound.

P2 viết khoảng cách Cook là $D_i = e_i^2 h_{ii} / (p s^2 (1 - h_{ii})^2)$, với phần dư $e_i$ (@eq:ols-cook-formula). Năm giá trị lớn nhất là như sau.

| xe | $D_i$ | $h_{ii}$ | phần dư | khối lượng | mpg |
| --- | --- | --- | --- | --- | --- |
| Mazda GLC | 0.0383 | 0.0052 | 16.52 | 2110 | 46.6 |
| Honda Civic 1500 GL | 0.0299 | 0.0071 | 12.53 | 1850 | 44.6 |
| VW Rabbit C (diesel) | 0.0285 | 0.0054 | 14.03 | 2085 | 44.3 |
| VW Pickup | 0.0272 | 0.0051 | 14.07 | 2130 | 44.0 |
| VW Dasher (diesel) | 0.0244 | 0.0040 | 15.04 | 2335 | 43.4 |

Cả năm đều là xe nhẹ có phần dư dương lớn và giá trị mũ nhỏ, và hai xe có động cơ diesel. Không $D_i$ nào gần 1. Các xe này không phải là lỗi, nhưng tệp dữ liệu không có cột cho loại nhiên liệu. Một mô hình không nên lặng lẽ bỏ chúng đi, cũng không nên để chúng lái mô hình khớp, như @sec:linm-robust làm.

::: check chk:linm-diagnostics
1. Hình mẫu nào trong một biểu đồ phần dư cho biết mô hình bỏ sót một đường cong, và hình mẫu nào cho biết phương sai không hằng?
2. Tại sao một xe có phần dư lớn lại có thể có khoảng cách Cook nhỏ?
3. Một hệ số của $\log y$ theo $x$ là $-0.35$. Khi $x$ tăng thêm 1 thì $y$ thay đổi bao nhiêu phần trăm?
:::
