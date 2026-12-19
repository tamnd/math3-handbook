---
title: Ghi chú
source: content/P3-probability-theory/02-expectation-integral/notes.md
source_hash: "5106a090"
translator: agent
reviewed_by: ""
---

## Lịch sử

Henri Lebesgue xây dựng tích phân của ông trong luận án năm 1902 và trong các bài giảng năm 1904 [@lebesgue1904], và ông chứng minh định lý hội tụ bị trội cho các dãy bị chặn. Năm 1906, Beppo Levi chứng minh rằng tích phân của một chuỗi các hàm không âm bằng chuỗi các tích phân [@levi1906], tức là định lý hội tụ đơn điệu. Cũng năm 1906, Pierre Fatou thêm bổ đề của ông, trong luận án về chuỗi Taylor. Năm 1907, Giuseppe Vitali tìm ra điều kiện liên tục tuyệt đối đều, dưới điều kiện đó giới hạn của các tích phân bằng tích phân của giới hạn. Charles de la Vallée Poussin đưa điều kiện này về dạng có một hàm $G$ trong bài báo dài năm 1915 của ông [@vallee1915].

Aleksandr Lyapunov chứng minh bất đẳng thức giữa các mômen của @prop:pexp-lyapunov năm 1901, như một bước trong chứng minh của ông cho định lý giới hạn trung tâm với các mômen bậc lớn hơn $2$ [@lyapunov1901]. Năm 1933, Kolmogorov biến kỳ vọng thành tích phân Lebesgue theo xác suất [@kolmogorov1933], và từ đó các định lý hội tụ của lý thuyết độ đo trở thành các định lý của xác suất. Sơ đồ các kiểu hội tụ đã là nội dung chuẩn trong các sách của thập niên 1950. Henry Scheffé công bố bổ đề của ông năm 1947, cho các phân phối của thống kê [@scheffe1947]. Phép đổi xác suất bằng một hàm mật độ là định lý Radon-Nikodym của các năm 1913 và 1930, viết bằng ngôn ngữ xác suất. Phép nghiêng mũ bắt nguồn từ công trình của Esscher về bảo hiểm năm 1932 và từ các độ lệch lớn của Cramér năm 1938.

## Đi tiếp từ đây

Chương 3 dùng công thức đổi biến trên các không gian tích để chứng minh rằng kỳ vọng của một tích các biến độc lập bằng tích các kỳ vọng. Chương 4 chứng minh luật mạnh với kỳ vọng hữu hạn, và tính khả tích đều của các trung bình mẫu trong @exr:pexp-ui-sums biến nó thành hội tụ trong $L^1$. Chương 5 nghiên cứu hội tụ theo phân phối, kiểu hội tụ yếu nhất của sơ đồ, và Chương 7 chứng minh định lý giới hạn trung tâm với điều kiện Lindeberg, một điều kiện khả tích đều cho các bình phương. Chương 8 dùng phép nghiêng mũ để chứng minh định lý Cramér. Chương 9 định nghĩa kỳ vọng có điều kiện bằng định lý Radon-Nikodym, và Chương 10 và Chương 11 dùng tính khả tích đều để quyết định khi nào một martingale hội tụ trong $L^1$ và khi nào phép dừng tùy chọn giữ nguyên kỳ vọng.

## Sách khác

Rick Durrett (2019) trình bày tích phân, các bất đẳng thức và các định lý hội tụ trong chương đầu tiên, còn tính khả tích đều nằm ở Mục 4.6 về martingale [@durrett2019, Chapter 1 and Section 4.6]. David Williams (1991) có một chương ngắn và rõ ràng về tính khả tích đều, với chứng minh định lý Vitali từ trường hợp bị chặn [@williams1991, Chapter 13]. Patrick Billingsley (1995) trình bày tích phân, các kiểu hội tụ và bổ đề Scheffé với nhiều ví dụ [@billingsley1995, Sections 15 to 21].

## Lean

Trong Mathlib, kỳ vọng của `X : Ω → ℝ` theo `P : Measure Ω` là tích phân Bochner `∫ ω, X ω ∂P`, và ký hiệu xác suất viết nó là `P[X]`. Công thức đổi biến của @thm:pexp-change-variables là `MeasureTheory.integral_map`, được dùng trong @exr:pexp-lean. Bất đẳng thức Markov là `MeasureTheory.mul_meas_ge_le_integral_of_nonneg`, bất đẳng thức Hölder là `integral_mul_le_Lp_mul_Lq_of_nonneg`, và bất đẳng thức Jensen là `ConvexOn.map_integral_le`. Công thức đuôi là `MeasureTheory.Integrable.integral_eq_integral_meas_lt` và, với tích phân dưới, `MeasureTheory.lintegral_eq_lintegral_meas_lt`.

Các định lý hội tụ là `MeasureTheory.lintegral_iSup` cho hội tụ đơn điệu, `MeasureTheory.lintegral_liminf_le` cho bổ đề Fatou và `MeasureTheory.tendsto_integral_of_dominated_convergence` cho hội tụ bị trội. Tính khả tích đều là `MeasureTheory.UniformIntegrable`, một cấu trúc ghép tính đo được, một chặn trong $L^p$ và `MeasureTheory.UnifIntegrable`, tức là dạng thứ hai của @prop:pexp-ui-forms. Định lý Vitali là `MeasureTheory.tendstoInMeasure_iff_tendsto_Lp_finite`, và `MeasureTheory.tendsto_Lp_finite_of_tendstoInMeasure` là chiều được chứng minh trong @thm:pexp-vitali. Hội tụ theo xác suất là `MeasureTheory.TendstoInMeasure`, và `MeasureTheory.TendstoInMeasure.exists_seq_tendsto_ae` là @prop:pexp-subsequence. Một phép đổi xác suất là `MeasureTheory.Measure.withDensity`, và `integral_withDensity_eq_integral_smul` là phần 1 của @prop:pexp-change-law.
