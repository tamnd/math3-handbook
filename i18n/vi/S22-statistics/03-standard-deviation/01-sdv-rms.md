---
title: "Căn bậc hai của trung bình bình phương"
source: content/S22-statistics/03-standard-deviation/01-sdv-rms.md
source_hash: "a2609640"
translator: agent
reviewed_by: ""
---

Các giá trị của một dãy nằm cách trung bình của chúng bao xa? Mỗi giá trị $x_i$ có [[deviation-from-mean|độ lệch]] $x_i - \bar{x}$ của nó. Ta muốn một con số cho độ lớn điển hình của các độ lệch. Trung bình của chúng không dùng được, vì các độ lệch luôn có tổng bằng 0 (@prop:dst-deviations). Các độ lệch dương và âm triệt tiêu nhau.

## Độ lớn của các số

Có hai cách tự nhiên để các dấu không triệt tiêu nhau. Ta có thể lấy giá trị tuyệt đối, hoặc ta có thể bình phương. Trung bình của các giá trị tuyệt đối dễ hiểu. Các bình phương dẫn đến một con số có tính chất đại số tốt hơn, và phần còn lại của thống kê dùng con số này.

::: definition def:sdv-rms (Căn bậc hai của trung bình bình phương)
**Căn bậc hai của trung bình bình phương** của các số $a_1, \ldots, a_n$ là
$$ \sqrt{\frac{1}{n} \sum_{i=1}^{n} a_i^2} . $$
:::

Tên gọi cho biết thứ tự các bước, khi đọc từ phải sang trái. Trước hết bình phương mỗi số, sau đó lấy trung bình của các bình phương, rồi lấy căn bậc hai của trung bình đó. Phép lấy căn hoàn tác phép bình phương, nên kết quả có cùng đơn vị với các số.

::: example ex:sdv-rms (Các độ lệch của một dãy nhỏ)
Dãy 1, 2, 4, 7, 11 có trung bình 5 và các độ lệch $-4$, $-3$, $-1$, 2 và 6. Các bình phương của chúng là 16, 9, 1, 4 và 36. Trung bình của các bình phương là $\frac{66}{5} = 13.2$, nên căn bậc hai của trung bình bình phương các độ lệch là $\sqrt{13.2} \approx 3.63$. Trung bình của các giá trị tuyệt đối là $\frac{4 + 3 + 1 + 2 + 6}{5} = 3.2$.
:::

@fig:sdv-squares vẽ mỗi độ lệch thành một hình vuông. Diện tích trung bình là 13.2, và cạnh của hình vuông có diện tích này là 3.63.

::: figure fig:sdv-squares {fig=s22-sdv-squares width=1}
Các độ lệch $-4$, $-3$, $-1$, 2 và 6 của dãy 1, 2, 4, 7, 11 vẽ thành các hình vuông. Hình vuông cuối cùng có diện tích bằng diện tích trung bình 13.2 của chúng, và cạnh của nó là căn bậc hai của trung bình bình phương 3.63.
:::

Trong ví dụ, căn bậc hai của trung bình bình phương lớn hơn trung bình của các giá trị tuyệt đối. Điều này luôn đúng, trừ khi mọi độ lớn đều bằng nhau.

::: proposition prop:sdv-rms-mean (Căn bậc hai của trung bình bình phương ít nhất bằng độ lớn trung bình)
Cho $R$ là căn bậc hai của trung bình bình phương của $a_1, \ldots, a_n$, và cho $m = \frac{1}{n} \sum_{i=1}^{n} |a_i|$. Khi đó $R \geq m$. Đẳng thức xảy ra đúng khi mọi số $|a_i|$ bằng nhau.
:::

::: proof
Một tổng các bình phương không bao giờ âm, nên
$$ 0 \leq \frac{1}{n} \sum_{i=1}^{n} (|a_i| - m)^2 = \frac{1}{n} \sum_{i=1}^{n} a_i^2 - 2m \cdot \frac{1}{n} \sum_{i=1}^{n} |a_i| + m^2 = R^2 - 2m^2 + m^2 = R^2 - m^2 . $$
Ở đây ta đã dùng $|a_i|^2 = a_i^2$ và các quy tắc của S20. Vậy $R^2 \geq m^2$, và vì $R \geq 0$ và $m \geq 0$, ta có $R \geq m$. Đẳng thức xảy ra đúng khi mỗi bình phương $(|a_i| - m)^2$ bằng 0, tức là khi mỗi $|a_i|$ bằng $m$.
:::

Các bình phương cho các số lớn trọng số lớn hơn. Trong ví dụ, độ lệch 6 đóng góp 36 trong tổng 66. Vì vậy căn bậc hai của trung bình bình phương phản ứng với các giá trị xa mạnh hơn trung bình của các giá trị tuyệt đối.

::: pitfall pit:sdv-order (Thứ tự các bước)
Các bước của căn bậc hai của trung bình bình phương không thể đổi chỗ cho nhau. Bình phương của trung bình của $-4$, $-3$, $-1$, 2 và 6 bằng 0, còn trung bình của căn bậc hai các độ lớn thì không có ích gì. Bình phương trước, rồi lấy trung bình, rồi lấy căn.
:::

::: check chk:sdv-rms
1. Tìm căn bậc hai của trung bình bình phương của 3, $-4$, 5 và 0, và trung bình của các giá trị tuyệt đối của chúng.
2. Tìm căn bậc hai của trung bình bình phương của dãy 7, 7, 7, 7.
3. Căn bậc hai của trung bình bình phương của một dãy bằng 0. Bạn có thể nói gì về dãy đó?
:::
