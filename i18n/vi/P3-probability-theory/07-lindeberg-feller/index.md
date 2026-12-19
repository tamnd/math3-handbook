---
title: Định lý Lindeberg-Feller và các kết quả liên quan
source: content/P3-probability-theory/07-lindeberg-feller/index.md
source_hash: "ae0f3e92"
translator: agent
reviewed_by: ""
---

Xáo một bộ bài gồm $1000$ lá, và theo dõi các chu trình của phép xáo: lá $1$ đi đến chỗ của lá $\pi(1)$. Lá đó lại đi đến chỗ của lá $\pi(\pi(1))$, và cứ thế cho đến khi đường đi khép lại. Một phép xáo ngẫu nhiên có bao nhiêu chu trình? Với hạt giống $1$, chương trình Go của chương này xáo $20\,000$ lần và tìm được trung bình $7.4850$. Kỳ vọng chính xác là số điều hòa $H_{1000} = 7.4855$, và độ lệch chuẩn là $2.4169$. Số chu trình là tổng của $1000$ biến chỉ thị độc lập, nhưng chúng không có cùng phân phối: biến thứ $k$ bằng $1$ với xác suất $1/k$. @fig:lind-opening cho thấy phân phối của nó dù vậy vẫn gần với một phân phối chuẩn.

::: figure fig:lind-opening {fig=p3-lind-opening width=1.0 panels=2}
Số $K_n$ các chu trình của một hoán vị ngẫu nhiên đều của $n$ phần tử. (a) Phân phối chính xác của $K_{1000}$ (các cột), so với mật độ chuẩn có cùng kỳ vọng $7.4855$ và cùng độ lệch chuẩn $2.4169$. (b) Khoảng cách $\sup_x \lvert \mathbb{P}(K_n \le x) - \Phi((x - H_n)/s_n) \rvert$ (các chấm), theo $\log_{10} n$, cùng với tỉ số $\rho_n = \sum_k \mathbb{E}\lvert I_k - 1/k \rvert^3 / s_n^3$ của @sec:lind-berry-esseen (các vòng tròn). Cả hai đều giảm chậm, như $1/\sqrt{\log n}$.
:::

Định lý giới hạn trung tâm của Chương 6 cần các số hạng có cùng phân phối. Chương này bỏ điều kiện đó. Điều kiện Lindeberg nói rằng không có số hạng đơn lẻ nào mang một phần cố định của phương sai, và dưới điều kiện này, tổng đã chuẩn hóa gần với phân phối chuẩn. Feller đã chứng minh rằng điều kiện này cũng là cần khi mỗi số hạng đều nhỏ. Ta đưa ra hai phép chứng minh: một phép dùng hàm đặc trưng, và phép chứng minh của chính Lindeberg, thay lần lượt từng số hạng bằng một số hạng chuẩn.

Sau đó ta đi theo ba hướng. Các vectơ Gauss và định lý giới hạn trung tâm trong $\mathbb{R}^d$ cho phân phối của thống kê khi bình phương Pearson, mà P1 đã phát biểu không chứng minh. Định lý Berry-Esseen chặn sai số của xấp xỉ chuẩn bởi $3\rho/(\sigma^3 \sqrt{n})$, và ta chứng minh nó bằng một bất đẳng thức làm trơn. Cuối cùng, khi phương sai vô hạn, tổng của các biến Pareto cần thang đo $n^{1/\alpha}$ và hội tụ tới các phân phối ổn định.

Các ví dụ Go tính các phân phối chính xác của tổng các biến chỉ thị độc lập, tổng Lindeberg cho các mảng gồm các phân phối rời rạc, và khoảng cách chính xác giữa các phân phối lưới và phân phối chuẩn. Chúng nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy, nên các mẫu của chúng khác với các mẫu của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một tổng các số hạng độc lập có phân phối khác nhau thành một hàng của một mảng tam giác, và tính tổng Lindeberg $L_n(\varepsilon)$;
- chứng minh định lý Lindeberg-Feller bằng hàm đặc trưng, và trình bày phép chứng minh bằng phương pháp thay thế của Lindeberg;
- xác định định lý giới hạn trung tâm có đúng hay không cho các chu trình, các kỷ lục, các dấu có trọng số và các mảng có một số hạng lớn;
- làm việc với các vectơ Gauss thông qua hàm đặc trưng của chúng, và chứng minh định lý giới hạn trung tâm trong $\mathbb{R}^d$;
- chứng minh rằng thống kê Pearson tiến tới phân phối khi bình phương với $k - 1$ bậc tự do;
- chứng minh cận Berry-Esseen với một hằng số tường minh, và tính sai số chính xác cho phân phối nhị thức;
- nhận biết các phân phối ổn định đối xứng, và chứng minh rằng tổng của các biến Pareto hội tụ tới chúng.

## Kiến thức cần có

Từ P1, bạn cần định lý giới hạn trung tâm và cận Berry-Esseen dưới dạng phát biểu (Chương 11) và thống kê khi bình phương (Chương 13). Từ D1, bạn cần các chu trình của một hoán vị và số Stirling loại một (Chương 8). Từ A1, bạn cần ma trận đối xứng, định lý phổ và phép chiếu trực giao (Chương 10 và 12). Từ Chương 5, bạn cần hội tụ yếu và định lý ánh xạ liên tục, và từ Chương 6 là toàn bộ các công cụ về hàm đặc trưng.
