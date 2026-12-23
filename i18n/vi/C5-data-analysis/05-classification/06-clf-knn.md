---
title: "Các láng giềng gần nhất"
source: content/C5-data-analysis/05-classification/06-clf-knn.md
source_hash: "77ec6575"
translator: agent
reviewed_by: ""
---

Cách thứ ba để ước lượng bộ phân loại Bayes không dùng mô hình nào cả. Các điểm gần $x$ hẳn có hậu nghiệm $p_k(x)$ xấp xỉ như nhau, nên các lớp của những điểm huấn luyện gần $x$ ước lượng được nó.

## Quy tắc

::: definition def:clf-knn (Bộ phân loại k láng giềng gần nhất)
Cho $x_1, \dots, x_n$ là các điểm huấn luyện với các lớp $y_1, \dots, y_n$, và cho $1 \le k \le n$. Với một điểm mới $x$, hãy sắp các điểm huấn luyện theo khoảng cách Euclid của chúng tới $x$, phá thế hòa theo chỉ số, và gọi $N_k(x)$ là $k$ điểm đầu tiên. Khi đó **bộ phân loại k láng giềng gần nhất** (**k-NN**) gán cho $x$ lớp xuất hiện nhiều nhất trong $N_k(x)$. Nếu cuộc bỏ phiếu này hòa, phần thắng thuộc về lớp có điểm gần nhất trong $N_k(x)$ trong số các lớp đang hòa.
:::

::: lean def:clf-knn
:::

Với hai lớp, tỉ lệ $\hat p(x)$ của lớp 1 trong $N_k(x)$ ước lượng $p(x)$, và quy tắc chọn lớp 1 khi $\hat p(x) > 1/2$, bỏ qua các trường hợp hòa. Với $k = 1$, quy tắc chép lại lớp của điểm huấn luyện gần nhất.

::: algorithm alg:clf-knn (Bộ phân loại k láng giềng gần nhất)
Đầu vào: các điểm huấn luyện $x_i \in \mathbb{R}^p$ với các lớp $y_i$, một số $k \le n$, một điểm mới $x$.
1. Với mỗi $i$, tính $d_i = |x - x_i|^2$.
2. Sắp các chỉ số theo $d_i$, phá thế hòa theo chỉ số, và giữ lại $k$ chỉ số đầu tiên.
3. Đếm số phiếu cho mỗi lớp trong $k$ điểm được giữ lại.
4. Trả về lớp có nhiều phiếu nhất. Nếu nhiều lớp hòa nhau, trả về lớp có điểm đầu tiên đứng sớm nhất theo thứ tự của bước 2.
:::

Không có gì để khớp, nhưng mỗi điểm mới tốn $O(n p)$ phép tính cho các khoảng cách và $O(n \log n)$ cho việc sắp xếp. Hàm `KNN` của gói `classify` làm theo các bước này.

## Chọn k

@fig:clf-knn cho thấy tác động của $k$. Với $k = 1$, biên quyết định uốn lượn quanh mọi điểm huấn luyện, và sai số huấn luyện bằng 0. Khi $k$ tăng, biên quyết định trơn hơn và gần biên Bayes hơn. Trên 2000 điểm mới từ cùng phân phối (hạt giống 20260604), số lỗi kiểm tra là 407 với $k = 1$, 326 với $k = 5$ và 304 với $k = 25$, còn số lỗi huấn luyện là 0, 21 và 24. Sai số Bayes của phân phối này là $\Phi(-1.5/\sqrt 2) = 0.1444$, khoảng 289 lỗi trên 2000.

::: figure fig:clf-knn {fig=c5-clf-knn width=0.95}
Các miền k-NN với $k = 1$, 5 và 25 (từ trái sang phải) trên dữ liệu mô phỏng (hạt giống 20260504). Lớp 0 có 100 điểm (chấm đặc), phân phối chuẩn với trung bình $(0, 0)$ và hiệp phương sai $I$, và lớp 1 có 100 điểm (chấm rỗng), phân phối chuẩn với trung bình $(1.5, 1.5)$ và hiệp phương sai $I$. Phần tô bóng được xếp vào lớp 1. Đường nét đứt là biên Bayes $x_1 + x_2 = 1.5$.
:::

Một $k$ nhỏ bám theo nhiễu của tập huấn luyện, còn một $k$ lớn lấy trung bình trên những miền mà $p(x)$ thay đổi. Trong trường hợp giới hạn $k = n$, quy tắc xếp mọi điểm vào lớp chiếm đa số. Ngay cả $k = 1$ cũng không vô vọng, như Cover và Hart đã chỉ ra.

::: proposition prop:clf-cover-hart (Cover và Hart) {lean="none: Mathlib has no convergence of the nearest neighbour in a sample to the query point, on which the limit of the 1-NN error rests"}
Giả sử các cặp huấn luyện là các bản sao độc lập của $(X, Y)$, với hai lớp, hậu nghiệm $p(x)$ và một phân phối bất kỳ của $X$ trên $\mathbb{R}^p$. Khi $n \to \infty$, tỉ lệ lỗi kỳ vọng của bộ phân loại 1-NN tiến tới $R_{\mathrm{NN}} = E[2 p(X) (1 - p(X))]$, và
$$ R^* \le R_{\mathrm{NN}} \le 2 R^* (1 - R^*) \le 2 R^* . $$
:::

Cover và Hart đã chứng minh giới hạn này cho các mật độ lớp liên tục hầu khắp nơi, còn trường hợp tổng quát có trong [@devroye1996, Chapter 5]. Ở đây ta không chứng minh nó; @exr:clf-cover-hart suy ra các cận từ nó. Điểm mới và láng giềng gần nhất của nó có hậu nghiệm gần như bằng nhau, và quy tắc sai khi hai lớp của chúng, được rút độc lập, khác nhau. Điều đó có xác suất $2 p (1 - p)$. Trong mô phỏng, sai số kiểm tra 0.2035 của 1-NN nằm giữa $R^* = 0.1444$ và $2 R^* (1 - R^*) = 0.2471$.

## Thang đo và số chiều

Khoảng cách phụ thuộc vào đơn vị đo. Trên 10 số đo trung bình của các khối u theo đơn vị gốc, diện tích chạy từ 143.5 đến 2501 còn độ trơn chạy từ 0.05 đến 0.16. Vì thế diện tích quyết định gần như mọi khoảng cách. Trên các khối u kiểm tra, k-NN mắc các lỗi sau:

| $k$ | 1 | 3 | 5 | 9 | 15 | 25 | 51 |
|---|---|---|---|---|---|---|---|
| đã chuẩn hóa | 14 | 13 | 12 | 10 | 10 | 9 | 7 |
| đơn vị gốc | 26 |  | 17 |  | 17 |  |  |

Chuẩn hóa bằng các trung bình và độ lệch chuẩn của tập huấn luyện (@def:dmx-standardized) giảm số lỗi của 1-NN từ 26 xuống 14. Không nên dùng bảng này để chọn $k$: một $k$ được chọn trên tập kiểm tra làm cho sai số kiểm tra của nó quá lạc quan. Chọn $k$ một cách trung thực là việc của kiểm định chéo trong chương sau.

Các chữ số viết tay có 64 điểm ảnh, và @sec:dmx-dimension đã cảnh báo rằng trong số chiều cao các khoảng cách có thể trông như nhau cả. Với các chữ số viết tay thì không: trung vị của tỉ số giữa khoảng cách lớn nhất và khoảng cách nhỏ nhất là 4.12, so với khoảng 1.61 cho các tọa độ đều độc lập. Vậy các láng giềng gần nhất hẳn sẽ hiệu quả, và quả thật như vậy. Với cách chia của @sec:clf-irls, 1-NN mắc 7 lỗi trên 597 chữ số kiểm tra, ba trong số đó là chữ số tám bị đoán thành một. 3-NN và 5-NN mỗi cái mắc 9 lỗi. Quy tắc đơn giản này thắng mô hình logistic đa thức với 23 lỗi của nó, vì biên giữa các chữ số rất xa với tuyến tính theo các điểm ảnh.

::: check chk:clf-knn
1. Vì sao sai số huấn luyện của 1-NN luôn bằng 0 khi không có hai điểm huấn luyện nào trùng nhau?
2. k-NN với $k = n$ dự đoán gì?
3. Nếu $R^* = 0.05$, @prop:clf-cover-hart cho phép $R_{\mathrm{NN}}$ nằm trong khoảng nào?
:::
