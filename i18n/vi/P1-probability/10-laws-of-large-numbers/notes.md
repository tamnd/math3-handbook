---
title: Ghi chú
source: content/P1-probability/10-laws-of-large-numbers/notes.md
source_hash: "d1be093f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Jakob Bernoulli làm việc khoảng hai mươi năm với định lý nói rằng tần suất của một biến cố trong nhiều phép thử độc lập gần với xác suất của nó. Định lý xuất hiện năm 1713, sau khi ông mất, trong Phần 4 của cuốn sách Ars Conjectandi của ông [@bernoulli1713]. Bernoulli không dừng lại ở giới hạn: ông tính cần bao nhiêu phép thử để tần suất rơi vào một khoảng cho trước với một độ chắc chắn cho trước, và số phép thử ông tính được lớn hơn nhiều so với mức cần thiết. Chebyshev chứng minh luật yếu cho các biến độc lập có phương sai bị chặn năm 1867, bằng bất đẳng thức của Chương 4 [@chebyshev1867]. Aleksandr Khinchin bỏ điều kiện phương sai năm 1929: chỉ cần kỳ vọng hữu hạn là đủ [@khinchin1929].

Luật mạnh bắt đầu với Émile Borel. Năm 1909, ông chứng minh rằng tần suất các chữ số 1 trong các chữ số nhị phân của một số ngẫu nhiên dần về $\frac12$ hầu chắc chắn, và rằng hầu hết mọi số đều chuẩn tắc [@borel1909]. Năm 1917, Francesco Cantelli chứng minh một luật mạnh với mômen bậc bốn, gần với @thm:strong-law-fourth-moment [@cantelli1917]. Năm 1930, Andrey Kolmogorov chứng minh luật mạnh chỉ với kỳ vọng hữu hạn, và ông đưa nó vào cuốn sách năm 1933 của mình [@kolmogorov1933]. Năm 1981, Nasrollah Etemadi tìm ra một chứng minh ngắn chỉ cần tính độc lập từng đôi [@etemadi1981].

Sergei Bernstein đưa ra chứng minh của ông cho định lý Weierstrass năm 1912, trong một bài báo dài hai trang [@bernstein1912]. Các cận mũ ra đời muộn hơn. Năm 1952, Herman Chernoff nghiên cứu tốc độ mũ chính xác của đuôi các tổng, để so sánh các kiểm định thống kê [@chernoff1952]. Cận của @thm:chernoff-bound đã được biết đến trước ông, và nó mang tên ông theo thói quen. Wassily Hoeffding chứng minh bất đẳng thức của mình cho các biến bị chặn năm 1963 [@hoeffding1963]. Phương pháp Monte Carlo được đặt tên bởi Nicholas Metropolis và Stanislaw Ulam, những người đã dùng nó ở Los Alamos, và bài báo năm 1949 của họ là mô tả công khai đầu tiên của phương pháp [@metropolis1949].

## Đi tiếp từ đây

Chương 11 hỏi $\overline{X}_n$ cách $\mu$ bao xa trên thang $\frac{\sigma}{\sqrt n}$, và tìm ra phân phối chuẩn: định lý giới hạn trung tâm. Chương này cũng cho các khoảng sai số cho Monte Carlo ngắn hơn khoảng Hoeffding, nhưng chỉ đúng trong giới hạn. Chương 12 chứng minh một luật số lớn cho xích Markov, nơi các biến phụ thuộc nhau: tỉ lệ thời gian ở một trạng thái dần về xác suất dừng của trạng thái đó. Chương 13 dùng Monte Carlo với các số ngẫu nhiên do máy tính tạo ra.

Giáo trình giải tích N6 chứng minh @thm:strong-law với kỳ vọng hữu hạn, và cho thấy ba kiểu hội tụ là ba trong số các kiểu hội tụ của hàm trong lý thuyết độ đo. Thống kê dùng các luật số lớn để chứng minh rằng các ước lượng hội tụ về giá trị thật, và lý thuyết học máy dùng bất đẳng thức Hoeffding để chặn sai số của một bộ phân loại trên dữ liệu mới.

## Đọc thêm

William Feller (1968) bàn về luật yếu, các phép thử Bernoulli và những ngộ nhận của người đánh bạc với nhiều ví dụ [@feller1968]. Geoffrey Grimmett và David Stirzaker (2020) trình bày đầy đủ các kiểu hội tụ và luật mạnh, với chứng minh bằng phương pháp chặt cụt [@grimmett2020]. Patrick Billingsley (1995) chứng minh định lý số chuẩn tắc của Borel ngay trong mục đầu tiên, và luật mạnh với kỳ vọng hữu hạn ở phần sau [@billingsley1995]. Joseph Blitzstein và Jessica Hwang (2019) trình bày các bất đẳng thức và các luật số lớn với các mô phỏng [@blitzstein2019]. Charles Grinstead và Laurie Snell (1997) trình bày luật số lớn với các chương trình mà bạn đọc có thể chạy [@grinstead1997]. Bài báo năm 1963 của Hoeffding ngắn và dễ đọc [@hoeffding1963].

## Lean

Trong Mathlib, hội tụ theo xác suất là `MeasureTheory.TendstoInMeasure`, và `MeasureTheory.tendstoInMeasure_of_tendsto_ae` là @prop:as-implies-probability. Hội tụ theo phân phối là `MeasureTheory.TendstoInDistribution`. Luật mạnh là `ProbabilityTheory.strong_law_ae`, cho các biến có giá trị trong một không gian Banach, và `ProbabilityTheory.strong_law_ae_real` cho các biến thực, cả hai đều với tính độc lập từng đôi và `ProbabilityTheory.IdentDistrib`. `ProbabilityTheory.strong_law_Lp` cho sự hội tụ của các trung bình trong $L^p$. Mathlib không có định lý nào mang tên “luật yếu”. Luật yếu suy ra từ luật mạnh bằng `MeasureTheory.tendstoInMeasure_of_tendsto_ae`, hoặc từ bất đẳng thức Chebyshev `ProbabilityTheory.meas_ge_le_variance_div_sq` cùng với `ProbabilityTheory.IndepFun.variance_sum`. Cận Chernoff là `ProbabilityTheory.measure_ge_le_exp_mul_mgf`, và dạng với hàm sinh tích lũy là `ProbabilityTheory.measure_ge_le_exp_cgf`. Bất đẳng thức Hoeffding đến qua các biến dưới Gauss: `ProbabilityTheory.HasSubgaussianMGF` nói rằng hàm sinh mômen không vượt quá hàm sinh mômen của một biến chuẩn, và `ProbabilityTheory.HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun` chặn đuôi của một tổng các biến độc lập như vậy.
