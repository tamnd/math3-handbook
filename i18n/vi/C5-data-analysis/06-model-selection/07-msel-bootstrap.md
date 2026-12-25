---
title: "Bootstrap cho sai số dự đoán"
source: content/C5-data-analysis/06-model-selection/07-msel-bootstrap.md
source_hash: "02774a5f"
translator: agent
reviewed_by: ""
---

Mục này dùng bootstrap của P2 Chương 9 để ước lượng một sai số dự đoán, và chỉ ra vì sao ước lượng đơn thuần quá nhỏ.

## Ước lượng bootstrap đơn thuần

Một mẫu bootstrap rút ngẫu nhiên có hoàn lại $n$ hàng từ $n$ hàng của dữ liệu (@def:boot-bootstrap-law). Rút $B$ mẫu, và gọi $\hat f^{*b}$ là mô hình khớp trên mẫu $b$. Ước lượng bootstrap đơn thuần của sai số dự đoán đo mỗi mô hình khớp trên các hàng gốc:
$$ \widehat{\operatorname{Err}}_{\text{boot}} = \frac{1}{B} \sum_{b=1}^B \frac{1}{n} \sum_{i=1}^n L\big(y_i, \hat f^{*b}(x_i)\big) . $$
Ước lượng này quá nhỏ. Các hàng gốc đóng vai trò tập kiểm tra, nhưng mỗi mẫu bootstrap chứa nhiều hàng trong số đó, và mô hình khớp $\hat f^{*b}$ đã thấy những hàng này. Bao nhiêu hàng?

::: proposition prop:msel-bootstrap-distinct (Các hàng trong một mẫu bootstrap)
Trong một mẫu bootstrap cỡ $n$, một hàng cho trước xuất hiện với xác suất $1 - (1 - 1/n)^n$. Đây cũng là tỉ lệ kỳ vọng của các hàng phân biệt trong mẫu, và nó tiến tới $1 - 1/e \approx 0.632$ khi $n \to \infty$.
:::

::: proof
Mỗi lần rút trong $n$ lần rút bỏ qua hàng $i$ với xác suất $1 - 1/n$, độc lập với các lần khác. Vậy mọi lần rút đều bỏ qua nó với xác suất $(1 - 1/n)^n$. Số hàng phân biệt là tổng của $n$ biến chỉ thị của các biến cố hàng $i$ xuất hiện, và trung bình của nó là $n(1 - (1 - 1/n)^n)$. Cuối cùng $n \log(1 - 1/n) \to -1$, vì $\log(1 - h)/h \to -1$ khi $h \to 0$, nên $(1 - 1/n)^n \to e^{-1}$.
:::

::: lean prop:msel-bootstrap-distinct
:::

Xác suất này bằng 0.75 với $n = 2$, 0.651 với $n = 10$ và 0.632 với $n = 1000$ (@fig:msel-bootstrap). Phép kiểm thử `TestBootstrap` rút 1000 mẫu cỡ 1000 với hạt giống 1 và thấy tỉ lệ trung bình của các hàng phân biệt nằm trong phạm vi 0.01 quanh 0.632. Vậy khoảng 63 phần trăm các hàng trong ước lượng đơn thuần là những hàng mà mô hình khớp đã thấy.

::: figure fig:msel-bootstrap {fig=c5-msel-bootstrap width=0.85}
Xác suất $1 - (1 - 1/n)^n$ để một hàng cho trước xuất hiện trong một mẫu bootstrap cỡ $n$, theo $n$ từ 1 đến 1000 trên một thang lôgarit. Nó giảm từ 1 tại $n = 1$ về phía giới hạn chấm chấm $1 - 1/e = 0.632$.
:::

## Bỏ ra các hàng đã thấy

Bootstrap bỏ một đo mỗi hàng chỉ trên các mẫu không chứa nó. Gọi $C_i$ là tập các mẫu $b$ không chứa hàng $i$. Khi đó
$$ \widehat{\operatorname{Err}}^{(1)} = \frac{1}{n} \sum_{i=1}^n \frac{1}{\lvert C_i \rvert} \sum_{b \in C_i} L\big(y_i, \hat f^{*b}(x_i)\big) . $$
Giờ đây mỗi hàng là một hàng kiểm tra thực sự đối với các mô hình khớp của nó. Nhưng mỗi mô hình khớp chỉ dùng khoảng $0.632n$ hàng phân biệt, nên nó kém hơn một mô hình khớp trên cả $n$ hàng, và $\widehat{\operatorname{Err}}^{(1)}$ quá lớn. Bộ ước lượng .632 của Efron trộn hai độ chệch này [@efron1983]:
$$ \widehat{\operatorname{Err}}^{(.632)} = 0.368\, \overline{\operatorname{err}} + 0.632\, \widehat{\operatorname{Err}}^{(1)} . $$

## Bình phương tối thiểu trên các mẫu rượu vang

Ta khớp bình phương tối thiểu với mười một phép đo trên 1199 mẫu rượu vang huấn luyện đã chuẩn hóa. Ta rút $B = 200$ mẫu bootstrap từ SplitMix64 với hạt giống 9: mỗi lần rút lấy hàng $\lfloor n u \rfloor$, đếm từ 0, với một số ngẫu nhiên đều $u$. Các ước lượng bootstrap và hai sai số kiểm định chéo là:

| ước lượng | giá trị |
| --- | --- |
| sai số huấn luyện $\overline{\operatorname{err}}$ | 0.412 |
| bootstrap đơn thuần | 0.417 |
| bootstrap bỏ một | 0.427 |
| bộ ước lượng .632 | 0.422 |
| kiểm định chéo 10 phần, hạt giống 6 | 0.423 |
| kiểm định chéo bỏ một | 0.422 |

Sai số trên 400 mẫu rượu vang kiểm tra là 0.436. Bootstrap đơn thuần chỉ dịch khỏi sai số huấn luyện một chút. Bộ ước lượng .632 phù hợp với cả hai loại kiểm định chéo. Tất cả chúng đều nhỏ hơn 0.436.

Với mười hai tham số và 1199 hàng, bình phương tối thiểu quá khớp rất ít, nên mọi ước lượng trung thực đều gần sai số huấn luyện. Với các phép khớp linh hoạt, bootstrap đơn thuần có thể nhỏ hơn sai số thật rất nhiều, như câu hỏi thứ hai của phần tự kiểm tra dưới đây cho thấy.

::: check chk:msel-bootstrap
1. Một mẫu bootstrap của 50 xe huấn luyện được rút ra. Nó chứa khoảng bao nhiêu xe phân biệt?
2. Vì sao $\widehat{\operatorname{Err}}^{(1)}$ của hồi quy 1 láng giềng gần nhất không bằng 0, trong khi ước lượng bootstrap đơn thuần của 1 láng giềng gần nhất lại nhỏ?
3. Bộ ước lượng .632 của một phép khớp có $\hat y = y$ có trung thực không? Hãy tính nó theo $\widehat{\operatorname{Err}}^{(1)}$.
:::
