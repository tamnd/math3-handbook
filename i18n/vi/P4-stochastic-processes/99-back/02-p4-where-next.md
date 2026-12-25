---
title: Đi tiếp từ đây
source: content/P4-stochastic-processes/99-back/02-p4-where-next.md
source_hash: "1db96d2e"
translator: agent
reviewed_by: ""
---

Giờ đây bạn có thể dựng một quá trình từ các phân phối hữu hạn chiều của nó, quyết định xem một xích trên một tập đếm được có hồi quy không, và nó trộn nhanh đến mức nào. Bạn có thể tính toán với các quá trình điểm Poisson, các xích thời gian liên tục, các quá trình đổi mới và các quá trình phân nhánh. Bạn có thể dựng chuyển động Brown, chứng minh các tính chất quỹ đạo của nó, tính phân phối của các cực đại và các thời điểm chạm mức của nó, và chứng minh nguyên lý bất biến Donsker. Các kỹ năng này mở ra nhiều con đường.

## P6 Giải tích ngẫu nhiên

Một quỹ đạo Brown không có đạo hàm, nên phép tính vi tích phân của N1 không dùng được trên nó. Cuốn P6 xây dựng tích phân ngẫu nhiên theo các semimartingale liên tục, chứng minh công thức Itô và giải các phương trình vi phân ngẫu nhiên, mà nghiệm của chúng là các quá trình khuếch tán. Nó bắt đầu từ các martingale trong thời gian liên tục, tính Markov mạnh và nguyên lý phản xạ của các Chương 10 đến 12, và chương đầu tiên của nó bắt đầu từ biến phân bậc hai của Mục 11.8. Công thức Dynkin của Mục 12.7 là ví dụ đầu tiên của nó về một toán tử sinh, và quá trình Ornstein-Uhlenbeck của Chương 9 là quá trình khuếch tán đầu tiên của nó. Nó đi tiếp đến định lý Girsanov, thời gian địa phương, điều khiển ngẫu nhiên và công thức Black-Scholes. Cột mốc của nó là công thức Feynman-Kac, công thức viết nghiệm của một phương trình parabolic như một trung bình trên các quỹ đạo. Nó cũng cần N7 Giải tích hàm.

## P14 Thời gian trộn

Chương 4 cho thấy cần bao nhiêu lần xáo bài kiểu riffle để trộn đều một bộ bài 52 lá. Bảy lần xáo đưa khoảng cách biến phân toàn phần đến một thứ tự đều xuống dưới 1/2, và tám lần đưa nó xuống dưới 1/4. Cuốn P14 đặt cùng câu hỏi đó cho nhiều xích, với phép so sánh các xích và sự trộn của các hệ spin. Nó cho thấy hiện tượng ngưỡng: nhiều xích chuyển từ chưa trộn sang đã trộn trong một cửa sổ ngắn hơn nhiều so với thời gian trộn. Nó dùng phép ghép cặp, các thời điểm cân bằng mạnh, khe phổ và độ dẫn của Chương 4. Cột mốc của nó là hiện tượng ngưỡng của bước ngẫu nhiên trên các đồ thị chính quy ngẫu nhiên. Nó cũng cần D3 Lý thuyết đồ thị.

## P10, P13 và P17

Cuốn P10 Thấm và các mô hình lưới mở các cạnh của một lưới một cách ngẫu nhiên và hỏi khi nào một cụm vô hạn xuất hiện. Cuốn P13 Hệ hạt tương tác và tính phổ quát KPZ cho nhiều hạt nhảy trên một lưới và nghiên cứu sự tăng trưởng của các mặt ngẫu nhiên. Cả hai dựng các mô hình của mình từ các xích thời gian liên tục của Chương 6 và các đồng hồ Poisson của Chương 5. Cuốn P17 Thống kê Bayes phi tham số đặt một phân phối tiên nghiệm lên một không gian các hàm hoặc các phân phối. Nó dùng các quá trình Gauss của Chương 9 và các quá trình điểm Poisson của Chương 5, và nó dựng quá trình Dirichlet.

## C13, C23 và C24

Cuốn C13 Phương pháp Monte Carlo chạy phương pháp Monte Carlo xích Markov trên các không gian trạng thái tổng quát. Nó mở rộng định lý ergodic của Chương 2, tiêu chuẩn Foster-Lyapunov của Chương 3 và định lý giới hạn trung tâm cho xích của Mục 7.8. Cuốn C23 Toán sinh học nghiên cứu các dịch bệnh và các quần thể có cấu trúc. Nó dùng các quá trình phân nhánh và số sinh sản cơ bản của Chương 8, và phương trình đổi mới của Chương 7. Cuốn C24 Lý thuyết điều khiển dùng phép lấy điều kiện Gauss của Chương 9 cho bộ lọc Kalman, và dùng chuyển động Brown làm nhiễu cho các hệ của nó.

## D15 và D18

Cuốn D15 Thuật toán ngẫu nhiên dùng các xích để lấy mẫu và để đếm. Nó chặn thời gian chạy của một bộ lấy mẫu bằng phép ghép cặp và độ dẫn của Chương 4, và nó nghiên cứu các bước ngẫu nhiên trên đồ thị bằng các hàm điều hòa của Chương 3. Cuốn D18 Đồ thị ngẫu nhiên khám phá một đồ thị ngẫu nhiên từ một đỉnh, và quá trình khám phá đó là một quá trình phân nhánh. Nó tìm thành phần khổng lồ bằng tổng số con cháu của Chương 8.

## Sách

Cuốn Markov Chains của Norris trình bày các Chương 2, 3 và 6 với nhiều ví dụ [@norris1997]. Cuốn Essentials of Stochastic Processes của Durrett trình bày các xích, các quá trình Poisson, lý thuyết đổi mới và các hàng đợi ở mức nhẹ hơn [@durrett2016]. Cuốn Probability: Theory and Examples của ông trình bày phần lớn cuốn sách này với chứng minh đầy đủ [@durrett2019]. Cuốn Markov Chains and Mixing Times của Levin, Peres và Wilmer đi tiếp Chương 4 [@levin2017]. Cuốn Poisson Processes của Kingman đi tiếp Chương 5 [@kingman1993]. Cuốn Brownian Motion của Mörters và Peres đi tiếp các Chương 10 đến 12 [@morters2010]. Cuốn Convergence of Probability Measures của Billingsley đi tiếp Chương 13 tới các không gian quỹ đạo có bước nhảy [@billingsley1999].
