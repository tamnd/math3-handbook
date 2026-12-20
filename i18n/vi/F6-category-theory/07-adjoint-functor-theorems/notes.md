---
title: Ghi chú
source: content/F6-category-theory/07-adjoint-functor-theorems/notes.md
source_hash: "403a1bf1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1958, Kan định nghĩa các hàm tử liên hợp [@kan1958], và ông mô tả các giới hạn và đối giới hạn như các liên hợp của hàm tử đường chéo. Câu hỏi ngược lại, khi nào một hàm tử bảo toàn giới hạn có một liên hợp, được Freyd trả lời trong cuốn sách của ông về các phạm trù abel [@freyd1964]. Freyd chứng minh định lý hàm tử liên hợp tổng quát với điều kiện tập nghiệm, và định lý đặc biệt với một tập đối tách, và ông dùng chúng để dựng các vật tự do trong nhiều phạm trù cùng một lúc. @thm:aft-freyd-preorder cũng là của ông. Nó cho thấy điều kiện tập nghiệm là một điều kiện có dạng đúng: một phạm trù đầy đủ không thể nhỏ, trừ trường hợp một tiền thứ tự.

Cùng năm đó, Gaifman và Hales chứng minh độc lập với nhau rằng các đại số Boole đầy đủ không có vật tự do trên một tập đếm được [@gaifman1964; @hales1964]. Kết quả của họ cho một trong những ví dụ tự nhiên đầu tiên về hàm tử bảo toàn giới hạn mà không có liên hợp trái. Các chứng minh sau này của @thm:aft-gaifman-hales dùng phương pháp cưỡng bức của lý thuyết tập hợp, và chúng ngắn hơn.

## Đi tiếp từ đây

Chương 8 bắt đầu từ một phép liên hợp và dựng một đơn tử trên phạm trù đích của liên hợp phải. Với các định lý của chương này, mỗi hàm tử quên của đại số bảo toàn giới hạn và thỏa mãn một chặn về cỡ cho một đơn tử. Với nhóm tự do, các đại số của đơn tử này là các nhóm. Chương 12 dựng bó của một tiền bó như một phản xạ, một liên hợp trái khác của một phép bao hàm.

Gói `aft` tính các liên hợp trái của các ánh xạ giữa các dàn hữu hạn bằng @alg:aft-poset, các vật đầu từ các tập đầu yếu bằng @alg:aft-initial, và các tập nghiệm của các ánh xạ vào các nhóm hữu hạn bằng @alg:aft-solution-set. Các phép thử của nó kiểm tra bao đóng của cả $29$ tôpô trên $3$ điểm, các ánh xạ đơn điệu ngẫu nhiên giữa các dàn nhỏ so với gói `galois`, và các nhóm con của $S_3$ và $S_4$ sinh bởi một hoặc hai phần tử.

## Mathlib

Trong Mathlib [@mathlib2026], điều kiện tập nghiệm của @def:aft-solution-set là `CategoryTheory.SolutionSetCondition`, với tập chỉ số nằm trong một vũ trụ `w` là một tham số. Định lý cần các giới hạn cỡ `w` trong $\mathcal{D}$ và các tập hom nhỏ theo `w`. @thm:aft-general là `isRightAdjoint_of_preservesLimits_of_solutionSetCondition`, và chiều ngược lại của nó là `solutionSetCondition_of_isRightAdjoint`. Phạm trù dấu phẩy $(X \downarrow G)$ là `CategoryTheory.StructuredArrow X G`, và chứng minh đi qua `isRightAdjointOfStructuredArrowInitials`, chính là @lem:aft-comma-initial. @thm:aft-initial là hai bổ đề `has_weakly_initial_of_weakly_initial_set_and_hasProducts`, từ một tập tới một vật, và `hasInitial_of_weakly_initial_and_hasWideEqualizers`, từ một vật tới một vật đầu. Các vật con là `CategoryTheory.Subobject`, một phạm trù lũy thừa tốt là lớp `CategoryTheory.WellPowered`, và một tập đối tách là `CategoryTheory.ObjectProperty.IsCoseparating`. @thm:aft-special là `isRightAdjoint_of_preservesLimits_of_isCoseparating`, và @exr:aft-cocomplete là `hasColimits_of_hasLimits_of_isCoseparating`. Phép liên hợp `stoneCechAdjunction` đi từ các kiểu tới các không gian Stonean, tức các không gian Hausdorff compact không liên thông cực trị, và phản xạ của các không gian vào các không gian Hausdorff compact là `topToCompHaus`.

## Sách khác

[@maclane1998, Chapter V] chứng minh định lý hàm tử liên hợp tổng quát và định lý hàm tử liên hợp đặc biệt, với các bước giống như @thm:aft-general và @thm:aft-special, và trình bày định lý biểu diễn được. [@riehl2016, Chapter 4] phát biểu các định lý với nhiều ví dụ. [@leinster2014, Chapter 6] trình bày mối tương tác giữa các liên hợp, các hàm tử biểu diễn được và các giới hạn, và phát biểu định lý tổng quát.
