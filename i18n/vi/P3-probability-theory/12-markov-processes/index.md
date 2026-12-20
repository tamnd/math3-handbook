---
title: Quá trình Markov
source: content/P3-probability-theory/12-markov-processes/index.md
source_hash: "454f4752"
translator: agent
reviewed_by: ""
---

Cho $\varepsilon_1, \varepsilon_2, \ldots$ là các biến chuẩn tắc độc lập, và cho $X_{n+1} = a X_n + \varepsilon_{n+1}$ xuất phát từ $X_0 = 0$. Đây là xích AR(1) của chuỗi thời gian. Hàm Go `AR1Path` chạy nó với hạt giống $1$.

| $a$ | $X_{10}$ | $X_{100}$ | $X_{1000}$ |
| --- | --- | --- | --- |
| $0.5$ | $0.1632$ | $-0.6395$ | $1.2199$ |
| $1$ | $0.8219$ | $3.8759$ | $19.2020$ |

Với $a = 0.5$, các giá trị ở gần $0$. Qua $10^6$ bước, các trung bình theo thời gian của $X_n$ và $X_n^2$ là $-0.0003$ và $1.3325$, gần với $0$ và $\frac43$. Với $a = 1$, xích là một bước ngẫu nhiên với các bước có phân phối chuẩn, và nó trôi đi xa. @fig:mkv-opening vẽ năm quỹ đạo cho mỗi $a$.

::: figure fig:mkv-opening {fig=p3-mkv-opening width=1.0 panels=2}
Năm quỹ đạo của xích AR(1) $X_{n+1} = a X_n + \varepsilon_{n+1}$ xuất phát từ $X_0 = 0$, trong $200$ bước, với hạt giống numpy $1$. (a) Với $a = 0.5$, các quỹ đạo ở trong một dải quanh $0$. (b) Với $a = 1$, chúng tản ra như $\sqrt{n}$.
:::

Xích của P1, Chương 12 sống trên một tập đếm được, và một ma trận cho các bước của nó. Ở đây không gian trạng thái là đường thẳng thực, và mỗi trạng thái $x$ có một phân phối $\mathcal{N}(ax, 1)$ cho trạng thái kế tiếp. Cái gì thay thế ma trận, xích ổn định về phân phối nào, và xích có tồn tại như một dãy ngẫu nhiên không? Chương này trả lời các câu hỏi đó bằng hạch. Sau đó chương cho thời gian chạy liên tục: quá trình Poisson đếm các lần đến tại các thời điểm ngẫu nhiên, các xích nhảy sau các thời gian lưu có phân phối mũ, và một hàng đợi dài ra rồi ngắn lại.

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy, nên các mẫu của chúng khác với các mẫu của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả một xích trên một không gian trạng thái tổng quát bằng một hạch Markov, và cho các hạch tác động lên hàm và lên phân phối;
- dựng phân phối của một xích trên không gian quỹ đạo, và dùng tính chất Markov tại các thời điểm cố định và tại các thời điểm dừng;
- tìm các xác suất chạm từ các hàm điều hòa bằng một martingale;
- dựng quá trình Poisson từ các khoảng cách có phân phối mũ, chứng minh rằng các số đếm của nó có phân phối Poisson với số gia độc lập, và tỉa và gộp các quá trình như vậy;
- mô tả một xích thời gian liên tục bằng ma trận Q của nó, tính $e^{tQ}$ và phân phối dừng, và mô phỏng xích;
- tìm phân phối dừng của một xích sinh tử, và áp dụng nó cho hàng đợi M/M/1.

## Kiến thức cần có

Từ P1, bạn cần xích Markov trên một tập đếm được (Chương 12), phân phối Poisson (Chương 5) và phân phối mũ (Chương 6). Từ A1, bạn cần hàm mũ của một ma trận (Chương 9). Từ N6, bạn cần định lý π-λ (Chương 2), hàm đơn giản (Chương 4) và các định lý hội tụ đơn điệu và hội tụ bị trội (Chương 6). Từ tập này, bạn cần định lý mở rộng Kolmogorov (Chương 3), hội tụ yếu và hàm đặc trưng (Chương 5 và 6), hạch xác suất (Chương 9) và thời điểm dừng cùng dừng tùy chọn (Chương 10).
