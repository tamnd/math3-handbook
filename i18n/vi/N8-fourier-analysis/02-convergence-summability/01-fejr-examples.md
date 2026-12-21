---
title: "Hai sóng và một lời cảnh báo"
source: content/N8-fourier-analysis/02-convergence-summability/01-fejr-examples.md
source_hash: "932636b2"
translator: agent
reviewed_by: ""
---

Nhắc lại từ Chương 1 rằng một hàm $f$ khả tích trên đường tròn có các hệ số Fourier và các tổng riêng
$$ \hat f(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) e^{-in\theta} \, d\theta , \qquad S_N f(\theta) = \sum_{n=-N}^{N} \hat f(n) e^{in\theta} . $$
Chương này hỏi khi nào $S_N f(\theta)$ có giới hạn khi $N \to \infty$, và khi nào giới hạn đó là $f(\theta)$. Hai sóng có bước nhảy cho thấy điều ta nên chờ đợi.

Sóng vuông $w$ là $\operatorname{sign}\theta$ trên $(-\pi, \pi)$, nên $w = 1$ trên $(0, \pi)$ và $w = -1$ trên $(-\pi, 0)$. Giá trị của nó tại $0$ và $\pi$ không làm thay đổi các hệ số. Với $n \ne 0$,
$$ \hat w(n) = \frac{1}{2\pi} \Big( \int_0^\pi e^{-in\theta} \, d\theta - \int_{-\pi}^0 e^{-in\theta} \, d\theta \Big) = \frac{1 - (-1)^n}{\pi i n} , $$
bằng $\frac{2}{\pi i n}$ với $n$ lẻ và $0$ với $n$ chẵn, và $\hat w(0) = 0$. Các số hạng ứng với $n$ và $-n$ gộp lại thành một hàm sin, vì $e^{in\theta} - e^{-in\theta} = 2i \sin n\theta$. Vậy
$$ S_N w(\theta) = \frac{4}{\pi} \sum_{\substack{k \le N \\ k \text{ odd}}} \frac{\sin k\theta}{k} . $$ {#eq:fejr-square-sum}
Tại $\theta = 0$ và $\theta = \pi$ mọi số hạng đều triệt tiêu, nên ở đó $S_N w = 0$. Giá trị $0$ là trung bình của các giới hạn $1$ và $-1$ của $w$ từ hai phía.

Sóng răng cưa $v$ là $v(\theta) = \theta$ trên $(-\pi, \pi)$, thác triển với chu kỳ $2\pi$. Nó nhảy từ $\pi$ xuống $-\pi$ tại $\theta = \pi$. Tích phân từng phần cho $\hat v(0) = 0$ và $\hat v(n) = (-1)^n i / n$ với $n \ne 0$, nên
$$ S_N v(\theta) = 2 \sum_{k=1}^{N} (-1)^{k+1} \frac{\sin k\theta}{k} = 2 \Big( \sin\theta - \frac{\sin 2\theta}{2} + \frac{\sin 3\theta}{3} - \cdots \Big) . $$ {#eq:fejr-sawtooth-sum}
Tại bước nhảy $\theta = \pi$, tổng lại bằng $0$, tức trung bình của $\pi$ và $-\pi$.

Cả hai sóng gợi ý một quy tắc: chuỗi hội tụ về $f(\theta)$ ở nơi $f$ liên tục, và về trung bình của hai phía tại một bước nhảy. Mục 2.3 chứng minh quy tắc này cho mọi hàm có biến phân bị chặn.

## Tính liên tục là chưa đủ

Trong nhiều thập kỷ, người ta chưa biết liệu mọi hàm liên tục có chuỗi Fourier hội tụ hay không. N3 đã chỉ ra rằng không. Theo @cor:baire-fourier-divergence, các hàm liên tục có các tổng riêng tại $0$ không bị chặn tạo thành một tập thặng dư của $C(\mathbb{T})$. Chứng minh bằng định lý Baire cho thấy những hàm như vậy tồn tại, và thậm chí chúng là điển hình, nhưng nó không chỉ ra hàm nào cụ thể. Du Bois-Reymond tìm ra ví dụ đầu tiên vào năm 1876 [@duboisreymond1876]. Mục 2.8 xây dựng một ví dụ bằng tay, theo một cách dựng đơn giản hơn của Fejér.

Vậy sự hội tụ phải đến từ một điều gì đó hơn tính liên tục. Ở đây ta nghiên cứu hai lối thoát.

1. Đòi hỏi nhiều hơn ở $f$ gần điểm đó: một điều kiện Hölder (tiêu chuẩn Dini của Mục 2.3), hoặc biến phân bị chặn (tiêu chuẩn Dirichlet-Jordan).
2. Đòi hỏi ít hơn ở chuỗi: thay $S_N f$ bằng một trung bình của $S_0 f, \dots, S_N f$ (Mục 2.5), hoặc bằng tổng $\sum_n r^{|n|} \hat f(n) e^{in\theta}$ với $r \to 1$ (Mục 2.6). Các trung bình này hội tụ với mọi $f$ liên tục.

::: check chk:fejr-examples
1. Đặt $\theta = \frac{\pi}{2}$ vào @eq:fejr-square-sum. Bạn được chuỗi nào, và tổng của nó phải bằng bao nhiêu nếu quy tắc trên đúng?
2. Đặt $\theta = \frac{\pi}{2}$ vào @eq:fejr-sawtooth-sum. Bạn được chuỗi nào?
3. Đặt $f = w + v$. Theo quy tắc, $S_N f(\pi)$ phải dần tới giá trị nào?
:::
