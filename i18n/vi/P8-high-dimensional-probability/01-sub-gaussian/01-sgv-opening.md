---
title: "Một nghìn đồng xu"
source: content/P8-high-dimensional-probability/01-sub-gaussian/01-sgv-opening.md
source_hash: "712e612c"
translator: agent
reviewed_by: ""
---

Hãy tung một đồng xu cân đối 1000 lần, và gọi $H$ là số mặt ngửa. Kỳ vọng của $H$ là 500, phương sai là 250, và độ lệch chuẩn vào khoảng 15.8. Xác suất để có ít nhất 600 mặt ngửa là bao nhiêu?

| phương pháp | thông tin được dùng | giá trị cho $\mathbb{P}(H \ge 600)$ |
| --- | --- | --- |
| Chebyshev (@thm:chebyshev-inequality) | phương sai | không quá $0.025$ |
| Hoeffding (@thm:hoeffding) | các giá trị nằm trong $[0, 1]$ | không quá $e^{-20} \approx 2.1 \cdot 10^{-9}$ |
| tổng chính xác | toàn bộ phân phối | $1.4 \cdot 10^{-10}$ |

Cận Chebyshev lệch tám bậc độ lớn, còn cận Hoeffding chỉ lớn hơn giá trị chính xác khoảng 15 lần. @fig:sgv-opening vẽ các cận này cho mọi ngưỡng đến 620.

## Đó là tính chất nào?

Tính chất nào của đồng xu cho ta một đuôi như $e^{-t^2}$? Chứng minh bất đẳng thức Hoeffding trong P1 có câu trả lời. Chứng minh đó viết $\mathbb{P}(S \ge t) \le e^{-\lambda t}\,\mathbb{E}[e^{\lambda S}]$ và tách kỳ vọng cuối thành một tích theo các số hạng độc lập. Tính bị chặn của các số hạng chỉ được dùng một lần, để có cận $\mathbb{E}[e^{\lambda X}] \le e^{\lambda^2/8}$ cho một đồng xu $X$ đã quy tâm.

Vậy mọi biến có một cận dạng $\mathbb{E}[e^{\lambda X}] \le e^{a\lambda^2}$ cũng dùng được như thế. Một biến Gauss có kỳ vọng 0 thỏa mãn cận này với dấu bằng, và biến đó không bị chặn. Mục 1.2 cho thấy rằng với một biến có kỳ vọng 0, đây là một tính chất của đuôi: $\mathbb{P}(|X| \ge t)$ có cỡ không quá $e^{-ct^2}$ với một $c > 0$ nào đó.

## Còn lại gì khi thiếu tính chất đó?

Bây giờ cho $X_1, \ldots, X_n$ là các thời gian chờ độc lập có phân phối mũ với kỳ vọng 1. Một biến trong số đó có đuôi $\mathbb{P}(X_1 \ge s) = e^{-s}$. Tổng $S$ của chúng có kỳ vọng $n$ và phương sai $n$. Chỉ một số hạng lớn đã làm cho tổng lớn: $\mathbb{P}(S \ge n + t) \ge \mathbb{P}(X_1 \ge n + t) = e^{-n-t}$. Vậy không cận nào dạng $2e^{-ct^2/n}$ có thể đúng với mọi $t$.

Nhưng định lý giới hạn trung tâm nói rằng gần kỳ vọng của nó, $S$ trông giống một biến Gauss. Vậy phải có hai chế độ. Với $n = 1000$, đuôi chính xác của $S$ là một tổng hữu hạn, và chương trình của @sec:sgv-computing tính tổng đó.

| $t$ | $50$ | $100$ | $200$ | $400$ | $1000$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{P}(S \ge 1000 + t)$ | $5.9 \cdot 10^{-2}$ | $1.1 \cdot 10^{-3}$ | $1.3 \cdot 10^{-9}$ | $8.0 \cdot 10^{-30}$ | $6.8 \cdot 10^{-136}$ |
| đuôi Gauss với phương sai $1000$ | $5.7 \cdot 10^{-2}$ | $7.8 \cdot 10^{-4}$ | $1.3 \cdot 10^{-10}$ | $5.7 \cdot 10^{-37}$ | $9.0 \cdot 10^{-220}$ |

Với $t = 50$ hai hàng gần nhau, và với $t = 1000$ chúng khác nhau 84 bậc độ lớn. Bất đẳng thức Bernstein trong @sec:sgv-bernstein mô tả cả hai chế độ bằng một công thức.

::: check chk:sgv-opening
1. Bất đẳng thức Hoeffding cho cận nào đối với xác suất có ít nhất 550 mặt ngửa? Giá trị chính xác là $8.7 \cdot 10^{-4}$.
2. Cho $X$ có mật độ $\frac{3}{2}|x|^{-4}$ với $|x| \ge 1$. Với những $\lambda$ nào thì $\mathbb{E}[e^{\lambda X}]$ hữu hạn? Biến $X$ có thể thỏa mãn một cận $\mathbb{E}[e^{\lambda X}] \le e^{a\lambda^2}$ không?
:::
