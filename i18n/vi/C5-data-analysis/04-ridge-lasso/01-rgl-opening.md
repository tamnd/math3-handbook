---
title: "Mười một phép đo của một loại rượu vang"
source: content/C5-data-analysis/04-ridge-lasso/01-rgl-opening.md
source_hash: "40ca2bcc"
translator: agent
reviewed_by: ""
---

1599 loại rượu vang đỏ của Chương 1 đi kèm mười một phép đo hóa học và một điểm chất lượng, là giá trị ở giữa của các điểm do ít nhất ba người nếm rượu cho [@cortez2009]. Các điểm trong tệp chạy từ 3 đến 8. Các phép đo có dự đoán được điểm không?

## Một tập kiểm tra

Ta giữ lại 400 mẫu rượu vang làm tập kiểm tra và khớp trên 1199 mẫu còn lại. Bộ sinh SplitMix64 của `examples/C5/cluster` với hạt giống 4 rút một số ngẫu nhiên đều cho mỗi mẫu rượu vang, theo thứ tự trong tệp. 400 mẫu rượu vang có các số nhỏ nhất tạo thành tập kiểm tra. Khi đánh số các mẫu rượu vang từ 1, các mẫu kiểm tra đầu tiên là các hàng 9, 18, 20, 22 và 24 của tệp.

Cho $n = 1199$ và $p = 11$. Từ mỗi cột huấn luyện ta trừ đi trung bình của nó, rồi chia cho thang đo $s_j$ của nó, là căn bậc hai của trung bình các bình phương độ lệch. Số chia là $n$, không phải $n - 1$ như trong @def:dmx-standardized. Vậy mỗi cột $x_j$ của ma trận huấn luyện $X$ có trung bình 0 và $\lVert x_j \rVert^2 = n$, và $X^{\mathsf T} X / n$ là ma trận tương quan. Biến đáp ứng $y_i$ là chất lượng trừ đi trung bình huấn luyện $\bar y = 5.641$ của nó.

Các mẫu rượu vang kiểm tra được chuẩn hóa bằng các trung bình và các thang đo huấn luyện. Một vectơ hệ số $b$ dự đoán $\bar y + z^{\mathsf T} b$ cho một mẫu rượu vang với các phép đo đã chuẩn hóa $z$. Gọi $T$ là tập kiểm tra và $q_i$ là chất lượng của mẫu rượu vang $i$. Sai số kiểm tra của $b$ là
$$ \frac{1}{400} \sum_{i \in T} \big( q_i - \bar y - z_i^{\mathsf T} b \big)^2 . $$ {#eq:rgl-test-error}
Mọi khẳng định về dự đoán trong chương này là một sai số kiểm tra, và không phép khớp nào nhìn thấy các mẫu rượu vang kiểm tra.

## Bình phương tối thiểu

@fig:rgl-opening cho thấy các hệ số bình phương tối thiểu $\hat\beta$ của các mẫu rượu vang huấn luyện, với hai sai số chuẩn về mỗi phía. Các sai số chuẩn dùng $\hat\sigma = 0.645$, với số chia $n - 12$ cho mười một phép đo và hệ số chặn $\bar y$.

Nồng độ cồn có hệ số lớn nhất, 0.317: một mẫu rượu vang có nồng độ cồn cao hơn một đơn vị thang đo thì được nhiều hơn 0.317 điểm, khi các phép đo khác giữ cố định. Tiếp theo là sulphat với 0.167, còn độ axit bay hơi có $-0.196$. Năm thanh cắt qua 0: độ axit cố định, axit citric, đường dư, lưu huỳnh đioxit tự do và khối lượng riêng.

Các thanh rộng nhất là của độ axit cố định, với sai số chuẩn 0.052, và của khối lượng riêng, với 0.047. Hai cột này có các hệ số phóng đại phương sai lớn nhất, 7.78 và 6.24 (@prop:ols-vif). Độ axit cố định có tương quan 0.663 với khối lượng riêng và 0.675 với axit citric. Đây là [[multicollinearity|đa cộng tuyến]] ở mức nhẹ: số điều kiện của $X$ là 7.18, và không hệ số phóng đại nào gần 10.

Trên các mẫu rượu vang kiểm tra, bình phương tối thiểu có sai số 0.436. Dự đoán $\bar y$, với $b = 0$, có sai số 0.635. Vậy các phép đo có ích, nhưng một số trong mười một hệ số có thể chỉ thêm phương sai. Chương này thử hai cách chữa: co mọi hệ số về phía 0 (@sec:rgl-ridge), hoặc đặt một số hệ số bằng đúng 0 (@sec:rgl-lasso). Mỗi cách có một trọng số $\lambda$, và @sec:rgl-choose chọn trọng số đó.

::: check chk:rgl-opening
1. Vì sao hệ số chặn không xuất hiện trong $b$ sau khi quy tâm?
2. Một phép đo được cho theo gam trên lít. Hệ số chuẩn hóa của nó có thay đổi không nếu ta cho phép đo đó theo miligam trên lít?
3. Vì sao các mẫu rượu vang kiểm tra phải dùng các trung bình và các thang đo huấn luyện, chứ không dùng của chính chúng?
:::
