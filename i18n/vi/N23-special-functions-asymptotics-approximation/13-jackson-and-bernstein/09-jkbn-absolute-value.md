---
title: "Hàm $|x|$ và hằng số Bernstein"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/09-jkbn-absolute-value.md
source_hash: "aaf78a84"
translator: agent
reviewed_by: ""
---

## Hai cận

Trong @sec:chba-rational, các hàm hữu tỉ xấp xỉ $|x|$ với sai số nhỏ hơn $3 e^{-\sqrt n}$. Bây giờ ta có thể nói chính xác các đa thức kém hơn bao nhiêu.

::: proposition prop:jkbn-absolute (Cỡ của $E_n(|x|)$) {lean="none: Mathlib không có tốc độ xấp xỉ nào; chứng minh sẽ có cùng với tệp Lean của tập này"}
Với mọi $n \ge 0$
$$ \frac{1}{4\pi (n+1)} \le E_n(|x|) \le \frac{\pi}{2(n+1)} . $$
:::

::: proof
Cận trên là phần 3 của @cor:jkbn-jackson-interval, vì $|x|$ có độ dốc $\pm 1$.

*Cận dưới.* Theo phần 1 của cùng hệ quả đó, và nhờ một phép tịnh tiến $\frac\pi2$, $E_n(|x|) = E_n^*(|\cos \theta|) = E_n^*(|\sin \theta|)$. Ta tìm một hàm $K$ trực giao với $\mathcal{T}_n$ và nhìn thấy rõ $|\sin \theta|$. Đặt
$$ K(\theta) = \cos \big( (2n+1) \theta \big) \, F_n(\theta) , \qquad F_n(\theta) = \sum_{|l| \le n} \Big( 1 - \frac{|l|}{n+1} \Big) \cos l\theta \ge 0 . $$
Ở đây $F_n$ là nhân Fejér (@prop:fejr-fejer-formula). Khi đó $K(\theta) = \sum_{|l| \le n} (1 - \frac{|l|}{n+1}) \cos (2n + 1 + l) \theta$, với các tần số từ $n + 1$ đến $3n + 1$. Vậy $K$ trực giao với $\mathcal{T}_n$. Với mỗi $T \in \mathcal{T}_n$
$$ \Big| \frac{1}{2\pi} \int_0^{2\pi} |\sin \theta| \, K(\theta) \, d\theta \Big| = \Big| \frac{1}{2\pi} \int_0^{2\pi} \big( |\sin \theta| - T(\theta) \big) K(\theta) \, d\theta \Big| \le \big\lVert |\sin| - T \big\rVert , $$
vì $\frac{1}{2\pi} \int |K| \le \frac{1}{2\pi} \int F_n = 1$. Vậy vế trái là một cận dưới của $E_n^*(|\sin \theta|)$.

*Vế trái.* Chuỗi Fourier hội tụ đều (@exr:fser-abs-sine). Chuỗi đó là
$$ |\sin \theta| = \frac2\pi - \frac4\pi \sum_{j=1}^\infty \frac{\cos 2j\theta}{4j^2 - 1} . $$ {#eq:jkbn-abs-sine}
Trung bình của $\cos m\theta \cdot \cos m\theta$ là $\frac12$ với $m \ge 1$. Với $m = 2n + 1 + l$, chỉ $l$ lẻ mới cho $m$ chẵn. Vậy vế trái là
$$ \frac2\pi \sum_{|l| \le n, \ l \text{ lẻ}} \Big( 1 - \frac{|l|}{n+1} \Big) \frac{1}{(2n + 1 + l)^2 - 1} . $$
Mọi số hạng đều cùng dấu. Hàm $\frac{1}{x^2 - 1}$ lồi với $x > 1$. Vậy tổng của hai số hạng ứng với $l$ và $-l$ không tăng nếu ta thay $l$ bằng 0 trong mẫu số, và mẫu số trở thành $(2n+1)^2 - 1 = 4n(n+1)$. Tổng của các số $1 - \frac{|l|}{n+1}$ theo $l$ lẻ là $\frac{n+1}{2}$ với $n$ lẻ và $\frac{n(n+2)}{2(n+1)}$ với $n$ chẵn. Tổng này ít nhất là $\frac n2$. Với $n \ge 1$ ta được
$$ E_n(|x|) \ge \frac2\pi \cdot \frac n2 \cdot \frac{1}{4n(n+1)} = \frac{1}{4\pi(n+1)} . $$
Với $n = 0$, sai số là $\frac12$.
:::

@cor:jkbn-inverse-smooth cho một khẳng định yếu hơn mà không cần tính toán. Nếu $E_n(|x|)$ là $O(n^{-1-\alpha})$ với một $\alpha > 0$ nào đó, thì $|\cos \theta|$ sẽ có đạo hàm tại $\frac\pi2$, nhưng hàm này không có đạo hàm ở đó.

## Hằng số Bernstein

Mệnh đề để lại một thừa số $2\pi^2$ giữa hai cận. Phương pháp thay điểm cho chính các số đó.

| $n$ | $2$ | $4$ | $8$ | $16$ | $32$ |
| --- | --- | --- | --- | --- | --- |
| $E_n(\lvert x \rvert)$ | $0.125$ | $0.0676209$ | $0.0346897$ | $0.0174681$ | $0.0087499$ |
| $n E_n(\lvert x \rvert)$ | $0.25$ | $0.270484$ | $0.277518$ | $0.279489$ | $0.279998$ |

Hàng thứ hai có vẻ có một giới hạn. Bernstein chứng minh điều này vào năm 1914 [@bernstein1914b]:
$$ \beta = \lim_{m \to \infty} 2m \, E_{2m}(|x|) \quad \text{tồn tại, và} \quad 0.278 < \beta < 0.286 . $$
Số $\beta$ là **hằng số Bernstein**. Ta phát biểu điều này và phần còn lại của mục mà không chứng minh. Với $n$ lẻ ta có $E_n(|x|) = E_{n-1}(|x|)$, nên $n E_n(|x|)$ có cùng giới hạn.

Bernstein nhận xét rằng $\frac{1}{2\sqrt\pi} = 0.28209\dots$ nằm giữa hai cận của ông, và gọi đó là một sự trùng hợp kỳ lạ. Trong 70 năm, câu hỏi $\beta$ có phải là số này hay không vẫn là một câu hỏi mở. Varga và Carpenter đưa ra câu trả lời vào năm 1985 [@vargacarpenter1985]. Họ chứng minh
$$ 0.2801685 < \beta < 0.2801734 , $$
nên $\beta$ không phải là $\frac{1}{2\sqrt\pi}$. Với $m \le 52$, họ cũng tính $E_{2m}(|x|)$ đến khoảng 95 chữ số. Từ các số này, họ tìm được $\beta = 0.28016949902\dots$ bằng phép ngoại suy. Trong bài báo của họ, giá trị này có 50 chữ số, nhưng các chữ số đi xa hơn hai cận vừa nêu thì không được chứng minh ở đó. @fig:jkbn-absolute cho thấy hai ứng viên gần nhau đến mức nào.

::: figure fig:jkbn-absolute {fig=n23-jkbn-absolute width=0.85}
Các số $n E_n(|x|)$ với $n$ chẵn từ 4 đến 50 (chấm tròn). Đường nét liền ở $\beta = 0.28017$ và đường nét đứt ở $\frac{1}{2\sqrt\pi} = 0.28209$. Tại $n = 50$, số này là $0.28010$.
:::

Varga và Carpenter viết rằng việc $\beta$ có thể biểu diễn được bằng các hàm và các hằng số đã biết hay không là một câu hỏi mở. Vào ngày 27 tháng 12 năm 2026, ta không tìm thấy công thức nào như vậy trong các tài liệu.

::: check chk:jkbn-absolute
1. Một đa thức cần bậc nào để xấp xỉ $|x|$ với sai số $10^{-3}$? Hãy dùng $\beta$.
2. Hãy so sánh kết quả này với cận $3 e^{-\sqrt n}$ của @thm:chba-newman cho các hàm hữu tỉ.
3. Vì sao bảng chỉ có các số $n$ chẵn?
:::
