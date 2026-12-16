---
title: "Bách phân vị"
source: content/S22-statistics/05-z-scores/04-zsc-percentiles.md
source_hash: "837c2e7e"
translator: agent
reviewed_by: ""
---

Kết quả kiểm tra thường được báo dưới dạng “Lan ở bách phân vị thứ 90”. Câu này cho biết bao nhiêu phần trăm của lớp nằm dưới Lan, chứ không cho biết Lan đạt bao nhiêu phần trăm số điểm. Trong mục này ta định nghĩa bách phân vị cho một dãy và cho một đường cong chuẩn. Với một đường cong chuẩn, ta tìm chúng bằng cách đọc ngược bảng của $\Phi$.

## Bách phân vị của một dãy

::: definition def:zsc-rank (Hạng bách phân vị)
**Hạng bách phân vị** của một giá trị $x$ trong một dãy là phần trăm các giá trị của dãy nhỏ hơn $x$.
:::

::: definition def:zsc-percentile (Bách phân vị của một dãy)
Cho $0 < p < 100$. Một **bách phân vị** thứ $p$ của một dãy là một số $c$ sao cho ít nhất $p\%$ các giá trị $\le c$ và ít nhất $(100 - p)\%$ các giá trị $\ge c$.
:::

::: example ex:zsc-ranks (Các hạng của Lan)
Trong bài kiểm tra toán của @fig:zsc-opening, 16 trong 20 điểm số nhỏ hơn 70. Vậy hạng bách phân vị của Lan ở môn toán là $\frac{16}{20} = 80\%$, gọi tắt là 80. Ở môn tiếng Anh, 18 trong 20 điểm số nhỏ hơn 80, nên hạng bách phân vị là 90. Các hạng phù hợp với các điểm z của @ex:zsc-lan: kết quả tiếng Anh tốt hơn.
:::

::: example ex:zsc-height-percentiles (Bách phân vị của 20 chiều cao)
20 chiều cao giả định của @ex:nor-heights, theo thứ tự, là 156, 160, 162, 164, 165, 166, 167, 168, 169, 170, 170, 171, 172, 173, 174, 176, 178, 180, 184, 185 cm.

Với bách phân vị thứ 90, ít nhất 18 giá trị phải $\le c$ và ít nhất 2 giá trị phải $\ge c$. Mọi số $c$ từ 180 đến 184 đều thỏa mãn, và không số nào khác thỏa mãn. Với bách phân vị thứ 50, ít nhất 10 giá trị phải $\le c$ và ít nhất 10 giá trị phải $\ge c$. Chỉ $c = 170$ thỏa mãn, và 170 là trung vị.

Các tứ phân vị của S13 là $Q_1 = 165.5$ và $Q_3 = 175$. Năm giá trị $\le 165.5$ và mười lăm giá trị $\ge 165.5$, nên $Q_1$ là một bách phân vị thứ 25. Tương tự, $Q_3$ là một bách phân vị thứ 75.
:::

Như ví dụ cho thấy, một dãy ngắn có thể có nhiều bách phân vị thứ $p$. Các sách và các máy tính dùng những quy tắc khác nhau để chọn một trong số đó, nên câu trả lời của chúng có thể hơi khác nhau. Với một dãy dài, các khác biệt là nhỏ.

Khi một dãy gần chuẩn, đường cong chuẩn cũng ước lượng được hạng bách phân vị. Hạng của $x$ khoảng $100\,\Phi(z)$, trong đó $z$ là điểm z của $x$ (@prop:zsc-areas).

::: example ex:zsc-rank-normal (Một hạng từ đường cong)
Trong 20 chiều cao của @ex:zsc-height-percentiles, 15 giá trị nhỏ hơn 176 cm, nên hạng bách phân vị của 176 là 75. Đường cong chuẩn cho một ước lượng. Điểm z là $\frac{176 - 170.5}{7.41} = 0.74$. Bảng cho $\Phi(0.7) = 0.7580$ và $\Phi(0.8) = 0.7881$, nên $\Phi(0.74) \approx 0.7580 + 0.4 \cdot 0.0301 = 0.770$. Ước lượng là 77, gần với hạng thật 75.
:::

::: pitfall pit:zsc-rank-percent (Hạng không phải là điểm số)
Hạng bách phân vị 80 không nói rằng Lan đạt 80% số điểm. Lan được 70 trên 100 điểm ở môn toán, và 80% của lớp được ít điểm hơn. Một phần trăm số điểm và một phần trăm của lớp là hai điều khác nhau.
:::

## Bách phân vị của một đường cong chuẩn

::: definition def:zsc-normal-percentile (Bách phân vị của một đường cong chuẩn)
Cho $0 < p < 100$. **Bách phân vị của đường cong chuẩn** thứ $p$ là số $c$ sao cho diện tích dưới đường cong bên trái $c$ bằng $\frac{p}{100}$.
:::

Để tìm nó, hãy đọc ngược bảng của $\Phi$: tìm diện tích $\frac{p}{100}$ bên trong bảng, và đọc giá trị $z$ bên cạnh nó.

::: example ex:zsc-ninety (Bách phân vị thứ 90 của đường cong chuẩn tắc)
Tìm $z$ với $\Phi(z) = 0.90$. Trong bảng, $\Phi(1.2) = 0.8849$ và $\Phi(1.3) = 0.9032$. Số 0.90 nằm giữa chúng, ở $\frac{0.90 - 0.8849}{0.9032 - 0.8849} = 0.83$ quãng đường. Vậy $z$ khoảng $1.2 + 0.083 = 1.28$ (@fig:zsc-backwards). Máy tính cho 1.2816.
:::

::: figure fig:zsc-backwards {fig=s22-zsc-backwards width=0.9}
Bảng được đọc ngược. Diện tích bên trái $z = 1.28$ là 0.90, nên 1.28 là bách phân vị thứ 90 của đường cong chuẩn tắc.
:::

Viết $z_p$ cho bách phân vị thứ $p$ của đường cong chuẩn tắc, sao cho $\Phi(z_p) = \frac{p}{100}$. Các giá trị ta dùng nhiều nhất ở bảng dưới đây.

| $p$ | 50 | 75 | 80 | 90 | 95 | 97.5 | 99 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $z_p$ | 0 | 0.674 | 0.842 | 1.282 | 1.645 | 1.960 | 2.326 |

::: proposition prop:zsc-normal-percentile (Bách phân vị của một đường cong chuẩn bất kỳ)
Cho $0 < p < 100$, và cho $z_p$ thỏa mãn $\Phi(z_p) = \frac{p}{100}$. Khi đó:

1. $\mu + z_p \sigma$ là bách phân vị thứ $p$ của đường cong chuẩn có trung bình $\mu$ và độ lệch chuẩn $\sigma$, và không số nào khác có diện tích $\frac{p}{100}$ ở bên trái nó;
2. $z_{100 - p} = -z_p$.
:::

::: proof
1. Điểm z của $c = \mu + z_p \sigma$ là $z_p$. Theo @prop:zsc-areas, diện tích bên trái $c$ là $\Phi(z_p) = \frac{p}{100}$. Cho $c' > c$. Diện tích bên trái $c'$ là diện tích bên trái $c$ cộng với diện tích giữa $c$ và $c'$. Đường cong nằm trên trục, vì $e^t > 0$ với mọi $t$. Vậy diện tích giữa $c$ và $c'$ dương, và diện tích bên trái $c'$ lớn hơn $\frac{p}{100}$. Tương tự, mỗi $c' < c$ có diện tích bên trái nhỏ hơn.

2. Theo @prop:nor-rules, $\Phi(-z_p) = 1 - \Phi(z_p) = 1 - \frac{p}{100} = \frac{100 - p}{100}$. Theo phần 1 với $\mu = 0$ và $\sigma = 1$, số duy nhất có diện tích này ở bên trái là $z_{100 - p}$. Vậy $z_{100 - p} = -z_p$.
:::

::: example ex:zsc-tall (Một phần mười cao nhất)
Với chiều cao của @ex:zsc-heights, có trung bình 158 cm và độ lệch chuẩn 6 cm, một phụ nữ thuộc nhóm 10% cao nhất cao bao nhiêu? Bách phân vị thứ 90 là $158 + 1.282 \cdot 6 = 165.7$ cm. Vậy 10% cao nhất cao hơn khoảng 165.7 cm.
:::

## Các tứ phân vị của một đường cong chuẩn

Bách phân vị thứ 25 và thứ 75 của một đường cong chuẩn là các tứ phân vị của nó. Theo bảng và @prop:zsc-normal-percentile, chúng là $\mu - 0.674\sigma$ và $\mu + 0.674\sigma$. Cùng với trung vị $\mu$, chúng cắt diện tích thành bốn phần, mỗi phần 0.25 (@fig:zsc-quartiles).

::: proposition prop:zsc-normal-box (Biểu đồ hộp của một đường cong chuẩn)
Với một đường cong chuẩn có độ lệch chuẩn $\sigma$:

1. khoảng tứ phân vị là $1.349\sigma$, chính xác đến ba chữ số thập phân;
2. các ngưỡng ngoại lai của quy tắc $1.5 \times \text{IQR}$ của S13 nằm tại $\mu \pm 2.698\sigma$, và diện tích bên ngoài chúng là 0.0070.
:::

::: proof
1. Với giá trị chính xác hơn $z_{75} = 0.6745$, IQR là $(\mu + 0.6745\sigma) - (\mu - 0.6745\sigma) = 1.349\sigma$.

2. Ngưỡng trên là $Q_3 + 1.5 \cdot \text{IQR} = \mu + (0.6745 + 1.5 \cdot 1.349)\sigma = \mu + 2.698\sigma$, và tương tự ngưỡng dưới là $\mu - 2.698\sigma$. Theo @prop:nor-rules, diện tích bên ngoài cả hai ngưỡng là $2\big(1 - \Phi(2.698)\big)$. Máy tính cho $\Phi(2.698) = 0.9965$, nên diện tích là 0.0070.
:::

::: figure fig:zsc-quartiles {fig=s22-zsc-quartiles width=0.95}
Các tứ phân vị $\mu \pm 0.674\sigma$ và trung vị $\mu$ cắt diện tích dưới một đường cong chuẩn thành bốn phần, mỗi phần 0.25. Bên dưới là biểu đồ hộp của đường cong, với các vạch nét đứt tại các ngưỡng ngoại lai $\mu \pm 2.698\sigma$.
:::

Vậy quy tắc của S13 đánh dấu khoảng 7 trong 1000 giá trị của một dãy chuẩn lớn là giá trị ngoại lai. Trong một dãy chuẩn gồm 20 giá trị, một giá trị ngoại lai theo quy tắc này là hiếm. Một dãy có nhiều giá trị ngoại lai có lẽ không chuẩn.

::: check chk:zsc-percentiles
Điểm số của một kỳ thi lớn theo một đường cong chuẩn có trung bình 500 và độ lệch chuẩn 100 (các số giả định). (a) Tìm bách phân vị thứ 95 và thứ 5. (b) Tìm các tứ phân vị và khoảng tứ phân vị.
:::
