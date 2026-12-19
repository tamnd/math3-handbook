---
title: "Ghi chú"
source: content/N6-measure/12-riesz-representation/notes.md
source_hash: "92a1c569"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1909 Frigyes Riesz chứng tỏ rằng mọi phiếm hàm tuyến tính bị chặn trên $C[a, b]$ là một tích phân Stieltjes $\int f \, d\alpha$ với $\alpha$ có biến phân bị chặn [@riesz1909]. Đây là @thm:bv-riesz của N3. Năm 1913 Johann Radon dựng tích phân theo một hàm tập trên các tập Borel của $\mathbb{R}^n$. Ông biểu diễn các phiếm hàm trên các hàm liên tục trên một tập con compact của $\mathbb{R}^n$ bằng các tích phân như vậy [@radon1913]. Các độ đo của chương này mang tên ông.

Năm 1938 Andrei Markov mở rộng định lý cho các không gian chuẩn tắc, với các hàm tập chính quy chỉ cộng tính hữu hạn [@markov1938]. Năm 1941 Shizuo Kakutani chứng minh nó cho các không gian Hausdorff compact, với các độ đo chính quy cộng tính đếm được, trong công trình của ông về các (M)-không gian trừu tượng [@kakutani1941]. Dạng cho các không gian compact địa phương trong @thm:rmk-riesz là dạng được dùng ngày nay.

Năm 1933 Alfred Haar dựng một độ đo bất biến trên mỗi nhóm compact địa phương có một cơ sở đếm được, bằng cách đếm các tịnh tiến như trong @exr:rmk-haar1933 [@haar1933]. Năm 1940 André Weil chứng minh sự tồn tại và tính duy nhất cho mọi nhóm compact địa phương [@weil1940].

## Đi tiếp từ đây

@thm:rmk-dual đồng nhất không gian đối ngẫu của $C_0(X)$. Một tập sau về giải tích hàm bàn về các không gian đối ngẫu, tôpô yếu-sao, và định lý Banach-Alaoglu. Định lý này làm cho tập các độ đo xác suất trên một không gian compact là compact đối với hội tụ yếu. Trong xác suất, hội tụ yếu của các phân phối là hội tụ theo phân phối, chủ đề của P3 Chương 5.

## Sách khác

[@folland1999, Chapter 7] chứng minh định lý cho các phiếm hàm dương và đối ngẫu của $C_0(X)$, với cùng định nghĩa độ đo Radon. [@folland1999, Chapter 11] chứng minh sự tồn tại và tính duy nhất của độ đo Haar. [@billingsley1995, Section 25] trình bày hội tụ yếu của các độ đo xác suất trên $\mathbb{R}$, với các hàm phân phối như trong @exr:rmk-weak-cdf.

Trong Mathlib, độ đo của @thm:rmk-riesz là `RealRMK.rieszMeasure`, và `RealRMK.integral_rieszMeasure` nói rằng nó biểu diễn phiếm hàm [@mathlib2026]. Instance `RealRMK.regular_rieszMeasure` nói rằng nó chính quy theo nghĩa của `MeasureTheory.Measure.Regular`, và `MeasureTheory.IsFiniteMeasureOnCompacts` là điều kiện thứ nhất của @def:rmk-radon. Không gian $C_c(X)$ là `CompactlySupportedContinuousMap` và $C_0(X)$ là `ZeroAtInftyContinuousMap`. Phần 2 của @thm:rmk-urysohn-lch gần với `exists_continuous_one_zero_of_isCompact`, và @prop:rmk-partition-unity gần với `exists_continuous_sum_one_of_isOpen_isCompact`. @thm:rmk-cc-dense với $p < \infty$ là `MeasureTheory.MemLp.exists_hasCompactSupport_eLpNorm_sub_le`. Kiểu `MeasureTheory.ProbabilityMeasure` mang tôpô của hội tụ yếu, và `MeasureTheory.ProbabilityMeasure.tendsto_iff_forall_integral_tendsto` là @def:rmk-weak-convergence cho các độ đo xác suất. Độ đo Haar là `MeasureTheory.Measure.haarMeasure`, và `MeasureTheory.Measure.haarMeasure_unique` cho tính duy nhất sai khác một hằng số nhân, với các độ đo thuộc lớp `MeasureTheory.Measure.IsHaarMeasure`.
