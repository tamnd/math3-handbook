---
title: Ghi chú
source: content/G1-topology/01-spaces-and-bases/notes.md
source_hash: "5fc4089c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Maurice Fréchet, trong luận án năm 1906 của ông, nghiên cứu giới hạn trong các tập trừu tượng: các tập hàm, tập đường cong hay tập điểm, có một khoảng cách hoặc một quy tắc cho giới hạn của dãy [@frechet1906]. Năm 1914, Felix Hausdorff tiến thêm một bước tới một không gian được cho bởi các lân cận [@hausdorff1914]. Các tiên đề (A), (B) và (C) của ông là các tiên đề của @exr:tsp-hausdorff-axioms, và tiên đề (D) của ông tách hai điểm bằng các lân cận rời nhau. Chương 6 nghiên cứu tiên đề đó.

Năm 1922, Casimir Kuratowski lấy bao đóng làm khái niệm cơ bản [@kuratowski1922a]. Bài báo là phần đầu của luận án năm 1920 của ông, và bối cảnh của nó là các tập điểm của không gian Euclid. Ông lấy bốn tính chất của bao đóng làm tiên đề, chính là các tính chất của @def:tsp-kuratowski, và suy ra phần còn lại của lý thuyết tập đóng và tập mở từ chúng. Trong cùng bài báo, ông chứng minh rằng bao đóng và phần bù cho nhiều nhất mười bốn tập, và đưa ra một tập trên đường thẳng cho đúng mười bốn tập, như trong @thm:tsp-fourteen.

Các khoảng nửa mở làm một cơ sở xuất hiện trong một ghi chú ngắn năm 1947 của Robert Sorgenfrey [@sorgenfrey1947]. Ông dùng đường thẳng $\mathbb{R}_{\ell}$ để chỉ ra rằng tích của hai không gian paracompact không nhất thiết paracompact. Hình vuông $\mathbb{R}_{\ell} \times \mathbb{R}_{\ell}$ không thỏa một tiên đề tách của Chương 6.

## Đi tiếp từ đây

Chương 2 định nghĩa ánh xạ liên tục bằng tập mở, và Chương 3 xây dựng các không gian mới từ các không gian cũ, dưới dạng không gian con, tích và thương. Chương 4 nghiên cứu các không gian liên thông, và Chương 6 nghiên cứu các tiên đề tách, với $\mathbb{R}_{\ell}$ và $[0, \omega_1)$ làm các trường hợp thử. Chương 8 thay dãy bằng lưới và bộ lọc, vốn tìm được bao đóng trong mỗi không gian, khác với dãy trong @prop:tsp-cocountable-sequences.

## Sách khác

[@munkres2000, Chapter 2] trình bày cơ sở, tiền cơ sở, tôpô thứ tự và bao đóng theo cùng thứ tự như chương này, với nhiều bài tập. Mathlib định nghĩa một không gian bằng lớp `TopologicalSpace`, với `IsOpen`, `IsClosed`, `closure`, `interior`, `frontier`, `nhds`, `TopologicalSpace.IsTopologicalBasis` và `TopologicalSpace.generateFrom` [@mathlib2026].
