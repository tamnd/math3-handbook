---
title: "Ba câu hỏi"
source: content/N8-fourier-analysis/04-series-at-work/01-fwrk-examples.md
source_hash: "8351094a"
translator: agent
reviewed_by: ""
---

Chương này áp dụng Chương 1 và 2 cho ba câu hỏi cổ điển và cho một hàm nổi tiếng. Mỗi câu hỏi có một câu trả lời ngắn, được phát biểu ngay bây giờ và được chứng minh sau.

## Đường cong có độ dài cho trước

Một đường cong đóng có độ dài $L$ bao một miền có diện tích $A$. Đường cong nào làm cho $A$ lớn nhất? Co giãn một đường cong theo hệ số $c$ sẽ nhân $L$ với $c$ và $A$ với $c^2$, nên tỉ số $4\pi A/L^2$ không phụ thuộc vào kích thước. Với một đường tròn bán kính $r$, tỉ số này là $4\pi \cdot \pi r^2/(2\pi r)^2 = 1$. Với đa giác đều $n$ cạnh, nó là $\frac{\pi}{n} \cot \frac{\pi}{n}$, bằng $0.78540$ với hình vuông, $0.90690$ với lục giác và $0.97705$ với $n = 12$. Các giá trị tăng dần về $1$ nhưng luôn nhỏ hơn giá trị đó.

Câu trả lời là đường tròn: mọi đường cong đóng không tự cắt đều có $4\pi A \le L^2$, với dấu bằng chỉ cho đường tròn. Đây là bất đẳng thức đẳng chu. Mục 4.3 chứng minh nó cho các đường cong thuộc lớp $C^1$ bằng cách so sánh từng số hạng của hai tổng các hệ số Fourier.

## Các bội của căn bậc hai của hai

Các số $n\sqrt2$ là $1.41421$, $2.82843$, $4.24264$, $5.65685$, $7.07107$ với $n = 1, \dots, 5$. Chỉ giữ lại các phần lẻ: $0.41421$, $0.82843$, $0.24264$, $0.65685$, $0.07107$. Chúng nhảy khắp $[0, 1)$ mà không có quy luật nào nhìn thấy được. Hãy đếm xem trong $N$ số đầu tiên có bao nhiêu số rơi vào $[0, \frac12)$. Với $N = 100$, $1000$ và $10000$, số lượng là $51$, $501$ và $5002$, mỗi lần đều gần một nửa. @fig:fwrk-weyl xếp các phần lẻ vào mười ô có độ rộng $0.1$.

::: figure fig:fwrk-weyl {fig=n8-fwrk-weyl panels=3 width=1.0}
Các phần lẻ của $n\sqrt2$, $n = 1, \dots, N$, trong mười ô có độ rộng $0.1$, biểu diễn bằng số lượng của mỗi ô chia cho $N/10$. (a)~$N = 100$: các số lượng nằm giữa $9$ và $11$. (b)~$N = 1000$: giữa $99$ và $101$. (c)~$N = 10000$: giữa $998$ và $1002$.
:::

Một dãy có tính chất này, trong đó mỗi khoảng nhận được phần công bằng của các số hạng, được gọi là phân bố đều modulo $1$. Mục 4.4 kiểm tra tính chất đó bằng các trung bình của $e^{2\pi i k x_n}$, mà với $x_n = n\alpha$ là các tổng cấp số nhân. Cũng phép thử đó giải thích vì sao $30.1$ phần trăm các lũy thừa $2^n$ bắt đầu bằng chữ số $1$.

## Nhiệt trong một vòng

Chương 1 mở đầu bằng nhiệt độ $u(\theta, t)$ của một vòng mảnh, tuân theo @eq:fser-heat, $u_t = u_{\theta\theta}$. Mỗi sóng $e^{in\theta}$ tắt dần với tốc độ riêng $e^{-n^2 t}$ của nó. Vậy nhiệt độ bắt đầu bằng $f$ phải là
$$ u(\theta, t) = \sum_{n \in \mathbb{Z}} \hat f(n) e^{-n^2 t} e^{in\theta} . $$ {#eq:fwrk-heat-series}
Bắt đầu với sóng vuông $w$, bằng $1$ trên $(0, \pi)$ và $-1$ trên $(-\pi, 0)$, như trong Chương 2. Chuỗi của nó có các số hạng $\frac{4}{\pi k} \sin k\theta$ với $k$ lẻ. Sóng với $k = 1$ tắt dần như $e^{-t}$ và sóng tiếp theo như $e^{-9t}$, nên sau một thời gian ngắn, vòng gần như chỉ còn một sóng sin.

## Kế hoạch

Mục 4.2 chứng minh bất đẳng thức Wirtinger bằng đẳng thức Parseval, và Mục 4.3 suy ra bất đẳng thức đẳng chu từ nó. Mục 4.4 chứng minh tiêu chuẩn Weyl bằng định lý Fejér và áp dụng nó. Mục 4.5 và 4.6 nghiên cứu phương trình truyền nhiệt và nhân của nó. Mục 4.7 quay lại hàm Weierstrass của N3 và chứng tỏ, bằng nhân de la Vallée Poussin, rằng một số hàm trong họ này không có đạo hàm tại bất kỳ điểm nào. Mục 4.8 so sánh Mục 4.4 với chứng minh định lý Weyl bằng lý thuyết ergodic trong N10.

::: check chk:fwrk-examples
1. Tính $\frac{\pi}{n} \cot \frac{\pi}{n}$ với $n = 3$, tức tam giác đều, và đối chiếu với $4\pi A/L^2$ tính từ cạnh.
2. Trong năm phần lẻ liệt kê ở trên, những phần lẻ nào nằm trong $[0, \frac12)$?
3. Dùng @eq:fwrk-heat-series để tìm nhiệt độ khi $f(\theta) = \cos\theta$.
:::
