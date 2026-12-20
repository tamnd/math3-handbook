---
title: Hội tụ martingale
source: content/P3-probability-theory/11-martingale-convergence/index.md
source_hash: "d37dd8e8"
translator: agent
reviewed_by: ""
---

Một cái bình chứa một bi đỏ và một bi xanh. Ta rút một bi, rồi bỏ nó lại vào bình cùng với một bi nữa có cùng màu. Tỉ lệ $M_n$ của bi đỏ sau $n$ lần rút là một martingale (@ex:mart-polya). Hàm Go `PolyaPath` chạy năm bình với hạt giống $1$.

| lần chạy | $M_{10}$ | $M_{100}$ | $M_{1000}$ | $M_{10^4}$ | $M_{10^5}$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $0.1667$ | $0.1961$ | $0.1248$ | $0.1181$ | $0.1253$ |
| $2$ | $0.7500$ | $0.6176$ | $0.5369$ | $0.5442$ | $0.5438$ |
| $3$ | $0.0833$ | $0.0980$ | $0.0858$ | $0.0929$ | $0.0893$ |
| $4$ | $0.9167$ | $0.6471$ | $0.6886$ | $0.6743$ | $0.6746$ |
| $5$ | $0.5000$ | $0.5000$ | $0.4970$ | $0.4971$ | $0.4954$ |

Mỗi lần chạy đều ổn định, nhưng ở một giá trị khác nhau. Các lần rút đầu tiên quyết định giới hạn, và các lần rút về sau thay đổi nó ngày càng ít. @fig:mconv-opening cho thấy hai mươi lần chạy và phân phối của giới hạn.

::: figure fig:mconv-opening {fig=p3-mconv-opening width=1.0 panels=2}
Bình Pólya bắt đầu từ một bi đỏ và một bi xanh, với hạt giống numpy $1$. (a) Tỉ lệ $M_n$ của bi đỏ trong hai mươi bình, với $n \le 2000$. (b) Biểu đồ tần suất của $M_{2000}$ trong $10\,000$ bình, cùng với mật độ đều.
:::

Mỗi lần chạy có hội tụ không, và vì sao? Chương này chứng minh rằng một martingale bị chặn trong $L^1$ hội tụ hầu chắc chắn. Chứng minh đếm số lần một quỹ đạo vượt qua một khoảng. Sau đó ta hỏi khi nào giới hạn cũng đúng theo trung bình, và ta nhận được các định lý của Lévy về thông tin tăng dần, lại các luật 0-1, một chứng minh thứ ba của luật mạnh và định lý Kakutani về độ đo tích.

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy, nên các mẫu của chúng khác với các mẫu của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- đếm các lần vượt lên của một quỹ đạo, và chặn trung bình của chúng cho một martingale dưới;
- chứng minh rằng một martingale dưới bị chặn trong $L^1$ hội tụ hầu chắc chắn, và áp dụng điều này cho các bình, các bước ngẫu nhiên và các quá trình phân nhánh;
- xác định một martingale có hội tụ trong $L^1$ hay trong $L^p$ hay không, và dùng tính khả tích đều cho định lý dừng tùy chọn;
- chứng minh rằng $\mathbb{E}[X \mid \mathcal{F}_n]$ tiến tới $\mathbb{E}[X \mid \mathcal{F}_\infty]$, và suy ra luật 0-1 của Lévy và luật 0-1 của Kolmogorov;
- chứng minh luật mạnh số lớn bằng một martingale ngược;
- xác định hai phân phối tích vô hạn là tương đương hay kỳ dị.

## Kiến thức cần có

Từ P1, bạn cần các quá trình phân nhánh (Chương 9). Từ N6, bạn cần các định lý hội tụ (Chương 6), định lý Radon-Nikodym (Chương 9) và định lý vi phân Lebesgue (Chương 10). Từ tập này, bạn cần tính khả tích đều và định lý Vitali (Chương 2), các luật 0-1 (Chương 3), kỳ vọng có điều kiện (Chương 9) và các martingale cùng định lý dừng tùy chọn và các bất đẳng thức Doob (Chương 10).
