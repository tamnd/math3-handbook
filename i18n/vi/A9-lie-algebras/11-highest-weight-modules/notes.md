---
title: "Ghi chú"
source: content/A9-lie-algebras/11-highest-weight-modules/notes.md
source_hash: "8ad419b1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Élie Cartan đã phân loại các môđun bất khả quy hữu hạn chiều của các đại số Lie đơn trên $\mathbb{C}$ theo trọng cao nhất của chúng vào năm 1913. Ông dựng các môđun của các trọng cơ bản theo từng trường hợp, và ông tìm thấy các môđun khác bên trong các tích tensor. Một cách dựng đại số cho mọi kiểu cùng một lúc dùng đại số bao. Harish-Chandra công bố nó vào năm 1951 [@harishchandra1951]. Nó lấy thương của $U(\mathfrak{g})$ theo một iđêan trái, như trong @exr:hwm-harish-chandra.

Các môđun $M(\lambda)$ có tên từ luận án của Daya-Nand Verma, người đã thông báo các kết quả của nó vào năm 1968 [@verma1968]. Ông chứng minh rằng mỗi đồng cấu khác không giữa hai môđun trong số chúng là đơn ánh (@prop:hwm-verma-injective), và ông tìm ra nhiều đồng cấu như vậy. Bernstein, Gelfand và Gelfand đã chứng tỏ vào năm 1971 rằng không còn đồng cấu nào khác [@bernstein1971]. Công thức năm 1959 của Kostant cho các bội trong $L(\lambda)$ dùng hàm $p$ của @def:hwm-partition-function.

## Đi tiếp từ đây

Các môđun hữu hạn chiều nay đã được biết tên, nhưng ta mới tìm số chiều của chúng trong các trường hợp nhỏ. Chương 12 chứng minh các công thức của Weyl, Freudenthal và Kostant cho các đặc trưng, các số chiều và các bội.

Các trọng trội cũng đánh nhãn các biểu diễn bất khả quy của các nhóm Lie compact. Môđun spin của $\mathfrak{so}_5$ trong @ex:hwm-b2 là một biểu diễn của phủ kép của $SO(5)$.

Trong Mathlib [@mathlib2026] cấu trúc `LieModule.Weight` chứa một hàm trên một đại số Lie lũy linh $H$ có một không gian trọng suy rộng khác không trong một môđun cho trước. Thể hiện `LieModule.Weight.instFinite` nói rằng một môđun Noether không xoắn có hữu hạn trọng. Định lý `LieModule.iSupIndep_genWeightSpace` là tính độc lập mà @exr:hwm-lean dùng. Trong phiên bản mà cuốn sách này kiểm tra, chúng tôi không tìm thấy dàn trọng của một đại số Lie nửa đơn, không tìm thấy môđun Verma và không tìm thấy định lý về trọng cao nhất.

## Sách khác

Humphreys [@humphreys1972] dựng $L(\lambda)$ như một thương của một môđun Verma và chứng minh định lý về trọng cao nhất như chúng tôi làm. Carter [@carter2005] cho một chứng minh tương tự, và ông mô tả các môđun cơ bản của các đại số đơn theo từng kiểu một. Các bài giảng của Etingof [@etingof2024] trình bày chủ đề này cùng với các nhóm Lie. Cuốn sách [@humphreys2008] nói về phạm trù các môđun chứa các môđun Verma và các thương của chúng. Kac [@kac1990] trình bày các môđun trọng cao nhất trên các đại số vô hạn chiều, mà với chúng chỉ một phần của chương này còn đúng.
