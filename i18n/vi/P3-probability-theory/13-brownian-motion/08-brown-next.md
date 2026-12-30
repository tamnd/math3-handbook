---
title: Đi tiếp từ đây
source: content/P3-probability-theory/13-brownian-motion/08-brown-next.md
source_hash: "b9c232af"
translator: agent
reviewed_by: ""
---

@sec:brown-scaling-walks đã chỉ ra rằng các bước ngẫu nhiên co giãn có các phân phối hữu hạn chiều của chuyển động Brown ở giới hạn. @sec:brown-martingales đã chỉ ra rằng các cực đại của chúng có phân phối của $\lvert B_1 \rvert$ ở giới hạn. Cả hai đều là cái bóng của một định lý về toàn bộ quỹ đạo. Gọi $\widetilde{W}_n$ là bước ngẫu nhiên $S_k / \sqrt{n}$ tại các thời điểm $k/n$, nối với nhau bằng các đoạn thẳng, sao cho $\widetilde{W}_n$ là một phần tử ngẫu nhiên của $C[0, 1]$ với mêtric đều.

::: proposition prop:brown-donsker (Nguyên lý bất biến Donsker)
Cho $\xi_1, \xi_2, \ldots$ độc lập cùng phân phối với trung bình $0$ và phương sai $1$. Khi đó các phân phối của $\widetilde{W}_n$ trên $C[0, 1]$ hội tụ yếu tới độ đo Wiener trên $C[0, 1]$.
:::

::: lean prop:brown-donsker
:::

Ta phát biểu kết quả này mà không chứng minh [@donsker1951; @billingsley1999, Theorem 8.2]. Chứng minh bổ sung tính chặt vào @prop:brown-walk-fdd: các quỹ đạo của $\widetilde{W}_n$ không được dao động quá nhiều, đều theo $n$. Định lý Prokhorov (@thm:wconv-prokhorov) khi đó cho giới hạn. P4 chứng minh kết quả này.

Định lý này biến các kết quả về bước ngẫu nhiên thành các kết quả về chuyển động Brown và ngược lại. Ánh xạ $w \mapsto \max_{t \le 1} w(t)$ liên tục trên $C[0, 1]$, nên theo định lý ánh xạ liên tục (@thm:wconv-mapping), $\max_{t \le 1} \widetilde{W}_n(t) = M_n / \sqrt{n}$ hội tụ theo phân phối tới $\max_{t \le 1} B_t$. Cùng với @eq:brown-walk-max-limit, điều này chứng minh @prop:brown-maximum tại $t = 1$. Đây là ý nghĩa của cái tên: giới hạn của một phiếm hàm của bước ngẫu nhiên không phụ thuộc vào phân phối của các bước. Vậy ta có thể tính nó cho bước ngẫu nhiên đơn giản, nơi nguyên lý phản xạ cho kết quả chính xác, và dùng nó cho mọi bước có trung bình $0$ và phương sai $1$.

## Chương này được dùng ở đâu

- P4 Quá trình ngẫu nhiên dựng chuyển động Brown theo nhiều cách hơn và chứng minh tính Markov mạnh, luật Blumenthal, luật lôgarit lặp và định lý Donsker. Cuốn này nghiên cứu các martingale thời gian liên tục, các quá trình Lévy và các quá trình khuếch tán.
- Giải tích ngẫu nhiên bắt đầu từ @thm:brown-quadratic-variation. Tích phân Itô $\int_0^t H_s \, dB_s$ tồn tại như một giới hạn trong $L^2$ vì tổng bình phương các số gia bằng $t$, và công thức Itô có số hạng thêm $\frac12 f''(B_t) \, dt$ cũng vì lý do đó.
- P7 Thống kê toán học dùng cầu Brown $B_t - tB_1$ của @sec:brown-simulation. Hàm phân phối thực nghiệm của $n$ mẫu, sau khi định tâm và nhân với $\sqrt{n}$, hội tụ tới một cầu Brown. Phép kiểm định Kolmogorov-Smirnov dùng phân phối của cực đại của nó.
- P8 Xác suất nhiều chiều nghiên cứu supremum của các quá trình Gauss, như @prop:brown-gaussian-tail và cận trong chứng minh của @thm:brown-levy-construction đã làm cho một mức các hàm lều.
- N16 Lý thuyết ergodic dùng phép dịch của @thm:brown-invariance, phép dịch này bảo toàn độ đo Wiener.

## Nhìn lại cột mốc

Cột mốc của cuốn sách này là sự hội tụ của các martingale khả tích đều (@thm:mconv-ui). Chuyển động Brown cho một ví dụ rõ ràng trong đó một martingale hội tụ nhưng không hội tụ trong $L^1$. Cố định $\theta \ne 0$ và đặt $X_t = \exp(\theta B_t - \theta^2 t / 2)$. Theo @prop:brown-martingales, $X$ là một martingale dương, và $\mathbb{E} X_t = 1$ với mọi $t$. Theo @prop:brown-lln,
$$ \theta B_t - \frac{\theta^2 t}{2} = t \Big( \theta \frac{B_t}{t} - \frac{\theta^2}{2} \Big) \to -\infty , $$
nên $X_t \to 0$ hầu chắc chắn. Trên các thời điểm nguyên, $(X_n)$ là một martingale dương. @prop:mconv-supermartingale nói rằng một martingale như vậy hội tụ hầu chắc chắn, và ở đây giới hạn là $0$. Giới hạn có trung bình $0$, không phải $1$, nên sự hội tụ không xảy ra trong $L^1$. Theo @thm:mconv-ui, họ $(X_n)$ không khả tích đều. Phần lớn khối lượng của $X_t$ nằm trên các quỹ đạo hiếm mà $B_t$ gần $\theta t$, và tại đó nó lớn tới $e^{\theta^2 t / 2}$.

Bài toán thoát của @prop:brown-exit đã dùng phía bên kia của định lý. Ở đó martingale dừng $B_{\tau \wedge N}$ bị chặn, do đó khả tích đều, và định lý dừng tùy chọn đúng tại $\tau$.

::: check chk:brown-next
1. Ánh xạ $w \mapsto w(1)$ có liên tục trên $C[0, 1]$ không? Định lý Donsker nói gì về $\widetilde{W}_n(1)$?
2. Với $\theta = 1$, tìm $\mathbb{P}(X_t \ge 1)$ theo $\Phi$, và giới hạn của nó khi $t \to \infty$.
3. Ánh xạ $w \mapsto \int_0^1 w(t) \, dt$ có liên tục trên $C[0, 1]$ không? Phân phối giới hạn của $\int_0^1 \widetilde{W}_n(t) \, dt$ là gì?
:::
