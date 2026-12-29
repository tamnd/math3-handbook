---
title: "Tóm tắt"
source: content/D15-randomized-algorithms/05-random-walks-electrical/summary.md
source_hash: "12684047"
translator: agent
reviewed_by: ""
---

- Bước ngẫu nhiên trên một đồ thị liên thông có phân phối dừng $\pi(v) = d(v)/2m$ (@prop:rwg-stationary), và $C(u, v) \le 2m$ với một cạnh $uv$ (@prop:rwg-edge-commute).
- Thời gian phủ trung bình là nhiều nhất $2m(n - 1)$ (@prop:rwg-cover-upper). Nó là $(n - 1)^2$ từ một đầu của đường đi có $n$ đỉnh, và là $(n - 1)H_{n-1}$ trên $K_n$.
- Dòng điện có năng lượng nhỏ nhất trong các luồng đơn vị (@prop:rwg-thomson), nên các cạnh thêm vào và các điện trở nhỏ hơn không bao giờ làm tăng $R(u, v)$ (@cor:rwg-rayleigh).
- Thời gian khứ hồi là $C(u, v) = 2mR(u, v)$ (@thm:rwg-commute-time), và $G_v(u, u) = d(u)R(u, v)$ (@prop:rwg-green). Thời gian phủ nằm giữa $mR_{\max}$ và $2mR_{\max}H_{n-1}$ (@thm:rwg-matthews).
- Các đồ thị kẹo mút đạt các thời gian chạm lớn nhất, gần bằng $4n^3/27$.
- Bước ngẫu nhiên cho 2-SAT dừng sau trung bình nhiều nhất $n^2$ nước đi (@prop:rwg-two-sat). Thuật toán Schöning tìm một nghiệm của một công thức $k$-CNF trong thời gian $(2(k - 1)/k)^n$ nhân với một đa thức (@thm:rwg-schoening).
- Cho một bước ngẫu nhiên đi tới khi phủ hết đồ thị; các cạnh nó theo để vào mỗi đỉnh lần đầu tạo thành một cây khung phân phối đều (@thm:rwg-aldous-broder). Thuật toán Wilson cũng cho một cây như vậy, với thời gian chạy trung bình bằng thời gian khứ hồi trung bình giữa gốc và một đỉnh được rút từ $\pi$ (@thm:rwg-wilson).
- Một cạnh $uv$ nằm trong một cây khung phân phối đều với xác suất $R(u, v)$ (@cor:rwg-edge-resistance).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $d(v)$ | bậc của $v$, tức là số đỉnh kề của nó | @sec:rwg-walks |
| $n$ | số đỉnh | @sec:rwg-walks |
| $m$ | số cạnh | @sec:rwg-walks |
| $\pi$ | phân phối dừng $\pi(v) = d(v)/2m$ | @sec:rwg-walks |
| $\tau_v$ | thời điểm đầu tiên ở $v$, tính từ thời điểm $0$ | @sec:rwg-walks |
| $\tau_v^+$ | thời điểm đầu tiên ở $v$, tính từ thời điểm $1$ | @sec:rwg-walks |
| $H(u, v)$ | thời gian chạm $\mathbb{E}_u\tau_v$ | @sec:rwg-walks |
| $C(u, v)$ | thời gian khứ hồi $H(u, v) + H(v, u)$ | @sec:rwg-walks |
| $t_{\mathrm{cov}}(u)$ | thời gian phủ từ $u$ | @sec:rwg-cover |
| $t_{\mathrm{cov}}(G)$ | thời gian phủ lớn nhất trên các đỉnh bắt đầu $u$ | @sec:rwg-cover |
| $H_k$ | số điều hòa $1 + \frac{1}{2} + \dots + \frac{1}{k}$ | @sec:rwg-cover |
| $L$ | ma trận Laplace, $(L\varphi)(x) = \sum_y c(x, y)(\varphi(x) - \varphi(y))$ | @sec:rwg-electrical |
| $r(e)$ | điện trở của cạnh $e$ | @sec:rwg-electrical |
| $c(e)$ | độ dẫn $1/r(e)$ của cạnh $e$ | @sec:rwg-electrical |
| $\varphi$ | điện thế | @sec:rwg-electrical |
| $\vec{e}$ | cạnh $e$ cùng với một hướng | @sec:rwg-electrical |
| $\theta$ | một luồng, tức là một hàm trên các cạnh có hướng | @sec:rwg-electrical |
| $\operatorname{div}\theta(x)$ | độ phân kỳ của $\theta$ tại $x$ | @sec:rwg-electrical |
| $i$ | dòng điện | @sec:rwg-electrical |
| $\mathcal{E}(\theta)$ | năng lượng của một luồng $\theta$ | @sec:rwg-electrical |
| $R(u, v)$ | điện trở hiệu dụng giữa $u$ và $v$ | @sec:rwg-electrical |
| $G_v(u, u)$ | số lần thăm $u$ trung bình trước $\tau_v$ | @sec:rwg-commute |
| $R_{\max}$ | điện trở hiệu dụng lớn nhất giữa hai đỉnh | @sec:rwg-commute |
| $h_{\max}$ | thời gian chạm lớn nhất giữa hai đỉnh | @sec:rwg-commute |
| $\operatorname{Lol}(k, l)$ | đồ thị kẹo mút có một clique gồm $k$ đỉnh và một đường đi gồm $l$ cạnh | @sec:rwg-commute |
| $\tau(G)$ | số cây khung của $G$ | @sec:rwg-aldous-broder |
| $\operatorname{LE}(\gamma)$ | đường xóa vòng của một hành trình $\gamma$ | @sec:rwg-wilson |
| $\mu_2$ | giá trị riêng nhỏ thứ hai của $L$ | @sec:rwg-known |
| $h(G)$ | độ giãn nở cạnh của $G$ | @sec:rwg-known |
