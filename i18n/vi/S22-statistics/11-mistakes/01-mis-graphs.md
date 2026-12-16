---
title: "Những hình vẽ gây hiểu lầm"
source: content/S22-statistics/11-mistakes/01-mis-graphs.md
source_hash: "80723552"
translator: agent
reviewed_by: ""
---

Một hình vẽ biến các con số thành độ dài và diện tích, và mắt ta so sánh những thứ đó, chứ không so sánh các con số trên các trục. Năm 1954, nhà văn Darrell Huff tập hợp những mẹo như vậy trong một cuốn sách nhỏ, *How to Lie with Statistics* (Nói dối bằng thống kê) [@huff1954]. Chương “The Gee-Whiz Graph” của ông nói về các trục bị cắt, và chương “The One-Dimensional Picture” của ông nói về những hình ảnh lớn lên theo hai chiều. Mục này giải thích cả hai mẹo bằng một chút đại số.

## Trục bị cắt

Người đọc so sánh hai cột của một biểu đồ cột bằng tỉ số độ dài của chúng. Cách này chỉ đúng khi mỗi cột bắt đầu từ 0.

::: definition def:mis-truncated (Trục bị cắt)
Một biểu đồ cột có một **trục bị cắt** khi trục giá trị của nó bắt đầu từ một số $c > 0$ thay vì từ 0. Khi đó cột ứng với giá trị $v$ có độ dài được vẽ là $v - c$, chứ không phải $v$.
:::

::: example ex:mis-sales (Doanh số tăng một chút)
Các con số của ví dụ này là bịa ra. Một cửa hàng bán được 52, 53, 54 và 55 nghìn món hàng trong bốn năm. Doanh số tăng 3 nghìn, tức là tăng $\frac{3}{52} \approx 5.8\%$ (@fig:mis-axis). Ở hình bên trái, trục bắt đầu từ 0, và bốn cột trông gần như bằng nhau. Ở hình bên phải, trục bắt đầu từ 51. Cột đầu tiên có độ dài được vẽ là $52 - 51 = 1$ và cột cuối có độ dài được vẽ là $55 - 51 = 4$. Cột cuối trông cao gấp 4 lần cột đầu.
:::

::: figure fig:mis-axis {fig=s22-mis-axis width=1}
Doanh số bịa ra của một cửa hàng trong bốn năm: 52, 53, 54 và 55 nghìn món hàng. (a) Trục bắt đầu từ 0. (b) Trục bắt đầu từ 51, và mức tăng 5.8% trông như một mức tăng gấp 4 lần.
:::

Hình bên phải không có con số nào sai, nhưng mắt đọc các độ dài, và các độ dài thì sai. Một trục bị cắt luôn làm một mức tăng trông lớn hơn.

::: proposition prop:mis-truncated (Trục bị cắt làm mức tăng trông lớn hơn)
Cho $0 < c < a < b$. Hai cột ứng với các giá trị $a$ và $b$ trên một trục bắt đầu từ $c$ có tỉ số độ dài được vẽ là
$$ \frac{b - c}{a - c} > \frac{b}{a} . $$
Tỉ số độ dài được vẽ tăng không giới hạn khi $c$ tiến gần đến $a$.
:::

::: proof
Cả hai mẫu số $a - c$ và $a$ đều dương. Vì vậy ta có thể so sánh hai phân số qua hiệu
$$ \frac{b - c}{a - c} - \frac{b}{a} = \frac{a(b - c) - b(a - c)}{a(a - c)} = \frac{c(b - a)}{a(a - c)} . $$
Ở đây $c > 0$, $b - a > 0$, $a > 0$ và $a - c > 0$, nên hiệu này dương. Với khẳng định thứ hai, tử số $b - c$ ít nhất bằng $b - a > 0$, còn mẫu số $a - c$ dần về 0. Vì vậy tỉ số tăng không giới hạn.
:::

Như vậy người vẽ hình có thể chọn độ lớn của hiệu ứng. Với các giá trị 52 và 55, cắt trục tại 51.9 cho hệ số 31.

Quy tắc “bắt đầu từ 0” là quy tắc cho các cột và các diện tích, là những thứ biểu diễn một độ lớn. Một đồ thị đường biểu diễn các giá trị bằng các điểm so với trục của nó, nên một đồ thị thân nhiệt từ 36 °C đến 40 °C là trung thực nếu trục của nó có nhãn rõ ràng.

## Những hình ảnh lớn lên theo hai chiều

Một tờ báo có thể biểu diễn một con số bằng một hình ảnh nhỏ thay cho một cột, chẳng hạn một túi tiền hay một ngôi nhà.

::: definition def:mis-pictogram (Biểu đồ tranh)
Một **biểu đồ tranh** biểu diễn một con số bằng kích thước của một hình ảnh. Trong một biểu đồ tranh trung thực, diện tích của hình ảnh, hoặc số bản sao bằng nhau của một hình ảnh nhỏ, tỉ lệ với con số đó.
:::

Sai lầm thường gặp là làm hình ảnh cao lên theo tỉ lệ với con số, và giữ nguyên hình dạng của nó. Khi đó hình ảnh cũng rộng ra.

::: proposition prop:mis-area (Diện tích tăng theo bình phương)
Nếu một hình phẳng được phóng to theo hệ số $k > 0$ theo mọi chiều, diện tích của nó được nhân với $k^2$. Nếu một khối được phóng to theo hệ số $k$ theo mọi chiều, thể tích của nó được nhân với $k^3$.
:::

::: proof
Với một hình chữ nhật có các cạnh $u$ và $v$, hình chữ nhật sau khi phóng to có các cạnh $k u$ và $k v$. Diện tích của nó là $k u \cdot k v = k^2 u v$. Mọi hình phẳng đều có thể được phủ bằng các hình vuông nhỏ trên một lưới mịn, và phép phóng to biến mỗi hình vuông nhỏ thành một hình vuông có diện tích gấp $k^2$ lần. Vì vậy tổng diện tích được nhân với $k^2$. Với một hình hộp có các cạnh $u$, $v$ và $w$, thể tích $k u \cdot k v \cdot k w = k^3 u v w$ được nhân với $k^3$, và cùng lập luận đó với các hình lập phương nhỏ cho khẳng định với mọi khối.
:::

::: example ex:mis-wages (Hai mức lương thành hai túi tiền)
Huff so sánh lương hằng tuần của thợ mộc ở hai nước, 60 đô la và 30 đô la, trong đó nước thứ hai là bịa ra [@huff1954]. Một biểu đồ cột vẽ hai cột cùng độ rộng, với các độ dài theo tỉ lệ 2 với 1. Một biểu đồ tranh vẽ túi tiền cao gấp đôi cho mức lương lớn hơn. Theo @prop:mis-area, khi đó túi tiền có diện tích gấp 4 lần. Nếu túi tiền được vẽ như một khối có tô bóng, nó trông như một túi có thể tích gấp 8 lần. @fig:mis-pictogram cho thấy các cột và các hình vuông.
:::

::: figure fig:mis-pictogram {fig=s22-mis-pictogram width=1}
Các mức lương 60 và 30 của @ex:mis-wages. (a) Hai cột cùng độ rộng, với các chiều cao theo tỉ lệ 2 với 1. (b) Hai hình vuông với các cạnh theo tỉ lệ 2 với 1, có các diện tích theo tỉ lệ 4 với 1.
:::

Một hình ảnh cao gấp đôi nói “gấp đôi” bằng chiều cao của nó và nói “gấp bốn” bằng diện tích của nó, và phần lớn người đọc nhìn thấy diện tích. Một biểu đồ tranh trung thực làm cho diện tích tỉ lệ với con số. Điều đó có nghĩa là các cạnh được nhân với $\sqrt{2} \approx 1.41$ khi con số tăng gấp đôi. Một cách trung thực đơn giản hơn là lặp lại một hình ảnh nhỏ: 60 đô la là hai túi tiền và 30 đô la là một túi tiền.

::: pitfall pit:mis-3d (Các cột được vẽ thành hình hộp)
Một biểu đồ cột được vẽ thành các hình hộp phối cảnh có cùng vấn đề như một biểu đồ tranh. Mắt nhìn thấy mặt trên và mặt bên của các hình hộp, cùng với chiều cao. Các cột phẳng trên một trục bắt đầu từ 0 dễ đọc hơn.
:::

Với mỗi hình vẽ, hãy hỏi độ dài hay diện tích biểu diễn điều gì, mỗi trục bắt đầu từ đâu, và dữ liệu nào bị thiếu.

::: check chk:mis-graphs
1. Một biểu đồ cột biểu diễn các giá trị 80 và 90 trên một trục bắt đầu từ 70. Tìm tỉ số các độ dài được vẽ và tỉ số thật.
2. Một biểu đồ tranh biểu diễn dân số của hai thị trấn bằng hai bản sao của cùng một ngôi nhà, một bản cao gấp 3 lần bản kia. Chiều cao cho thấy tỉ số dân số nào, và diện tích cho thấy tỉ số nào?
3. Một đồ thị đường của giá bánh mì biểu diễn các giá từ 2.00 đến 2.40 euro trên một trục từ 1.90 đến 2.50 euro. Đồ thị đó có thiếu trung thực không? Hãy giải thích.
:::
