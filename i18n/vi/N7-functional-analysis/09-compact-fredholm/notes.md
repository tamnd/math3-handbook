---
title: Ghi chú
source: content/N7-functional-analysis/09-compact-fredholm/notes.md
source_hash: "3be91edc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1903, Fredholm giải các phương trình tích phân loại hai với nhân liên tục bằng các chuỗi định thức [@fredholm1903]. @exr:fred-fredholm1903 đi theo định thức của ông. Năm 1904, Hilbert tìm lại các chuỗi này như giới hạn của các hệ tuyến tính hữu hạn. Ông cũng xét các nhân đối xứng, và khai triển các hàm theo các hàm riêng của chúng [@hilbert1904]. Riesz nghiên cứu phương trình $x - T x = y$ với $T$ compact trên các hàm liên tục với chuẩn max, không dùng tích trong [@riesz1918]. Bổ đề của ông về các phần tử gần trực giao cho lý thuyết của Mục 9.4.

Năm 1930, Schauder chứng minh rằng toán tử liên hợp của một toán tử compact là compact [@schauder1930b]. Trong cùng tập tạp chí đó, ông chứng minh định lý điểm bất động của mình [@schauder1930]. Cùng năm đó, Nyström thay tích phân bằng một công thức cầu phương [@nystrom1930]. Năm 1954, Aronszajn và Smith tìm ra các không gian con bất biến của các toán tử compact [@aronszajnsmith1954], và năm 1973 Lomonosov mở rộng kết quả của họ [@lomonosov1973]. Cũng năm đó, Enflo dựng một không gian Banach khả li không có tính chất xấp xỉ [@enflo1973]. [@pietsch2007] kể lại lịch sử của các toán tử compact và các toán tử Fredholm.

## Đi tiếp từ đây

Chương 10 chứng minh định lý phổ cho các toán tử compact tự liên hợp. Chương đó chéo hóa $K$ bằng các hàm riêng $\sin(n \pi x)$ của Mục 9.6, và đọc ra định lý luân phiên Fredholm từ các trị riêng. Mục cuối của chương đó nối định lý luân phiên của Mục 9.5 với các bài toán biên của N4. N1 đã chứng minh rằng một ánh xạ liên tục từ một đoạn đóng vào chính nó có một điểm bất động (@prop:fixed-point-interval). Đây là định lý Brouwer với $n = 1$, và Mục 9.8 đưa nó lên vô hạn chiều.

## Sách khác

[@brezis2011, Chapter 6] xét các toán tử compact, lý thuyết Riesz-Fredholm và phổ của các toán tử compact, cùng với định lý Schauder về toán tử liên hợp.

Mathlib có các toán tử compact dưới dạng `IsCompactOperator`, và không gian con của chúng là `compactOperator` [@mathlib2026]. Tính chất iđêan là `IsCompactOperator.comp_clm`, còn `isClosed_setOfPred_isCompactOperator` và `isCompactOperator_of_tendsto` cho các giới hạn. Với một toán tử compact trên một không gian Banach, `IsCompactOperator.hasEigenvalue_or_mem_resolventSet` là phần 1 của @thm:fred-spectrum, cùng với `IsCompactOperator.hasEigenvalue_iff_mem_spectrum` và `IsCompactOperator.antilipschitz_of_not_hasEigenvalue`. Các toán tử Fredholm là `ContinuousLinearMap.IsFredholm`, với một hạt nhân có bù trong định nghĩa. Chỉ số của một tích là `ContinuousLinearMap.IsFredholm.index_comp`, còn `ContinuousLinearMap.isOpen_setOfPred_isFredholm` và `ContinuousLinearMap.IsFredholm.eventually_nhds_index_eq` cho @prop:fred-open.
