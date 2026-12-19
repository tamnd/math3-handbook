---
title: Trò chơi công bằng và chiến lược đặt cược
source: content/P3-probability-theory/10-martingales/01-mart-fair-games.md
source_hash: "e0cb7c40"
translator: agent
reviewed_by: ""
---

Cho $X_1, X_2, \ldots$ là các dấu cân đối độc lập, $\mathbb{P}(X_k = 1) = \mathbb{P}(X_k = -1) = \frac12$, và $S_n = X_1 + \cdots + X_n$ với $S_0 = 0$. Một người chơi cược $1$ vào mỗi lần tung có vốn $S_n$ sau $n$ lần tung. Mỗi quy tắc trong bảng mở đầu quyết định dựa trên các lần tung đã thấy cho đến lúc đó.

## Chiến lược gấp đôi

Người chơi cược $1$, gấp đôi tiền cược sau mỗi lần thua, và dừng sau lần thắng đầu tiên. Nếu lần thắng đầu tiên đến ở lần tung thứ $k$, thì cô ấy đã thua $1 + 2 + \cdots + 2^{k-2} = 2^{k-1} - 1$ và thắng $2^{k-1}$, nên lãi của cô ấy là $1$. Lần thắng đầu tiên đến với xác suất $1$, nên lãi bằng $1$ hầu chắc chắn.

Vấn đề nằm ở số tiền cô ấy cần có trên đường đi. Với nhiều nhất $m$ lần cược, cô ấy thắng $1$ với xác suất $1 - 2^{-m}$ và thua $2^m - 1$ với xác suất $2^{-m}$, và lãi trung bình là $(1 - 2^{-m}) - (2^m - 1) 2^{-m} = 0$. @fig:mart-doubling cho thấy một người chơi lặp lại trò chơi này với $m = 10$. Nếu không có cận cho các lần cược, tiền cược cuối cùng $2^{k-1}$ có trung bình $\sum_{k \ge 1} 2^{k-1} 2^{-k} = \infty$.

::: figure fig:mart-doubling {fig=p3-mart-doubling width=1.0}
Tổng lãi của một người chơi theo chiến lược gấp đôi với nhiều nhất mười lần cược trong $3000$ ván, từ hạt giống numpy $4$. Mỗi ván thắng $1$ với xác suất $1 - 2^{-10}$ và thua $1023$ với xác suất $2^{-10}$. Ba lần tụt xuống là ba ván thua, và tổng sau $3000$ ván là $-72$.
:::

## Dừng khi đang thắng

Quy tắc thứ hai cược $1$ cho đến khi vốn lần đầu đạt $1$. Cho $\tau = \min\{n : S_n = 1\}$. Theo @prop:gamblers-ruin của P1 với $p = \frac12$, bước ngẫu nhiên xuất phát từ $0$ đạt tới $1$ trước $-N$ với xác suất $\frac{N}{N + 1}$, và thời gian trung bình để rời khỏi $(-N, 1)$ là $N$. Cho $N \to \infty$: $\tau < \infty$ và $S_\tau = 1$ hầu chắc chắn, nhưng $\mathbb{E}[\tau] = \infty$. Một lần nữa, trung bình chỉ thay đổi nhờ một thứ không bị chặn: trước $\tau$, bước ngẫu nhiên có thể đi xuống rất xa dưới $0$. Ba mục tiếp theo làm chính xác các khái niệm trò chơi công bằng (@sec:mart-martingales), chiến lược (@sec:mart-transforms) và thời điểm dừng (@sec:mart-stopping).

::: check chk:mart-fair-games
1. Trong chiến lược gấp đôi với nhiều nhất $m = 3$ lần cược, liệt kê các kết quả, xác suất của chúng và các khoản lãi, và kiểm tra rằng lãi trung bình bằng $0$.
2. Với $\tau = \min\{n : S_n = 1\}$, ta sẽ thấy rằng $\mathbb{E}[S_{\tau \wedge n}] = 0$ với mỗi $n$, trong khi $S_{\tau \wedge n} \to 1$. Những giá trị nào của $S_{\tau \wedge n}$ giữ trung bình ở $0$?
:::
