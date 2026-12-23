---
title: "Các xuyến tối đại và nhóm Weyl"
source: content/G12-lie-groups/08-maximal-tori/index.md
source_hash: "6774494f"
translator: agent
reviewed_by: ""
---

Chuyển năm tọa độ của một vectơ trong $\mathbb{R}^5$ sang vị trí tiếp theo, và đưa tọa độ cuối cùng lên đầu. Ánh xạ $Q$ này giữ mọi độ dài, và định thức của nó là $1$. Vậy nó là một phép quay. Nhưng nó xoay cái gì, và xoay các góc nào? @fig:mtor-opening cho thấy điều đó: $\mathbb{R}^5$ là tổng của một đường thẳng mà $Q$ giữ cố định và của hai mặt phẳng vuông góc. Trong mặt phẳng thứ nhất, $Q$ xoay một góc $72^\circ$, và trong mặt phẳng thứ hai, một góc $144^\circ$.

::: figure fig:mtor-opening {fig=g12-mtor-opening width=1.0}
Phép dịch vòng $Q$ của các tọa độ của $\mathbb{R}^5$. Các vectơ đơn vị $\mathbf{e}_0, \dots, \mathbf{e}_4$ được chiếu lên hai mặt phẳng mà $Q$ giữ bất biến, và mỗi mũi tên đi từ $\mathbf{e}_j$ đến $Q\mathbf{e}_j = \mathbf{e}_{j+1}$. Bên trái: một phép xoay góc $72^\circ$. Bên phải: một phép xoay góc $144^\circ$.
:::

Mỗi phép quay của $\mathbb{R}^5$ có dạng như vậy. Vậy hai góc đủ để mô tả nó, sai khác cách chọn các trục. Các phép quay với các mặt phẳng đã cố định tạo thành một xuyến $T$ có số chiều $2$ trong nhóm $SO(5)$ có số chiều $10$. Mỗi phần tử của $SO(5)$ liên hợp với một phần tử của $T$. Và hai phần tử của $T$ liên hợp với nhau khi và chỉ khi một nhóm hữu hạn gồm tám phép đối xứng đưa phần tử này đến phần tử kia.

Chương này chứng minh điều tương tự cho mọi nhóm compact liên thông. Mục 8.2 định nghĩa các xuyến tối đại, và Mục 8.3 định nghĩa nhóm hữu hạn $W$ tác động trên một xuyến như vậy. Mục 8.4 chứng minh rằng các liên hợp của một xuyến tối đại lấp đầy nhóm. Chứng minh đếm số lần một ánh xạ phủ $G$. Sau đó ta tìm các tâm hóa tử và các lớp liên hợp. Các Mục 8.6 và 8.7 đưa vào các nghiệm của A9, và chứng minh rằng $W$ là nhóm sinh bởi các phép phản xạ qua các gương của các nghiệm. Mục 8.8 tính tất cả các đối tượng này cho các nhóm cổ điển, và Mục 8.9 để máy tính tìm xuyến.

Chương 9 viết tích phân trên $G$ thành một tích phân trên $T$, và từ đó tìm mọi đặc trưng bất khả quy.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các mặt phẳng và các góc của một phép quay;
- quyết định xem một phần tử của một xuyến có sinh ra một nhóm con trù mật hay không;
- tính nhóm Weyl của một xuyến tối đại, với các nhóm cổ điển thì tính bằng tay;
- nói khi nào hai phần tử của một nhóm compact liên thông liên hợp với nhau;
- đọc các nghiệm, các đối nghiệm và tâm của một nhóm compact từ xuyến của nó;
- tìm một xuyến tối đại và các nghiệm bằng máy tính.

## Kiến thức cần có

Các Chương từ 1 đến 6. Từ G4 Chương 10: bậc của một ánh xạ. Từ A2 Chương 9: các toán tử chuẩn tắc. Từ A9 các Chương từ 6 đến 8: các nghiệm, các hệ nghiệm và các nhóm Weyl của chúng.
