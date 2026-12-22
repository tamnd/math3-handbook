---
title: Định lý giới hạn trung tâm
source: content/P1-probability/11-central-limit-theorem/index.md
source_hash: "b8a787d5"
translator: agent
reviewed_by: ""
---

Gieo một con xúc xắc. Mỗi mặt từ 1 đến 6 có xác suất $\frac16$, và biểu đồ cột của phân phối là phẳng. Gieo hai con xúc xắc và cộng lại. Tổng 7 có xác suất lớn nhất, và biểu đồ có hình mái lều. Gieo năm con, rồi hai mươi con, và biểu đồ có một hình dạng không phụ thuộc vào con xúc xắc: hình chuông của mật độ chuẩn. @fig:clt-dice cho thấy điều này sau một phép đổi thang đặt mỗi biểu đồ tại trung bình 0 với độ phân tán 1.

::: figure fig:clt-dice {fig=p1-clt-dice width=1}
Phân phối của tổng $n$ con xúc xắc với $n = 1, 2, 5, 20$, đã chuẩn hóa. Mỗi tổng có thể $k$ là một cột tại $z = \frac{k - 3.5n}{s_n}$, trong đó $s_n = \sqrt{35n/12}$ là độ lệch chuẩn của tổng. Chiều cao của cột là $s_n$ nhân với xác suất của $k$, để tổng diện tích các cột bằng 1. Đường cong là mật độ chuẩn tắc. Khoảng chênh lớn nhất giữa một cột và đường cong là 0.148, 0.033, 0.0125 và 0.0032.
:::

Điều tương tự xảy ra với đồng xu, với thời gian chờ, với sai số đo và với hầu hết mọi tổng của nhiều phần nhỏ độc lập. Chương 10 đã chứng minh rằng trung bình $\frac{S_n}{n}$ của $n$ bản sao độc lập của một biến ổn định tại giá trị kỳ vọng $\mu$. Luật đó không nói gì về độ lớn và hình dạng của sai số. Sai số $S_n - n\mu$ có độ lệch chuẩn $\sigma\sqrt n$, nên nó tăng, trong khi sai số của trung bình giảm như $\frac{\sigma}{\sqrt n}$. Định lý giới hạn trung tâm cho biết hình dạng: sau khi chia cho $\sigma\sqrt n$, sai số có phân phối gần như chuẩn tắc, bất kể phân phối của một phần là gì.

Abraham de Moivre tìm ra điều này cho việc tung đồng xu năm 1733, như một xấp xỉ cho các xác suất nhị thức, và in nó bằng tiếng Anh năm 1738 [@demoivre1738]. Pierre-Simon Laplace mở rộng nó năm 1812 cho tổng các sai số với phân phối bất kỳ [@laplace1812]. Các chứng minh đạt chuẩn mực của giải tích hiện đại đến từ Aleksandr Lyapunov năm 1901 [@lyapunov1901] và Jarl Waldemar Lindeberg năm 1922 [@lindeberg1922]. George Pólya đặt tên cho định lý năm 1920: nó là trung tâm vì rất nhiều phần của xác suất và thống kê dựa trên nó [@polya1920].

Chương này trước hết phát biểu định lý và làm chính xác kiểu hội tụ. Nó chứng minh trường hợp của de Moivre và Laplace từ công thức Stirling. Sau đó nó chứng minh định lý cho các biến có hàm sinh mômen gần 0, từ định lý liên tục cho các hàm này. Định lý tổng quát, chỉ với phương sai hữu hạn, được phát biểu và gắn với chứng minh của nó trong Lean. Chương kết thúc với các ứng dụng (xấp xỉ chuẩn, khoảng tin cậy và sai số của Monte Carlo) và với tốc độ hội tụ.

## Mục tiêu

Học xong chương này, bạn có thể:

- chuẩn hóa một tổng và phát biểu định lý giới hạn trung tâm, cùng các điều kiện của nó;
- giải thích hội tụ theo phân phối bằng các hàm phân phối, và vì sao chỉ các điểm liên tục mới được tính;
- chứng minh định lý de Moivre và Laplace từ công thức Stirling, và mô phỏng một bảng Galton bằng Go;
- chứng minh định lý giới hạn trung tâm cho các biến có hàm sinh mômen, bằng một khai triển Taylor;
- xấp xỉ các xác suất nhị thức và Poisson với hiệu chỉnh liên tục, và lập một khoảng tin cậy cho một kỳ vọng;
- ước lượng sai số của xấp xỉ chuẩn bằng cận Berry-Esseen, và biết khi nào xấp xỉ kém.

## Kiến thức cần có

Từ Chương 4, bạn cần công thức phương sai và các bất đẳng thức Chebyshev và Jensen (@prop:variance-formula, @thm:chebyshev-inequality, @thm:jensen). Từ Chương 5, bạn cần các phân phối nhị thức, hình học và Poisson và định lý giới hạn Poisson (@def:binomial, @def:geometric, @def:poisson, @thm:poisson-limit). Từ Chương 10, bạn cần hội tụ theo phân phối (@def:convergence-in-distribution), luật yếu (@thm:weak-law) và tích phân Monte Carlo (@alg:monte-carlo). Từ Chương 6, bạn cần phân phối chuẩn và hàm phân phối $\Phi$ của nó (@def:normal-law, @def:standard-normal-cdf). Từ Chương 7, bạn cần tính độc lập của các biến ngẫu nhiên (@def:independent-random-variables) và quy tắc phương sai của các biến độc lập cộng lại được (@thm:variance-of-sum). Từ Chương 9, bạn cần hàm sinh mômen, các đạo hàm của nó tại 0 và quy tắc cho tổng (@def:mgf, @thm:mgf-moments, @thm:mgf-sum-independent), và hàm sinh mômen của phân phối chuẩn (@prop:mgf-normal). Từ giáo trình giải tích, bạn cần công thức Stirling (@thm:stirling), định lý Taylor (@thm:taylor-peano) và giới hạn $(1 + \frac{x}{n})^n \to e^x$ (@prop:elem-exp-limit).
