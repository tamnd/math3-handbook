---
title: Bài tập
source: content/S24-precalculus/11-fitting-models/exercises.md
source_hash: "a1d85674"
translator: agent
reviewed_by: ""
---

::: exercise exr:fit-which-table {level=1}
Mỗi bảng có $x = 0, 1, 2, 3, 4$. Hãy quyết định bảng đó là tuyến tính, bậc hai hay hàm mũ, và tìm công thức của nó: (a) $7, 10, 13, 16, 19$; (b) $2, 6, 18, 54, 162$; (c) $5, 4, 7, 14, 25$; (d) $64, 48, 36, 27, 20.25$.
:::

::: exercise exr:fit-quadratic-table {level=1}
Tìm một mô hình cho bảng có $x = 10, 20, 30, 40, 50$ và $y = 26, 84, 182, 320, 498$.
:::

::: exercise exr:fit-ball {level=1}
Một quả bóng được ném lên. Độ cao của nó tính bằng mét sau mỗi nửa giây, từ $t = 0$ đến $t = 2$, là $1.5$, $6.275$, $8.6$, $8.475$ và $5.9$. Tìm một mô hình bậc hai cho độ cao, và dùng nó để tìm điểm cao nhất của quả bóng.
:::

::: exercise exr:fit-iodine {level=1}
Một mẫu iốt-131 cho 1000, 841, 707, 595 và 500 lần đếm mỗi phút, đo sau mỗi 2 ngày. Chứng tỏ rằng số lần đếm giảm theo một thừa số không đổi. Tìm thừa số cho mỗi ngày và chu kỳ bán rã.
:::

::: exercise exr:fit-semilog-read {level=1}
Trên một đồ thị nửa lôgarit, các điểm của một tập dữ liệu nằm trên đường thẳng qua $(0, 1.2)$ và $(10, 2.0)$. Tìm mô hình hàm mũ $y = a\,b^x$, mức tăng tính bằng phần trăm cho mỗi bước 1 của $x$, và thời gian nhân đôi.
:::

::: exercise exr:fit-power-table {level=2}
Một bảng có $x = 1, 2, 4, 8$ và $y = 5, 14.1, 40, 113$. Chứng tỏ rằng mỗi lần $x$ nhân đôi thì $y$ được nhân với gần như cùng một thừa số. Tìm một mô hình lũy thừa, dùng @prop:fit-scaling.
:::

::: exercise exr:fit-moons {level=2}
Bốn mặt trăng lớn của Sao Mộc có các khoảng cách $a$ tới Sao Mộc, tính bằng nghìn km, và các chu kỳ $T$, tính bằng ngày, như sau.

| Mặt trăng | Io | Europa | Ganymede | Callisto |
|---|---|---|---|---|
| $a$ | 421.7 | 671.0 | 1070.4 | 1882.7 |
| $T$ | 1.769 | 3.551 | 7.155 | 16.689 |

Tìm hệ số góc của đường thẳng log-log qua Io và Callisto. Tính $\frac{T^2}{a^3}$ cho mỗi mặt trăng, và cho biết định luật Kepler dự đoán điều gì.
:::

::: exercise exr:fit-soup {level=2}
Một bát súp nguội đi từ 85 xuống 60 độ trong 10 phút, trong một căn phòng ở 20 độ. Dùng @prop:fit-newton để tìm khi nào nó xuống tới 40 độ.
:::

::: exercise exr:fit-tide {level=2}
Ở một bến cảng, mực nước cao $5.2$ m lúc triều cường, vào lúc 3:00, và cao $1.0$ m lúc triều kiệt. Thủy triều có chu kỳ $12.4$ giờ. Tìm một mô hình $h = D + A\cos\left(\frac{2\pi}{P}(t - t_0)\right)$, với $t$ tính bằng giờ sau nửa đêm. Tìm độ cao lúc giữa trưa và thời điểm của lần triều cường tiếp theo.
:::

::: exercise exr:fit-six-points {level=2}
Khớp một đường thẳng với các điểm có $x = 1, 2, 3, 4, 5, 6$ và $y = 3.1, 4.8, 7.2, 8.9, 11.1, 12.9$ bằng phương pháp hai nhóm. Tìm các phần dư, vẽ đồ thị phần dư, và quyết định xem một đường thẳng có phải là một mô hình tốt hay không.
:::

::: exercise exr:fit-salary {level=2}
Hai công việc đều bắt đầu với 30 000 euro mỗi năm. Ở công việc A, lương tăng 1500 euro mỗi năm, còn ở công việc B tăng 4 phần trăm mỗi năm. Viết một mô hình cho mỗi công việc. Vào năm nào công việc B lần đầu tiên trả nhiều hơn? Giải thích vì sao đến một lúc nào đó nó phải vượt công việc A.
:::

::: exercise exr:fit-room {level=3}
Một vật đang nguội đi có các nhiệt độ 80, 50 và 35 độ tại ba thời điểm cách đều nhau. Giả sử @prop:fit-newton đúng, và tìm nhiệt độ $R$ của căn phòng. Sau đó chứng tỏ rằng trong trường hợp tổng quát, ba nhiệt độ $T_0$, $T_1$, $T_2$ tại các bước đều cho
$$ R = \frac{T_0 T_2 - T_1^2}{T_0 + T_2 - 2T_1}. $$
:::

::: exercise exr:fit-wrong-plot {level=3}
Vẽ các điểm của $y = 2^x$ tại $x = 1, 2, 4, 8$ trên một đồ thị log-log. Tìm hệ số góc của ba đoạn giữa các điểm kề nhau, và chứng tỏ rằng các điểm không nằm trên một đường thẳng. Sau đó chứng tỏ rằng trên một đồ thị nửa lôgarit, các điểm của $y = x^2$ tại $x = 1, 2, 3, 4$ cũng không nằm trên một đường thẳng.
:::

::: exercise exr:fit-hooke {level=3}
Một lò xo giãn ra $y = 2.0$, $4.1$, $5.9$ và $8.1$ cm dưới các tải $x = 1$, 2, 3 và 4 niutơn. Định luật Hooke nói rằng $y = mx$. Chứng tỏ rằng tổng bình phương của các phần dư là
$$ S(m) = \sum y_i^2 - 2m\sum x_iy_i + m^2\sum x_i^2, $$
và nó nhỏ nhất tại $m = \frac{\sum x_iy_i}{\sum x_i^2}$. Tìm $m$ này cho lò xo.
:::

::: exercise exr:fit-converse {level=4}
Cho một bảng có các bước đều $h$, và cho mọi hiệu bậc $k$ của nó đều bằng cùng một số $s \ne 0$. Chứng minh rằng các điểm của nó nằm trên một đa thức bậc $k$. Đây là mệnh đề đảo của @prop:fit-degree.
:::

## Cùng thảo luận

1. Một tờ báo khớp một mô hình hàm mũ với doanh số sáu tháng của một mẫu điện thoại mới và dự đoán doanh số sau năm năm. Bạn sẽ hỏi gì trước tiên?
2. Kepler tìm ra định luật của mình từ sáu hành tinh, và nó vẫn đúng với các hành tinh được tìm thấy về sau. Mô hình điều tra dân số khớp với tám cuộc điều tra dân số và thất bại trong vòng 40 năm. Điều gì tạo nên sự khác biệt?
3. Vì sao phương pháp bình phương nhỏ nhất cộng các bình phương của các phần dư, mà không cộng chính các phần dư? Điều gì sẽ sai nếu dùng tổng thông thường?

Dự án: Đo sự nguội đi của một cốc nước nóng. Ghi lại nhiệt độ của nó sau mỗi hai phút trong nửa giờ, và nhiệt độ của căn phòng. Vẽ đồ thị nhiệt độ, rồi đồ thị lôgarit của phần vượt quá nhiệt độ phòng. Khớp một đường thẳng với đồ thị thứ hai, viết mô hình của @prop:fit-newton, và vẽ đồ thị phần dư của nó.
