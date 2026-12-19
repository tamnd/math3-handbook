---
title: Kỳ vọng có điều kiện
source: content/P3-probability-theory/09-conditional-expectations/index.md
source_hash: "455bab26"
translator: agent
reviewed_by: ""
---

Chọn một điểm $\omega$ một cách đều trong $[0, 1)$, và đặt $X(\omega) = \omega + \frac12 \sin(4\pi\omega)$. Bạn không nhìn thấy $\omega$. Bạn chỉ biết nó nằm trong khoảng nào trong $2^k$ khoảng $[j 2^{-k}, (j + 1) 2^{-k})$. Dự đoán tốt nhất của bạn cho $X$ là gì? Hãy đoán giá trị trung bình của $X$ trên khoảng đó. Dự đoán này là một biến ngẫu nhiên mới, kỳ vọng có điều kiện của $X$ theo thông tin đó. Bảng sau cho căn sai số bình phương trung bình của dự đoán, được tính bởi hàm Go `DyadicError`.

| $k$ | $0$ | $1$ | $2$ | $3$ | $4$ | $6$ | $8$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sai số | $0.3588$ | $0.2574$ | $0.1700$ | $0.1581$ | $0.0814$ | $0.0205$ | $0.0051$ | $0.0013$ |

Với $k = 0$, bạn không biết gì, dự đoán là kỳ vọng $\frac12$, và sai số là độ lệch chuẩn của $X$. Từ $k = 4$ trở đi, mỗi mức thông tin mới làm sai số giảm một nửa. @fig:cexp-opening cho thấy các dự đoán với $k = 1$, $3$ và $5$.

::: figure fig:cexp-opening {fig=p3-cexp-opening width=1.0 panels=2}
Các giá trị trung bình của $X(\omega) = \omega + \frac12 \sin(4\pi\omega)$ trên các khoảng nhị phân. (a) $X$ (đường cong mảnh) và các giá trị trung bình của nó trên $2$, $8$ và $32$ khoảng (các bậc thang). Mỗi bậc thang là kỳ vọng có điều kiện của $X$ theo σ-đại số của các khoảng. (b) Căn sai số bình phương trung bình của các giá trị trung bình trên $2^k$ khoảng theo $k$, trên thang lôgarit. Từ $k = 4$ trở đi, nó gần đường thẳng $1.3146 \cdot 2^{-k}$.
:::

P1 đã định nghĩa $\mathbb{E}[Y \mid X]$ cho một biến ngẫu nhiên $X$, và N6 đã định nghĩa $\mathbb{E}[f \mid \mathcal{G}]$ cho một σ-đại số $\mathcal{G}$, nhờ định lý Radon-Nikodym. Chương này lấy định nghĩa, sự tồn tại và quy tắc tháp từ N6, và bổ sung những gì xác suất cần. Ta chứng minh lại sự tồn tại, bằng một phép chiếu trực giao, và ta tập hợp các quy tắc để tính toán với kỳ vọng có điều kiện. Sau đó ta lấy điều kiện cho các biến cố, các họ biến cố và toàn bộ các phân phối: xác suất có điều kiện, tính độc lập có điều kiện và phân phối có điều kiện chính quy. Chương kết thúc với các vectơ Gauss, nơi mọi phân phối có điều kiện đều là phân phối Gauss, và với bộ lọc Kalman, bộ lọc này cập nhật một phân phối có điều kiện với mỗi phép đo mới. Martingale ở Chương 10 và các quá trình Markov ở Chương 12 dùng tất cả các công cụ này.

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy, nên các mẫu của chúng khác với các mẫu của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- tính $\mathbb{E}[X \mid \mathcal{G}]$ khi $\mathcal{G}$ đến từ một phân hoạch, và kiểm tra tính chất định nghĩa;
- chứng minh sự tồn tại của kỳ vọng có điều kiện bằng một phép chiếu trực giao trong $L^2$;
- dùng tính tuyến tính, tính dương, quy tắc tháp, quy tắc lấy ra phần đã biết, tính độc lập, bất đẳng thức Jensen có điều kiện và các định lý hội tụ có điều kiện;
- giải thích vì sao một xác suất có điều kiện chỉ cộng tính đếm được hầu chắc chắn;
- xác định hai họ biến cố có độc lập có điều kiện hay không, và tính toán với một đồng xu có độ lệch ngẫu nhiên;
- dựng một phân phối có điều kiện chính quy của một biến thực, và tính kỳ vọng bằng phép phân rã;
- lấy điều kiện cho một vectơ Gauss, và chạy bộ lọc Kalman.

## Kiến thức cần có

Từ P1, bạn cần kỳ vọng có điều kiện theo một biến ngẫu nhiên (Chương 8) và xích Markov (Chương 12). Từ N6, bạn cần các định lý hội tụ (Chương 6), các không gian $L^p$ và không gian Hilbert (Chương 8), và kỳ vọng có điều kiện theo một σ-đại số (Chương 9). Từ tập này, bạn cần σ-đại số của một biến ngẫu nhiên và bổ đề Doob-Dynkin (Chương 1), tính độc lập của các σ-đại số (Chương 3), và các vectơ Gauss (Chương 7).
