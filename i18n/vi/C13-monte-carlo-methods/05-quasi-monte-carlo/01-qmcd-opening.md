---
title: "Các điểm trải ra đều"
source: content/C13-monte-carlo-methods/05-quasi-monte-carlo/01-qmcd-opening.md
source_hash: "fb8ea802"
translator: agent
reviewed_by: ""
---

Ước lượng Monte Carlo thô của Chương 1 có căn sai số bình phương trung bình $\sigma/\sqrt{n}$ trong mọi số chiều. Điểm yếu của nó thấy được ngay trên hình vẽ: các điểm độc lập tụ thành cụm và để lại những lỗ trống. Chương này thay các điểm ngẫu nhiên bằng những điểm được chọn để lấp đầy hình lập phương một cách đều đặn, và hỏi khi đó sai số giảm đến mức nào.

## Ba tập gồm 256 điểm

@fig:qmcd-opening cho thấy ba tập gồm 256 điểm: các điểm đều độc lập rút với hạt giống $(2026, 51)$, tập các tâm ô $((i + \frac{1}{2})/16, (j + \frac{1}{2})/16)$, và 256 điểm Halton đầu tiên của @sec:qmcd-halton. Một hàm chỉ phụ thuộc vào $x_1$ chỉ thấy 16 điểm trong số các tâm ô, còn 256 giá trị của $x_1$ ở các điểm Halton thì khác nhau từng đôi một. Độ lệch sao $D^*_n$ của @sec:qmcd-discrepancy đo độ đều bằng một con số. Chương trình cho $D^*_{256} = 0.0736$ với các điểm ngẫu nhiên, $0.0615$ với các tâm ô và $0.0188$ với các điểm Halton.

## Sai số trong 2, 5 và 10 chiều

Ta lấy lại hàm dưới dấu tích phân của @eq:mcin-exp-product,

$$ h_d(x) = \prod_{j=1}^d \frac{e^{x_j}}{e - 1} , \qquad \int_{[0,1]^d} h_d = 1 . $$

Ta so sánh ba quy tắc với $n = 2^{10}$ và $n = 2^{20}$ điểm. Với Monte Carlo, ta cho căn sai số bình phương trung bình $\sigma_d/\sqrt{n}$, với

$$ \sigma_d^2 = \Big( \frac{e + 1}{2(e - 1)} \Big)^d - 1 , $$

vì $\int_0^1 e^{2t} \, dt/(e - 1)^2 = (e + 1)/(2(e - 1))$. Quy tắc tâm ô lấy $k^d = n$ tâm của các hình lập phương cạnh $1/k$. Trong một biến, trung bình của $e^t$ tại các tâm là một tổng cấp số nhân, và sai số của quy tắc tâm ô trong $d$ biến là

$$ \Big( \frac{1/(2k)}{\sinh(1/(2k))} \Big)^d - 1 . $$

Quy tắc Halton lấy $n$ điểm Halton đầu tiên với $d$ số nguyên tố đầu tiên làm cơ số. Sai số của nó lấy từ chương trình `examples/C13/qmc`.

| $d$ | $n$ | Monte Carlo (căn sai số bình phương trung bình) | tâm ô | Halton |
| --- | --- | --- | --- | --- |
| 2 | $2^{10}$ | $1.29 \cdot 10^{-2}$ | $-8.14 \cdot 10^{-5}$ ($k = 32$) | $-2.58 \cdot 10^{-3}$ |
| 2 | $2^{20}$ | $4.03 \cdot 10^{-4}$ | $-7.95 \cdot 10^{-8}$ ($k = 1024$) | $-3.75 \cdot 10^{-6}$ |
| 5 | $2^{10}$ | $2.17 \cdot 10^{-2}$ | $-1.29 \cdot 10^{-2}$ ($k = 4$) | $-1.05 \cdot 10^{-2}$ |
| 5 | $2^{20}$ | $6.79 \cdot 10^{-4}$ | $-8.13 \cdot 10^{-4}$ ($k = 16$) | $-2.04 \cdot 10^{-5}$ |
| 10 | $2^{10}$ | $3.42 \cdot 10^{-2}$ | $-9.87 \cdot 10^{-2}$ ($k = 2$) | $-5.06 \cdot 10^{-2}$ |
| 10 | $2^{20}$ | $1.07 \cdot 10^{-3}$ | $-2.57 \cdot 10^{-2}$ ($k = 4$) | $-1.15 \cdot 10^{-4}$ |

Trong hai chiều, quy tắc tâm ô thắng, vì sai số của nó có bậc $k^{-2} = n^{-1}$. Trong năm và mười chiều, nó có ít điểm trên mỗi trục, và nó thua Monte Carlo tại $n = 2^{20}$. Từ $n = 2^{10}$ đến $n = 2^{20}$, sai số Halton giảm khoảng 690, 510 và 440 lần với $d = 2$, 5 và 10. Con số này không xa hệ số $1024$ của tốc độ $n^{-1}$, trong khi sai số Monte Carlo chỉ giảm 32 lần. Nhưng tại $n = 2^{10}$ với $d = 10$, quy tắc Halton không tốt hơn Monte Carlo: lợi thế của nó cần đủ nhiều điểm.

## Kế hoạch của chương

Bảng trên đặt ra ba câu hỏi: đo độ đều của một tập điểm như thế nào (@sec:qmcd-discrepancy), sai số phụ thuộc vào độ đều đó ra sao (@sec:qmcd-koksma), và độ lệch có thể nhỏ đến đâu (@sec:qmcd-halton, @sec:qmcd-nets và @sec:qmcd-lower). @sec:qmcd-lattice chuyển sang các quy tắc dàn cho các hàm tuần hoàn, với một công thức sai số chính xác. @sec:qmcd-randomized đưa tính ngẫu nhiên trở lại để có một ước lượng của sai số, và @sec:qmcd-next giải thích vì sao phương pháp này hiệu quả trong hàng trăm chiều với một số hàm dưới dấu tích phân. Một quy tắc lấy trung bình của $f$ trên những điểm tất định như vậy là một quy tắc tựa Monte Carlo. Cái tên cũ này không chính xác, vì không có gì ngẫu nhiên cho đến @sec:qmcd-randomized.

::: check chk:qmcd-opening

1. Tập $k \times k$ tâm ô có bao nhiêu giá trị khác nhau của $x_1$, và một tập gồm $k^2$ điểm đều độc lập có bao nhiêu giá trị như vậy, với xác suất 1?
2. Dùng công thức của $\sigma_d$ để tìm căn sai số bình phương trung bình của Monte Carlo với $d = 5$ và $n = 2^{14}$.
3. Theo bảng, sai số Halton giảm bao nhiêu lần từ $n = 2^{10}$ đến $n = 2^{20}$ với $d = 5$? Điều đó gợi ý lũy thừa nào của $n$?
:::
