---
title: "Liên kết: kiểm định phân phối Poisson trên dữ liệu"
source: content/P4-stochastic-processes/05-poisson-processes/08-ppp-link-p2.md
source_hash: "0c2567b2"
translator: agent
reviewed_by: ""
---

Mục này dùng kiểm định khi bình phương của P2 cho các quả bom và các trận động đất. Các chương sau không phụ thuộc vào mục này.

## Các số đếm có tuân theo phân phối Poisson không? {#sec:ppp-count-test link=P2}

[[goodness-of-fit-test|Kiểm định độ phù hợp]] của P2 so sánh các số đếm quan sát được $O_1, \ldots, O_k$ trong $k$ ô với các số đếm kỳ vọng $E_1, \ldots, E_k$ bằng thống kê Pearson $X^2 = \sum_j (O_j - E_j)^2 / E_j$. Khi các xác suất của các ô đã cho trước, $X^2$ có phân phối xấp xỉ $\chi^2(k - 1)$ dưới mô hình (@prop:hyt-pearson-lr). Mỗi tham số được ước lượng từ các số đếm bằng hợp lý cực đại lấy đi thêm một bậc tự do (@prop:hyt-pearson-df).

::: example ex:ppp-clarke-test (Các ô vuông của Clarke)
Mô hình nói rằng $576$ số đếm độc lập với phân phối $\operatorname{Poisson}(\lambda)$, theo @def:ppp-poisson. Có $6$ lớp, và $\lambda$ được ước lượng từ dữ liệu, nên số bậc tự do là $6 - 1 - 1 = 4$. Bảng ở phần mở đầu cho $X^2 = 1.17$. Xác suất của một giá trị lớn hơn dưới $\chi^2(4)$ là $e^{-x/2}(1 + x/2)$ tại $x = 1.169$, tức là $0.883$. Với $5$ bậc tự do, như thể $\lambda$ đã biết, nó sẽ là $0.948$.

Có hai chi tiết cần chú ý. Lớp cuối có số đếm kỳ vọng $1.57$, nhỏ đối với phân phối giới hạn. Khi gộp hai lớp cuối, lớp “từ $4$ trở lên” có các số đếm $8$ và $8.71$. Khi đó $X^2 = 1.018$ với $5 - 1 - 1 = 3$ bậc tự do, và giá trị p là $0.797$. Ngoài ra, @prop:hyt-pearson-df đòi hỏi ước lượng từ các số đếm đã gộp nhóm. Ở đây ước lượng đó là $0.929$, gần với trung bình $0.932$ của các số đếm gốc.
:::

Với các trận động đất có một kiểm định không cần ước lượng tham số nào. Nếu các thời điểm tạo thành một quá trình Poisson thuần nhất thì theo @prop:ppp-conditional, $457$ điểm độc lập và phân phối đều khi biết số lượng của chúng. Vậy các số đếm của $30$ năm có phân phối đa thức với các xác suất bằng nhau $\frac{1}{30}$, nếu bỏ qua sai khác nhỏ giữa năm nhuận và các năm khác.

::: example ex:ppp-quake-test (Động đất theo năm)
Mọi số đếm kỳ vọng đều bằng $457/30 = 15.23$, nên $X^2 = 29 \, s^2 / 15.23 = 24.51$, trong đó $s^2 = 12.87$ là phương sai mẫu của $30$ số đếm. Với $29$ bậc tự do, giá trị p là $0.703$. Thống kê này so sánh phương sai với trung bình, hai đại lượng bằng nhau đối với một phân phối Poisson.

Các độ lớn có thể được kiểm định như các dấu (@ex:ppp-quake-marks). Ta chia bản ghi tại đầu năm $2005$. Trong $15$ năm đầu có $11$ trận động đất với độ lớn từ $8$ trở lên và $217$ trận nhỏ hơn, trong $15$ năm cuối có $19$ và $210$ trận. Nếu các dấu độc lập với các thời điểm và có cùng một phân phối thì đây là một bảng của hai yếu tố độc lập. @prop:hyt-independence-test cho $X^2 = 2.246$ với một bậc tự do, và giá trị p là $0.134$.
:::

Không kiểm định nào trong số này bác bỏ mô hình Poisson. Một giá trị p lớn không phải là một chứng minh cho mô hình, vì hai lý do.

Lý do thứ nhất là lực của kiểm định. Giả sử cường độ là $15.23 - d$ trong các năm xen kẽ và $15.23 + d$ trong các năm còn lại. Phép thử Go mô phỏng $10^4$ bản ghi $30$ năm với mỗi $d$, với hạt giống $7$, và kiểm định ở mức $5$ phần trăm. Kiểm định theo năm bác bỏ trong một tỉ lệ $0.257$ của các lần chạy khi $d = 2$, $0.620$ khi $d = 3$ và $0.918$ khi $d = 4$.

Lý do thứ hai là các số đếm theo cả năm không thể thấy những gì xảy ra trong vài ngày. Trong danh mục, $36$ trong số $456$ khoảng cách giữa các trận động đất kề nhau ngắn hơn một ngày. Phép thử Go đặt $457$ điểm đều độc lập lên $10\,957$ ngày, $20\,000$ lần với hạt giống $8$. Số trung bình các khoảng cách như vậy là $18.62$ và độ lệch chuẩn là $4.10$. Chỉ một lần chạy có từ $36$ khoảng cách trở lên. Vậy các trận động đất lớn đến thành cặp sát nhau thường xuyên hơn mức một quá trình Poisson thuần nhất cho phép. Một cách giải thích là một trận động đất lớn làm các trận khác dễ xảy ra hơn trong một thời gian ngắn, dưới dạng dư chấn. Khi đó các số đếm trên các khoảng rời nhau không độc lập. Mô hình Poisson mô tả được các năm, nhưng thất bại với các giờ.

Ta chọn khoảng cách một ngày sau khi đã xem dữ liệu, nên không nên đọc tỉ lệ chính xác $1/20\,000$ như một giá trị p.

::: check chk:ppp-link-p2
1. Giả sử Clarke đã công bố cường độ $0.93$ trước khi đếm. Kiểm định với $6$ lớp sẽ có bao nhiêu bậc tự do?
2. Kiểm định theo năm cho $X^2 = 24.51$ với $29$ bậc tự do. Một giá trị chẳng hạn như $5$ sẽ gợi ý điều gì?
3. Tại sao kiểm định theo năm của @ex:ppp-quake-test không phát hiện được một cường độ mà mỗi mùa hè cao gấp đôi mỗi mùa đông?
:::
