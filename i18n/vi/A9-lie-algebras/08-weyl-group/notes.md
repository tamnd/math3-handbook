---
title: "Ghi chú"
source: content/A9-lie-algebras/08-weyl-group/notes.md
source_hash: "b903c8ac"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các tích của những phép phản xạ đơn có trước nhóm này. Killing và Cartan đã dùng chúng vào khoảng năm 1890, nhưng không như các phần tử của một nhóm [@armstrong2009, Section 2.6]. Weyl biến chính nhóm này thành một công cụ trong các bài báo năm 1925 và 1926 của ông về các biểu diễn của các nhóm nửa đơn [@weyl1925], và nhóm mang tên ông. Hawkins theo dõi lịch sử này một cách chi tiết [@hawkins2000].

Coxeter tìm ra mọi nhóm hữu hạn được sinh bởi các phép phản xạ [@coxeter1934]. Không phải nhóm nào trong đó cũng đến từ hệ nghiệm: @exr:wgrp-reflection-groups cho điều kiện. Sau đó Coxeter tính cấp và các trị riêng của các tích $s_1s_2\cdots s_\ell$, và số $h_W$ được đặt tên từ công trình này. Bourbaki lấy tính chất trao đổi làm điểm xuất phát của lý thuyết [@bourbaki1968]. Sách của Humphreys [@humphreys1990] là phần nhập môn chuẩn mực, với các nhóm phản xạ hữu hạn trước và lý thuyết tổng quát sau.

## Đi tiếp từ đây

Chương 9 phân loại các hệ nghiệm bất khả quy. Nó dùng việc hai cơ sở nghiệm của $\Phi$ khác nhau một phần tử của $W$, nên các số nguyên $\langle\alpha_i, \alpha_j\rangle$ không phụ thuộc vào cơ sở nghiệm. Trong Chương 11 nhóm này tác động lên các trọng của một môđun, và buồng cơ bản đóng chứa một trọng của mỗi quỹ đạo. Trong Chương 12 đặc trưng của một môđun bất khả quy là thương của hai tổng trên $W$ với các dấu $(-1)^{\ell(w)}$.

Trong Mathlib [@mathlib2026] nhóm Weyl của một phép ghép cặp nghiệm là `RootPairing.weylGroup`, một nhóm con của các tự đẳng cấu của phép ghép cặp. Tác động của nó trên các nghiệm là `RootPairing.weylGroup_apply_root`. Các phép trình bày có dạng của @thm:wgrp-presentation là `CoxeterSystem`, với độ dài và các nghịch thế của một phần tử. Các số $m_{ij}$ của $E_8$ là ma trận `CoxeterMatrix.E₈`. Việc $W$ có phép trình bày này, việc nó tác động tự do và bắc cầu trên các cơ sở nghiệm, và các số Coxeter chưa có trong Mathlib.

## Sách khác

[@humphreys1972, Chapter III] chứng minh các kết quả của các Mục 8.3 đến 8.5 cho hệ nghiệm trong vài trang. [@humphreys1990, Chapter 1] chứng minh chúng cho mọi nhóm phản xạ hữu hạn, cùng với phép trình bày, và Chương 3 của sách đó xét các bậc và các tích của những phép phản xạ đơn. [@armstrong2009, Chapter 2] là một bài tổng quan với nhiều hình vẽ, và được đọc miễn phí.
