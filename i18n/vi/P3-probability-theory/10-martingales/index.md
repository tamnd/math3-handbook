---
title: Martingale
source: content/P3-probability-theory/10-martingales/index.md
source_hash: "f0803695"
translator: agent
reviewed_by: ""
---

Một người chơi đặt cược vào các lần tung một đồng xu cân đối. Khi thắng, người chơi được thêm số tiền cược, và khi thua thì mất số tiền đó. Liệu một quy tắc khéo léo cho tiền cược, hoặc cho thời điểm dừng, có làm trò chơi trở nên có lợi không? Hàm Go `Play` thử ba quy tắc, mỗi quy tắc $10^6$ lần với hạt giống $1$.

| chiến lược | lãi trung bình | $\mathbb{P}(\text{lãi} > 0)$ | lãi tệ nhất |
| --- | --- | --- | --- |
| cược $1$ trong $100$ ván | $-0.0067$ | $0.4596$ | $-48$ |
| cược $1$ cho đến khi lãi bằng $1$, nhiều nhất $100$ ván | $0.0090$ | $0.9209$ | $-50$ |
| cược $1, 2, 4, \ldots$ cho đến lần thắng đầu tiên, nhiều nhất $10$ lần cược | $-0.0271$ | $0.9990$ | $-1023$ |

Hai quy tắc cuối kết thúc khi đang thắng trong phần lớn các lượt chơi, nhưng lãi trung bình vẫn bằng $0$, sai khác sai số lấy mẫu. Các xác suất chính xác để kết thúc khi đang thắng là $0.4602$, $0.9204$ và $1 - 2^{-10} = 0.99902$, và mỗi lãi trung bình chính xác đều bằng $0$. Các lần thua lớn hiếm hoi bù cho các lần thắng nhỏ thường xuyên. @fig:mart-opening cho thấy vốn của người chơi theo quy tắc thứ nhất.

::: figure fig:mart-opening {fig=p3-mart-opening width=1.0 panels=2}
Một người chơi cược $1$ vào mỗi lần tung một đồng xu cân đối. (a) Hai mươi đường vốn $S_0, \ldots, S_{100}$. (b) Trung bình của $10\,000$ đường vốn tại mỗi thời điểm $n$ vẫn ở gần $0$, trong khi các đường vốn tản ra cỡ $\pm\sqrt{n}$.
:::

Một martingale là vốn trong một trò chơi công bằng: biết quá khứ, trung bình của vốn tiếp theo là vốn hiện tại. Không có quy tắc bị chặn nào cho tiền cược hay cho thời điểm dừng làm thay đổi trung bình. Định lý dừng tùy chọn này cũng là một phương pháp để tính xác suất phá sản, thời gian chờ và thời điểm thoát. Các bất đẳng thức Doob chặn giá trị lớn nhất của một martingale, và bất đẳng thức Azuma-Hoeffding chặn các độ lệch của nó.

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy, nên các mẫu của chúng khác với các mẫu của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một quá trình có là martingale, martingale dưới hay martingale trên hay không, và dựng các martingale từ tổng, tích và kỳ vọng có điều kiện;
- viết một chiến lược đặt cược dưới dạng một phép biến đổi martingale, và xác định một thời điểm ngẫu nhiên có là thời điểm dừng hay không;
- phát biểu định lý dừng tùy chọn cùng các điều kiện của nó, và dùng nó để tính xác suất phá sản, thời gian kéo dài trung bình và thời gian chờ;
- chứng minh các đẳng thức Wald và chặn thời điểm thoát trung bình;
- viết phân tích Doob, và dùng bất đẳng thức cực đại Doob và bất đẳng thức $L^p$ của Doob;
- chặn các độ lệch của một hàm của các biến độc lập bằng bất đẳng thức Azuma-Hoeffding.

## Kiến thức cần có

Từ P1, bạn cần bài toán phá sản của con bạc (Chương 12), đẳng thức Wald (Chương 8) và bất đẳng thức Hoeffding (Chương 10). Từ N6, bạn cần các định lý hội tụ (Chương 6), định lý Fubini (Chương 7) và bất đẳng thức Hölder (Chương 8). Từ tập này, bạn cần tính khả tích đều (Chương 2), tính độc lập (Chương 3), bất đẳng thức cực đại Kolmogorov (Chương 4) và kỳ vọng có điều kiện (Chương 9).
