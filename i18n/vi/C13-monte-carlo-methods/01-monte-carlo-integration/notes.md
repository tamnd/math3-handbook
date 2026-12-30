---
title: "Ghi chú"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/notes.md
source_hash: "f37e7309"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1777, Buffon công bố bài toán một cây kim được thả trên một sàn nhà kẻ các đường song song, và ông tính xác suất để kim cắt một đường [@buffon1777]. Đáp số chứa diện tích của hình tròn đơn vị, nên nhiều lần thả sẽ ước lượng được diện tích này; đó là một phương pháp ngẫu nhiên sớm để tính một con số. E. Fermi đã dùng lấy mẫu ngẫu nhiên để nghiên cứu sự làm chậm neutron ở Roma vào đầu những năm 1930, và ông không công bố điều đó [@metropolis1987, p. 128]. Năm 1946, S. Ulam đề xuất làm sống lại phương pháp lấy mẫu thống kê với các máy tính điện tử mới. Ngày 11 tháng 3 năm 1947, J. von Neumann gửi cho R. Richtmyer trong một lá thư một kế hoạch tính sự khuếch tán neutron bằng phương pháp này [@metropolis1987, pp. 126 and 127]. N. Metropolis gợi ý cái tên Monte Carlo [@metropolis1987, p. 127]. Cái tên này lần đầu xuất hiện trên ấn phẩm trong một bài báo của Metropolis và Ulam năm 1949 [@metropolis1949].

Cận Berry-Esseen đến từ [@berry1941] và [@esseen1942], còn bất đẳng thức Hoeffding đến từ [@hoeffding1963]. Lugosi và Mendelson truy nguồn gốc trung vị của các trung bình về Nemirovsky và Yudin năm 1983, về Jerrum, Valiant và Vazirani năm 1986, và về Alon, Matias và Szegedy [@lugosimendelson2019, Section 2.1]. Chow và Robbins chứng minh định lý của họ về khoảng tuần tự năm 1965 [@chowrobbins1965]. N. S. Bakhvalov chứng minh cận dưới của @sec:mcin-dimension và cận dưới cho các quy tắc ngẫu nhiên hóa trên các lớp trơn được phát biểu trong @sec:mcin-randomized năm 1959, bằng tiếng Nga; một bản dịch tiếng Anh xuất hiện năm 2015 [@bakhvalov2015; @novak2016, Theorems 1 and 3].

## Đi tiếp từ đây

Chương 2 tạo ra các mẫu mà chương này đã giả thiết. Chương 3 chứng minh tốc độ phân tầng $n^{-1/2-1/d}$ và xây dựng các biến điều khiển. Chương 4 làm cho biến cố hiếm trở nên rẻ, và Chương 5 thay các điểm ngẫu nhiên bằng các điểm có độ lệch thấp. Từ Chương 6 trở đi, các mẫu tạo thành một xích Markov, và khoảng của @thm:mcin-clt-interval trở lại với phương sai của xích thay cho $\sigma^2$. Chương 11 dùng phương sai nhân chi phí để so sánh các mức của một ước lượng đa mức. Việc nghiên cứu sai số tốt nhất mà một thuật toán bất kỳ đạt được trên một lớp hàm, mà @sec:mcin-dimension và @sec:mcin-randomized bắt đầu, là lĩnh vực độ phức tạp dựa trên thông tin [@novak1988; @novak2016]. Các ước lượng của một kỳ vọng khi đuôi nặng, với trung vị của các trung bình và ước lượng Catoni, thuộc về thống kê bền vững [@lugosimendelson2019; @devroye2016; @catoni2012].

## Sách khác

[@robert2004, Chapter 3] là một chương về tích phân Monte Carlo viết cho người làm thống kê. [@owen2013] là một cuốn sách miễn phí về các phương pháp Monte Carlo, từ các bộ sinh số đều đến lấy mẫu quan trọng. [@lugosimendelson2019, Theorem 2] chứng minh @prop:mcin-median-of-means với cùng các hằng số và cùng kế hoạch. [@novak2016] khảo sát các kết quả của Bakhvalov và ý tưởng chứng minh của chúng, và [@mukhopadhyaydatta1996] nghiên cứu các khoảng tuần tự vượt ra ngoài bậc nhất.

Mathlib có luật mạnh số lớn dưới tên `ProbabilityTheory.strong_law_ae`, phương sai của tổng các biến độc lập dưới tên `ProbabilityTheory.IndepFun.variance_sum`, bất đẳng thức Chebyshev dưới tên `ProbabilityTheory.meas_ge_le_variance_div_sq`, và định lý giới hạn trung tâm dưới tên `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum` [@mathlib2026]. Khoảng của @thm:mcin-clt-interval, định lý Berry-Esseen, trung vị của các trung bình và các cận dưới của Bakhvalov không có trong Mathlib.
