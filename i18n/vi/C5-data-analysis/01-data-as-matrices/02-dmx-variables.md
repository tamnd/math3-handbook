---
title: "Biến và cách mã hóa"
source: content/C5-data-analysis/01-data-as-matrices/02-dmx-variables.md
source_hash: "c200623f"
translator: agent
reviewed_by: ""
---

Một cột của tệp chim cánh cụt có thể chứa ba loại giá trị. Một [biến định lượng]{.idx} có các giá trị mà ta có thể cộng và trừ, như chiều dài vây tính bằng milimét. Một [biến thứ bậc]{.idx} có các giá trị theo một thứ tự, nhưng các khoảng cách giữa chúng không có độ lớn cố định. Chất lượng của một loại rượu vang đỏ là một điểm từ 0 đến 10 do những người nếm rượu cho, và trong tệp chỉ xuất hiện các điểm từ 3 đến 8. Một [biến phân loại]{.idx} có các giá trị không có thứ tự, như loài hay đảo của một con chim cánh cụt. S13 gọi những giá trị như vậy là [[categorical-data|dữ liệu định tính]].

Một ma trận chứa các con số, nên một cột phân loại phải trở thành các con số trước khi đi vào $X$. Viết các đảo Biscoe, Dream và Torgersen thành 1, 2 và 3 là một lựa chọn tồi. Cách viết đó nói rằng Dream nằm giữa hai đảo kia, và bước từ Biscoe đến Dream bằng bước từ Dream đến Torgersen. Khi đó một khoảng cách hay một mô hình tuyến tính sẽ dùng thứ tự sai này.

## Mã hóa one-hot

::: definition def:dmx-one-hot (Mã hóa one-hot)
Cho một biến phân loại nhận giá trị trong một tập gồm $k$ mức $\{1, \ldots, k\}$, và cho $c_i$ là giá trị của nó tại đối tượng $i$. **Mã hóa one-hot** của biến là ma trận $E \in \{0, 1\}^{n \times k}$ với $e_{ij} = 1$ nếu $c_i = j$ và $e_{ij} = 0$ trong trường hợp ngược lại.
:::

::: lean def:dmx-one-hot
:::

Mỗi hàng của $E$ có đúng một phần tử bằng 1, nên $E \mathbf{1} = \mathbf{1}$. Tổng các cột đếm số đối tượng ở mỗi mức. Với 342 con chim cánh cụt và biến đảo, tổng các cột là 167 cho Biscoe, 124 cho Dream và 51 cho Torgersen. Cả ba khoảng cách giữa hai hàng của $E$ thuộc hai mức khác nhau đều bằng $\sqrt 2$, nên cách mã hóa này không đặt mức nào gần một mức khác hơn.

Các cột của $E$ là các [[indicator-variable|biến chỉ thị]] của các mức. P2 đã dùng chúng làm biến hồi quy và cảnh báo việc dùng đầy đủ các biến chỉ thị bên cạnh một hệ số chặn (@pit:ols-dummy-trap).

::: proposition prop:dmx-one-hot-rank (Hạng của một mã hóa one-hot)
Cho $E \in \{0, 1\}^{n \times k}$ là một mã hóa one-hot trong đó mỗi mức trong $k$ mức xuất hiện ít nhất một lần. Khi đó $E$ có hạng $k$, và ma trận $[\mathbf{1} \ E]$ với $k + 1$ cột cũng có hạng $k$. Nếu ta xóa một cột bất kỳ của $E$, ma trận $[\mathbf{1} \ E']$ còn lại có hạng $k$, nên $k$ cột của nó độc lập.
:::

::: proof
Với mỗi mức $j$, chọn một đối tượng $i_j$ với $c_{i_j} = j$. Các hàng $i_1, \ldots, i_k$ của $E$ tạo thành ma trận đơn vị $k \times k$, nên $E$ có $k$ hàng độc lập và có [[rank-of-matrix|hạng]] $k$. Cột $\mathbf{1}$ bằng $E \mathbf{1}$, một tổng các cột của $E$. Vậy $[\mathbf{1} \ E]$ có cùng không gian cột với $E$, và hạng của nó là $k$. $k + 1$ cột của nó phụ thuộc, với vectơ khác không $(1, -1, \ldots, -1)$ nằm trong không gian null của nó.

Xóa cột $j$ của $E$ và gọi phần còn lại là $E'$. Cột $e_j$ bằng $\mathbf{1} - E' \mathbf{1}$, nên không gian cột của $[\mathbf{1} \ E']$ chứa mọi cột của $E$. Nó lại nằm trong không gian cột của $E$, nên hai không gian bằng nhau và hạng là $k$. Ma trận có $k$ cột, nên các cột đó độc lập.
:::

::: lean prop:dmx-one-hot-rank
:::

Một [[design-matrix|ma trận thiết kế]] cho một mô hình tuyến tính có hệ số chặn và một biến phân loại dùng $k - 1$ biến chỉ thị. Mức mà ta bỏ cột là mức tham chiếu, và hệ số của một mức khác là hiệu giữa trung bình biến đáp ứng của mức đó và của mức tham chiếu. Các giá trị khớp không phụ thuộc vào việc ta bỏ mức nào, vì không gian cột vẫn như cũ. @exr:dmx-one-hot-rank hỏi về hạng khi có hai biến phân loại.

Một số phương pháp cần toàn bộ ma trận $E$. Một khoảng cách giữa các đối tượng không có hệ số chặn, nên nó dùng cả $k$ cột. Nếu ta bỏ một cột, các đối tượng ở mức tham chiếu nằm cách mọi đối tượng khác một khoảng 1, còn các đối tượng ở hai mức khác nằm cách nhau một khoảng $\sqrt 2$. Khi đó mức bị bỏ trông như gần mọi mức khác hơn.

## Năm và đảo của một con chim cánh cụt

Năm của một con chim cánh cụt là một con số, 2007, 2008 hoặc 2009. Là một cột định lượng trong một mô hình tuyến tính, nó cho một hệ số, mức thay đổi của biến đáp ứng sau mỗi năm. Là một cột phân loại, nó cho hai biến chỉ thị và cho phép ba trung bình bất kỳ. Khối lượng cơ thể trung bình của ba năm là 4124.5, 4266.7 và 4210.3 g. Ba trung bình này không nằm trên một đường thẳng. Một biến năm định lượng ép một xu hướng thẳng đi qua chúng, còn một biến năm phân loại khớp chúng một cách chính xác.

Lựa chọn tùy thuộc vào câu hỏi. Ba năm khảo sát thực địa không nói rằng một con chim cánh cụt năm 2010 sẽ nặng hơn, và dữ liệu không thể phân biệt một xu hướng với ba mùa riêng rẽ. Vì vậy ta coi năm là biến phân loại. Đảo không có thứ tự nào cả, nên nó phải là biến phân loại. Khối lượng trung bình trên ba đảo là 4716.0 g trên Biscoe, 3712.9 g trên Dream và 3706.4 g trên Torgersen. Mọi con chim cánh cụt Gentoo đều sống trên Biscoe, nên đảo và loài bị trộn lẫn với nhau. Trong 167 con chim trên Biscoe, 123 con là Gentoo và 44 con là Adelie.

Một biến thứ bậc có thể được xử lý theo cả hai cách. Các điểm rượu vang từ 3 đến 8 xuất hiện 10, 53, 681, 638, 199 và 18 lần. Là một con số, điểm đi vào một mô hình hồi quy với một hệ số góc. Là một phân loại, nó cho năm biến chỉ thị, và các điểm hiếm 3 và 8 nhận các hệ số chỉ dựa trên ít loại rượu. Chương 4 dự đoán điểm như một con số.

::: check chk:dmx-variables
1. Hãy viết mã hóa one-hot của các mức a, b, a, c, b.
2. Một mô hình có hệ số chặn, biến đảo dưới dạng ba biến chỉ thị và chiều dài vây. Vì sao hệ phương trình chuẩn có nhiều hơn một nghiệm?
3. Tháng của một phép đo là biến định lượng, thứ bậc hay phân loại? Hãy nêu lý do cho mỗi lựa chọn.
:::
