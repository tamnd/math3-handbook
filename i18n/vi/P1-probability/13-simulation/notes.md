---
title: Ghi chú
source: content/P1-probability/13-simulation/notes.md
source_hash: "b6c0c4de"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1777, Georges-Louis Leclerc, Bá tước Buffon, hỏi xác suất để một cây kim ném lên một sàn nhà lát các tấm ván song song cắt một đường kẻ [@buffon1777]. Phương pháp Monte Carlo có tên của nó ở Los Alamos sau chiến tranh, nơi Stanislaw Ulam và John von Neumann dùng các ván chơi ngẫu nhiên trên những máy tính mới cho sự khuếch tán của neutron. Năm 1949, Nicholas Metropolis và Ulam công bố bài báo đầu tiên về phương pháp này [@metropolis1949].

Các máy tính cần số ngẫu nhiên. Von Neumann đề xuất phương pháp bình phương giữa và phương pháp loại bỏ [@vonneumann1951], và năm 1949, Derrick Lehmer đề xuất bộ sinh đồng dư nhân [@lehmer1951]. Các bộ sinh đồng dư tuyến tính là tiêu chuẩn trong bốn mươi năm, cho đến khi George Marsaglia chỉ ra năm 1968 rằng các bộ của chúng nằm trên các mặt phẳng [@marsaglia1968]. Năm 1998, Makoto Matsumoto và Takuji Nishimura công bố Mersenne Twister [@matsumoto1998], và năm 2014, Melissa O'Neill công bố họ PCG [@oneill2014].

Năm 1958, George Box và Mervin Muller công bố phép biến đổi của họ [@box1958], và năm 1964, Marsaglia và Thomas Bray công bố phương pháp tọa độ cực [@marsaglia1964]. Alastair Walker tìm ra phương pháp bí danh năm 1974 và công bố nó năm 1977 [@walker1977]. Năm 1991, Michael Vose đưa ra cách dựng trong thời gian tuyến tính [@vose1991]. Năm 2000, Marsaglia và Wai Wan Tsang công bố phương pháp ziggurat [@marsaglia2000].

Thuật toán Metropolis xuất hiện năm 1953 [@metropolis1953], và năm 1970, Keith Hastings mở rộng nó cho các đề xuất không đối xứng [@hastings1970]. Năm 1900, Karl Pearson đưa ra phép kiểm định khi bình phương [@pearson1900], và năm 1933, Andrey Kolmogorov tìm ra phân phối của khoảng cách lớn nhất [@kolmogorov1933b]. Pierre L'Ecuyer và Richard Simard tập hợp các phép kiểm định bộ sinh hiện đại trong TestU01 [@lecuyer2007].

## Đi tiếp từ đây

Các phương pháp Monte Carlo là một công cụ của mọi ngành khoa học có tính toán. Sai số $\sigma / \sqrt n$ của chúng không phụ thuộc vào số chiều, nên chúng thắng các lưới đối với tích phân trong nhiều chiều. Các phương pháp tựa Monte Carlo thay các điểm ngẫu nhiên bằng các dãy lấp đầy không gian đều hơn.

Monte Carlo xích Markov là công cụ tính toán chính của thống kê Bayes, và các thời gian trộn của Chương 12 đo một xích trộn nhanh đến đâu [@levin2017]. Lấy mẫu theo trọng số (@exr:sim-importance) ước lượng xác suất của các biến cố hiếm. Mô phỏng các quá trình trong thời gian liên tục, như chuyển động Brown, sẽ có trong P3.

## Đọc thêm

Luc Devroye (1986) là tác phẩm chuẩn mực về lấy mẫu từ một phân phối cho trước, và nó có miễn phí trên mạng [@devroye1986]. Donald Knuth (1997), Chương 3, trình bày sâu các bộ sinh đều, phép kiểm định phổ và các phép kiểm định thống kê [@knuth1997]. Art Owen (2013) là một cuốn sách hiện đại miễn phí về các phương pháp Monte Carlo, với giảm phương sai và lấy mẫu theo tầm quan trọng [@owen2013]. Christian Robert và George Casella (2004) trình bày các phương pháp Monte Carlo cho thống kê, với các chứng minh cho Monte Carlo xích Markov [@robert2004]. Với các xích trên không gian trạng thái tổng quát, xem Sean Meyn và Richard Tweedie (2009) [@meyn2009].

## Lean

Mathlib không mô hình hóa các bộ sinh số giả ngẫu nhiên, vì một chương trình với một hạt giống cố định là một hàm chứ không phải một biến ngẫu nhiên. Nó có thể phát biểu các định lý đứng sau các bộ lấy mẫu. Độ đo Lebesgue là `MeasureTheory.volume`, và `Real.volume_Ioc` cho độ dài của một khoảng, sự kiện đứng sau @thm:inverse-transform mà @exr:sim-lean chứng minh. `ProbabilityTheory.cdf` là hàm phân phối của một phân phối trên $\mathbb{R}$, và các phân phối rời rạc là `PMF`. Mathlib không có hàm phân vị, không có định lý Box-Muller và không có thuật toán Metropolis.
