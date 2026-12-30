---
title: Tóm tắt
source: content/C23-mathematical-biology/01-single-population/summary.md
source_hash: "a956bfc9"
translator: agent
reviewed_by: ""
---

- Phương trình logistic $x' = rx(1 - x/K)$ có nghiệm $K/(1 + ce^{-rt})$, và ba số đếm cách đều nhau xác định $K$, $r$ và $c$ (@eq:popu-logistic-solution, @prop:popu-three-points). Pearl và Reed khớp nó với tổng điều tra dân số của Hoa Kỳ. Họ tìm được một giới hạn khoảng 197 triệu, và đến năm 1970 số đếm đã vượt qua giới hạn đó (@ex:popu-census).
- Một luật tăng trưởng $g$ cho $x' = x g(x)$. Nếu $g$ giảm ngặt và có một không điểm $K > 0$, mọi nghiệm dương tiến đơn điệu tới $K$ (@def:popu-growth-rate, @thm:popu-carrying-capacity). Một hiệu ứng Allee mạnh thêm vào một ngưỡng $A$: xuất phát dưới $A$ thì chết hết, và xuất phát trên đó thì tiến tới $K$ (@def:popu-allee, @prop:popu-allee). Luật Gompertz không xác định tại $0$ và được giải qua $\ln x$ (@ex:popu-gompertz).
- Một hạn ngạch cố định $H$ lớn hơn sản lượng bền vững tối đa $rK/4$ làm cạn đàn cá sau thời gian hữu hạn, trước $\pi/\sqrt{a\delta}$. Tại đúng sản lượng tối đa, điểm cân bằng $K/2$ chỉ nửa ổn định (@def:popu-msy, @prop:popu-quota, @eq:popu-collapse-time). Một cường độ cố định $E < r$ giữ một đàn cá ổn định $K(1 - E/r)$ với thời gian trở về $1/(r - E)$ (@prop:popu-effort, @fig:popu-harvest).
- Trong mô hình sâu cuốn chồi, các điểm cân bằng là nghiệm của $r = R(x)$. Với $q > 3\sqrt3$ có một dải $r_- < r < r_+$ với ba điểm cân bằng. Dải này được giới hạn bởi đường gấp, và hai nhánh của đường gấp gặp nhau tại điểm lùi $(3\sqrt3, 3\sqrt3/8)$ (@thm:popu-budworm-cusp, @eq:popu-fold, @fig:popu-cusp). Khi $r$ tăng chậm qua $r_+$, một đợt bùng phát bắt đầu, và nó chỉ dừng ở phía dưới $r_-$ (@cor:popu-outbreak).
- Với một tốc độ $r(t)$ và một sức chứa $K(t)$ có chu kỳ $T$, phép thế $y = 1/x$ làm phương trình trở thành tuyến tính. Nếu $r \ge 0$, $K > 0$ và $\bar r > 0$, có đúng một nghiệm tuần hoàn dương, và nó hút mọi nghiệm dương (@thm:popu-periodic, @eq:popu-seasonal-fixed). Với $r$ không đổi, trung bình của nó nằm giữa trung bình điều hòa và trung bình cộng của $K$ (@prop:popu-variable-capacity).
- Ánh xạ Beverton-Holt có dáng điệu đơn giản: $1/x_n$ tuân theo một hệ thức truy hồi tuyến tính (@prop:popu-beverton-holt). Ánh xạ Ricker $x e^{r(1 - x)}$ đưa mọi điểm xuất phát dương về $1$ với $0 < r \le 2$, nhờ hình nêm của @lem:popu-ricker-wedge và khoảng cách $\lvert x - 1 \rvert$ (@thm:popu-ricker, @fig:popu-ricker). Qua khỏi $r = 2$, một chu trình chu kỳ $2$ xuất hiện.
- Phương trình có trễ Hutchinson cần một lịch sử trên $[-\tau, 0]$, và ở giới hạn các nghiệm của nó không vượt quá $Ke^{r\tau}$ (@def:popu-hutchinson, @prop:popu-delay-bound). Phương trình tuyến tính hóa ổn định khi và chỉ khi $r\tau < \pi/2$ (@thm:popu-delay-roots). Ta chứng minh sự hút toàn cục với $r\tau \le 1$ (@thm:popu-delay-global), và ta phát biểu kết quả của van den Berg và Jaquette cho đến $\pi/2$ (@thm:popu-wright, @fig:popu-delay).
- Trong quá trình sinh tử tuyến tính, dòng dõi của $m$ cá thể gốc chết hết với xác suất $\min(1, \mu/\lambda)^m$ (@def:popu-birth-death, @thm:popu-extinction). Xác suất $p(t)$ để tuyệt chủng tính đến thời điểm $t$ thỏa một phương trình Riccati (@prop:popu-extinct-by, @fig:popu-extinction). Thời gian trung bình đến lúc tuyệt chủng hữu hạn với $\lambda < \mu$ và vô hạn với $\lambda = \mu$ (@prop:popu-mean-extinction).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x$ | cỡ của một quần thể tại thời điểm t, một số thực | @sec:popu-opening |
| $r$ | tốc độ tăng trưởng nội tại, tức tốc độ tăng trưởng bình quân đầu cá thể của một quần thể nhỏ | @sec:popu-opening |
| $K$ | sức chứa của môi trường đối với một quần thể | @sec:popu-opening |
| $g$ | luật tăng trưởng, tức tốc độ tăng trưởng bình quân đầu cá thể như một hàm của cỡ quần thể | @sec:popu-growth-laws |
| $A$ | ngưỡng của một hiệu ứng Allee | @sec:popu-growth-laws |
| $H$ | hạn ngạch khai thác, sản lượng đánh bắt trong một đơn vị thời gian | @sec:popu-harvest |
| $E$ | cường độ khai thác, tỉ lệ của đàn cá bị đánh bắt trong một đơn vị thời gian | @sec:popu-harvest |
| $q$ | sức chứa sau khi đổi thang đo của mô hình sâu cuốn chồi | @sec:popu-budworm |
| $T$ | chu kỳ của các mùa; cũng là thời gian đến lúc sụp đổ hoặc tuyệt chủng | @sec:popu-seasons |
| $R$ | hệ số tăng trưởng của ánh xạ Beverton-Holt khi quần thể nhỏ | @sec:popu-generations |
| $M$ | cỡ quần thể mà tại đó hệ số tăng trưởng của ánh xạ Beverton-Holt còn một nửa | @sec:popu-generations |
| $\tau$ | độ trễ của một phương trình có trễ | @sec:popu-delay |
| $\alpha$ | tích của tốc độ tăng trưởng và độ trễ | @sec:popu-delay |
| $\lambda$ | tốc độ sinh của một cá thể; trong mục về độ trễ là một nghiệm của phương trình đặc trưng | @sec:popu-birth-death |
| $\mu$ | tốc độ chết của một cá thể | @sec:popu-birth-death |
| $N(t)$ | cỡ tại thời điểm t của một quần thể có sinh và tử ngẫu nhiên | @sec:popu-birth-death |
| $p(t)$ | xác suất để dòng dõi của một cá thể đã chết hết tính đến thời điểm t | @sec:popu-birth-death |
