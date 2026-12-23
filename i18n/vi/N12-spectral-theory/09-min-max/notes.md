---
title: "Ghi chú"
source: content/N12-spectral-theory/09-min-max/notes.md
source_hash: "897b8606"
translator: agent
reviewed_by: ""
---

## Lịch sử

Rayleigh chặn trên tần số thấp nhất của một sợi dây bằng tần số của một hình dạng thử, và nhận xét rằng các ràng buộc làm tăng các tần số còn khối lượng thêm vào làm giảm chúng [@rayleigh1877]. Ritz lấy tổ hợp tốt nhất của hữu hạn hàm, đó là phương pháp của @sec:mmax-ritz [@ritz1909]. Fischer phát biểu công thức min-max cho một dạng toàn phương thực vào năm 1905 [@fischer1905]. Weyl chứng minh định luật tiệm cận cho toán tử Laplace năm 1912 [@weyl1912]. Năm 1920, Courant biến nguyên lý min-max thành công cụ cho các toán tử vi phân, với phép so sánh các miền làm nền cho @thm:mmax-bracketing [@courant1920]. Temple tìm ra cận dưới của @thm:mmax-temple năm 1928 [@temple1928], và Kato đưa ra các cận hai phía cùng loại năm 1949 [@kato1949]. Bổ đề đếm mang tên Glazman. Năm 1976, Simon chứng minh rằng các giếng hút yếu có trạng thái liên kết trong một chiều và hai chiều, và tìm ra số hạng chính của năng lượng [@simon1976].

## Đi tiếp từ đây

Chương 10 tìm các trị riêng của hiđrô nói đến trong @thm:mmax-coulomb-infinite. Chương 11 chứng minh định luật Weyl cho toán tử Laplace Dirichlet của một miền bị chặn bằng phép kẹp của @thm:mmax-bracketing. Chương 8 của N11 bắt đầu từ trường hợp giải thức compact. Quyển C3 tính các trị riêng bằng phương pháp Lanczos, và các giá trị của phương pháp này là các giá trị Ritz của @prop:mmax-ritz trên các không gian con Krylov.

## Sách khác

[@reedsimon1978, Sections XIII.1 and XIII.15] chứng minh nguyên lý min-max cho các toán tử bị chặn dưới và phép kẹp Dirichlet-Neumann cho định luật Weyl. [@teschl2014, Section 4.4] chứng minh định lý min-max trong cùng bối cảnh. [@liebloss2001, Chapters 11 and 12] trình bày nguyên lý biến phân, các trị riêng của các toán tử Schrödinger và nguyên tử hiđrô, và [@franklaptevweidl2022, Chapter 1] mở đầu việc nghiên cứu các bất đẳng thức Lieb-Thirring từ nguyên lý biến phân và hàm đếm.

Mathlib có thương Rayleigh `ContinuousLinearMap.rayleighQuotient`, các vectơ riêng tại các cực trị của nó, `IsSelfAdjoint.hasEigenvector_of_isMaxOn`, và trong trường hợp hữu hạn chiều có các mệnh đề `LinearMap.IsSymmetric.hasEigenvalue_iSup_of_finiteDimensional` và `LinearMap.IsSymmetric.hasEigenvalue_iInf_of_finiteDimensional`. Mathlib không có công thức min-max cho trị riêng thứ $k$ của một toán tử bị chặn dưới, không có hàm đếm và không có cận Temple [@mathlib2026]. @exr:mmax-lean-top chứng minh rằng thương Rayleigh lớn nhất của một ánh xạ đối xứng là một trị riêng.
