---
title: Biến phân bậc hai và semimartingale liên tục
source: content/P6-stochastic-calculus/01-quadratic-variation/index.md
source_hash: "5d0e7b7e"
translator: agent
reviewed_by: ""
---

Cắt một quỹ đạo Brown trên $[0, 1]$ thành nhiều đoạn nhỏ, bình phương các số gia rồi cộng lại. Tổng này gần bằng $1$, và nó vẫn gần bằng $1$ khi bạn cắt mịn hơn. Với một hàm trơn, chính tổng ấy dần tới $0$. Chương này cho thấy hiện tượng thứ nhất là quy luật chung của một lớp lớn các quá trình ngẫu nhiên, các martingale địa phương liên tục, và giới hạn của các tổng là một quá trình $\langle M \rangle_t$, gọi là móc (bracket). Móc là đồng hồ của giải tích ngẫu nhiên: Chương 2 dùng nó để dựng tích phân ngẫu nhiên, và Chương 4 cho thấy một martingale địa phương liên tục là một chuyển động Brown chạy theo đồng hồ $\langle M \rangle_t$.

@fig:qvs-partition cho thấy một cách cắt như vậy thành vài đoạn.

::: figure fig:qvs-partition {fig=p6-qvs-partition width=0.95}
Một quỹ đạo Brown trên $[0, 1]$ và phân hoạch thành $8$ đoạn bằng nhau. Các vạch thẳng đứng là các số gia $B_{t_k} - B_{t_{k-1}}$, và đường gấp khúc nét đứt nối các điểm của quỹ đạo ở phía trên các điểm chia. Các tổng trong chương cộng bình phương của các vạch, hoặc cộng độ dài của chúng.
:::

Trước hết là các công cụ: các quá trình có biến phân hữu hạn, mà theo chúng ta lấy tích phân trên từng quỹ đạo, và các martingale địa phương, là những quá trình trở thành martingale khi dừng theo một dãy thời điểm dừng. Tiếp theo là định lý về móc, biến phân bậc hai chéo (covariation) và không gian $\mathbb{H}^2$. Chương kết thúc với các semimartingale, là những quá trình mà Chương 2 định nghĩa tích phân theo chúng, và với một quá trình có bước nhảy, ở đó hai cách định nghĩa móc tự nhiên cho hai kết quả khác nhau.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một quá trình có phải là quá trình có biến phân hữu hạn, đo được lũy tiến (progressive), martingale địa phương hay semimartingale liên tục hay không;
- địa phương hóa một martingale địa phương liên tục, và dùng phép địa phương hóa để chứng minh các tính chất của nó;
- tìm móc của một martingale địa phương liên tục từ một martingale có dạng $M_t^2 - A_t$, và tìm biến phân bậc hai chéo của hai martingale địa phương liên tục;
- dùng bất đẳng thức Kunita-Watanabe và đẳng thức $\mathbb{E}[M_\infty^2] = \mathbb{E}[M_0^2] + \mathbb{E}[\langle M \rangle_\infty]$;
- tách một semimartingale liên tục thành hai phần của nó và tính móc của nó;
- giải thích vì sao móc của quá trình Poisson bù có hai phiên bản.

## Kiến thức cần có

Từ P3 bạn cần kỳ vọng có điều kiện, martingale trong thời gian rời rạc với các bất đẳng thức Doob (Chương 10), và [[brownian-motion|chuyển động Brown]] với biến phân bậc hai của nó (Chương 13). Từ P4 bạn cần martingale trong thời gian liên tục, [[usual-conditions|các điều kiện thông thường]], [[stopping-time|các thời điểm dừng]], phép dừng tùy chọn và các bất đẳng thức Doob trong thời gian liên tục (Chương 12), và biến phân vô hạn của các quỹ đạo Brown (Chương 11). Từ N3 bạn cần các hàm có [[bounded-variation|biến phân bị chặn]] và tích phân Stieltjes (Chương 12), và từ N6 là các không gian $L^p$ và độ đo Lebesgue-Stieltjes. @sec:qvs-h2 dùng các không gian Hilbert của N7. @sec:qvs-poisson dùng [[poisson-process|quá trình Poisson]] của P3, Chương 12.
