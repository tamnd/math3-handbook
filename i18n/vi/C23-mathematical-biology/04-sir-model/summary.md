---
title: Tóm tắt
source: content/C23-mathematical-biology/04-sir-model/summary.md
source_hash: "da56fdad"
translator: agent
reviewed_by: ""
---

- Cho $\beta, \gamma > 0$ và $s_0, i_0 > 0$ với $s_0 + i_0 \le 1$. Mô hình SIR @eq:sirm-sir có một nghiệm với mọi $t \ge 0$, và $s + i - R_0^{-1} \ln s$ không đổi dọc theo nghiệm đó. Tỉ phần $i$ có một đỉnh khi và chỉ khi $R_0 s_0 > 1$, tại $s = 1/R_0$, với giá trị @eq:sirm-peak. Giới hạn $s_\infty$ là nghiệm duy nhất trong $(0, s_0)$ của @eq:sirm-final-relation, và $R_0 s_\infty < 1$ (@thm:sirm-final-size).
- Khi $i_0 \to 0$ và $s_0 \to 1$, quy mô cuối cùng dần tới nghiệm lớn nhất $z \in [0, 1)$ của $1 - z = e^{-R_0 z}$. Nghiệm này dương khi và chỉ khi $R_0 > 1$ (@prop:sirm-final-equation). Dịch bệnh vượt qua ngưỡng $1 - 1/R_0$ và kết thúc ở trên ngưỡng đó.
- Cho $A \ge 0$ bị chặn và đo được với $R_0 = \int A < \infty$, cho $\Lambda_0 \ge 0$ liên tục, bị chặn và khả tích, và cho $s_0 \in (0, 1]$. Mô hình theo tuổi lây nhiễm @eq:sirm-kermack có đúng một nghiệm. Nghiệm này thuộc lớp $C^1$, dương và không tăng, và giới hạn của nó thỏa mãn @eq:sirm-kermack-final, hệ thức chỉ chứa $A$ qua $R_0$. Nếu $\int \Lambda_0 > 0$, đây là nghiệm duy nhất trong $(0, s_0)$; nếu $\int \Lambda_0 = 0$, nghiệm là hằng (@thm:sirm-kermack).
- Cho $R_0 > 1$, $g = A/R_0$, và cho $\Lambda_0 \ge 0$ liên tục, bị chặn và không đồng nhất bằng $0$. Phương trình $R_0 \int e^{-r\tau} g = 1$ có một nghiệm thực $r > 0$. Nghiệm $j$ của phương trình tuyến tính @eq:sirm-linear, tức là mô hình gần $s = 1$, tăng giống như $e^{rt}$ (@thm:sirm-growth-rate). Đây không phải là một khẳng định về mô hình phi tuyến cho mọi thời gian.
- Với một mật độ $g$ có trung bình hữu hạn $T_g$ và $r > 0$, số @eq:sirm-wallinga thỏa mãn $1 < R_0 < e^{r T_g}$, và cận trên là chặt (@cor:sirm-growth-bounds). Một tốc độ tăng trưởng với hai phân phối của $g$ cho hai giá trị của $R_0$.
- Cho $\beta, \gamma, \mu > 0$ trong mô hình lưu hành địa phương @eq:sirm-endemic. Nếu $R_0 \le 1$, mọi nghiệm trong $D$ dần tới $(1, 0)$. Nếu $R_0 > 1$, mọi nghiệm với $I(0) > 0$ dần tới điểm cân bằng lưu hành @eq:sirm-endemic-point (@thm:sirm-endemic). Nếu $\omega^2 > 0$, hệ tuyến tính hóa quay quanh điểm đó với chu kỳ $2\pi/\omega$, gần $2\pi / \sqrt{\mu(\gamma + \mu)(R_0 - 1)}$ khi $\mu$ nhỏ (@prop:sirm-period).
- Cho $F \ge 0$, cho $V$ khả nghịch với $V^{-1} \ge 0$, và cho $A = F - V$ có các phần tử ngoài đường chéo $\ge 0$, với $A + cI \ge 0$ bất khả quy. Khi đó $s(A)$ có cùng dấu với $R_0 - 1$, với $R_0 = \rho(F V^{-1})$. Điểm $0$ hút mọi nghiệm của $x' = A x$ nếu $R_0 < 1$, không ổn định nếu $R_0 > 1$, và ổn định nhưng không hút nếu $R_0 = 1$ (@thm:sirm-next-generation). Hai cách tách của một mô hình cho cùng một ngưỡng nhưng các giá trị khác nhau của $R_0$.
- Cho $K \ge 0$ bất khả quy. Nếu $\rho(K) \le 1$, thì $z = 0$ là nghiệm duy nhất của $z = G(z)$ trong $[0, 1]^n$. Nếu $\rho(K) > 1$, có đúng một nghiệm nữa $z^*$, nó nằm trong $(0, 1)^n$, và nếu $y \ne 0$ là một nghiệm trên thì $y \ge z^*$ (@thm:sirm-final-groups). Các quy mô cuối cùng của @eq:sirm-groups dần tới $z^*$ hoặc $0$ khi lần lây nhiễm ban đầu $\delta \ne 0$ dần tới $0$ (@cor:sirm-final-groups).
- Với $R_0 > 1$ và một vắc-xin có hiệu lực $e$, sự tăng trưởng dừng với mọi điểm xuất phát nhỏ khi và chỉ khi độ bao phủ $p$ thỏa mãn $p e \ge 1 - 1/R_0$ (@prop:sirm-vaccination).
- Cho độ dễ nhiễm $X \ge 0$ có $\mathbb{E} X = 1$. Khi đó $R(\Lambda) \le R_0 S(\Lambda)$. Sự tăng trưởng dừng tại một tỉ phần chưa bị nhiễm $S_h \ge 1/R_0$, và quy mô cuối cùng nhiều nhất bằng nghiệm của $1 - z = e^{-R_0 z}$. Mỗi bất đẳng thức là ngặt trừ khi $X$ là hằng (@thm:sirm-heterogeneity). Với một phân phối gamma có phương sai $v$, $R = R_0 S^{1 + v}$, và sự tăng trưởng dừng tại tỉ phần bị nhiễm $1 - R_0^{-1/(1 + v)}$ (@cor:sirm-gamma).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $s$ | tỉ phần dễ nhiễm | @sec:sirm-opening |
| $i$ | tỉ phần đang nhiễm | @sec:sirm-opening |
| $r$ | tỉ phần đã hồi phục, và về sau là tốc độ tăng trưởng lúc đầu | @sec:sirm-opening |
| $\beta$ | tốc độ lây nhiễm | @sec:sirm-opening |
| $\gamma$ | tốc độ hồi phục | @sec:sirm-opening |
| $R_0$ | số sinh sản cơ bản | @sec:sirm-opening |
| $s_0$ | tỉ phần dễ nhiễm tại thời điểm $0$ | @sec:sirm-final-size |
| $i_0$ | tỉ phần đang nhiễm tại thời điểm $0$ | @sec:sirm-final-size |
| $s_\infty$ | giới hạn của $s$ | @sec:sirm-final-size |
| $z$ | quy mô cuối cùng, tỉ phần cuối cùng đã nhiễm | @sec:sirm-final-size |
| $i_{\max}$ | đỉnh của $i$ | @sec:sirm-final-size |
| $A(\tau)$ | tốc độ lây nhiễm tại tuổi lây nhiễm $\tau$ | @sec:sirm-kermack-mckendrick |
| $\Lambda$ | lực lây nhiễm, và ở Mục 4.8 là lực này cộng dồn theo thời gian | @sec:sirm-kermack-mckendrick |
| $\Lambda_0$ | lực lây nhiễm từ các ca lây nhiễm ban đầu | @sec:sirm-kermack-mckendrick |
| $g$ | mật độ của khoảng thế hệ | @sec:sirm-growth-rate |
| $T_g$ | thời gian thế hệ trung bình | @sec:sirm-growth-rate |
| $j$ | nghiệm của phương trình tuyến tính gần $s = 1$ | @sec:sirm-growth-rate |
| $\mu$ | tốc độ sinh và tốc độ chết | @sec:sirm-endemic |
| $S^*$ | phần dễ nhiễm của điểm cân bằng lưu hành | @sec:sirm-endemic |
| $I^*$ | phần đang nhiễm của điểm cân bằng lưu hành | @sec:sirm-endemic |
| $\omega$ | tần số góc của các dao động | @sec:sirm-endemic |
| $F$ | ma trận của các ca lây nhiễm mới | @sec:sirm-next-generation |
| $V$ | ma trận của các thay đổi khác | @sec:sirm-next-generation |
| $K$ | ma trận thế hệ kế tiếp $F V^{-1}$ | @sec:sirm-next-generation |
| $s(A)$ | hoành độ phổ, phần thực lớn nhất của một trị riêng | @sec:sirm-next-generation |
| $G$ | ánh xạ của quy mô cuối cùng theo nhóm | @sec:sirm-groups |
| $z^*$ | nghiệm dương của $z = G(z)$ | @sec:sirm-groups |
| $p$ | độ bao phủ của một vắc-xin | @sec:sirm-heterogeneity |
| $e$ | hiệu lực của một vắc-xin | @sec:sirm-heterogeneity |
| $X$ | độ dễ nhiễm của một người được chọn ngẫu nhiên | @sec:sirm-heterogeneity |
| $S(\Lambda)$ | tỉ phần chưa bị nhiễm sau lực cộng dồn $\Lambda$ | @sec:sirm-heterogeneity |
| $R(\Lambda)$ | số sinh sản sau lực cộng dồn $\Lambda$ | @sec:sirm-heterogeneity |
| $v$ | phương sai của $X$ | @sec:sirm-heterogeneity |
