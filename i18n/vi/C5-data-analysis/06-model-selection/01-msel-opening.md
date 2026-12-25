---
title: "Mô hình khớp tốt nhất không phải là mô hình tốt nhất"
source: content/C5-data-analysis/06-model-selection/01-msel-opening.md
source_hash: "b98ddb5a"
translator: agent
reviewed_by: ""
---

Một mô hình là để dùng cho dữ liệu mới. Mục này định nghĩa sai số trên dữ liệu huấn luyện và sai số trên dữ liệu mới, và cho thấy hai sai số đó có thể cách xa nhau đến mức nào.

## Xe huấn luyện và xe kiểm tra

Ta lấy 392 xe đầy đủ dữ liệu của Chương 2 và rút một số ngẫu nhiên đều cho mỗi xe, theo thứ tự trong tệp, từ bộ sinh SplitMix64 với hạt giống 7. 50 xe có các số nhỏ nhất là các xe huấn luyện, và 342 xe còn lại là các xe kiểm tra. Như trong @sec:linm-basis, mã lực được ánh xạ lên $[-1, 1]$ bởi $t = (2\,\text{hp} - 276)/184$, và mô hình khớp bậc $d$ là bình phương tối thiểu trên các cột $1, t, \dots, t^d$.

Các xe huấn luyện có từ 46 đến 200 mã lực. Mười xe kiểm tra có hơn 200 mã lực, nên tập kiểm tra cũng đòi hỏi các dự đoán nằm ngoài miền của dữ liệu huấn luyện.

::: definition def:msel-training-error (Sai số huấn luyện)
Cho $(x_1, y_1), \dots, (x_n, y_n)$ là dữ liệu huấn luyện, và cho $\hat f$ là hàm được khớp với chúng. Với mất mát bình phương, **sai số huấn luyện** của $\hat f$ là
$$ \overline{\operatorname{err}} = \frac{1}{n} \sum_{i=1}^n \big(y_i - \hat f(x_i)\big)^2 . $$
:::

::: lean def:msel-training-error
:::

::: definition def:msel-test-error (Sai số kiểm tra)
Cho các cặp $(x_i, y_i)$ là các lần rút độc lập của một cặp ngẫu nhiên $(X, Y)$, và cho $(X^0, Y^0)$ là một lần rút mới, độc lập với chúng. Hàm đã khớp có **sai số kiểm tra** là
$$ \operatorname{Err}_{\mathcal T} = E\big[(Y^0 - \hat f(X^0))^2 \mid \mathcal T\big] , $$ {#eq:msel-test-error}
trong đó $\mathcal T$ là dữ liệu huấn luyện. Trung bình của nó theo các tập huấn luyện là sai số kiểm tra kỳ vọng $\operatorname{Err} = E\,\operatorname{Err}_{\mathcal T}$. Sai số kiểm tra còn được gọi là sai số tổng quát hóa.
:::

::: lean def:msel-test-error
:::

Một tập kiểm tra gồm $m$ cặp mới ước lượng $\operatorname{Err}_{\mathcal T}$ bằng sai số bình phương trung bình $\frac{1}{m}\sum_k (y^0_k - \hat f(x^0_k))^2$. Với một bộ phân loại, mất mát bằng $0$ cho một nhãn đúng và bằng $1$ cho một nhãn sai. Khi đó sai số kiểm tra là tỉ lệ phân loại sai trên dữ liệu mới, và số lỗi trên một tập kiểm tra gồm $m$ cặp ước lượng $m$ lần tỉ lệ đó. Chương 5 gọi số đếm này là số lỗi kiểm tra (@sec:clf-opening).

## Sai số huấn luyện và sai số kiểm tra theo bậc

@fig:msel-fits cho thấy ba trong số các mô hình khớp, và @fig:msel-opening cho cả hai sai số với các bậc từ 1 đến 12.

::: figure fig:msel-fits {fig=c5-msel-fits width=0.85}
Các đa thức bậc 1, 3 và 12 khớp mức tiết kiệm nhiên liệu theo mã lực, được khớp với 50 xe huấn luyện (màu đậm). 342 xe kiểm tra có màu xám. Đường cong bậc 12 uốn về phía từng xe huấn luyện riêng lẻ, và giữa 180 và 200 mã lực nó vượt ra ngoài khung hình, với 433 dặm trên một galông ở 195 mã lực. Quá 200 mã lực nó rơi xuống dưới khung hình.
:::

Sai số huấn luyện giảm ở mọi bước, từ 25.4 ở bậc 1 xuống 17.2 ở bậc 12. Nó buộc phải giảm: các cột của bậc $d$ nằm trong số các cột của bậc $d + 1$, nên mô hình khớp lớn hơn làm được mọi điều mà mô hình khớp nhỏ hơn làm được. Sai số kiểm tra giảm từ 24.5 ở bậc 1 xuống 19.1 ở bậc 2. Sau đó nó tăng ở mọi bước: 19.5 ở bậc 3, 5268 ở bậc 8 và $6.6 \cdot 10^{8}$ ở bậc 12.

Các sai số lớn đến từ hai đầu. Ở 200 mã lực, giá trị lớn nhất trong dữ liệu huấn luyện, các mô hình khớp bậc 1, 3 và 12 cho 6.8, 11.3 và 10.0 dặm trên một galông. Quá giá trị đó, đường cong bậc 12 rơi xuống $-357781$ ở 230 mã lực, và mười xe trên 200 mã lực mang phần lớn sai số kiểm tra của nó. Giữa các xe huấn luyện nó cũng dao động mạnh: nó đạt 433 ở 195 mã lực, nơi không có xe huấn luyện nào.

Một mô hình khớp bám theo nhiễu của dữ liệu huấn luyện, đến mức một mô hình khớp đơn giản hơn trong cùng họ dự đoán dữ liệu mới tốt hơn, được gọi là bị **quá khớp**. Bậc là một thước đo độ phức tạp. Khi bậc tăng, mô hình khớp có thể bám theo hàm thật nhiều hơn, và cũng bám theo nhiễu nhiều hơn. Sai số huấn luyện thưởng cho cả hai, còn sai số kiểm tra chỉ thưởng cho điều thứ nhất.

## Phần còn lại của chương làm gì

Tập kiểm tra đã chọn bậc 2. Nhưng một tập kiểm tra đã chọn một mô hình thì không còn đo mô hình đó một cách trung thực được nữa, như @sec:rgl-choose đã lưu ý với các mẫu rượu vang. Và thường không có tập kiểm tra nào để dành ra: dữ liệu ít, và mọi hàng đều cần cho phép khớp. Vì vậy phần còn lại của chương ước lượng sai số kiểm tra từ dữ liệu huấn luyện.

::: check chk:msel-opening
1. Một mô hình dự đoán mọi xe bằng mức tiết kiệm nhiên liệu trung bình của các xe huấn luyện. Sai số huấn luyện của nó lớn hơn hay nhỏ hơn sai số huấn luyện của đường thẳng?
2. Vì sao sai số huấn luyện của bậc 12 không thể vượt quá sai số huấn luyện của bậc 11?
3. Mười xe kiểm tra trên 200 mã lực được bỏ khỏi tập kiểm tra. Khi đó bạn có chờ đợi bậc 12 thắng không?
:::
