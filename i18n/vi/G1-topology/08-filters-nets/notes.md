---
title: Ghi chú
source: content/G1-topology/08-filters-nets/notes.md
source_hash: "8c323171"
translator: agent
reviewed_by: ""
---

## Lịch sử

E. H. Moore và H. L. Smith đưa ra lý thuyết tổng quát đầu tiên về giới hạn năm 1922 [@moore1922]. Giới hạn của họ chạy theo một tập chỉ số mà ở đó hai chỉ số bất kỳ có một chỉ số đứng sau chung. Các ví dụ của họ gồm giới hạn của một dãy, giới hạn của một hàm tại một điểm và tích phân Riemann. Các dãy Moore-Smith này chính là các lưới của chương này. Tên gọi lưới và định nghĩa lưới con mà ta dùng xuất hiện muộn hơn, với J. L. Kelley năm 1950 [@kelley1950conv]. Kelley đưa vào các lưới phổ dụng, chứng minh rằng mỗi lưới có một lưới con phổ dụng, và nhờ đó cho lưới sức mạnh của siêu lọc.

Henri Cartan đưa vào bộ lọc và siêu lọc trong hai ghi chú ngắn năm 1937 [@cartan1937]. Cartan là một thành viên của nhóm Bourbaki, và Bourbaki đã biến bộ lọc thành ngôn ngữ của giới hạn trong cuốn General Topology của nhóm, mà các chương đầu ra đời năm 1940. Richard Arens đưa ra không gian của @exr:fil-arens năm 1950 [@arens1950], trong một ghi chú về giới hạn của dãy.

## Đi tiếp từ đây

Chương 9 chứng minh định lý Tychonoff bằng siêu lọc: một siêu lọc trên một tích các không gian compact có các ảnh trên các nhân tử hội tụ (@prop:fil-image-ultrafilter, @exr:fil-product-convergence), và do đó nó hội tụ. Cũng chương đó dựng $\beta \mathbb{N}$ như không gian các siêu lọc trên $\mathbb{N}$. Chương 11 định nghĩa các bộ lọc Cauchy và các không gian đều đầy đủ, nơi bộ lọc thay thế dãy Cauchy. Trong F9, phương pháp cưỡng bức (forcing) dựng các mô hình mới của lý thuyết tập hợp từ các bộ lọc generic trên một thứ tự bộ phận.

## Sách khác

[@engelking1989, Section 1.6] trình bày lưới và bộ lọc song song với nhau và kể lại lịch sử. [@munkres2000, Chapter 3] phát triển lưới trong một loạt bài tập bổ sung. Trong Mathlib, mỗi giới hạn là một phát biểu về bộ lọc [@mathlib2026]. Kiểu các bộ lọc là `Filter`, với `Filter.NeBot` cho các bộ lọc không chứa $\emptyset$, và `Filter.Tendsto`, `nhds`, `Filter.map`, `Filter.atTop` và `nhdsWithin` là các tên của @sec:fil-filters. Một điểm tụ của một bộ lọc là `ClusterPt`, và một điểm tụ của một hàm dọc theo một bộ lọc, xem như một lưới, là `MapClusterPt`. Các siêu lọc là `Ultrafilter`, với ảnh `Ultrafilter.map` và phép mở rộng `Ultrafilter.of` một bộ lọc thành một siêu lọc. Các không gian dãy là `SequentialSpace`, với `IsSeqClosed` cho các tập đóng theo dãy, và mỗi `FirstCountableTopology` là một instance của nó. @thm:fil-compact-ultrafilters là `isCompact_iff_ultrafilter_le_nhds`, và phần 3 của @thm:fil-closure-filters cho dãy là `tendsto_nhds_unique`.
