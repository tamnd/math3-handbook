---
title: "Phân loại các nhóm Lie compact"
source: content/G12-lie-groups/10-compact-classification/index.md
source_hash: "3f38ae7f"
translator: agent
reviewed_by: ""
---

Lấy các cặp quaternion đơn vị, tức là nhóm $SU(2) \times SU(2)$. Tâm của nó chỉ có bốn phần tử, $(\pm1, \pm1)$, và bốn phần tử này tạo thành một nhóm có năm nhóm con. Nếu ta chia cho một trong năm nhóm con đó thì ta được một nhóm compact liên thông. Cả năm kết quả có cùng đại số Lie, và số chiều của nó là $6$. Vậy có bao nhiêu nhóm khác nhau? Câu trả lời nằm trong @fig:ccls-opening: có bốn nhóm, vì hai trong năm nhóm là ảnh gương của nhau.

::: figure fig:ccls-opening {fig=g12-ccls-opening width=1.0}
Năm nhóm con của tâm của $SU(2) \times SU(2)$ và các thương theo chúng. Các điểm tô đặc là các phần tử của nhóm con. Thương thứ hai và thương thứ ba đẳng cấu với nhau, qua phép đổi chỗ hai nhân tử. Vậy đại số Lie của $SU(2) \times SU(2)$ ứng với bốn nhóm compact liên thông.
:::

Hai trong bốn nhóm đó là $SO(4)$ và $SO(3) \times SU(2)$. Cả hai có nhóm cơ bản $\mathbb{Z}/2$ và có tâm cấp $2$, nhưng chúng không đẳng cấu với nhau. Vậy đại số Lie, tâm và nhóm cơ bản cùng với nhau vẫn không xác định nhóm. Thế thì cái gì xác định nó?

Câu trả lời của chương này là một dữ liệu nhỏ trong một dàn. Một xuyến tối đại $T$ có một dàn các đặc trưng và một dàn các nhóm con một tham số đóng. Trong dàn thứ nhất có các nghiệm, trong dàn thứ hai có các đối nghiệm. Hai dàn này cùng với các tập hữu hạn của chúng là dữ liệu nghiệm của $G$. Ta chứng minh rằng dữ liệu nghiệm xác định một nhóm compact liên thông, và mỗi dữ liệu nghiệm đều xuất hiện. Với bốn kiểu ngoại lệ, phần thứ hai dựa trên một định lý của Serre mà A9 phát biểu nhưng không chứng minh. Vậy một danh sách các sơ đồ và các dàn mô tả mọi nhóm compact liên thông.

Mục 10.2 chứng minh rằng một nhóm compact liên thông là tích của một xuyến và các phần đơn, chia cho một nhóm hữu hạn. Mục 10.3 đọc nhóm cơ bản và tâm từ các dàn. Mục 10.4 dựng một dạng compact cho mỗi đại số Lie phức nửa đơn. Các Mục 10.5 và 10.6 định nghĩa dữ liệu nghiệm và chứng minh phép phân loại. Mục 10.7 cho bảng các nhóm đơn. Mục 10.8 dựng một nhóm ngoại lệ bằng tay: $G_2$ là nhóm các phép đối xứng của các số octonion, tức là của một phép nhân trên $\mathbb{R}^8$. Trong Mục 10.9, máy tính tìm các bất biến của một nhóm từ các số nguyên của nó.

Chương 11 dùng dạng compact của Mục 10.4 để nghiên cứu các nhóm không compact.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một nhóm compact liên thông thành tích của một xuyến và một nhóm đơn liên, chia cho một nhóm hữu hạn;
- tính nhóm cơ bản và tâm từ các nghiệm và các đối nghiệm;
- liệt kê mọi nhóm compact liên thông có một đại số Lie cho trước;
- tìm dạng compact của một đại số Lie phức nửa đơn;
- dùng dữ liệu nghiệm để quyết định xem hai nhóm có đẳng cấu với nhau hay không, và tìm đối ngẫu của một dữ liệu nghiệm;
- nhân các số octonion, và giải thích vì sao nhóm đối xứng của chúng có số chiều $14$.

## Kiến thức cần có

Các Chương từ 1 đến 6, Chương 8 và Chương 9. Từ A9 Chương 4: dạng Killing. Từ A9 các Chương từ 6 đến 9: các nghiệm, các hệ nghiệm, các nhóm Weyl và các sơ đồ Dynkin. Từ A9 Chương 11: dàn trọng. Từ G5 Chương 4: các không gian phủ. Từ A4 Chương 9: dạng chuẩn Smith.
