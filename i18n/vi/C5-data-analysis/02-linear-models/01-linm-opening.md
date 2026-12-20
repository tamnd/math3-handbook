---
title: "Nhiên liệu và khối lượng"
source: content/C5-data-analysis/02-linear-models/01-linm-opening.md
source_hash: "2c8d7de6"
translator: agent
reviewed_by: ""
---

J. R. Quinlan dùng một bảng gồm 398 chiếc xe của các năm sản xuất từ 1970 đến 1982 để so sánh các phương pháp dự báo mức tiết kiệm nhiên liệu [@quinlan1993]. Chương 1 đã nạp bảng này dưới tên Auto MPG. Sáu xe thiếu mã lực, nên trong suốt chương ta dùng 392 xe đầy đủ dữ liệu.

Biến đáp ứng $y$ là mức tiết kiệm nhiên liệu tính bằng dặm trên một galông, viết tắt là mpg. Lượng nhiên liệu một xe dùng cho một quãng đường cố định tỉ lệ với $1/y$, và @sec:linm-diagnostics hỏi thang đo nào hợp với một mô hình tuyến tính hơn.

## Đường thẳng

@fig:linm-opening cho thấy mức tiết kiệm nhiên liệu theo khối lượng. Xe nặng đi được ít dặm hơn trên một galông, và tương quan mẫu là $-0.832$. Gọi $x_i$ là khối lượng của xe $i$ theo đơn vị 1000 pound. Đường bình phương tối thiểu của S22 là đường $b_0 + b_1 x$ làm cho tổng bình phương các khoảng cách theo phương thẳng đứng từ các điểm đến nó nhỏ nhất. Với các xe, đường đó là
$$ \hat y = 46.217 - 7.647\, x . $$ {#eq:linm-line}
Vậy mỗi 1000 pound tăng thêm làm mất trung bình 7.6 dặm trên một galông, và một xe nặng 3000 pound đạt 23.27 theo đường thẳng. Tổng bình phương các phần dư là $\mathrm{RSS} = 7321.2$. So với tổng bình phương toàn phần $\sum_i (y_i - \bar y)^2 = 23819.0$, đường thẳng giải thích được tỉ lệ
$$ R^2 = 1 - \frac{\mathrm{RSS}}{\sum_i (y_i - \bar y)^2} = 0.693 $$
của độ biến thiên, bằng bình phương của hệ số tương quan.

## Nhắc lại mô hình tuyến tính

P2 Chương 10 đặt đường thẳng này vào một khung tổng quát. Một [[linear-regression-model|mô hình hồi quy tuyến tính]] nói rằng
$$ y = X \beta + \varepsilon , $$ {#eq:linm-model}
trong đó $y \in \mathbb{R}^n$ chứa các biến đáp ứng, [[design-matrix|ma trận thiết kế]] $X \in \mathbb{R}^{n \times p}$ chứa các biến hồi quy, $\beta \in \mathbb{R}^p$ chưa biết, và các sai số $\varepsilon$ có trung bình 0 (@def:ols-design-matrix). Với đường thẳng, $X = [\mathbf{1} \ x]$ và $p = 2$. Khi $X$ có hạng $p$, [[least-squares-estimator|ước lượng bình phương tối thiểu]] là
$$ \hat\beta = (X^{\mathsf T} X)^{-1} X^{\mathsf T} y , $$
nghiệm duy nhất của [[normal-equations|hệ phương trình chuẩn]] $X^{\mathsf T} X \hat\beta = X^{\mathsf T} y$ (@thm:normal-equations, @thm:ols-estimator-formula).

Các giá trị khớp là $\hat y = X \hat\beta = H y$, với [[hat-matrix|ma trận mũ]] $H = X (X^{\mathsf T} X)^{-1} X^{\mathsf T}$. P2 đã chứng minh $H$ đối xứng và lũy đẳng với vết $p$, nên nó là [[orthogonal-projection|phép chiếu trực giao]] lên không gian cột của $X$ (@prop:ols-hat-properties). [[residual|Phần dư]] $r = y - \hat y = (I - H) y$ nằm trong [[orthogonal-complement|phần bù trực giao]] của không gian cột, nên $X^{\mathsf T} r = 0$. Khi $X$ có một cột toàn số một, tổng các phần dư bằng 0. @exr:linm-lean chứng minh sự kiện về phần bù này trong Lean.

Không có gì trong @eq:linm-model đòi hỏi các cột của $X$ phải là các số đo thô. Một cột có thể là bất kỳ hàm cố định nào của dữ liệu, chẳng hạn một lũy thừa, một lôgarit, một biến chỉ thị hay tích của hai cột. Mô hình vẫn tuyến tính theo $\beta$, và lý thuyết của P2 vẫn áp dụng được.

## Hai biến dự báo

Mã lực cũng dự báo được mức tiết kiệm nhiên liệu. Đường thẳng của nó là $\hat y = 39.936 - 0.1578\, \text{hp}$ với $R^2 = 0.606$, nhỏ hơn so với khối lượng. Với cả hai biến dự báo, và khối lượng tính bằng 1000 pound,
$$ \hat y = 45.640 - 5.794\, \text{weight} - 0.0473\, \text{hp} , \qquad \mathrm{RSS} = 6993.8 , \quad R^2 = 0.706 . $$ {#eq:linm-two}
Hệ số của khối lượng đổi từ $-7.65$ thành $-5.79$ khi mã lực được đưa vào, vì xe nặng có động cơ lớn. Trong @eq:linm-two, hệ số đó so sánh các xe có cùng mã lực.

## Những gì đường thẳng bỏ sót

Mỗi mục tiếp theo xét một điểm.

- Mô hình khớp phải được tính tốt, và hệ phương trình chuẩn bình phương số điều kiện (@sec:linm-computing).
- Đám mây điểm bị cong, và các đường cong là mô hình tuyến tính trong một cơ sở hàm (@sec:linm-basis).
- Các xe đến từ ba khu vực, và đường thẳng của các khu vực có thể khác nhau (@sec:linm-categorical).
- Các phần dư có một quy luật, và độ phân tán của chúng tăng theo mức tiết kiệm nhiên liệu (@sec:linm-diagnostics).
- Một giá trị xấu có thể kéo một mô hình khớp bình phương tối thiểu đi bất cứ đâu (@sec:linm-robust).
- Một người mua có thể quan tâm đến những xe tệ nhất ở một khối lượng cho trước, chứ không phải xe trung bình (@sec:linm-quantile).

::: check chk:linm-opening
1. @eq:linm-line cho mức tiết kiệm nhiên liệu bao nhiêu với một xe nặng 4000 pound?
2. Vì sao tổng các phần dư của một mô hình có hệ số chặn bằng 0?
3. Vì sao hệ số của khối lượng có thể thay đổi khi mã lực được đưa vào mô hình?
:::
