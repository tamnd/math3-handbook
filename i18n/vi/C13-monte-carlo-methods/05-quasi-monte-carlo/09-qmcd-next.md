---
title: "Khi nào tựa Monte Carlo có ích, và tiếp theo là gì"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/09-qmcd-next.md
source_hash: "af9d4c25"
translator: agent
reviewed_by: ""
---

Các cận của @sec:qmcd-koksma và @sec:qmcd-halton tăng như $(\log n)^d/n$. Với $d = 20$ và $n = 10^6$, $(\log n)^{20}/n$ xấp xỉ $6 \cdot 10^{16}$, nên các cận này không cho thông tin nào ở những kích thước dùng trong thực tế. Thế nhưng tựa Monte Carlo thường cho kết quả tốt trong những số chiều như vậy. Mục này giải thích lý do, với hàm dưới dấu tích phân của kho ví dụ trong Chương 1.

## Số chiều hiệu dụng

Nhiều hàm dưới dấu tích phân có số chiều danh nghĩa cao phụ thuộc vào các tọa độ của chúng theo một cách đơn giản. Mỗi tọa độ có thể ít quan trọng hơn tọa độ đứng trước nó, hoặc hàm có thể gần một tổng của các hàm chỉ phụ thuộc vào ít tọa độ. Caflisch, Morokoff và Owen [@caflisch1997] làm chính xác ý tưởng này bằng hai loại số chiều hiệu dụng; xem [@dick2013, Section 4.1]. Ta dùng một trong hai loại, cho các hàm dạng tích, vì với các hàm này nó có một dạng ngắn gọn.

Cho $f(x) = \prod_{j=1}^d (1 + \phi_j(x_j))$ với $\int_0^1 \phi_j = 0$ và $v_j = \int_0^1 \phi_j^2 < \infty$. Khai triển tích:

$$ f(x) = \sum_{u \subseteq \{1, \dots, d\}} f_u(x) , \qquad f_u(x) = \prod_{j \in u} \phi_j(x_j) . $$

Với $u \ne w$, chọn $j$ thuộc một tập nhưng không thuộc tập kia. Khi đó $\int f_u f_w \, dx$ có thừa số $\int_0^1 \phi_j = 0$, nên các phần trực giao với nhau. Do đó phương sai tách thành $\sigma^2(f) = \sum_{u \ne \emptyset} \sigma_u^2$ với $\sigma_u^2 = \prod_{j \in u} v_j$, và $\sigma^2(f) = \prod_j (1 + v_j) - 1$. Phần $f_u$ chỉ phụ thuộc vào các tọa độ trong $u$. *Số chiều chồng chất* của $f$ ở mức $0.99$ là số $s$ nhỏ nhất sao cho các phần có $\lvert u \rvert \le s$ mang ít nhất $99$ phần trăm của $\sigma^2(f)$.

Hàm dưới dấu tích phân của kho ví dụ $g_d(x) = \prod_{j \le d} (1 + (x_j - 1/2)/j)$ có $\phi_j(t) = (t - 1/2)/j$ và $v_j = 1/(12 j^2)$. Chương trình cộng các phần theo cấp:

| $d$ | $\sigma^2(g_d)$ | tỉ phần của cấp 1 | tỉ phần của cấp $\le 2$ | số chiều chồng chất |
| --- | --- | --- | --- | --- |
| 5 | $0.125696$ | $0.970340$ | $0.999671$ | 2 |
| 10 | $0.133800$ | $0.965224$ | $0.999472$ | 2 |
| 100 | $0.141879$ | $0.960313$ | $0.999246$ | 2 |

Vậy $g_{100}$ là một hàm của 100 biến, nhưng hơn $99.9$ phần trăm phương sai của nó nằm trong các phần của một hoặc hai biến. Một quy tắc có các phép chiếu tốt lên mọi cặp tọa độ sẽ tính tốt tích phân của nó. Các tập có độ lệch thấp của chương này có các phép chiếu tốt lên vài tọa độ đầu, và theo cách dựng, các dàn với trọng số giảm dần có các phép chiếu tốt lên các cặp tọa độ đầu.

## Trọng số

Sloan và Woźniakowski [@sloan1998] đưa ý tưởng này vào các không gian hàm. Họ gán cho tọa độ $j$ một trọng số $\gamma_j$, như trong không gian Korobov của @sec:qmcd-lattice. Theo dạng của [@dick2013, Theorem 4.1], với trọng số dạng tích trong các không gian Sobolev có trọng của bài tổng quan đó, có những tập điểm có sai số xấu nhất bị chặn bởi một số không phụ thuộc vào $d$ khi và chỉ khi $\sum_j \gamma_j < \infty$. Với các trọng số bằng nhau, cận phải tăng theo $d$; các trọng số $\gamma_j = 1/j$ không thỏa mãn điều kiện, nhưng chỉ thiếu một chút. Để có một tốc độ gần $n^{-1}$ không phụ thuộc vào $d$, điều kiện mạnh hơn $\sum_j \gamma_j^{1/2} < \infty$ là đủ [@dick2013, Section 4.1]. @thm:qmcd-cbc là một kết quả cùng loại cho không gian Korobov, và cách dựng của nó là tường minh.

Với $g_d$, hệ số của $x_j$ là $1/j$, nên ta dựng dàn với $\gamma_j = 1/j$. Chương trình chạy cách dựng của @sec:qmcd-lattice với $n = 1021$ và $\alpha = 1$, và áp dụng mười phép dịch ngẫu nhiên với hạt giống $(2026, 9)$. Nó cũng áp dụng $1021$ điểm Halton đầu tiên. Monte Carlo với cùng $10 \cdot 1021 = 10210$ giá trị sẽ có sai số chuẩn $\sigma(g_d)/\sqrt{10210}$.

| $d$ | trung bình trên dàn | sai số chuẩn của dàn | sai số Halton | sai số chuẩn Monte Carlo |
| --- | --- | --- | --- | --- |
| 5 | $0.999907$ | $1.06 \cdot 10^{-4}$ | $-4.14 \cdot 10^{-3}$ | $3.51 \cdot 10^{-3}$ |
| 10 | $0.999950$ | $1.24 \cdot 10^{-4}$ | $-7.09 \cdot 10^{-3}$ | $3.62 \cdot 10^{-3}$ |
| 20 | $1.000020$ | $1.95 \cdot 10^{-4}$ | $-1.35 \cdot 10^{-2}$ | $3.68 \cdot 10^{-3}$ |

Về sai số chuẩn, dàn được dịch tốt hơn Monte Carlo $33$, $29$ và $19$ lần. Sai số của nó chỉ tăng một chút theo $d$, vì các tọa độ sau thêm ít phương sai. Sai số Halton tăng nhanh hơn: các tọa độ sau dùng các cơ số nguyên tố lớn, và các phép chiếu của chúng kém, như trong @fig:qmcd-halton-projections. Các trọng số đặt công sức của cách dựng vào nơi hàm có phương sai.

## Tiếp theo là gì

Cho đến giờ, ta lấy tích phân theo những phân phối mà ta có thể lấy mẫu trực tiếp. Chương 6 chuyển sang những phân phối mà ta chỉ biết sai khác một hằng số, chẳng hạn một phân phối hậu nghiệm trong thống kê. Ở đó ta dựng một xích Markov có phân phối dài hạn là phân phối mục tiêu $\pi$, và lấy trung bình dọc theo đường đi của nó. Các câu hỏi lại trở về: các trung bình hội tụ nhanh đến đâu, và làm thế nào để ước lượng sai số của chúng từ một lần chạy.

::: check chk:qmcd-next

1. Với $g_5$, tỉ phần nào của phương sai nằm trong các phần cấp 3 trở lên?
2. Vì sao trong bảng cuối, các sai số Halton tăng theo $d$ nhanh hơn các sai số của dàn?
3. Điều kiện $\sum_j \gamma_j < \infty$ có đúng với $\gamma_j = 1/j^2$ không? Với $\gamma_j = 1/j$ thì sao?
:::
