---
title: Bài tập
source: content/C23-mathematical-biology/04-sir-model/exercises.md
source_hash: "942bd3c6"
translator: agent
reviewed_by: ""
---

::: exercise exr:sirm-r0-time {level=1}
Một bệnh có tốc độ lây nhiễm $\beta = 0.4$ mỗi ngày, và một người đang nhiễm có khả năng lây nhiễm trung bình trong $5$ ngày. Tìm $\gamma$ và $R_0$. Một cách điều trị làm thời gian lây nhiễm giảm một nửa. Giá trị $\beta$ nào cho cùng $R_0$ như trước?
:::

::: exercise exr:sirm-iterate {level=1}
Cho $R_0 = 1.2$, và cho $z_0 = 1$ và $z_{k + 1} = 1 - e^{-R_0 z_k}$.

1. Chứng minh rằng dãy giảm và dần tới nghiệm dương $z$ của @eq:sirm-final-size.
2. Tính $z_1$, $z_2$, $z_3$ và đủ số hạng để tìm $z$ tới ba chữ số.
3. Giải thích sự hội tụ chậm bằng đạo hàm của $u \mapsto 1 - e^{-R_0 u}$ tại $z$.
:::

::: exercise exr:sirm-efficacy {level=1}
Một vắc-xin bảo vệ hoàn toàn bốn trong năm người được tiêm và không có tác dụng gì với người thứ năm. Tìm độ bao phủ làm dừng sự tăng trưởng với $R_0 = 2.5$. Với $R_0$ nào thì không độ bao phủ nào là đủ?
:::

::: exercise exr:sirm-two-groups-ngm {level=1}
Hai nhóm có các tốc độ $\beta_{11} = 0.4$, $\beta_{12} = \beta_{21} = 0.1$ và $\beta_{22} = 0.2$ mỗi ngày trong @eq:sirm-groups, và $\gamma_1 = \gamma_2 = 0.2$ mỗi ngày, và các nhóm có cỡ bằng nhau. Tìm $K$, cho biết $K_{12}$ đếm cái gì, và tìm $R_0 = \rho(K)$.
:::

::: exercise exr:sirm-large-r0 {level=2}
Gọi $z(R_0)$ là nghiệm dương của @eq:sirm-final-size, và $s_\infty = 1 - z$. Chứng minh rằng $s_\infty e^{R_0} \to 1$ khi $R_0 \to \infty$. Gợi ý: $s_\infty e^{R_0} = e^{R_0 s_\infty}$, và $R_0 s_\infty < 1$ cho $z > 1/2$ với $R_0 \ge 2$.
:::

::: exercise exr:sirm-near-one {level=2}
Cho $R_0 = 1 + \varepsilon$ với $\varepsilon > 0$, và gọi $z$ là nghiệm dương của @eq:sirm-final-size. Chứng minh rằng $z / (2\varepsilon) \to 1$ khi $\varepsilon \to 0$. Gợi ý: trước hết chứng minh $z \to 0$, rồi dùng $1 - u + u^2/2 - u^3/6 \le e^{-u} \le 1 - u + u^2/2$ với $u \ge 0$.
:::

::: exercise exr:sirm-seir {level=2}
Trong mô hình SEIR, những người bị nhiễm trước hết đi qua một giai đoạn tiềm ẩn $e$, trong đó họ không lây nhiễm:
$$ s' = -\beta s i , \qquad e' = \beta s i - \kappa e , \qquad i' = \kappa e - \gamma i . $$
Giả sử một nghiệm với $s, e, i > 0$ tồn tại với mọi $t \ge 0$, với $s \to s_\infty > 0$ và $e, i \to 0$. Chứng minh rằng $\ln(s_0/s_\infty) = R_0 (s_0 + e_0 + i_0 - s_\infty)$ với $R_0 = \beta/\gamma$. Vậy giai đoạn tiềm ẩn không làm thay đổi quy mô cuối cùng.
:::

::: exercise exr:sirm-latent {level=2}
Trong mô hình SEIR của @exr:sirm-seir, một người ở giai đoạn tiềm ẩn trong một thời gian có phân phối mũ với tốc độ $\kappa$, rồi có khả năng lây nhiễm trong một thời gian có phân phối mũ với tốc độ $\gamma$.

1. Chứng minh rằng $A(\tau) = \beta \int_0^\tau \kappa e^{-\kappa u} e^{-\gamma(\tau - u)} \, du$, và rằng @eq:sirm-wallinga cho $R_0 = (1 + r/\kappa)(1 + r/\gamma)$.
2. Kiểm tra rằng khi đó $r$ là trị riêng dương của hệ tuyến tính cho $(e, i)$ tại $s = 1$.
3. Tìm $R_0$ với $r = 0.1$ mỗi ngày, $1/\kappa = 3$ ngày và $1/\gamma = 4$ ngày, và so sánh nó với mô hình SIR với $1/\gamma = 7$ ngày.
:::

::: exercise exr:sirm-mosquito {level=2}
Lấy mô hình của Ross trong @ex:sirm-ross.

1. Tính $V_2^{-1}$ và $K_2 = F_2 V_2^{-1}$, và kiểm tra rằng $V_2^{-1} \ge 0$.
2. Chứng minh rằng $\rho(K_2) = \rho(K)^2$ với mọi $n/N$.
3. Với $n/N = 1$, tỉ phần nào của số muỗi phải mất đi để làm dừng sự tăng trưởng?
:::

::: exercise exr:sirm-lockdown {level=2 compute=true}
Lấy thị trấn của @sec:sirm-opening, với $R_0 = 2$, $\gamma = 1/7$ mỗi ngày và $i_0 = 10^{-4}$. Một biện pháp làm giảm $\beta$ một nửa trong $30$ ngày, kể từ ngày $t_1$.

1. Tính quy mô cuối cùng với $t_1 = 0$, với $t_1 = 40$ và khi không có biện pháp.
2. Tìm ngày bắt đầu $t_1$ cho quy mô cuối cùng nhỏ nhất, chính xác tới một ngày. So sánh nó với ngày của đỉnh.
3. Làm tương tự cho một biện pháp đặt $\beta = 0$ trong $30$ ngày. Giải thích các kết quả bằng sự vượt ngưỡng của @sec:sirm-final-size.
:::

::: exercise exr:sirm-sis {level=2}
Trong mô hình SIS, những người đang nhiễm lại trở thành dễ nhiễm: $i' = \beta i (1 - i) - \gamma i$ với $R_0 = \beta/\gamma$. Giải nó, và chứng minh rằng mọi nghiệm với $i(0) \in (0, 1]$ dần tới $1 - 1/R_0$ nếu $R_0 > 1$, và dần tới $0$ nếu $R_0 \le 1$.
:::

::: exercise exr:sirm-ngm-general {level=3}
Cho $F \ge 0$, cho $V$ có các phần tử ngoài đường chéo $\le 0$, và cho $V^{-1} \ge 0$. Không giả thiết tính bất khả quy. Đặt $K = F V^{-1}$ và $A = F - V$.

1. Chứng minh rằng mỗi ma trận $P \ge 0$ có một vectơ riêng $x \ge 0$, $x \ne 0$, với $P x = \rho(P) x$. Gợi ý: áp dụng @thm:man-perron-frobenius cho $P + \varepsilon E$, trong đó $E$ có mọi phần tử bằng $1$, và cho $\varepsilon \to 0$. Các trị riêng phụ thuộc liên tục vào các phần tử.
2. Cho $B$ có các phần tử ngoài đường chéo $\ge 0$ và $s(B) < 0$. Chứng minh rằng $-B^{-1} = \int_0^\infty e^{tB} \, dt \ge 0$.
3. Chứng minh rằng $\rho(K) < 1$ kéo theo $s(A) < 0$. Gợi ý: $(V - F)^{-1} = (I - V^{-1} F)^{-1} V^{-1} \ge 0$; dùng phần 1 cho $A + cI$.
4. Chứng minh rằng $s(A) < 0$ kéo theo $\rho(K) < 1$. Gợi ý: lấy $x$ từ phần 1 cho $K$ và đặt $u = V^{-1} x$.
5. Chứng minh rằng $\rho(K) > 1$ kéo theo $s(A) > 0$. Gợi ý: thay $V$ bằng $V + \delta I$.

Vậy phần 2 và phần 3 của @thm:sirm-next-generation đúng mà không cần tính bất khả quy. Van den Driessche và Watmough chứng minh điều này bằng các ma trận M [@vandendriessche2002, Theorem 2].
:::

::: exercise exr:sirm-activity {level=3}
Cho một quần thể có $n$ nhóm với các tỉ phần $\pi_i > 0$ và các mức hoạt động $a_i > 0$, với $\sum_i \pi_i a_i = 1$. Gọi $X$ là mức hoạt động của một người được chọn ngẫu nhiên. Một người của nhóm $i$ có các tiếp xúc với tốc độ $c a_i$, và mỗi tiếp xúc là với một người của nhóm $j$ với xác suất $\pi_j a_j$. Một tiếp xúc giữa một người dễ nhiễm và một người đang nhiễm truyền bệnh với xác suất $q$. Những người đang nhiễm hồi phục với tốc độ $\gamma$, và $\beta = c q$.

1. Chứng minh rằng các tỉ phần là nghiệm của @eq:sirm-groups với $\beta_{ij} = \beta a_i a_j \pi_j$, và rằng $R_0 = \rho(K) = (\beta/\gamma) \, \mathbb{E} X^2$.
2. Chứng minh rằng các quy mô cuối cùng là $z_i = 1 - e^{-a_i \theta}$, trong đó $\theta > 0$ là nghiệm của phương trình duy nhất $\theta = (\beta/\gamma) \sum_j \pi_j a_j z_j$.
3. Hai nhóm có cỡ bằng nhau có các mức hoạt động $1/2$ và $3/2$. Tìm $R_0$ theo $\beta/\gamma$.
:::

::: exercise exr:sirm-two-group-bounds {level=3}
Cho $K \ge 0$ bất khả quy, gọi $r_{\min}$ và $r_{\max}$ là tổng hàng nhỏ nhất và lớn nhất của nó, và gọi $z(R)$ là nghiệm lớn nhất của $1 - z = e^{-R z}$ trong $[0, 1)$. Dùng @thm:sirm-final-groups để chứng minh rằng $z(r_{\min}) \le z_i^* \le z(r_{\max})$ với mỗi $i$ nếu $\rho(K) > 1$. Kiểm tra điều này cho @ex:sirm-two-groups.
:::

::: exercise exr:sirm-measles-period {level=3}
Trong mô hình lưu hành địa phương @eq:sirm-endemic với $R_0 > 1$, gọi $D = 1/(\gamma + \mu)$ là thời gian lây nhiễm trung bình và $L = 1/(\mu(R_0 - 1))$.

1. Chứng minh rằng một người dễ nhiễm tại điểm cân bằng lưu hành bị nhiễm với tốc độ $1/L$. Vậy $L$ là tuổi trung bình lúc bị nhiễm nếu không ai chết trước đó.
2. Chứng minh rằng $T_0 = 2\pi\sqrt{L D}$ trong @prop:sirm-period.
3. Dùng các số của @ex:sirm-measles để tìm $L$ theo năm và $T_0$.
:::

::: exercise exr:sirm-bbt {level=4}
Bài tập này theo định nghĩa của Britton, Ball và Trapman về mức miễn dịch cộng đồng do dịch bệnh tạo ra, ký hiệu $h_D$, với hai nhóm thay cho ba nhóm của họ [@brittonballtrapman2020]. Lấy các nhóm của phần 3 của @exr:sirm-activity, với $R_0 = 2.5$. Các biện pháp nhân $K$ với $\alpha \in (0, 1)$ trong dịch bệnh thứ nhất, và chúng chấm dứt cùng với nó.

1. Chứng minh rằng sau một dịch bệnh thứ nhất với các quy mô cuối cùng $z_i$, ma trận thế hệ kế tiếp của phần còn lại là $K_{ij}(1 - z_i)$, và rằng nó có bán kính phổ $(\beta/\gamma) \sum_i \pi_i a_i^2 (1 - z_i)$.
2. Chứng minh rằng $h_D = 1 - \frac12 (y + y^3)$, trong đó $y = e^{-\theta/2}$ là nghiệm trong $(0, 1)$ của $y + 9 y^3 = 4$.
3. Tìm $y$, $h_D$ và $\alpha$, và so sánh $h_D$ với $1 - 1/R_0$ và với hàng của các mức hoạt động trong bảng của @sec:sirm-heterogeneity.
:::

::: exercise exr:sirm-lean {level=2 lean=true}
Chứng minh trong Lean, với Mathlib, rằng với $R > 1$ phương trình $1 - z = e^{-R z}$ có nhiều nhất một nghiệm $z > 0$. Dùng `strictConvexOn_exp`.
:::

## Cùng thảo luận

- Quy mô cuối cùng chỉ phụ thuộc vào $R_0$, nhưng $R_0$ suy ra từ tốc độ tăng trưởng lại phụ thuộc vào phân phối của khoảng thế hệ. Trong các tuần đầu của một dịch bệnh mới, bạn sẽ tin số nào hơn trong hai số này, và vì sao?
- @pit:sirm-split cho thấy hai giá trị của $R_0$ cho một mô hình sốt rét. Một báo cáo nên đưa ra giá trị nào, và nên nói gì kèm theo nó?
- Gomes và các cộng sự tìm được các ngưỡng miễn dịch cộng đồng thấp hơn nhiều so với $1 - 1/R_0$. Một mô hình cần chỉ ra điều gì trước khi một số như vậy có thể dẫn dắt một quyết định?
