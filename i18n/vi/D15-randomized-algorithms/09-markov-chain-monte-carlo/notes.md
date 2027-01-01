---
title: "Ghi chú"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/notes.md
source_hash: "14adb995"
translator: agent
reviewed_by: ""
---

## Lịch sử

Metropolis, Rosenbluth, Rosenbluth, Teller và Teller đã gửi bài báo của họ từ Los Alamos vào tháng 3 năm 1953 [@metropolis1953]. Họ di chuyển $224$ đĩa tròn cứng trong một hình vuông, mỗi lần một đĩa, trên máy MANIAC, và chấp nhận một nước đi bằng một trò chơi may rủi. Năm 1970, Hastings cho phép các đề xuất không đối xứng [@hastings1970]. Cận cho các cách tô màu với $q > 2\Delta$ là của Jerrum [@jerrum1995], và, một cách độc lập, của Salas và Sokal, như Levin, Peres và Wilmer cho biết [@levin2017, Notes to Chapter 14]. Năm 1997, Bubley và Dyer đã làm cho phương pháp ghép cặp theo đường trở nên tổng quát [@bubleydyer1997]. Propp và Wilson đã tìm ra ghép cặp từ quá khứ năm 1996 và dùng nó, qua mô hình cụm ngẫu nhiên, để có một trạng thái Ising ở nhiệt độ tới hạn trên một lưới $4200 \times 4200$ [@proppwilson1996].

## Các phiên bản chúng tôi đã đọc

- Với [@levin2017], chúng tôi đọc bản PDF của lần xuất bản thứ hai. Định lý 5.9 là cận của @prop:mcmc-hardcore-fast, Định lý 14.10 là @thm:mcmc-colourings, Định lý 15.1 là @exr:mcmc-ising-high, và Nhận xét 25.1 là lời cảnh báo về các đầu vào mới.
- Với [@proppwilson1996], chúng tôi đọc tệp PostScript trên trang cá nhân của Propp. Chúng tôi trích dẫn Định lý 5 của nó. Mục 5.1 của nó chặn thời gian trung bình, và @exr:mcmc-cftp-time chứng minh một cận có cùng dạng.
- Với [@luciermolloy2011], chúng tôi đọc phiên bản ngày 1 tháng 8 năm 2010 trên trang cá nhân của Molloy, với các Định lý 1.1 tới 1.3 và cận dưới của Mục 7.
- Với [@metropolis1953], chúng tôi đọc phiên bản trên tạp chí.
- Với [@chenchenyinzhang2025], chúng tôi đọc phiên bản arXiv 2411.03413v3, và với [@carlsonvigoda2025], phiên bản arXiv 2407.04870v3.
- Với [@sly2010], [@slysun2014], [@galanisstefankovicvigoda2016], [@anariliuoveisgharan2020] và [@chenliuvigoda2021], chúng tôi đọc các tóm tắt.
- Chúng tôi không có được [@jerrum1995], [@vigoda2000], [@weitz2006], [@bubleydyer1997] và [@hastings1970]. Chúng tôi trích dẫn chúng theo những gì [@levin2017], [@sly2010] và [@carlsonvigoda2025] nói về chúng.

## Hai bản thảo

Tính đến ngày 2026-12-31, hai bản thảo tuyên bố nhiều hơn cho các cách tô màu, và chưa bản thảo nào được phản biện. Yang tuyên bố rằng với mỗi $\gamma > 0$ và mọi $\Delta$ lớn, động lực học Glauber có khe phổ $\Omega_\gamma(1/n)$ và thời gian trộn $O_\gamma(n^2 \ln q)$ khi $q \ge (1 + 1/e + \gamma)\Delta$ [@yang2026glauber]. Boban, Chen, Feng, Guo, Liu, Liu, Yang và Zhang tuyên bố thời gian trộn $O(n \ln n)$ khi $q \ge (1 + \delta)\Delta$ và $\Delta$ đủ lớn theo $\delta$ [@bobanetal2026]. Họ cũng cho biết rằng việc lấy mẫu là $\mathrm{NP}$-khó trên các đồ thị hai phía với $\Delta > q \ge 3$. Chúng tôi đã đọc hai trang tóm tắt vào ngày 31 tháng 12 năm 2026.

## Đi tiếp từ đây

Chương 10 biến các bộ lấy mẫu thành các bộ đếm, cho các bài toán quy được về các bản nhỏ hơn của chính chúng. Chương 11 chứng minh sự trộn nhanh của xích trên các cặp ghép bằng các đường đi chính tắc, một phương pháp cũng dùng được ở những nơi chưa biết phép ghép cặp co nào. Chương 5 đã nghiên cứu bước ngẫu nhiên đơn giản trên một đồ thị, và @exr:mcmc-metropolis-uniform thay đổi phân phối dừng của nó bằng quy tắc Metropolis. Chương 8 đã cho các bộ lấy mẫu chính xác thuộc một loại khác: lấy mẫu loại bỏ từng phần, giống như ghép cặp từ quá khứ, là một thuật toán Las Vegas. Các chứng minh bằng tính độc lập phổ của các kết quả của @sec:mcmc-known thuộc về các phức giãn nở nhiều chiều, một chủ đề của P14.

## Sách khác

Levin, Peres và Wilmer [@levin2017] trình bày ghép cặp theo đường trong Chương 14, mô hình Ising trong Chương 15 và ghép cặp từ quá khứ trong Chương 25. Các bài giảng của Jerrum [@jerrum2003] liên kết lấy mẫu và đếm, chủ đề của các chương tiếp theo.

Mathlib có `Matrix.vecMul`, được dùng trong @exr:mcmc-lean, và các tên được nêu trong các ghi chú Lean của các hộp của chương này. Chúng tôi đã kiểm tra các tên này ở phiên bản được ghim [@mathlib2026]. Chúng tôi không tìm thấy xích Markov có thời gian trộn trong Mathlib.
