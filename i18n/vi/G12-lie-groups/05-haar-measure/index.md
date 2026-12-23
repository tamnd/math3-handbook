---
title: "Độ đo Haar"
source: content/G12-lie-groups/05-haar-measure/index.md
source_hash: "ad9c6fb2"
translator: agent
reviewed_by: ""
---

Một chương trình máy tính phải xoay một quả bóng một cách ngẫu nhiên, sao cho không vị trí nào được ưu tiên. Bạn có thể chọn trục ngẫu nhiên trên mặt cầu, rồi chọn ngẫu nhiên một góc giữa $0^\circ$ và $180^\circ$. Cách này trông có vẻ công bằng, nhưng không phải vậy. Các phép xoay góc nhỏ xuất hiện quá thường xuyên. Với một cách chọn công bằng, góc có mật độ $(1 - \cos\theta)/\pi$ trên $[0, \pi]$, và trung bình của nó khoảng $126.48^\circ$ (@fig:lhaa-opening).

::: figure fig:lhaa-opening {fig=g12-lhaa-opening width=1.0}
Mật độ của góc $\theta$ của một phép quay ngẫu nhiên, với hai phân phối. Đường nét đứt là phân phối với góc đều, có trung bình $90^\circ$. Đường cong liền $(1 - \cos\theta)/\pi$ ứng với phân phối duy nhất không ưu tiên phép quay nào, và trung bình của nó là $126.48^\circ$.
:::

Cách chọn công bằng là một độ đo trên nhóm $SO(3)$ không thay đổi khi ta nhân với một phép quay cố định. Mỗi nhóm Lie có một độ đo như vậy, và nó là duy nhất sai khác một hằng số nhân. Với nó, ta có thể lấy trung bình trên một nhóm compact. Phép lấy trung bình biến một tích vô hướng bất kỳ thành một tích vô hướng mà nhóm bảo toàn. Đó là công cụ cho các chương tiếp theo.

Mục 5.1 và Mục 5.2 dựng độ đo bất biến và chứng minh rằng nó là duy nhất. Mục 5.3 so sánh phép nhân từ bên trái và từ bên phải, Mục 5.4 có các công thức trong tọa độ, và Mục 5.5 chuyển độ đo sang $G/H$. Mục 5.6 lấy trung bình trên một nhóm compact. Mục 5.7 và Mục 5.8 tạo các ma trận trực giao ngẫu nhiên.

## Mục tiêu

Sau chương này, bạn có thể:

- viết ra độ đo Haar trái và độ đo Haar phải của một nhóm Lie trong tọa độ;
- tính hàm modula, và xác định một nhóm có đơn modula hay không;
- xác định $G/H$ có một độ đo bất biến hay không, và lấy tích phân trên $G$ theo hai bước;
- làm cho một tích vô hướng bất biến dưới một nhóm compact;
- xác định một đại số Lie có phải là đại số Lie của một nhóm compact hay không;
- tạo một ma trận trực giao ngẫu nhiên, và kiểm thử chương trình.

## Kiến thức cần có

Từ Chương 1: biểu diễn phụ hợp. Từ Chương 2: đạo hàm của ánh xạ mũ. Từ Chương 3: các nhóm con đóng và đa tạp $G/H$. Từ N6: định lý Fubini, phép đổi biến, và định lý Riesz ở Chương 12. Từ G4: các dạng vi phân và tích phân của chúng. Từ A9: dạng Killing.
