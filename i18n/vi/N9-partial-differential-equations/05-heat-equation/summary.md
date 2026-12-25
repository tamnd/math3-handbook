---
title: "Tóm tắt"
source: content/N9-partial-differential-equations/05-heat-equation/summary.md
source_hash: "5d09b15f"
translator: agent
reviewed_by: ""
---

- Nếu $u(x, t)$ giải $u_t = \Delta u$ thì $u(\lambda x, \lambda^2 t)$ cũng vậy. Nhân nhiệt $K_t$ là nghiệm tự đồng dạng có tích phân bằng $1$ (@def:pht-similarity, @prop:pht-kernel).
- Với dữ kiện thỏa mãn $|g| \le Ae^{a|x|^2}$, hàm $K_t * g$ là một nghiệm trơn khi $0 < t < \frac{1}{4a}$, và với mọi $t > 0$ nếu $g$ bị chặn. Nếu $g$ liên tục, nghiệm dần tới $g$ đều địa phương (@thm:pht-cauchy).
- Một giá trị ban đầu bằng $0$ bên ngoài một tập bị chặn tác động ngay lập tức ở mọi nơi. Tuy vậy, ảnh hưởng của nó rất nhỏ ở những khoảng cách lớn hơn nhiều so với $\sqrt t$ (@def:pht-infinite-speed). Với dữ kiện khả tích, cuối cùng chỉ tổng lượng là quan trọng (@prop:pht-decay).
- Một nguồn $f$ thêm vào tích phân theo $s$ của các nghiệm xuất phát với $f(\cdot, s)$ tại thời điểm $s$. Đây là một nghiệm nếu $f$ và các đạo hàm cấp một của nó theo $x$ liên tục và bị chặn (@thm:pht-duhamel).
- Trên nửa đường thẳng, ta dùng thác triển lẻ hoặc thác triển chẵn. Một bức tường ở nhiệt độ cố định cho $\operatorname{erf}\big( \frac{x}{\sqrt{4kt}} \big)$ (@prop:pht-half-line), và một nhiệt độ bề mặt tuần hoàn cho một sóng tắt dần đến muộn (@prop:pht-cellar).
- Trên một tập bị chặn, giá trị lớn nhất của một nghiệm nằm trên biên parabolic (@thm:pht-maximum). Vậy các nghiệm là duy nhất và có thể so sánh với nhau (@cor:pht-uniqueness-bounded).
- Trên $\mathbb{R}^n$, điều tương tự đúng cho các hàm với $u \le Ae^{a|x|^2}$ (@thm:pht-growth). Trong lớp các nghiệm có cận như vậy cho $|u|$, bài toán Cauchy đặt chỉnh (@cor:pht-well-posed). Không có cận thì bài toán có vô số nghiệm (@thm:pht-tychonoff).
- Mỗi nghiệm đều trơn theo $(x, t)$ và giải tích theo $x$ ở bên trong (@prop:pht-interior). Vậy với hầu hết dữ kiện, không có nghiệm ngược thời gian.
- Lược đồ hiện ổn định khi $\tau \le \frac{h^2}{2}$ trong không gian một chiều (@prop:pht-explicit), còn lược đồ ẩn ổn định với mọi $\tau$ (@prop:pht-implicit). Với các nghiệm trơn, cả hai đều có sai số cấp $\tau + h^2$ trong chuẩn cực đại.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $K_t$ | nhân nhiệt trên $\mathbb{R}^n$ tại thời điểm $t$ | @sec:pht-opening |
| $T_a$ | thời điểm $1/(4a)$, trước đó dữ kiện với hằng số tăng trưởng $a$ có nghiệm | @sec:pht-cauchy |
| $\operatorname{erf}$ | hàm sai số | @sec:pht-cauchy |
| $U_T$ | hình trụ không-thời gian $U \times (0, T]$ | @sec:pht-maximum |
| $\Gamma_T$ | biên parabolic của hình trụ | @sec:pht-maximum |
| $\Phi_S$ | hàm so sánh trở thành vô hạn tại thời điểm $S$ | @sec:pht-growth |
| $\mathcal{E}_T$ | các nghiệm trên $[0, T]$ có cận dạng $B e^{b \lvert x \rvert^2}$ | @sec:pht-growth |
| $\varphi$ | hàm phẳng $\exp(-1/t^2)$ khi $t > 0$, và 0 khi $t \le 0$ | @sec:pht-tychonoff |
| $\lambda$ | tỉ số giữa bước thời gian và bình phương bước không gian | @sec:pht-schemes |
| $U_j^k$ | giá trị mà lược đồ tính được tại $x = jh$ ở thời điểm bằng $k$ lần bước thời gian | @sec:pht-schemes |
