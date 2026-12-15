---
title: Ghi chú
source: content/P1-probability/09-generating-functions-and-transforms/notes.md
source_hash: "847f66e1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1873 Francis Galton đăng một câu hỏi trên một tạp chí: nếu mỗi người đàn ông trong một gia đình có một khả năng cố định để có 0, 1, 2, ... con trai, thì xác suất để họ của gia đình bị tuyệt tự là bao nhiêu? Henry William Watson đã trả lời câu hỏi, và năm 1875 hai người cùng công bố lời giải [@watson1875]. Watson viết hàm sinh $G$ của số con trai, và ông thấy rằng thế hệ $n$ có hàm sinh $G_n$, phép lặp thứ $n$ của $G$. Ông cũng thấy rằng xác suất tuyệt chủng là một nghiệm của $G(s) = s$. Nhưng ông lấy nghiệm 1, và ông kết luận rằng cuối cùng mọi họ đều bị tuyệt tự. Sai lầm này tồn tại trong nhiều thập kỷ. Lời giải đầy đủ, với nghiệm nhỏ nhất và điều kiện $\mu > 1$ để sống sót, xuất hiện muộn hơn. David Kendall (1966) kể lại lịch sử này, và ông mô tả quá trình phân nhánh đã phát triển thành một lĩnh vực lớn như thế nào [@kendall1966].

Hàm sinh lâu đời hơn lý thuyết xác suất. Chúng đếm các đường đi, các phân hoạch và tổng các con xúc xắc, và phương pháp trong @ex:gf-three-dice là một kinh điển của tổ hợp. Ronald Graham, Donald Knuth và Oren Patashnik (1994) đưa ra nhiều ví dụ [@graham1994].

## Đi tiếp từ đây

Chương 10 xây dựng trên cận Chernoff của @sec:gf-forward và chứng minh bất đẳng thức Hoeffding. Chương 11 chứng minh định lý giới hạn trung tâm cho các phân phối có hàm sinh mômen gần 0. Chứng minh dùng chuỗi của @thm:mgf-moments và một định lý liên tục cho hàm sinh mômen. Tập P3 Chương 6 định nghĩa hàm đặc trưng, chứng minh @thm:mgf-uniqueness và bỏ điều kiện về hàm sinh mômen. Quá trình phân nhánh trở lại trong phần nghiên cứu xích Markov ở Chương 12, và trong các mô hình dịch bệnh, phản ứng dây chuyền hạt nhân và sự lan truyền của gen.

## Đọc thêm

William Feller (1968) trình bày hàm sinh và quá trình phân nhánh trong Chương 11 và 12 [@feller1968]. Geoffrey Grimmett và David Stirzaker (2020) chứng minh các định lý của chương này với cùng các công cụ, và họ thêm nhiều bài tập về quá trình phân nhánh [@grimmett2020]. Joseph Blitzstein và Jessica Hwang (2019) dùng hàm sinh mômen để tìm phân phối của các tổng [@blitzstein2019]. Graham, Knuth và Patashnik (1994) dạy đại số của hàm sinh trong Chương 7 [@graham1994].

## Lean

Mathlib có hàm sinh mômen dưới tên `ProbabilityTheory.mgf X μ t`, tích phân của $e^{tX}$ dưới độ đo $\mu$, và lôgarit của nó `ProbabilityTheory.cgf`. Quy tắc tích của @thm:mgf-sum-independent là `ProbabilityTheory.IndepFun.mgf_add`, và `ProbabilityTheory.iIndepFun.mgf_sum` xử lý $n$ biến. Các mômen đến từ `ProbabilityTheory.deriv_mgf_zero` và `ProbabilityTheory.iteratedDeriv_mgf_zero`, vốn cần 0 nằm trong phần trong của tập mà $e^{tX}$ khả tích, như trong @thm:mgf-moments. @prop:mgf-normal là `ProbabilityTheory.mgf_gaussianReal`, được dùng trong @exr:gf-lean-mgf-normal. Mathlib chứng minh rằng hàm sinh mômen phức $\mathbb{E}[e^{zX}]$ xác định phân phối, trong `MeasureTheory.Measure.ext_of_complexMGF_eq`. Chúng tôi không tìm thấy phiên bản nào cho hàm sinh mômen thực dưới dạng của @thm:mgf-uniqueness. Mathlib không có hàm sinh xác suất, nên thư viện Lean của sách tự định nghĩa hàm này.
