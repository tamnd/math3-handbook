---
title: Ghi chú
source: content/G4-manifolds/05-vector-fields-flows/notes.md
source_hash: "8681d63d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Móc Lie ra đời trước khái niệm đa tạp. Khoảng năm 1840, Jacobi nghiên cứu các hệ phương trình đạo hàm riêng cấp một, và ông lập tổ hợp $A(B(f)) - B(A(f))$ của hai toán tử tuyến tính, trong đó các đạo hàm cấp hai triệt tiêu nhau. Trong cùng bài báo đó, ông chứng minh đồng nhất thức cho ba móc Poisson mà ngày nay mang tên ông. Bài báo được in sau khi ông mất, do Clebsch biên tập [@jacobi1862] (@exr:vff-jacobi).

Lie biến các toán tử này thành hình học. Một phép biến đổi vô cùng bé $Xf = \sum_i \xi_i \, \partial f/\partial x_i$ là một trường vectơ, nhóm một tham số của nó là dòng, và một họ trường sinh ra một nhóm khi họ đó đóng đối với móc Lie. Lie và Engel trình bày lý thuyết này trong ba tập của bộ *Theorie der Transformationsgruppen*, tập đầu in năm 1888 [@lie1888] (@exr:vff-lie). Các dòng giao hoán của @thm:vff-commuting-flows và các móc Lie của phép quay trong @prop:vff-rotation-brackets là một trong những ví dụ đầu tiên của các ông.

Poincaré nghiên cứu các đường cong của một trường trên mặt phẳng và trên các mặt để tìm hình dạng của chúng, không phải công thức của chúng. Trong phần thứ ba của bài báo về các đường cong xác định bởi phương trình vi phân, ông đếm các điểm kỳ dị của một trường trên một mặt theo loại của chúng. Ông tìm ra hệ thức với giống mà @sec:vff-link-g3 nhắc lại [@poincare1885]. Hopf chứng minh định lý tổng quát năm 1927 [@hopf1927]. Các dòng Kronecker của @prop:vff-kronecker mang tên định lý Kronecker năm 1884 về tính trù mật của các bội của một số vô tỉ theo modulo $1$.

## Đi tiếp từ đây

Chương 6 xem $TM$ như một phân thớ vectơ, và một trường vectơ như một lát cắt của nó. Chương này hỏi khi nào $n$ trường có thể là một cơ sở tại mỗi điểm, như trên $S^3$ ở @exr:vff-s3-frame. Chương 7 định nghĩa đạo hàm Lie của các tensor bằng công thức @eq:vff-lie-derivative. Chương 10 chứng minh rằng mỗi trường trên một mặt cầu chiều chẵn có một không điểm. Chương 11 chứng minh định lý Frobenius: một họ trường đóng đối với móc Lie thì tiếp xúc với một họ đa tạp con, điều này mở rộng @thm:vff-flow-box từ một trường lên nhiều trường. Chương 12 tìm các trường bất biến trái của một nhóm Lie, mà móc Lie của chúng là đại số Lie, và nhận ra các móc Lie của @prop:vff-rotation-brackets là các móc Lie của $SO(3)$. N10 nghiên cứu dáng điệu của các dòng khi thời gian dài, xuất phát từ các điểm kỳ dị của @sec:vff-canonical.

## Sách khác

[@lee2013, Chapter 8 and Chapter 9] là nguồn gần nhất với chương này: trường vectơ, móc Lie, đường cong tích phân, dòng, hộp dòng và các dòng giao hoán, với chứng minh sự phụ thuộc trơn trong Phụ lục D của sách. [@tu2011, Chapter 14] trình bày trường vectơ như các phép lấy đạo hàm và móc Lie với ít kiến thức cần có hơn, và làm nhiều ví dụ hơn về đường cong tích phân và dòng địa phương.

Mathlib định nghĩa đường cong tích phân trên đa tạp bằng `IsMIntegralCurve γ v` và dạng địa phương `IsMIntegralCurveAt` của nó [@mathlib2026]. Sự tồn tại địa phương cho một trường trơn trên một đa tạp không biên là `exists_isMIntegralCurveAt_of_contMDiffAt_boundaryless`, tính duy nhất là `isMIntegralCurve_eq_of_contMDiff`, và `exists_isMIntegralCurve_of_isMIntegralCurveOn` dựng một đường cong trên toàn $\mathbb{R}$ từ một thời gian đều, đó là ý của @thm:vff-compact-complete. Móc Lie trên một không gian định chuẩn là `VectorField.lieBracket`, và trên một đa tạp là `VectorField.mlieBracket`, với `mlieBracket_swap` và đồng nhất thức Jacobi `leibniz_identity_mlieBracket_apply`. Kéo lùi của một trường theo một ánh xạ là `VectorField.mpullback`. Mathlib chưa có dòng của trường vectơ trên đa tạp và chưa có định lý hộp dòng.
