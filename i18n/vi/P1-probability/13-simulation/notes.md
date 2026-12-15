---
title: Ghi chú
source: content/P1-probability/13-simulation/notes.md
source_hash: "b6c0c4de"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1777, Georges-Louis Leclerc, Bá tước Buffon, hỏi xác suất để một cây kim ném lên một sàn nhà lát các tấm ván song song cắt một đường kẻ [@buffon1777]. Những người viết về sau đã ném kim để ước lượng $\pi$, đó là những ước lượng Monte Carlo đầu tiên. Phương pháp có tên của nó ở Los Alamos sau chiến tranh. Năm 1946, khi bị ốm, Stanislaw Ulam chơi bài solitaire và tự hỏi xác suất thắng. Ông thấy rằng các ván chơi ngẫu nhiên trên những máy tính điện tử mới có thể trả lời những câu hỏi như vậy, và John von Neumann biến ý tưởng đó thành các chương trình cho sự khuếch tán của neutron. Năm 1949, Nicholas Metropolis và Ulam công bố bài báo đầu tiên về phương pháp này [@metropolis1949].

Các máy tính cần số ngẫu nhiên. Năm 1955, Tập đoàn RAND in một cuốn sách gồm một triệu chữ số ngẫu nhiên, được tạo ra bằng một vòng quay roulette điện tử. Von Neumann đề xuất phương pháp bình phương giữa, phương pháp bình phương một số và giữ lại các chữ số ở giữa, và ông cũng đưa ra phương pháp loại bỏ [@vonneumann1951]. Ông cảnh báo rằng bất cứ ai dùng số học để tạo ra các chữ số ngẫu nhiên đều đang ở trong tình trạng tội lỗi. Năm 1949, Derrick Lehmer đề xuất bộ sinh đồng dư nhân [@lehmer1951]. Các bộ sinh đồng dư tuyến tính là tiêu chuẩn trong bốn mươi năm. Năm 1968, George Marsaglia chỉ ra rằng các bộ của chúng nằm trên các mặt phẳng [@marsaglia1968], và RANDU trở thành ví dụ cảnh báo. Năm 1998, Makoto Matsumoto và Takuji Nishimura công bố Mersenne Twister [@matsumoto1998]. Năm 2014, Melissa O'Neill công bố họ PCG [@oneill2014]. Năm 2024, Go 1.22 lấy PCG và ChaCha8 làm các bộ sinh của nó.

Năm 1958, George Box và Mervin Muller công bố phép biến đổi của họ [@box1958], và năm 1964, Marsaglia và Thomas Bray công bố phương pháp tọa độ cực [@marsaglia1964]. Alastair Walker tìm ra phương pháp bí danh năm 1974 và công bố nó năm 1977 [@walker1977]. Năm 1991, Michael Vose đưa ra cách dựng trong thời gian tuyến tính [@vose1991]. Năm 2000, Marsaglia và Wai Wan Tsang công bố phương pháp ziggurat [@marsaglia2000].

Thuật toán Metropolis xuất hiện năm 1953, trong một bài báo của Nicholas Metropolis, Arianna Rosenbluth, Marshall Rosenbluth, Augusta Teller và Edward Teller về khí đĩa cứng [@metropolis1953]. Nó chạy trên máy tính MANIAC ở Los Alamos. Năm 1970, Keith Hastings mở rộng nó cho các đề xuất không đối xứng [@hastings1970]. Các nhà thống kê bắt đầu dùng phương pháp này vào khoảng năm 1990, khi máy tính đủ nhanh cho các mô hình Bayes có nhiều tham số. Năm 1900, Karl Pearson đưa ra phép kiểm định khi bình phương [@pearson1900], và năm 1933, Andrey Kolmogorov tìm ra phân phối của khoảng cách lớn nhất [@kolmogorov1933b]. Pierre L'Ecuyer và Richard Simard tập hợp các phép kiểm định bộ sinh hiện đại trong TestU01 [@lecuyer2007].

## Đi tiếp từ đây

Các phương pháp Monte Carlo là một công cụ của mọi ngành khoa học có tính toán. Vật lý mô phỏng các hạt, tài chính định giá quyền chọn như các khoản chi trả kỳ vọng, và kỹ thuật ước lượng xác suất của một sự cố. Sai số $\sigma / \sqrt n$ không phụ thuộc vào số chiều, nên các phương pháp Monte Carlo thắng các lưới đối với tích phân trong nhiều chiều. Các phương pháp tựa Monte Carlo thay các điểm ngẫu nhiên bằng các dãy lấp đầy không gian đều hơn, với sai số gần $1/n$ cho các hàm dưới dấu tích phân trơn.

Monte Carlo xích Markov là công cụ tính toán chính của thống kê Bayes. Bộ lấy mẫu Gibbs cập nhật từng tọa độ một từ phân phối có điều kiện của nó, và Monte Carlo Hamilton dùng gradient của logarit mật độ để thực hiện những bước đi dài. Lý thuyết hỏi một xích trộn nhanh đến đâu, và các thời gian trộn của Chương 12 đo điều đó [@levin2017]. Lấy mẫu theo trọng số (@exr:sim-importance) và các phương pháp phân tách ước lượng xác suất của các biến cố hiếm. Mô phỏng các quá trình ngẫu nhiên trong thời gian liên tục, như chuyển động Brown và các phương trình vi phân ngẫu nhiên, xây dựng trên các bộ lấy mẫu của chương này và sẽ có trong P3.

## Đọc thêm

Luc Devroye (1986) là tác phẩm chuẩn mực về lấy mẫu từ một phân phối cho trước, và nó có miễn phí trên mạng [@devroye1986]. Donald Knuth (1997), Chương 3, trình bày sâu các bộ sinh đều, phép kiểm định phổ và các phép kiểm định thống kê [@knuth1997]. Art Owen (2013) là một cuốn sách hiện đại miễn phí về các phương pháp Monte Carlo, với giảm phương sai và lấy mẫu theo tầm quan trọng [@owen2013]. Christian Robert và George Casella (2004) trình bày các phương pháp Monte Carlo cho thống kê, với các chứng minh cho Monte Carlo xích Markov [@robert2004]. Với các xích trên không gian trạng thái tổng quát, xem Sean Meyn và Richard Tweedie (2009) [@meyn2009].

## Lean

Mathlib không mô hình hóa các bộ sinh số giả ngẫu nhiên hay các bộ lấy mẫu, vì một chương trình với một hạt giống cố định là một hàm chứ không phải một biến ngẫu nhiên. Các định lý đứng sau các bộ lấy mẫu là những phát biểu về phân phối, và Mathlib có thể phát biểu chúng. Độ đo Lebesgue trên $\mathbb{R}$ là `MeasureTheory.volume`, và `Real.volume_Ioc` cho độ dài của một khoảng, sự kiện đứng sau @thm:inverse-transform mà @exr:sim-lean chứng minh. Phân phối của một biến ngẫu nhiên là độ đo đẩy tới `MeasureTheory.Measure.map`, và `ProbabilityTheory.cdf` là hàm phân phối của một phân phối trên $\mathbb{R}$. `MeasureTheory.pdf.IsUniform` nói rằng một biến có phân phối đều trên một tập. `ProbabilityTheory.gaussianReal` là phân phối chuẩn trên $\mathbb{R}$. Các phân phối rời rạc là `PMF`, với `PMF.bind` cho phép hợp thành hai bước ngẫu nhiên, như trong phương pháp bí danh. Mathlib không có hàm phân vị, không có định lý Box-Muller và không có thuật toán Metropolis; chúng là các mục tiêu của mô-đun của cuốn sách.
