---
title: Mô phỏng
source: content/P1-probability/13-simulation/index.md
source_hash: "9aa5953d"
translator: agent
reviewed_by: ""
---

Hãy ném ngẫu nhiên 1000 điểm vào hình vuông đơn vị và đếm số điểm nằm trong phần tư hình tròn $x^2 + y^2 < 1$. Tỉ lệ đó ước lượng diện tích $\frac\pi4$. Trong @fig:darts, 799 trong 1000 điểm rơi vào bên trong, và ước lượng của $\pi$ là $3.196$. Đây là phương pháp Monte Carlo. Nó cần một thứ mà các định lý coi là hiển nhiên: một dãy dài các số đều độc lập, và từ chúng, các mẫu của những phân phối khác.

::: figure fig:darts {fig=p1-darts width=1}
(a) 1000 điểm ngẫu nhiên trong hình vuông đơn vị; 799 điểm nằm trong phần tư hình tròn. (b) Ước lượng $4 k_n / n$ của $\pi$ sau $n$ điểm, trong đó $k_n$ đếm số điểm nằm bên trong. Dải $\pi \pm 1.96 \sqrt{\pi (4 - \pi) / n}$ của định lý giới hạn trung tâm hẹp lại như $1 / \sqrt n$, và đường nét đứt là $\pi$.
:::

Chương này tạo ra các số ngẫu nhiên trên máy tính, biến chúng thành các mẫu của những phân phối khác, và gắn khoảng sai số cho các ước lượng Monte Carlo lập từ các mẫu đó. Mỗi phương pháp có một cài đặt Go trong `examples/P1/sampling` kèm một phép kiểm thử, và các phép kiểm thử báo cáo những con số mà văn bản trích dẫn.

## Mục tiêu

Học xong chương này, bạn có thể:

- giải thích bộ sinh số giả ngẫu nhiên là gì, tìm chu kỳ của một bộ sinh đồng dư tuyến tính nhỏ, và dùng các bộ sinh của Go với hạt giống cố định;
- lấy mẫu một phân phối trên đường thẳng bằng phép biến đổi ngược, và chứng minh rằng phương pháp này đúng;
- lấy mẫu một phân phối hữu hạn bằng tìm kiếm trong bảng hoặc bằng phương pháp bí danh, và xây dựng một bảng bí danh;
- thiết kế một bộ lấy mẫu loại bỏ, tìm hằng số tốt nhất của nó, và chứng minh rằng đầu ra của nó có đúng phân phối;
- tạo các mẫu chuẩn bằng phép biến đổi Box-Muller và phương pháp tọa độ cực, và từ chúng tạo các cặp chuẩn tương quan;
- tính một ước lượng Monte Carlo cùng một khoảng tin cậy, chọn cỡ mẫu, và giảm phương sai bằng các cặp đối nghịch và các biến điều khiển;
- chạy thuật toán Metropolis, chứng minh rằng phân phối mục tiêu của nó là dừng, và đưa ra khoảng sai số trung thực bằng trung bình theo lô;
- kiểm định một bộ lấy mẫu bằng thống kê khi bình phương và khoảng cách Kolmogorov-Smirnov, đọc một biểu đồ phân vị-phân vị, và nhận ra một bộ sinh tồi.

## Kiến thức cần có

Từ Chương 3, bạn cần hàm phân phối, mật độ và hàm phân vị (@def:distribution-function, @def:density, @def:quantile-function, @thm:quantile-transform). Từ Chương 4, bạn cần kỳ vọng và phương sai (@thm:linearity-expectation, @def:variance). Từ Chương 5, bạn cần phân phối nhị thức và phân phối hình học (@thm:binomial-mean-variance, @def:geometric). Từ Chương 6, bạn cần các phân phối đều, mũ, chuẩn và beta cùng phân phối khi bình phương (@def:uniform-law, @def:exponential-law, @def:normal-law, @def:beta-law, @def:cl-chi-squared). Từ Chương 7, bạn cần tính độc lập và phân phối chuẩn hai chiều (@def:independent-random-variables, @def:bivariate-normal).

Từ Chương 10, bạn cần luật mạnh (@thm:strong-law), và từ Chương 11 là định lý giới hạn trung tâm và khoảng tin cậy (@thm:clt, @def:confidence-interval). @sec:sim-metropolis dùng định lý hội tụ và định lý ergodic cho xích Markov, cùng cân bằng chi tiết, từ Chương 12 (@thm:markov-convergence, @thm:markov-ergodic, @prop:detailed-balance-stationary). Chỉ @sec:sim-normal dùng phép đổi biến trong mặt phẳng của Chương 7 (@thm:jd-change-of-variables). Chứng minh của nó dựa vào N2, Chương 11, và mục này nhắc lại nội dung của định lý.
