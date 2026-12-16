---
title: "Phần trăm từ đường cong chuẩn"
source: content/S22-statistics/05-z-scores/03-zsc-percents.md
source_hash: "685f963a"
translator: agent
reviewed_by: ""
---

Nhiều dãy gần chuẩn: biểu đồ tần số ghép nhóm theo thang mật độ của chúng đi theo một đường cong chuẩn có trung bình và độ lệch chuẩn của dãy. Với một dãy như vậy, điểm z của một giá trị và bảng của $\Phi$ cho ta phần trăm của dãy nằm dưới giá trị đó. Ta không cần biết thêm điều gì khác về dãy.

## Diện tích thông qua điểm z

::: proposition prop:zsc-areas (Diện tích dưới một đường cong chuẩn thông qua điểm z)
Dưới đường cong chuẩn có trung bình $\mu$ và độ lệch chuẩn $\sigma$, cho $x < x'$ có các điểm z là $z = \frac{x - \mu}{\sigma}$ và $z' = \frac{x' - \mu}{\sigma}$. Khi đó:

1. diện tích bên trái $x$ là $\Phi(z)$;
2. diện tích bên phải $x$ là $1 - \Phi(z)$;
3. diện tích giữa $x$ và $x'$ là $\Phi(z') - \Phi(z)$.
:::

::: proof
Phần 1 là phần 3 của @thm:nor-any. Tổng diện tích dưới đường cong bằng 1, cũng theo phần 3 của @thm:nor-any. Đường thẳng đứng tại $x$ cắt vùng thành hai phần bên trái và bên phải $x$, nên diện tích bên phải là $1 - \Phi(z)$. Với phần 3, vùng bên trái $x'$ gồm vùng bên trái $x$ và vùng giữa $x$ và $x'$. Vậy diện tích giữa chúng là $\Phi(z') - \Phi(z)$.
:::

Với một dãy gần chuẩn, các diện tích gần với các tỉ lệ của dãy. Vậy phần trăm của dãy nằm dưới $x$ khoảng $100\,\Phi(z)$, với trung bình và độ lệch chuẩn của dãy. Hãy làm theo bốn bước.

1. Vẽ phác đường cong, đánh dấu các giá trị, và tô vùng mà câu hỏi yêu cầu.
2. Đổi các giá trị thành điểm z.
3. Đọc $\Phi$ từ bảng của @sec:nor-areas, và dùng $\Phi(-z) = 1 - \Phi(z)$ cho $z$ âm (@prop:nor-rules).
4. Đổi diện tích thành phần trăm, và kiểm tra nó với hình vẽ phác.

::: example ex:zsc-heights (Chiều cao của phụ nữ)
Chiều cao của những phụ nữ trưởng thành của một thị trấn theo một đường cong chuẩn có trung bình 158 cm và độ lệch chuẩn 6 cm. Các số này là giả định. Bao nhiêu phần trăm số phụ nữ (a) thấp hơn 149 cm, (b) cao từ 152 đến 167 cm, (c) cao hơn 170 cm?

(a) Điểm z của 149 là $\frac{149 - 158}{6} = -1.5$. Diện tích bên trái là $\Phi(-1.5) = 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668$. Khoảng 6.7% số phụ nữ thấp hơn 149 cm.

(b) Các điểm z là $\frac{152 - 158}{6} = -1$ và $\frac{167 - 158}{6} = 1.5$. Diện tích giữa chúng là $\Phi(1.5) - \Phi(-1) = 0.9332 - 0.1587 = 0.7745$ (@fig:zsc-percents). Khoảng 77% số phụ nữ cao từ 152 đến 167 cm.

(c) Điểm z của 170 là 2. Diện tích bên phải là $1 - \Phi(2) = 1 - 0.9772 = 0.0228$, khoảng 2.3%.
:::

::: figure fig:zsc-percents {fig=s22-zsc-percents width=0.9}
Chiều cao của @ex:zsc-heights. Diện tích được tô giữa 152 và 167 cm là 0.7745. Dưới mỗi chiều cao là điểm z của nó.
:::

Bảng của @sec:nor-areas cho $\Phi$ theo các bước 0.1. Với một điểm z nằm giữa hai bước, hãy đi một phần quãng đường giữa hai giá trị của bảng. Ví dụ, chiều cao 162 cm có điểm z bằng $\frac{4}{6} = 0.667$. Giá trị này nằm ở hai phần ba quãng đường từ 0.6 đến 0.7. Vậy $\Phi(0.667)$ khoảng $0.7257 + \frac23 \cdot (0.7580 - 0.7257) = 0.7472$. Máy tính cho 0.7475. Với hầu hết các câu hỏi, hai chữ số của phần trăm là đủ, và bước gần nhất của bảng là đủ tốt.

::: remark rem:zsc-model (Một mô hình, không phải dữ liệu)
Các câu trả lời của @ex:zsc-heights là các phần trăm của đường cong chuẩn. Chúng chỉ là phần trăm của dãy trong chừng mực dãy đi theo đường cong. Với chiều cao, sự khớp thường tốt ở giữa và kém hơn ở xa ngoài hai đuôi, nơi chỉ có ít người.
:::

::: pitfall pit:zsc-not-normal (Một đường cong không khớp)
Các thời gian chờ của @ex:nor-waits có trung bình 10 phút và độ lệch chuẩn 8.15 phút. Đường cong chuẩn với các số này đặt diện tích $\Phi\left(\frac{0 - 10}{8.15}\right) = 0.11$ dưới 0 phút. Không có thời gian chờ nào âm, nên phần trăm này sai. Trước khi dùng $\Phi$ cho một dãy, hãy hỏi dãy đó có gần chuẩn không. @sec:zsc-checking đưa ra hai phép kiểm tra.
:::

::: example ex:zsc-two-sided (Xa trung bình)
Với chiều cao của @ex:zsc-heights, bao nhiêu phần trăm số phụ nữ có chiều cao khác trung bình hơn 9 cm?

Các chiều cao 149 và 167 cm cách trung bình 9 cm, với các điểm z là $-1.5$ và 1.5. Diện tích giữa chúng là $2\Phi(1.5) - 1 = 0.8664$ theo @prop:nor-rules. Vậy diện tích bên ngoài là $1 - 0.8664 = 0.1336$, khoảng 13%. Theo tính đối xứng của đường cong, mỗi đuôi có một nửa diện tích đó, 6.7%, như ở phần (a) của @ex:zsc-heights.
:::

::: check chk:zsc-percents
Khối lượng trứng của một trang trại theo một đường cong chuẩn có trung bình 60 g và độ lệch chuẩn 5 g (các số giả định). Bao nhiêu phần trăm số trứng nặng (a) dưới 52 g, (b) từ 58 đến 68 g?
:::
