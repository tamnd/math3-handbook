---
title: Ghi chú
source: content/N6-measure/08-lp-spaces/notes.md
source_hash: "e1610f86"
translator: agent
reviewed_by: ""
---

## Lịch sử

Otto Hölder chứng minh bất đẳng thức của ông cho các tổng hữu hạn năm 1889, như một bất đẳng thức giữa các giá trị trung bình [@holder1889a]. Hermann Minkowski chứng minh bất đẳng thức tam giác cho các tổng lũy thừa bậc $p$ trong cuốn sách của ông về hình học các số [@minkowski1896], nơi các vật thể lồi như các hình cầu đơn vị của @fig:lsp-unit-balls đóng vai trò chính. Johan Jensen đưa ra bất đẳng thức của ông cho các hàm lồi năm 1906 [@jensen1906].

Năm 1907 Ernst Fischer chứng minh rằng $L^2$ đầy đủ [@fischer1907]. Cùng năm đó Frigyes Riesz chứng minh phát biểu tương đương rằng các dãy hệ số bình phương khả tổng của một hệ trực chuẩn đến từ các hàm của $L^2$ [@riesz1907a]. Ông cũng biểu diễn mỗi phiếm hàm tuyến tính bị chặn trên $L^2$ bằng một tích trong [@riesz1907]. Năm 1910 Riesz đưa vào các không gian $L^p$ với $1 < p < \infty$ [@riesz1910]. Ông chứng minh các bất đẳng thức Hölder và Minkowski cho tích phân và tìm ra đối ngẫu của mỗi $L^p$. W. H. Young chứng minh các bất đẳng thức của ông cho tích chập năm 1912 [@young1912].

Phép kiểm tra tính compact của @sec:lsp-compact bắt nguồn từ Kolmogorov năm 1931, cho các hàm trên một tập bị chặn [@kolmogorov1931], và từ M. Riesz năm 1933, cho toàn bộ $\mathbb{R}^n$ [@riesz1933]. [@hancheolsen2010] kể lại lịch sử của nó và đưa ra một chứng minh ngắn.

## Đi tiếp từ đây

Chương 9 dùng @prop:lsp-l2-functional, trong một chứng minh của von Neumann, để tìm mật độ của một độ đo đối với một độ đo khác. Một tập sách sau nghiên cứu các không gian Hilbert và các đối ngẫu của các không gian $L^p$. Trong xác suất, P3 chứng minh rằng kỳ vọng có điều kiện tồn tại bằng một phép chiếu trong $L^2$, và thêm hội tụ theo phân phối vào các kiểu hội tụ của @fig:lsp-modes.

## Sách khác

[@folland1999, Chapter 6] trình bày các không gian $L^p$, cùng với đối ngẫu và nội suy. [@steinshakarchi2005, Chapters 2 and 4] làm việc với $L^1$ và $L^2$ của $\mathbb{R}^n$ và với các không gian Hilbert. [@tao2011, Section 1.5] so sánh các kiểu hội tụ, như trong @fig:lsp-modes. [@billingsley1995, Sections 19 and 20] trình bày $L^p$ và các kiểu hội tụ cho xác suất.

Trong Mathlib [@mathlib2026], chuẩn $\lVert f \rVert_p$ là `MeasureTheory.eLpNorm`, và $L^p$ là `MeasureTheory.Lp`, với `MeasureTheory.MemLp` cho các hàm của nó. Bất đẳng thức Hölder là `ENNReal.lintegral_mul_le_Lp_mul_Lq`, bất đẳng thức Minkowski là `MeasureTheory.eLpNorm_add_le`, và bất đẳng thức Jensen là `ConvexOn.map_integral_le`. Tính đầy đủ của $L^p$ là instance `MeasureTheory.Lp.instCompleteSpace`. Hội tụ theo độ đo là `MeasureTheory.TendstoInMeasure`, và định lý dãy con của Riesz là `MeasureTheory.TendstoInMeasure.exists_seq_tendsto_ae`. Tính trù mật của các hàm liên tục có giá compact là `MeasureTheory.MemLp.exists_hasCompactSupport_eLpNorm_sub_le`. Định lý hình chiếu là `exists_norm_eq_iInf_of_complete_convex`, và biểu diễn Riesz là `InnerProductSpace.toDual`.
