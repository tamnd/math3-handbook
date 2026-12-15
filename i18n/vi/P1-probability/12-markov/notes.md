---
title: Ghi chú
source: content/P1-probability/12-markov/notes.md
source_hash: "51458ce6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Andrei Markov đưa ra các xích của ông vào năm 1906 [@markov1906]. Pavel Nekrasov đã khẳng định rằng luật số lớn cần tính độc lập, và Markov trả lời bằng một dãy các biến phụ thuộc mà luật vẫn đúng. Năm 1913 ông áp dụng các xích của mình vào văn bản: ông đếm các nguyên âm và phụ âm trong 20000 chữ cái đầu tiên của bài thơ Eugene Onegin của Pushkin, và ước lượng xác suất để một nguyên âm đứng sau một nguyên âm. Đây là lần đầu tiên một xích Markov được dùng trên dữ liệu thực.

Paul và Tatiana Ehrenfest đề xuất mô hình bình của họ vào năm 1907 [@ehrenfest1907]. Các nhà vật lý thời đó hỏi làm sao các định luật cơ học, vốn có thể chạy ngược thời gian, lại cho ra định luật thứ hai của nhiệt động lực học, vốn không thể. Mô hình bình cho thấy một xích quay lại mỗi trạng thái, nhưng thời gian quay lại trung bình về một trạng thái xa trạng thái cân bằng lớn đến mức không ai từng thấy nó. Mark Kac làm điều này trở nên chính xác vào năm 1947 bằng công thức của ông cho thời gian quay lại trung bình [@kac1947].

George Pólya chứng minh định lý của ông về bước ngẫu nhiên vào năm 1921 [@polya1921]. Ông kể rằng câu hỏi đến với ông trong những lần đi dạo ở một công viên gần Zürich, nơi ông gặp đi gặp lại cùng một cặp đôi trẻ. Hằng số $0.3405$ cho xác suất quay lại trong không gian ba chiều đến từ các tích phân trên lưới mà George Neville Watson tính vào năm 1939 [@watson1939]. Sydney Chapman viết các phương trình của @thm:chapman-kolmogorov vào năm 1928 cho chuyển động của các hạt, và Andrey Kolmogorov xây dựng lý thuyết tổng quát của các quá trình Markov trên chúng vào năm 1931.

Wolfgang Doeblin tìm ra lập luận ghép cặp của @sec:markov-convergence vào năm 1938, ở tuổi 23 [@doeblin1938]. Ông mất năm 1940 khi là một người lính Pháp. Trước khi mất ông gửi một lá thư niêm phong chứa các kết quả mới về khuếch tán cho Viện Hàn lâm Khoa học ở Paris, và nó chỉ được mở vào năm 2000. Sergey Brin và Lawrence Page mô tả PageRank vào năm 1998, như phân phối dừng của một người lướt web ngẫu nhiên [@brin1998]. Các ý tưởng kiểu này đã có từ trước: Leo Katz xếp hạng người trong các mạng xã hội bằng các hành trình vào năm 1953, và trắc lượng thư mục xếp hạng các tạp chí bằng các trích dẫn.

## Đi tiếp từ đây

Chương 13 đảo ngược định lý ergodic. Để lấy mẫu từ một phân phối $\pi$ khó lấy mẫu trực tiếp, hãy xây dựng một xích có phân phối dừng là $\pi$, chạy nó trong một thời gian dài và dùng các trạng thái của nó. Thuật toán Metropolis xây dựng một xích như vậy từ cân bằng chi tiết (@prop:detailed-balance-stationary). Đây là Monte Carlo xích Markov, và nó là công cụ chính của thống kê Bayes và của vật lý thống kê. Khi đó tốc độ hội tụ quyết định chi phí của mô phỏng, và việc nghiên cứu thời gian trộn bắt đầu từ đó [@levin2017].

Định lý giới hạn trung tâm cho xích, được phát biểu trong @sec:markov-ergodic, cho các thanh sai số của những mô phỏng như vậy. Một chứng minh cho xích trên không gian trạng thái tổng quát có trong sách của Sean Meyn và Richard Tweedie (2009) [@meyn2009]. Các xích trong thời gian liên tục, như quá trình Poisson và các hàng đợi, là bước tiếp theo, và Tập P3 trình bày chúng. Các mô hình Markov ẩn, trong đó chỉ một hàm của trạng thái là nhìn thấy được, là một nền tảng của nhận dạng tiếng nói và của phân tích DNA. Bước ngẫu nhiên trên đồ thị nối xác suất với các mạng điện và các trị riêng của đồ thị.

## Đọc thêm

James Norris (1997) là một giáo trình nhập môn ngắn và cẩn thận, với phân tích bước đầu, tính hồi quy và định lý ergodic được trình bày đầy đủ [@norris1997]. David Levin, Yuval Peres và Elizabeth Wilmer (2017) là giáo trình chuẩn về thời gian trộn, với ghép cặp, biến phân toàn phần và nhiều ví dụ [@levin2017]. Geoffrey Grimmett và David Stirzaker (2020) trình bày các xích trong thời gian rời rạc và liên tục [@grimmett2020]. William Feller (1968) có cách trình bày cổ điển, với bước ngẫu nhiên và nhiều bài toán [@feller1968]. Charles Grinstead và Laurie Snell (1997) trình bày các xích hấp thụ và xích ergodic kèm chương trình, trong một cuốn sách miễn phí [@grinstead1997].

## Lean

Trong Mathlib, `Matrix.rowStochastic R n` là vị nhóm con của các ma trận vuông có phần tử không âm và tổng mỗi hàng bằng 1. Đây là các ma trận chuyển của @def:transition-matrix trên một tập hữu hạn, và @exr:markov-lean dùng chúng. `Matrix.mem_rowStochastic_iff_sum` phát biểu định nghĩa bằng các tổng, và `Matrix.one_vecMul_of_mem_rowStochastic` nói rằng một ma trận như vậy giữ nguyên vectơ toàn số một, $P \mathbf{1} = \mathbf{1}$. `Matrix.isIrreducible_iff_exists_pow_pos` nối tính tối giản với các phần tử dương của các lũy thừa. Các ma trận không âm tối giản và nguyên thủy là `Matrix.IsIrreducible` và `Matrix.IsPrimitive`, và loại thứ hai là trường hợp của @prop:markov-positive-power. Với không gian trạng thái tổng quát, Mathlib có các nhân Markov, `ProbabilityTheory.IsMarkovKernel`, với `ProbabilityTheory.Kernel.Invariant` cho một phân phối dừng và `ProbabilityTheory.Kernel.IsReversible` cho cân bằng chi tiết. Mô-đun Lean của sách mô hình hóa một xích hữu hạn bằng `Math3.P1.FiniteChain S` với một hàm chuyển `P : S → S → ℝ`. Mathlib chưa có định lý hội tụ cho xích Markov và chưa có định lý Pólya; sự tồn tại của phân phối dừng (@thm:stationary-exists-unique) và định lý hội tụ (@thm:markov-convergence) là các mục tiêu của mô-đun của sách.
