---
title: Ghi chú
source: content/N7-functional-analysis/05-baire-at-work/notes.md
source_hash: "06c79fdc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Baire chứng minh định lý của ông trong luận án năm 1899, để phân loại các giới hạn của các hàm liên tục [@baire1899]. Năm 1927, Banach và Steinhaus chứng minh nguyên lý bị chặn đều [@banachsteinhaus1927]. Tiêu đề bài báo của họ là sự ngưng tụ các điểm kỳ dị, tức kết quả của @exr:omap-condensation-1927, và ví dụ chính của họ là sự phân kỳ của chuỗi Fourier. Hellinger và Toeplitz đã tìm ra định lý của Mục 5.5 vào năm 1910 cho các ma trận vô hạn, rất lâu trước khi Banach dùng định lý Baire trong giải tích hàm [@hellingertoeplitz1910].

Năm 1929, Banach chứng minh định lý toán tử ngược bị chặn, trong phần thứ hai của bài báo của ông về các phiếm hàm tuyến tính [@banach1929b]. Năm 1930, Schauder chứng minh định lý ánh xạ mở, với phép xấp xỉ liên tiếp của bước 2 [@schauder1930c]. Cuốn sách năm 1932 của Banach tập hợp các kết quả này cùng với định lý đồ thị đóng, và biến định lý Baire thành công cụ chung [@banach1932].

Năm 1933, Pólya chứng minh tiêu chuẩn của @prop:omap-quadrature, và chỉ ra rằng các công thức Newton-Cotes thất bại với một số hàm liên tục [@polya1933]. Năm 1940, Phillips chứng minh rằng $c_0$ không có bù trong $\ell^\infty$ [@phillips1940].

## Đi tiếp từ đây

Mục 7.2 dùng @prop:omap-weakly-bounded để chứng tỏ rằng các dãy hội tụ yếu thì bị chặn. Mục 8.3 chia phổ của một toán tử thành ba phần, và định lý toán tử ngược bị chặn cho thấy ba phần này phủ toàn bộ phổ. Mục 12.3 phát biểu định lý ánh xạ mở và nguyên lý bị chặn đều cho các không gian Fréchet, với cùng cách dùng định lý Baire.

N12 nghiên cứu các toán tử đóng có miền xác định trù mật, chẳng hạn đạo hàm và toán tử vị trí của Mục 5.5, và chứng minh định lý phổ cho chúng. Chứng minh định lý Baire trong G1, Chương 11, đúng trong mọi không gian mêtric đầy đủ, và N3, Chương 9 áp dụng nó cho các hàm thực. Cuốn C1 về giải tích số nghiên cứu các công thức Gauss và chứng minh rằng trọng số của chúng dương.

## Sách khác

[@brezis2011, Chapter 2] chứng minh nguyên lý bị chặn đều, các định lý ánh xạ mở và đồ thị đóng, và xét các không gian con có bù cùng các toán tử không bị chặn. [@folland1999, Section 5.3] chứng minh ba định lý của phạm trù Baire cho các không gian Banach. [@albiackalton2016, Chapter 2] chứng minh rằng $c_0$ không có bù trong $\ell^\infty$, và rằng mỗi không gian Banach khả li là một thương của $\ell^1$.

Mathlib có định lý Banach-Steinhaus dưới tên `banach_steinhaus`, với cận cho các chuẩn là `banach_steinhaus_iSup_nnNorm`, và định lý ánh xạ mở là `ContinuousLinearMap.isOpenMap` [@mathlib2026]. Định lý toán tử ngược bị chặn là `ContinuousLinearEquiv.ofBijective`, và định lý đồ thị đóng là `LinearMap.continuous_of_isClosed_graph`. Các toán tử đóng có miền xác định là `LinearPMap.IsClosed`, định lý Hellinger-Toeplitz là `LinearMap.IsSymmetric.continuous`, và một không gian con có bù là `Submodule.ClosedComplemented`. Bổ đề `ContinuousLinearMap.closed_complemented_range_of_isCompl_of_ker_eq_bot` dùng định lý toán tử ngược bị chặn. Nó chứng tỏ rằng ảnh của một toán tử đơn ánh là đóng nếu ảnh có một phần bù đại số đóng.
