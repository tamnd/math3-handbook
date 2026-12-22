---
title: "Đo một bộ phân loại"
source: content/C5-data-analysis/05-classification/07-clf-roc.md
source_hash: "dfa5eab2"
translator: agent
reviewed_by: ""
---

Tỉ lệ lỗi tính hai loại lỗi như nhau, và nó phụ thuộc vào một ngưỡng. Phần lớn các bộ phân loại của ta cho một điểm số $s(x)$ và gọi lớp 1 khi $s(x) > c$: xác suất hậu nghiệm của LDA, bộ dự báo tuyến tính $x^T \hat\beta$, tỉ lệ láng giềng ác tính. Mục này đo chính các điểm số đó.

## Độ nhạy, độ đặc hiệu và đường cong ROC

Ta gọi các khối u ác tính là dương tính. Với một ngưỡng $c$, [[test-sensitivity|độ nhạy]] là tỉ lệ các điểm dương tính có $s > c$, và [[test-specificity|độ đặc hiệu]] là tỉ lệ các điểm âm tính có $s \le c$. Hạ $c$ thì độ nhạy tăng và độ đặc hiệu giảm. Đường cong ROC cho thấy mọi ngưỡng cùng lúc.

::: definition def:clf-roc (Đường cong ROC)
Cho $s_1, \dots, s_n$ là điểm số của các điểm có lớp $y_i \in \{0, 1\}$, với $n_1 \ge 1$ điểm thuộc lớp 1 và $n_0 \ge 1$ điểm thuộc lớp 0. Với một ngưỡng $c$, đặt
$$ F(c) = \frac{\#\{i : y_i = 0, \ s_i > c\}}{n_0} , \qquad T(c) = \frac{\#\{i : y_i = 1, \ s_i > c\}}{n_1} . $$
Ta gọi đường gấp khúc đi qua các điểm $(F(c), T(c))$ theo thứ tự $c$ giảm dần, từ $(0, 0)$ đến $(1, 1)$, là **đường cong ROC**. Một nhóm điểm số bằng nhau cho một đoạn thẳng. Phần diện tích giữa đường này và trục hoành được gọi là **diện tích dưới đường cong ROC** (**AUC**).
:::

::: lean def:clf-roc
:::

$F(c)$ bằng một trừ độ đặc hiệu, tức là tỉ lệ [[false-positive|dương tính giả]], và $T(c)$ là độ nhạy. Cái tên đến từ ngành radar, nơi nó mô tả đặc tính hoạt động của bộ thu (receiver operating characteristic) của một máy dò.

::: algorithm alg:clf-roc (Đường cong ROC và AUC)
Đầu vào: các điểm số $s_i$ với lớp $y_i \in \{0, 1\}$, có mặt cả hai lớp.
1. Sắp xếp các chỉ số theo điểm số giảm dần.
2. Đặt $(x, y) = (0, 0)$ và $A = 0$.
3. Với mỗi nhóm điểm số bằng nhau, theo thứ tự đã sắp, gọi $a$ là số điểm thuộc lớp 1 và $b$ là số điểm thuộc lớp 0 của nhóm. Cộng $\frac{b}{n_0} \big( y + \frac{a}{2 n_1} \big)$ vào $A$, rồi chuyển tới $(x + b / n_0, \, y + a / n_1)$ và ghi lại điểm đó.
4. Trả về các điểm đã ghi và $A$.
:::

Chi phí là $O(n \log n)$, cho bước sắp xếp. Các hàm `ROC` và `Trapezoid` của gói `classify` làm theo các bước này.

## Diện tích như một xác suất

::: theorem thm:clf-auc (AUC đếm các cặp)
AUC bằng
$$ \frac{1}{n_0 n_1} \sum_{i : y_i = 1} \ \sum_{j : y_j = 0} \Big( \mathbf{1}\{s_i > s_j\} + \tfrac12 \mathbf{1}\{s_i = s_j\} \Big) . $$ {#eq:clf-auc}
Vậy nó là xác suất để một điểm dương tính ngẫu nhiên có điểm số cao hơn một điểm âm tính ngẫu nhiên, trong đó các trường hợp bằng nhau được tính là một nửa.
:::

::: proof
Đánh số các nhóm điểm số bằng nhau $g = 1, 2, \dots$ theo thứ tự điểm số giảm dần, và giả sử nhóm $g$ có $a_g$ điểm dương tính và $b_g$ điểm âm tính. Gọi $P_g$ là số điểm dương tính trong các nhóm đứng trước $g$. Đoạn thẳng của nhóm $g$ bắt đầu ở độ cao $P_g / n_1$ và kết thúc ở $(P_g + a_g) / n_1$, trên một bề rộng $b_g / n_0$. Diện tích bên dưới nó là một hình thang,
$$ \frac{b_g}{n_0} \cdot \frac{P_g + a_g / 2}{n_1} = \frac{1}{n_0 n_1} \Big( b_g P_g + \tfrac12 a_g b_g \Big) . $$
Ở đây $b_g P_g$ là số cặp gồm một điểm âm tính trong nhóm $g$ và một điểm dương tính có điểm số cao hơn. Ngoài ra, $a_g b_g$ là số cặp gồm một điểm âm tính và một điểm dương tính cùng nằm trong nhóm $g$. Mỗi cặp gồm một điểm dương tính và một điểm âm tính được đếm đúng một lần, tại nhóm của điểm âm tính. Lấy tổng theo $g$ ta được @eq:clf-auc.
:::

::: lean thm:clf-auc
:::

Tổng trong @eq:clf-auc là thống kê Mann-Whitney chia cho $n_0 n_1$. AUC bằng 1 nghĩa là mọi điểm dương tính đều có điểm số cao hơn mọi điểm âm tính, còn 1/2 là giá trị của một điểm số không mang thông tin. AUC không đổi khi ta áp một hàm tăng ngặt lên các điểm số, nên nó đo thứ hạng chứ không đo các xác suất.

## Bốn bộ phân loại trên các khối u kiểm tra

Ta khớp LDA, QDA, mô hình logistic và 15-NN trên 10 số đo trung bình của 400 khối u huấn luyện, rồi chấm điểm 169 khối u kiểm tra, gồm 59 khối u ác tính và 110 khối u lành tính. Điểm số là xác suất hậu nghiệm $\hat p(x)$ với LDA và QDA, bộ dự báo tuyến tính với mô hình logistic và tỉ lệ ác tính với 15-NN. Mỗi quy tắc dùng ngưỡng $1/2$ trên xác suất của nó. Bảng cho số lỗi tại ngưỡng đó, và @fig:clf-roc vẽ mọi ngưỡng.

| Bộ phân loại | Số lỗi | Độ nhạy | Độ đặc hiệu | AUC |
|---|---|---|---|---|
| LDA | 9 | 0.898 | 0.973 | 0.9844 |
| QDA | 10 | 0.915 | 0.955 | 0.9895 |
| logistic | 12 | 0.949 | 0.918 | 0.9881 |
| 15-NN | 10 | 0.949 | 0.936 | 0.9865 |

::: figure fig:clf-roc {fig=c5-clf-roc width=0.95}
Các đường cong ROC của LDA, QDA, mô hình logistic và 15-NN trên 169 khối u kiểm tra, gồm 59 khối u ác tính và 110 khối u lành tính, với 10 số đo trung bình. Chỉ vẽ góc có tỉ lệ dương tính giả đến 0.4 và độ nhạy từ 0.6 trở lên. Các chấm đánh dấu các ngưỡng của bảng. Các AUC là 0.9844, 0.9895, 0.9881 và 0.9865.
:::

LDA mắc ít lỗi nhất và QDA có AUC lớn nhất. Các chênh lệch chỉ là một hai khối u. Với tỉ lệ lỗi gần 0.06 trên 169 khối u, sai số chuẩn của tỉ lệ vào khoảng $\sqrt{0.06 \cdot 0.94 / 169} = 0.018$, tức ba khối u. Tập kiểm tra không thể xếp hạng bốn bộ phân loại này.

Các đường cong trả lời hai câu hỏi của sàng lọc. Để bắt được cả 59 khối u ác tính kiểm tra, LDA và mô hình logistic cũng phải đánh dấu 31 trong 110 khối u lành tính, QDA 28 và 15-NN 48. Nếu chỉ được đánh dấu nhiều nhất 5 khối u lành tính, LDA và QDA bắt được 56 trong 59 khối u ác tính, mô hình logistic 55 và 15-NN 53. Các ngưỡng này được đọc từ tập kiểm tra, nên các con số là lạc quan, giống như việc chọn $k$ trong @sec:clf-knn cũng lạc quan.

Khi sàng lọc, một bác sĩ sẽ đi dọc đường cong về phía độ nhạy cao hơn, như @prop:clf-cost-threshold nói cho trường hợp chi phí không bằng nhau. Mệnh đề đó cần các xác suất tốt, không chỉ một thứ hạng tốt. Một bộ phân loại được hiệu chuẩn nếu, trong các điểm mà nó cho xác suất $0.8$, khoảng 80 phần trăm là dương tính. AUC không thấy được việc hiệu chuẩn, và 15-NN, với các xác suất chỉ nhận 16 giá trị, là một chỉ dẫn kém cho việc này.

## Những gì ta chưa bàn tới

Cây quyết định, rừng ngẫu nhiên và boosting chia không gian thành các hộp rồi bỏ phiếu. Mạng nơ-ron học các đặc trưng và kết thúc bằng softmax của @def:clf-softmax. Máy vectơ hỗ trợ, bộ phân loại tuyến tính chính còn lại, nằm ở Chương 11 (@sec:krn-svm). Naive Bayes ước lượng mỗi $f_k$ như một tích của các mật độ một chiều. Lý thuyết chặn lỗi kiểm tra bằng lỗi huấn luyện thuộc về C12 Toán học của học máy. Các sách trong phần ghi chú bàn về tất cả những điều này.

::: check chk:clf-roc
1. Đường cong ROC và AUC của một bộ phân loại có điểm số đặt mọi điểm dương tính trên mọi điểm âm tính là gì?
2. Vì sao thay $s$ bằng $e^s$ không làm đổi đường cong ROC?
3. Nếu ngưỡng $c$ nằm dưới mọi điểm số thì độ nhạy và độ đặc hiệu bằng bao nhiêu?
:::
