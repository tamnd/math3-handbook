---
title: Ghi chú
source: content/P3-probability-theory/09-conditional-expectations/notes.md
source_hash: "df7ff62f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Pierre-Simon Laplace đã tính khả năng ra mặt ngửa sau một chuỗi liên tiếp mặt ngửa của một đồng xu có độ lệch chưa biết, và phát biểu quy tắc kế tiếp $\frac{S_n + 1}{n + 2}$ của @prop:cexp-random-bias trong tiểu luận năm 1814 của ông [@laplace1814]. Với ông, độ lệch có phân phối đều trước các lần tung, và các lần tung biến phân phối này thành phân phối Beta của phần 4.

Năm 1930, Otto Nikodym mở rộng định lý của Radon về hàm mật độ của các độ đo cho các không gian độ đo trừu tượng [@nikodym1930]. Andrey Kolmogorov dùng định lý này trong Chương V của cuốn Grundbegriffe năm 1933 của ông để định nghĩa xác suất có điều kiện khi biết giá trị của một hàm, và kỳ vọng có điều kiện [@kolmogorov1933]. Ông giải thích nghịch lý Borel trên mặt cầu trong cùng chương đó: một điều kiện có xác suất bằng không chỉ có ý nghĩa như một phần của một họ các điều kiện.

Joseph Doob biến kỳ vọng có điều kiện theo σ-đại số thành công cụ trung tâm của cuốn sách năm 1953 của ông, và chứng minh ở đó sự tồn tại của phân phối có điều kiện cho các biến thực [@doob1953]. Các martingale của Chương 10 đến từ cùng cuốn sách đó. Rudolf Kalman công bố bộ lọc của @prop:cexp-kalman năm 1960, cho các hệ tuyến tính với nhiễu Gauss [@kalman1960]. Trong vòng một thập kỷ, nó đã dẫn đường cho tàu vũ trụ Apollo, và ngày nay nó chạy trong hầu hết các hệ thống định vị.

## Đi tiếp từ đây

Chương 10 định nghĩa một martingale là một dãy $(M_n)$ với $\mathbb{E}[M_{n+1} \mid \mathcal{F}_n] = M_n$, và các giá trị trung bình nhị phân của ví dụ mở đầu là ví dụ đầu tiên của nó. Định lý hội tụ của Chương 11 chứng minh rằng sai số trong bảng ở phần mở đầu tiến tới $0$ với mọi $X \in L^2$, không chỉ với biến này. Chương 12 dùng các hạch của @def:cexp-kernel làm các phân phối chuyển, và dùng tính độc lập có điều kiện của @sec:cexp-conditional-independence làm tính chất Markov cho toàn bộ tương lai. Thống kê Bayes nghiên cứu các phân phối có điều kiện chính quy của một tham số khi biết dữ liệu, như trong phần 4 của @prop:cexp-random-bias. Bộ lọc Kalman mở rộng cho các mô hình phi tuyến bằng phép tuyến tính hóa và bằng các phương pháp hạt.

## Sách khác

David Williams (1991) xây dựng kỳ vọng có điều kiện từ phép chiếu trong $L^2$, như @sec:cexp-projection làm, và giải thích cẩn thận từng bước [@williams1991, Chapter 9]. Rick Durrett (2019) trình bày các tính chất và các phân phối có điều kiện chính quy ở dạng ngắn gọn [@durrett2019, Section 4.1]. Patrick Billingsley (1995) trình bày xác suất có điều kiện trước kỳ vọng có điều kiện, với nhiều ví dụ về các nghịch lý của việc lấy điều kiện theo biến cố không đáng kể [@billingsley1995, Sections 33 and 34].

## Lean

Mathlib viết `μ[X | m]` cho `MeasureTheory.condExp m μ X`, kỳ vọng có điều kiện theo σ-đại số `m`. Phép chiếu trong $L^2$ của @thm:cexp-l2-projection là `MeasureTheory.condExpL2`. Quy tắc tháp là `MeasureTheory.condExp_condExp_of_le`, lấy ra phần đã biết là `MeasureTheory.condExp_mul_of_stronglyMeasurable_left`, và bất đẳng thức Jensen có điều kiện là `ConvexOn.map_condExp_le`. Quy tắc cho một σ-đại số độc lập của @prop:cexp-independent là `MeasureTheory.condExp_indep_eq`, được dùng trong @exr:cexp-lean-independent. Tính độc lập có điều kiện của @def:cexp-conditional-independence là `ProbabilityTheory.CondIndep`. Các hạch là `ProbabilityTheory.Kernel`, với lớp `ProbabilityTheory.IsMarkovKernel` cho các hạch xác suất. Phân phối có điều kiện chính quy của @def:cexp-regular là `ProbabilityTheory.condDistrib`, và `ProbabilityTheory.compProd_map_condDistrib` là phép phân rã của @thm:cexp-disintegration cho phân phối đồng thời.
