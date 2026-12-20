---
title: Mô phỏng quỹ đạo Brown
source: content/P3-probability-theory/13-brownian-motion/07-brown-simulation.md
source_hash: "6bf22cb4"
translator: agent
reviewed_by: ""
---

Ta ước lượng $\mathbb{P}(\max_{t \le 1} B_t \ge 1)$, bằng $2(1 - \Phi(1)) = 0.3173$ theo @prop:brown-maximum. Hàm Go `LevyHit` dựng $100\,000$ quỹ đạo bằng cách dựng của Lévy ở mức $L$ từ hạt giống $10$, và đếm các quỹ đạo có giá trị trên lưới đạt tới $1$. Đặt $n = 2^L$ là số bước lưới.

| mức $L$ | $n$ | ước lượng | sai số | sai số $\times \sqrt{n}$ |
| --- | --- | --- | --- | --- |
| $4$ | $16$ | $0.2563$ | $0.0610$ | $0.244$ |
| $6$ | $64$ | $0.2843$ | $0.0330$ | $0.264$ |
| $8$ | $256$ | $0.3018$ | $0.0155$ | $0.248$ |
| $10$ | $1024$ | $0.3093$ | $0.0080$ | $0.256$ |

Mọi ước lượng đều quá thấp. Cực đại trên lưới không vượt quá cực đại trên $[0, 1]$, nên một quỹ đạo có thể đạt tới $1$ giữa hai thời điểm lưới mà bị bỏ sót. Trong bảng này, sai số giảm như $0.25 / \sqrt{n}$, nên số bước gấp bốn lần thì sai số giảm một nửa. Hằng số $0.25$ là một giá trị khớp thực nghiệm, và với $n$ lớn hằng số này tiến tới khoảng $0.28$ (@exr:brown-grid-max). Với $100\,000$ quỹ đạo, sai số ngẫu nhiên có độ lệch chuẩn $\sqrt{0.3 \cdot 0.7 / 100\,000} \approx 0.0015$, nên độ chệch chiếm ưu thế cho tới khi $n$ lên đến hàng chục nghìn. Độ chệch có cấp $n^{-1/2}$, cỡ của một số gia trên lưới. @exr:brown-grid-max nghiên cứu nó cho các quỹ đạo trên lưới.

## Ba phương pháp chính xác

Mỗi phương pháp sau đây cho đúng phân phối đồng thời của $B$ tại các thời điểm lưới. Sai số chỉ đến từ những gì xảy ra giữa các thời điểm lưới.

1. Tổng tích lũy. Rút các số gia $N(0, h)$ độc lập và cộng chúng lại: $B_{kh} = B_{(k-1)h} + \sqrt{h} \, Z_k$. Theo @prop:brown-increments, các giá trị có đúng phân phối. Hàm Go `GridPath` làm việc này với $n$ lần rút.
2. Cách dựng của Lévy (@alg:brown-levy). Nó rút giá trị cuối trước, rồi đến các trung điểm, từng mức một. Nó cũng cần $n$ lần rút cho $n = 2^L$ bước, và nó có thể dừng ở bất kỳ mức nào rồi tiếp tục sau.
3. Làm mịn bằng cầu. Cho một quỹ đạo trên một lưới, thêm một điểm bên trong một khoảng lưới, với phân phối có điều kiện dưới đây. Cách này chỉ làm mịn quỹ đạo ở những chỗ cần thiết, chẳng hạn gần mức $1$ ở trên.

Phương pháp thứ ba dựa trên phân phối của $B_s$ khi biết các giá trị tại hai thời điểm bao quanh $s$.

Cho $u < s < v$, đặt $\lambda = (s - u)/(v - u)$, và đặt
$$ Y = B_s - B_u - \lambda (B_v - B_u) . $$
Khi đó $Y$ không tương quan với mỗi $B_r$ với $r \le u$ và với mỗi số gia $B_r - B_v$ với $r \ge v$, vì chúng liên quan đến các khoảng thời gian rời nhau. Nó cũng không tương quan với $B_v - B_u$:
$$ \operatorname{Cov}(Y, B_v - B_u) = (s - u) - \lambda (v - u) = 0 . $$
Phương sai của nó là $(s - u) - 2\lambda (s - u) + \lambda^2 (v - u) = (s - u)(1 - \lambda)$. Theo @prop:lind-uncorrelated-independent, $Y$ độc lập với mọi $B_r$ với $r \notin (u, v)$, và
$$ B_s = B_u + \frac{s - u}{v - u} (B_v - B_u) + Y , \qquad Y \sim N\Big(0, \frac{(s - u)(v - s)}{v - u}\Big) . $$ {#eq:brown-bridge}
Vậy khi biết quỹ đạo bên ngoài $(u, v)$, giá trị $B_s$ có phân phối chuẩn với kỳ vọng nằm trên đường thẳng nối hai giá trị và phương sai $(s - u)(v - s)/(v - u)$. Quy tắc trung điểm của Lévy là trường hợp $s = (u + v)/2$, với phương sai $(v - u)/4$.

Hàm Go `Refine` nhận một quỹ đạo trên lưới với $4$ bước trên $[0, 1]$ và thêm $4$ trung điểm theo @eq:brown-bridge. Trên $200\,000$ quỹ đạo từ hạt giống $4$, hiệp phương sai mẫu của $B_{1/8}$ và $B_{3/8}$ là $0.1257$, phương sai mẫu của $B_{5/8}$ là $0.6270$, và hiệp phương sai của $B_{3/8}$ và $B_1$ là $0.3753$. Các giá trị chính xác là $\frac18$, $\frac58$ và $\frac38$.

Quá trình $B_s - sB_1$ trên $[0, 1]$ là cầu Brown: theo @eq:brown-bridge với $u = 0$ và $v = 1$, nó độc lập với $B_1$, và nó có phương sai $s(1 - s)$. Khi biết hai giá trị đầu mút của một khoảng lưới, xác suất để quỹ đạo vượt qua một mức ở giữa cũng có dạng đóng [@morters2010, Chapter 2]. Với công thức đó, độ chệch của bảng có thể được loại bỏ theo từng quỹ đạo.

::: check chk:brown-simulation
1. Biết $B_0 = 0$ và $B_1 = 1$, hãy tìm phân phối của $B_{1/4}$.
2. Trong bảng, khoảng bao nhiêu bước sẽ đưa độ chệch của `LevyHit` xuống dưới $0.001$?
3. Vì sao biến cố các giá trị trên lưới đạt tới $1$ là một phần của biến cố $\{\max_{t \le 1} B_t \ge 1\}$? Vì sao ước lượng trên lưới của $\mathbb{P}(B_1 \ge 1)$ không bị chệch?
:::
