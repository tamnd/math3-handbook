---
title: Định lý mở rộng Kolmogorov
source: content/P4-stochastic-processes/01-kolmogorov-extension/index.md
source_hash: "679d0ba4"
translator: agent
reviewed_by: ""
---

Hãy tung một đồng xu cân đối hết lần này đến lần khác, và viết $1$ cho mặt ngửa. Với hạt giống $1$, hàm Go `Tosses` cho hai mươi lần tung đầu tiên $11111010110111110010$. Tiếp theo, ta cộng thêm các bước nhảy chuẩn tắc độc lập. Với hạt giống $1$, hàm `GaussianWalk` cho các tổng riêng $S_n$ của một bước ngẫu nhiên Gauss.

| $n$ | mặt ngửa$/n$ | $S_n$ | $S_n / \sqrt{n}$ |
| --- | --- | --- | --- |
| $10$ | $0.8000$ | $0.8219$ | $0.2599$ |
| $100$ | $0.6100$ | $3.8759$ | $0.3876$ |
| $10^4$ | $0.5000$ | $51.0209$ | $0.5102$ |
| $10^6$ | $0.5010$ | $-116.0984$ | $-0.1161$ |

Tỉ lệ mặt ngửa ổn định gần $\frac12$, như luật mạnh khẳng định. Tỉ số $S_n / \sqrt{n}$ có phân phối $\mathcal{N}(0, 1)$ với mỗi $n$, và theo luật logarit lặp nó không ổn định (@prop:slaw-lil). @fig:kext-opening cho thấy các lần tung và năm bước ngẫu nhiên trên cùng một trục thời gian.

::: figure fig:kext-opening {fig=p4-kext-opening width=1.0 panels=2}
Các lần tung và các bước ngẫu nhiên mô phỏng tại các thời điểm từ $1$ đến $50$, từ hạt giống numpy $1$. (a) Các lần tung, vẽ thành các điểm ở độ cao $0$ và $1$, cùng với tỉ lệ mặt ngửa tích lũy. (b) Năm quỹ đạo của bước ngẫu nhiên Gauss, cùng với các đường cong $\pm 2 \sqrt{n}$.
:::

Một chương trình chỉ tung hữu hạn lần, nhưng luật mạnh là một khẳng định về cả dãy vô hạn. Vậy ta cần một không gian xác suất mang tất cả các lần tung cùng lúc. Với chuyển động Brown, ta cần một hàm ngẫu nhiên của $t \in [0, \infty)$, và lúc đầu ta chỉ biết các phân phối của nó tại hữu hạn thời điểm. Khi nào các phân phối như vậy đến từ một quỹ đạo ngẫu nhiên, và chúng xác định được bao nhiêu? Chương này trả lời cả hai câu hỏi.

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy, nên các mẫu của chúng khác với các mẫu của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả một quá trình ngẫu nhiên bằng các phân phối hữu hạn chiều của nó, và chứng tỏ rằng chúng xác định phân phối của nó trên σ-đại số tích;
- kiểm tra tính tương thích của một họ phân phối, và nhận ra các tích, các họ Gauss và các họ Markov là tương thích;
- chứng minh định lý mở rộng Kolmogorov cho một không gian trạng thái Ba Lan và một tập chỉ số bất kỳ, bằng bổ đề Ulam và các tập compact;
- dựng quá trình chính tắc của một họ tương thích, và dùng nó làm một mô hình chuẩn của một quá trình;
- chứng tỏ rằng mỗi biến cố của σ-đại số tích chỉ phụ thuộc vào đếm được tọa độ, nên tính liên tục của các quỹ đạo không phải là một biến cố;
- chứng minh định lý Ionescu-Tulcea cho các hạch trên không gian Ba Lan, và mô tả các dãy hoán đổi được như các hỗn hợp.

## Kiến thức cần có

Từ G1 bạn cần không gian Ba Lan (Chương 11). Từ N3 bạn cần không gian mêtric compact và tính hoàn toàn bị chặn (Chương 4). Từ N6 bạn cần định lý π-λ (Chương 2), phép mở rộng một tiền độ đo (Chương 3) và σ-đại số tích (Chương 7). Từ P3 bạn cần phân phối và π-hệ (Chương 1), định lý Kolmogorov trên $\mathbb{R}^{\mathbb{N}}$ và các luật 0-1 (Chương 3), vectơ Gauss (Chương 7) và hạch xác suất (Chương 9). Bạn cũng cần bình Pólya (Chương 11), xích chính tắc (Chương 12) và chuyển động Brown (Chương 13).
