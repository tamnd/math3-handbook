---
title: Không gian thương
source: content/A2-advanced-linear-algebra/02-quotients/index.md
source_hash: "b7e102a4"
translator: agent
reviewed_by: ""
---

Cho $W$ là một đường thẳng qua gốc tọa độ trong mặt phẳng. Các đường thẳng song song với $W$ phủ kín mặt phẳng, và mỗi điểm nằm trên đúng một đường trong số đó. @fig:quo-opening vẽ năm đường như vậy. Một đường thẳng thứ hai $L$ qua gốc tọa độ, khác $W$, cắt mỗi đường song song tại đúng một điểm. Vậy các đường song song tương ứng với các điểm của $L$, và theo một nghĩa chính xác, tập các đường song song là một đường thẳng. Chương này làm cho nghĩa đó trở nên chính xác. Các đường song song là các lớp kề của $W$, chúng tạo thành một không gian vectơ $V/W$, và sự tương ứng với $L$ là một đẳng cấu.

::: figure fig:quo-opening {fig=a2-quo-opening width=0.85}
Mặt phẳng được cắt thành các đường thẳng song song với $W$, bao tuyến tính của $(2, 1)$. Mỗi đường song song là một lớp kề $v + W$. Đường thẳng đứng $L$ cắt mỗi lớp kề đúng một lần. Các điểm $v$ và $v'$ nằm trên cùng một lớp kề, nên $v + W$ và $v' + W$ là hai tên gọi của cùng một phần tử của $\mathbb{R}^2/W$.
:::

Một không gian thương quên đi phần của một vectơ nằm trong $W$. Nó là công cụ cho các mệnh đề có dạng “$T$ là đơn ánh khi ta bỏ qua hạt nhân của nó”, và nó cho các công thức số chiều của A1 một chứng minh chung. Nó cũng không cần lựa chọn: một phần bù của $W$, thứ mà A1 và Chương 1 dùng cho cùng mục đích, phải được chọn ra, còn $V/W$ chỉ phụ thuộc vào $V$ và $W$. Đó là lý do không gian thương, chứ không phải phần bù, được mang sang vành, nhóm và môđun trong các tập sau.

Chương này định nghĩa lớp kề và không gian thương, chứng minh tính chất phổ dụng và ba định lý đẳng cấu, và đo kích thước của $W$ bên trong $V$ bằng đối chiều của nó. Chương kết thúc với dãy khớp, một cách viết gọn các công thức số chiều.

## Mục tiêu

Học xong chương này, bạn có thể:

- quyết định khi nào hai lớp kề $u + W$ và $v + W$ bằng nhau, và mô tả các lớp kề của đường thẳng và mặt phẳng;
- định nghĩa không gian thương $V/W$ và ánh xạ thương, và chứng minh rằng các phép toán trên lớp kề được xác định tốt;
- tính toán trong $F^n/W$ với một dạng chuẩn cho mỗi lớp kề;
- dùng tính chất phổ dụng để định nghĩa ánh xạ trên $V/W$, và chứng minh các định lý đẳng cấu thứ nhất, thứ hai và thứ ba;
- tìm đối chiều của một không gian con, kể cả trong trường hợp vô hạn chiều;
- kiểm tra rằng một dãy ánh xạ tuyến tính là khớp, và dùng dãy khớp để đếm số chiều.

## Kiến thức cần có

Từ A1 bạn cần [[subspace|không gian con]], [[subspace-sum|tổng của các không gian con]] (Chương 4), [[basis|cơ sở]] và [[dimension|số chiều]] (Chương 5), và [[kernel|hạt nhân]], [[image|ảnh]] cùng định lý hạng và số khuyết (Chương 6). Từ tập sách đi kèm về chứng minh, bạn cần [[equivalence-relation>|quan hệ tương đương]] và [[quotient-set>|tập thương]] (Chương 6). Từ Chương 1 bạn cần cơ sở của không gian vô hạn chiều và [[hom-space|không gian các ánh xạ tuyến tính]].
