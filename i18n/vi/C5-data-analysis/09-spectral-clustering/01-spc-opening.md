---
title: "Một câu lạc bộ tách làm hai"
source: content/C5-data-analysis/09-spectral-clustering/01-spc-opening.md
source_hash: "2248b1bd"
translator: agent
reviewed_by: ""
---

Từ năm 1970 đến năm 1972, W. Zachary quan sát một câu lạc bộ karate ở một trường đại học. Ông ghi lại những cặp thành viên nào gặp nhau ngoài các buổi tập và các cuộc họp của câu lạc bộ. Trong thời gian nghiên cứu, huấn luyện viên và người quản lý của câu lạc bộ bất đồng về giá các buổi tập. Câu lạc bộ tách làm hai, và Zachary ghi lại câu lạc bộ mà mỗi thành viên gia nhập [@zachary1977]. Tệp `karate-edges.csv` chứa 78 mối quan hệ giữa 34 thành viên, và `karate-members.csv` chứa câu lạc bộ của mỗi thành viên.

## Dữ liệu dưới dạng một đồ thị

Đánh số các thành viên từ 1 đến 34, như trong bài báo. Thành viên 1 là huấn luyện viên, với 16 mối quan hệ, và thành viên 34 là người quản lý, với 17 mối quan hệ. Sau khi tách, 17 thành viên ở câu lạc bộ của huấn luyện viên và 17 ở câu lạc bộ của người quản lý. Đồ thị có một đỉnh cho mỗi thành viên và một cạnh cho mỗi mối quan hệ. Nó liên thông.

Ma trận Laplace của A1 là $L = D - A$, trong đó $A$ là ma trận kề và $D$ là ma trận đường chéo của các bậc (@def:graph-laplacian). Các trị riêng của nó là $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_{34}$. Một vectơ riêng đơn vị ứng với $\lambda_2$ là một vectơ Fiedler, và $\lambda_2$ là độ liên thông đại số của D3 (@def:gmx-algebraic-connectivity). Với câu lạc bộ, $\lambda_2 = 0.4685$, $\lambda_3 = 0.9092$ và $\lambda_{34} = 18.1367$.

@fig:spc-fiedler vẽ 34 phần tử của vectơ Fiedler theo thứ tự tăng dần. Ta cố định dấu của nó sao cho thành viên 1 có phần tử âm. Bảng đếm các thành viên theo dấu của phần tử của họ và theo câu lạc bộ mà họ gia nhập.

::: figure fig:spc-fiedler {fig=c5-spc-fiedler width=0.95}
34 phần tử của vectơ Fiedler của câu lạc bộ karate, theo thứ tự tăng dần, với hình tròn cho câu lạc bộ của huấn luyện viên và hình vuông cho câu lạc bộ của người quản lý. Mười lăm phần tử âm và 19 phần tử dương. Hai phần tử được đánh dấu bằng vòng tròn, của các thành viên 3 và 9, dương nhưng thuộc câu lạc bộ của huấn luyện viên. Phần tử nhỏ nhất, $-0.4228$, thuộc về thành viên 17.
:::

| dấu của phần tử | câu lạc bộ của huấn luyện viên | câu lạc bộ của người quản lý |
| --- | --- | --- |
| âm | 15 | 0 |
| dương | 2 | 17 |

Dấu xếp sai hai thành viên, 3 và 9, và cả hai đều có phần tử gần 0. Thành viên 3 có phần tử 0.0232 và có quan hệ với sáu thành viên của câu lạc bộ của huấn luyện viên và bốn thành viên của câu lạc bộ của người quản lý, trong đó có thành viên 9. Thành viên 9 có phần tử 0.0516 và có quan hệ với hai thành viên của câu lạc bộ của huấn luyện viên và ba thành viên của câu lạc bộ của người quản lý. Một thành viên gần 0 là một thành viên nằm giữa các nhóm, và đồ thị không thể xếp nó một cách chắc chắn.

## Vì sao lại là dấu của một vectơ riêng

Dạng toàn phương của ma trận Laplace là $f^{\mathsf T} L f = \sum_{\{i, j\} \in E} (f_i - f_j)^2$ (@prop:laplacian-form). Các vectơ hằng cho giá trị 0, và vectơ Fiedler cho giá trị nhỏ nhất trong các vectơ đơn vị trực giao với chúng (@eq:gmx-fiedler-min). Vì vậy nó gán các giá trị gần nhau cho hai đầu của mỗi cạnh, nhưng nó vẫn phải thay đổi, vì nó có trung bình 0 và độ dài 1. Một đồ thị có hai nhóm dày đặc và ít cạnh giữa chúng làm điều này tốt nhất: một giá trị trên mỗi nhóm, và một bước nhảy qua số ít cạnh nằm giữa. Khi đó dấu cho ta đọc ra các nhóm.

@sec:spc-cuts làm cho điều này chính xác. Phép chia tốt nhất thành hai nhóm với một độ cân bằng cho trước là một bài toán tổ hợp khó, và vectơ Fiedler giải một phép nới lỏng của nó. Phép chia theo dấu cắt 10 mối quan hệ, còn phép chia mà các thành viên đã chọn cắt 11.

## Từ điểm đến đồ thị

Phần lớn dữ liệu đến dưới dạng điểm, không phải đồ thị. Chương 7 phân cụm các điểm theo khoảng cách của chúng tới các tâm, và @fig:kmc-rings cho thấy hai vành mà k-means không thể tách ra. Mỗi điểm của một vành gần các điểm khác của cùng vành đó, và hai vành ở xa nhau. Một đồ thị nối mỗi điểm với các láng giềng gần của nó có hai vành là hai thành phần liên thông. Ma trận Laplace thấy các thành phần này trong không gian null của nó (@thm:laplacian-components).

::: check chk:spc-opening
1. Đồ thị của câu lạc bộ có 34 đỉnh và 78 cạnh. Hãy tìm tổng các bậc và vết của $L$.
2. Vì sao vectơ Fiedler của một đồ thị liên thông có các phần tử mang cả hai dấu?
3. Đổi dấu vectơ Fiedler của câu lạc bộ. Khi đó dấu xếp sai những thành viên nào?
:::
