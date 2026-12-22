---
title: "Từ một dãy tới một hàm"
source: content/T3-analytic-number-theory/01-dirichlet-series/01-ands-opening.md
source_hash: "6c915a33"
translator: agent
reviewed_by: ""
---

Hãy bắt đầu với mười giá trị. Các số $\tau(1), \dots, \tau(10)$ là 1, 2, 2, 3, 2, 4, 2, 4, 3, 4, tổng của chúng là 27, nên trung bình là $2.7$. Ta viết $D(x) = \sum_{n \le x} \tau(n)$ và so sánh $D(x)/x$ với $\log x$.

| $x$ | $D(x)$ | $D(x)/x$ | $\log x$ | hiệu |
| --- | --- | --- | --- | --- |
| $10$ | 27 | 2.7000 | 2.3026 | 0.3974 |
| $10^2$ | 482 | 4.8200 | 4.6052 | 0.2148 |
| $10^3$ | 7 069 | 7.0690 | 6.9078 | 0.1612 |
| $10^4$ | 93 668 | 9.3668 | 9.2103 | 0.1565 |
| $10^5$ | 1 166 750 | 11.6675 | 11.5129 | 0.1546 |
| $10^6$ | 13 970 034 | 13.9700 | 13.8155 | 0.1545 |

Theo @thm:arf-divisor-sum, hiệu này nằm giữa $-1$ và $1$. Bảng cho biết nhiều hơn hẳn: hiệu có vẻ có một giới hạn gần $0.1544$. Trong @sec:ands-mean-values ta chứng minh rằng giới hạn là $2\gamma - 1$, với sai số cỡ $\frac{1}{\sqrt x}$. Trung bình ở gần $x$ lớn hơn một chút so với trung bình từ 1 tới $x$. Nó là đạo hàm của $x \log x + (2\gamma - 1)x$, tức là $\log x + 2\gamma$, đường cong nét đứt trong @fig:ands-opening.

## Chuỗi của dãy

Phương pháp của Dirichlet thay dãy bằng một hàm. Với $s > 1$ thực, chuỗi $\zeta(s) = \sum_{n \ge 1} n^{-s}$ hội tụ tuyệt đối. Hãy nhân nó với chính nó. Các số hạng $a^{-s}$ và $b^{-s}$ cho $(ab)^{-s}$. Vậy các cặp $(1, 6)$, $(2, 3)$, $(3, 2)$ và $(6, 1)$ đều cho $6^{-s}$, và $6^{-s}$ xuất hiện $\tau(6) = 4$ lần. Tổng quát
$$ \zeta(s)^2 = \sum_{a = 1}^{\infty} \sum_{b = 1}^{\infty} \frac{1}{(ab)^s} = \sum_{n = 1}^{\infty} \frac{\tau(n)}{n^s} . $$ {#eq:ands-tau-series}
Các giá trị của $\tau$ thì nhảy, nhưng hàm ở vế trái thì trơn. Tại $s = 2$ nó bằng $\frac{\pi^4}{36} = 2.7058$, theo @prop:res-basel.

Làm sao một hàm như vậy có thể biết một giá trị trung bình? Hãy nhìn vào $s$ gần 1. Theo @thm:gz-zeta-continuation, $\zeta(s)$ ở đó gần với $\frac{1}{s - 1}$, nên $\zeta(s)^2$ gần với $\frac{1}{(s - 1)^2}$. Dãy $\log n$ có chuỗi $\sum n^{-s} \log n = -\zeta'(s)$, và hàm này cũng gần với $\frac{1}{(s - 1)^2}$. Hai dãy có cùng trung bình ở bậc thứ nhất, và các hàm của chúng có cùng độ lớn gần $s = 1$. Số hạng tiếp theo cũng có ý nghĩa. Theo @eq:gz-zeta-minus-pole, $\zeta(s) = \frac{1}{s - 1} + \gamma + \cdots$, nên $\zeta(s)^2 = \frac{1}{(s - 1)^2} + \frac{2\gamma}{s - 1} + \cdots$. Số $2\gamma$ chính là số trong đường cong nét đứt.

Đây chưa phải là một chứng minh. Đặt $a_n = n \log 2$ khi $n$ là một lũy thừa của 2, và $a_n = 0$ trong các trường hợp khác. Chuỗi của dãy này là chuỗi hình học, với tổng $\frac{\log 2}{1 - 2^{1 - s}}$. Gần $s = 1$, tổng này gần với $\frac{1}{s - 1}$, giống như $\zeta(s)$. Nhưng trung bình của $a_1, \dots, a_n$ không có giới hạn: tại $n = 2^k$ nó gần bằng $2 \log 2$, còn ngay trước $n = 2^{k + 1}$ một bước nó chỉ là $\log 2$. Vậy độ lớn gần một điểm là chưa đủ, và ta đặt ba câu hỏi.

1. Với những số phức $s$ nào thì $\sum a_n n^{-s}$ hội tụ, và tổng có phải là một hàm chỉnh hình không?
2. Những phép toán nào trên các dãy ứng với tích, thương và đạo hàm của các hàm?
3. Hàm biết gì về các tổng $\sum_{n \le x} a_n$?

Các Mục 1.3 tới 1.5 trả lời hai câu đầu, và @sec:ands-landau có một câu trả lời đầu tiên cho câu thứ ba. Câu trả lời đầy đủ cần một tích phân chu tuyến và có ở Chương 3. Nhưng các Mục 1.7 và 1.8 tìm được nhiều điều chỉ với các số thực. Tất cả đều dựa vào một công cụ, phép lấy tổng từng phần.

Ta viết $s = \sigma + it$ với $\sigma$ và $t$ thực. Khi đó $n^{-s} = e^{-s \log n}$, và $\lvert n^{-s} \rvert = n^{-\sigma}$. Vậy độ lớn của một số hạng chỉ phụ thuộc vào $\sigma$, và các miền trong chương này là các nửa mặt phẳng $\sigma > \sigma_0$.

::: check chk:ands-opening
1. Tìm hệ số của $12^{-s}$ trong $\zeta(s)^2$ và trong $\zeta(s)^3$.
2. Tổng $D(200)$ là 1098. Bạn chờ đợi giá trị nào cho $D(210)$? Giá trị đúng là 1166.
3. Dãy nào có hàm $\zeta(s)\, \zeta(s - 1)$, với $s > 2$?
:::
