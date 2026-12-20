---
title: Bước đầu về chuyển động Brown
source: content/P3-probability-theory/13-brownian-motion/index.md
source_hash: "86d8a6cc"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối $n$ lần, và gọi $S_k$ là số lần ra mặt ngửa trừ số lần ra mặt sấp sau $k$ lần tung. Co thời gian lại $n$ lần và không gian lại $\sqrt{n}$ lần: bước ngẫu nhiên co giãn là $W_n(t) = S_{\lfloor nt \rfloor} / \sqrt{n}$ với $0 \le t \le 1$. Hàm Go `RescaledWalk` chạy $100\,000$ bước ngẫu nhiên như vậy cho mỗi $n$ với hạt giống $9$.

| $n$ | $\operatorname{Cov}\big(W_n(\frac12), W_n(1)\big)$ | $\mathbb{P}\big(\max_{t \le 1} W_n(t) \ge 1\big)$ |
| --- | --- | --- |
| $10$ | $0.4993$ | $0.2254$ |
| $100$ | $0.4998$ | $0.3175$ |
| $1000$ | $0.5014$ | $0.3115$ |

Hiệp phương sai bằng $\frac12$ với mọi $n$, vì $\operatorname{Cov}(S_j, S_k) = \min(j, k)$. Xác suất để bước ngẫu nhiên đạt độ cao $1$ dần tới $0.3173$, nhưng chậm và không đều. Bước ngẫu nhiên phải đạt điểm lưới $\lceil \sqrt{n} \rceil$. Điểm này là $4 > 3.16$ khi $n = 10$ và $32 > 31.6$ khi $n = 1000$, điều đó kéo hai giá trị này xuống, còn khi $n = 100$ mức cần đạt đúng bằng $10$. Các giá trị chính xác từ @thm:brown-walk-reflection là $0.2266$, $0.3197$ và $0.3118$, và bảng sai khác chúng một sai số ngẫu nhiên. @fig:brown-opening vẽ một bước ngẫu nhiên cho mỗi $n$.

::: figure fig:brown-opening {fig=p3-brown-opening width=1.0 panels=3}
Ba bước ngẫu nhiên đơn giản được co giãn thành $W_n(t) = S_{\lfloor nt \rfloor} / \sqrt{n}$ trên $[0, 1]$, với hạt giống numpy $1$. (a) Với $n = 10$ các bước hiện rõ. (b) Với $n = 100$ quỹ đạo là một đường răng cưa mịn. (c) Với $n = 10\,000$ không còn thấy bước nào, và quỹ đạo trông như một đường cong liên tục gồ ghề.
:::

Đường cong gồ ghề đó có tồn tại như một hàm liên tục ngẫu nhiên không? Những số nào mô tả phân phối của nó, và vì sao giới hạn là $0.3173 = 2\big(1 - \Phi(1)\big)$? Chương này trả lời các câu hỏi đó. Chương định nghĩa chuyển động Brown qua hiệp phương sai $\min(s, t)$ của nó, dựng nó bằng phương pháp của Lévy, và chứng minh rằng các quỹ đạo của nó có biến phân bậc hai $t$ và không đâu có đạo hàm. Khi đó các martingale của Chương 10 và 11 cho các xác suất thoát của nó, và nguyên lý phản xạ cho phân phối của cực đại của nó.

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy, nên các mẫu của chúng khác với các mẫu của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm giới hạn của các phân phối hữu hạn chiều của các bước ngẫu nhiên co giãn, và mô tả một quá trình Gauss bằng kỳ vọng và hiệp phương sai của nó;
- định nghĩa chuyển động Brown qua hiệp phương sai hoặc qua các số gia của nó, và dựng nó bằng cách dựng của Lévy với các hàm Schauder;
- kiểm tra phép co giãn, phép dịch và phép nghịch đảo thời gian của chuyển động Brown trên các hiệp phương sai, và chứng minh rằng $B_t / t \to 0$;
- chứng minh rằng các quỹ đạo có biến phân bậc hai $t$, biến phân không bị chặn và không có đạo hàm tại điểm nào;
- dùng các martingale $B_t$, $B_t^2 - t$ và $e^{\theta B_t - \theta^2 t / 2}$ để tìm các xác suất thoát và các thời điểm thoát trung bình;
- tìm phân phối của cực đại của một bước ngẫu nhiên bằng nguyên lý phản xạ, và mô phỏng các quỹ đạo Brown với một độ chệch đã biết.

## Kiến thức cần có

Từ P1 bạn cần phân phối chuẩn (Chương 6), bước ngẫu nhiên đơn giản và bài toán phá sản của con bạc (Chương 12), và bổ đề thứ nhất của Borel và Cantelli (Chương 2). Từ D1 bạn cần nguyên lý phản xạ cho các đường đi trên lưới (Chương 3). Từ N3 bạn cần hội tụ đều và tiêu chuẩn M (Chương 7), và hàm Weierstrass (Chương 9). Từ N6 bạn cần định lý π-λ (Chương 2), các định lý hội tụ đơn điệu và hội tụ bị trội (Chương 6) và định lý Tonelli (Chương 7). Từ tập này bạn cần định lý mở rộng Kolmogorov (Chương 3), luật mạnh (Chương 4), định lý ánh xạ liên tục và định lý Prokhorov (Chương 5), phương pháp Cramér-Wold (Chương 6) và vectơ Gauss (Chương 7). Bạn cũng cần kỳ vọng có điều kiện (Chương 9), định lý dừng tùy chọn và các bất đẳng thức Doob (Chương 10), sự hội tụ martingale (Chương 11) và xích chính tắc (Chương 12).
