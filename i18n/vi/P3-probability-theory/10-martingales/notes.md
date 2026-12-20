---
title: Ghi chú
source: content/P3-probability-theory/10-martingales/notes.md
source_hash: "28fceed8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Từ martingale ban đầu chỉ chiến lược gấp đôi của @sec:mart-fair-games. Năm 1937, Paul Lévy nghiên cứu các tổng của những số hạng phụ thuộc có kỳ vọng có điều kiện bằng không theo quá khứ [@levy1937]. Jean Ville cho từ này nghĩa hiện nay trong luận án năm 1939 của ông [@ville1939]. Ở đó ông chứng minh bất đẳng thức cực đại cho các martingale không âm, và chỉ ra rằng các hệ thống đặt cược kiểm tra tính ngẫu nhiên tốt hơn các quy tắc chọn của von Mises.

Năm 1940, Joseph Doob chứng minh các định lý hội tụ đầu tiên [@doob1940]. Cuốn sách năm 1953 của ông [@doob1953] cho lý thuyết hình dạng của nó, với định lý dừng tùy chọn, phân tích Doob, các bất đẳng thức cực đại và $L^p$, và các định lý hội tụ của Chương 11. Năm 1944, Abraham Wald tìm ra đẳng thức của ông cho các kiểm định tuần tự, những kiểm định dừng lại khi dữ liệu đã đủ rõ ràng [@wald1944].

Năm 1963, Wassily Hoeffding chứng minh các cận của ông cho tổng các biến độc lập và ghi nhận rằng chứng minh đó cũng đúng cho các martingale [@hoeffding1963]. Năm 1967, Kazuoki Azuma công bố dạng martingale [@azuma1967]. Năm 1987, Eli Shamir và Joel Spencer dùng nó cho sắc số của một đồ thị ngẫu nhiên [@shamirspencer1987]. Năm 1980, Bob Li tìm ra lập luận sòng bạc của các con bạc cho thời gian chờ một từ [@li1980], và năm 1981, Leo Guibas và Andrew Odlyzko tìm ra các hàm sinh của cùng bài toán đó [@guibasodlyzko1981].

## Đi tiếp từ đây

Chương 11 chứng minh rằng các martingale bị chặn trong $L^1$ hội tụ hầu chắc chắn, và tính khả tích đều đủ cho định lý dừng tùy chọn. Khi đó bình Pólya có một giới hạn phân phối đều. Chương 12 xây dựng các martingale $f(X_n)$ từ các hàm điều hòa của một xích Markov. Chương 13 chứng minh rằng $B_t$ và $B_t^2 - t$ là các martingale đối với chuyển động Brown. Trong thời gian liên tục, phép biến đổi martingale trở thành tích phân ngẫu nhiên Itô.

## Sách khác

David Williams (1991) xây dựng lý thuyết từ cách diễn giải đặt cược, với nhiều bài tập [@williams1991, Chapters 10 to 14]. Rick Durrett (2019) trình bày lý thuyết với nhiều ứng dụng [@durrett2019, Chapter 4]. Noga Alon và Joel Spencer (2016) dùng các hiệu bị chặn trong tổ hợp [@alon2016, Chapter 7].

## Lean

Mathlib định nghĩa `MeasureTheory.Filtration`, `MeasureTheory.Martingale`, `MeasureTheory.Submartingale` và `MeasureTheory.Supermartingale` bằng kỳ vọng có điều kiện. Một thời điểm dừng là `MeasureTheory.IsStoppingTime`, với giá trị trong `WithTop ℕ`. σ-đại số của nó là `MeasureTheory.IsStoppingTime.measurableSpace`, và `MeasureTheory.stoppedProcess` là quá trình dừng. Phần 1 của @thm:mart-optional-stopping là `MeasureTheory.Submartingale.expected_stoppedValue_mono`, được dùng trong @exr:mart-lean-optional. Phân tích Doob là `MeasureTheory.martingalePart` cộng `MeasureTheory.predictablePart`. Bất đẳng thức cực đại Doob cho các martingale dưới không âm là `MeasureTheory.maximal_ineq`. Bất đẳng thức Azuma là `ProbabilityTheory.measure_sum_ge_le_of_hasCondSubgaussianMGF` [@mathlib2026].
