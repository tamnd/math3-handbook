---
title: "Tóm tắt"
source: content/C17-convex-analysis/12-path-following/summary.md
source_hash: "bf5106bf"
translator: agent
reviewed_by: ""
---

- Cho $\varphi$ là một hàm chắn tự tương hợp với tham số $\nu$ cho một tập lồi đóng bị chặn $Q$ có phần trong khác rỗng. Khi đó $\varphi''(x)$ xác định dương trên $\operatorname{int} Q$ (@lem:pfol-distance). Với $t > 0$, hàm $f_t(x) = t \langle c, x \rangle + \varphi(x)$ có một điểm cực tiểu duy nhất $x(t)$, và các điểm này tạo thành đường trung tâm (@def:pfol-central-path). Trên đường, $\langle c, x(t) \rangle - c^* \le \nu/t$.
- Gần đường, khe gần như nhỏ bằng khe trên đường. Nếu độ giảm Newton $\lambda_t(x) = \lVert t c + \varphi'(x) \rVert_x^*$ không lớn hơn $1/9$ thì khe không lớn hơn $41 \nu / (36 t)$ (@prop:pfol-gap).
- Bước ngắn (@thm:pfol-short-step). Bắt đầu với độ giảm Newton không lớn hơn $1/9$. Nhân $t$ với $1 + (5/36)/(1/9 + \sqrt{\nu})$ và thực hiện một bước Newton đầy đủ. Khi đó độ giảm Newton vẫn không lớn hơn $1/9$, và $9 \sqrt{\nu} \log(41 \nu / (36 t_0 \varepsilon))$ bước cho khe không lớn hơn $\varepsilon$.
- Từ một điểm trong $y_0$, một đường phụ dẫn đến tâm giải tích, và tiếp theo là các bước ngắn trên đường trung tâm. Tổng cộng là $O(\sqrt{\nu} \log(\nu / ((1 - \pi) \varepsilon)))$ bước Newton cho khe $\varepsilon V$, trong đó $\pi$ đo mức độ gần biên của $y_0$ (@thm:pfol-milestone).
- Lấy một quy hoạch nón với một hàm chắn thuần nhất lôgarit với tham số $\nu$, và giả sử cả hai bài toán chấp nhận được ngặt. Khi đó điểm cực tiểu $x(t)$ trên tập chấp nhận được đi kèm một điểm đối ngẫu: $t s(t) = - \varphi'(x(t))$ nằm trong $\operatorname{int} K^*$, và khe đối ngẫu bằng đúng $\nu/t$ (@prop:scbr-homogeneous, @thm:pfol-conic-path). Với quy hoạch tuyến tính $x_i s_i = 1/t$, và với quy hoạch nửa xác định $X S = I/t$.
- Với quy hoạch tuyến tính và quy hoạch nửa xác định mà cả hai bài toán chấp nhận được ngặt, các điểm giới hạn của đường là các cặp tối ưu có hạng lớn nhất, bù chặt khi có một cặp tối ưu bù chặt. Với một quy hoạch tuyến tính, đường hội tụ đến tâm giải tích của mặt tối ưu (@thm:pfol-limit).
- Với một hàm chắn tự co giãn, $\varphi''(w)$ đưa $\operatorname{int} K$ vào $\operatorname{int} K^*$ với mỗi $w \in \operatorname{int} K$, và $\varphi_*(\varphi''(w) x) = \varphi(x) - 2 \varphi(w) - \nu$ (@def:pfol-self-scaled). Với các ma trận xác định dương $X$ và $S$, có một ma trận xác định dương duy nhất $W$ với $W S W = X$ (@thm:pfol-scaling-point).
- Bắt đầu từ một cặp chấp nhận được ngặt của một quy hoạch nửa xác định và bài toán đối ngẫu của nó, với độ gần không lớn hơn $1/4$. Các bước ngắn theo hướng Nesterov-Todd với $\sigma = 1 - 1/(4 \sqrt{n})$ giữ độ gần không lớn hơn $1/4$ và giảm khe theo hệ số $\sigma$ ở mỗi bước, nên $4 \sqrt{n} \log(n \mu_0 / \varepsilon)$ bước là đủ (@thm:pfol-nesterov-todd).
- Với một quy hoạch tuyến tính bị chặn có độ dài bit $L$ và một hình cầu bán kính $r \le 1$ đã biết nằm bên trong, phương pháp bám đường và phép làm sạch tìm ra một đỉnh tối ưu trong $O(\sqrt{m} (L + \log(1/r)))$ bước Newton (@thm:pfol-rounding).
- Cố định cỡ $0 < \theta < 1$ của lân cận rộng của đường. Với mọi $\rho$ đủ lớn, các phương pháp gốc-đối ngẫu với hàm chắn lôgarit nằm trong lân cận đó cần ít nhất $2^{r - 1}$ lần lặp trên $\mathrm{LW}_r(\rho)$ để giảm độ đo đối ngẫu từ $\rho^2$ xuống $1$ (@thm:pfol-abgj). Không phương pháp điểm trong nào dựa trên một hàm chắn tự tương hợp là đa thức mạnh, theo nghĩa của Allamigeon, Gaubert và Vandame (@thm:pfol-agv).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $\nu$ | tham số của hàm chắn | @sec:pfol-path |
| $\varphi$ | một hàm chắn tự tương hợp cho $Q$ hoặc $K$ | @sec:pfol-path |
| $f_t$ | hàm $t \langle c, x \rangle + \varphi(x)$ | @sec:pfol-path |
| $\lambda_t(x)$ | độ giảm Newton của $f_t$ tại $x$ | @sec:pfol-path |
| $x(t)$ | điểm của đường trung tâm ứng với $t$ | @sec:pfol-path |
| $x_F$ | tâm giải tích, điểm cực tiểu của $\varphi$ | @sec:pfol-path |
| $\pi$ | phiếm hàm Minkowski của $Q - x_F$ tại $y_0 - x_F$ | @sec:pfol-milestone |
| $\varphi_*$ | hàm chắn liên hợp trên $\operatorname{int} K^*$ | @sec:pfol-scaling |
| $W$ | điểm co giãn của $X$ và $S$ | @sec:pfol-scaling |
| $\mu$ | độ đo đối ngẫu $\langle X, S \rangle / n$ | @sec:pfol-scaling |
| $x^\lambda$ | đường trung tâm nhiệt đới | @sec:pfol-limits |
