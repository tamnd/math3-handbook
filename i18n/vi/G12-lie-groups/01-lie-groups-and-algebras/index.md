---
title: "Các nhóm Lie và các đại số Lie của chúng"
source: content/G12-lie-groups/01-lie-groups-and-algebras/index.md
source_hash: "490cf0c3"
translator: agent
reviewed_by: ""
---

Hãy xoay một cái hộp một chút về phía trước, một chút sang một bên, rồi xoay ngược lại và sang phía bên kia. Nó đã di chuyển, theo một phép xoay nhỏ quanh một trục thứ ba. Làm như vậy với các phép xoay một phần tư vòng, và nó kết thúc ở xa vị trí đầu tiên. @fig:gliea-opening cho thấy cả hai.

::: figure fig:gliea-opening {fig=g12-gliea-opening width=1.0}
Một cái hộp sau bốn phép xoay quanh các trục $x$, $y$, $x$, $y$, cố định trong căn phòng. Vị trí đầu tiên được vẽ nét đứt. (a) Bốn phép xoay góc $90^\circ$. Kết quả là một phép xoay góc $120^\circ$. (b) Bốn phép xoay góc $0.4$ radian. Kết quả là một phép xoay góc $9.0^\circ$, quanh một trục lệch $16^\circ$ so với phương thẳng đứng.
:::

Móc của đại số Lie giải thích phép xoay nhỏ. Cuốn sách này hỏi rằng đại số Lie của một nhóm biết được bao nhiêu về nhóm đó. Chương 12 của G4 đã giới thiệu cả hai. Ở đây ta tập hợp các công cụ và các ví dụ cho phần còn lại của cuốn sách.

Mục 1.1 tính bốn phép xoay. Mục 1.2 liệt kê các nhóm cổ điển, và Mục 1.3 tìm các thành phần của chúng. Các đồng cấu chuyển các sự kiện giữa các nhóm và các đại số (Mục 1.4). Tích nửa trực tiếp dựng các nhóm mới (Mục 1.5). Một nhóm tác động lên đại số Lie của chính nó, và tác động này tìm ra tâm (Mục 1.6). Mục 1.7 xét các nhóm phức, và trong Mục 1.8, một chương trình tìm một đại số Lie từ các phương trình.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm số chiều và đại số Lie của một nhóm bảo toàn một dạng, và nói nó có compact hay không;
- tìm thành phần đơn vị của một nhóm Lie, và chứng minh rằng một nhóm liên thông;
- quyết định khi nào một đồng cấu giữa các nhóm Lie là một đẳng cấu;
- tính đại số Lie của một tích nửa trực tiếp;
- tính $\operatorname{Ad}$ và $\operatorname{ad}$, và dùng chúng để tìm tâm;
- nhận ra các dạng thực của một đại số Lie phức;
- tính một đại số Lie và các bất biến của nó bằng một chương trình.

## Kiến thức cần có

Từ G4: Chương 12, đa tạp con và móc của các trường vectơ. Từ A9: các hằng số cấu trúc và dạng Killing, trong các Chương 1 và 4. Từ A3: tích nửa trực tiếp. Từ A2: định lý phổ.
