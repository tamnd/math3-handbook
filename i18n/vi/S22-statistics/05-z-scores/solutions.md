---
title: Lời giải
source: content/S22-statistics/05-z-scores/solutions.md
source_hash: "1897c93e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:zsc-scores
(a) $\frac{58 - 52}{4} = 1.5$ và $\frac{47 - 52}{4} = -1.25$. (b) $52 - 2.5 \times 4 = 42$ kg.
:::

::: answer chk:zsc-change
(a) Phép đổi là $y = 100x$, nên theo @prop:zsc-change trung bình là 250 cm và độ lệch chuẩn là 40 cm. (b) Thừa số 100 dương, nên điểm z vẫn là 1.2.
:::

::: answer chk:zsc-percents
(a) $z = \frac{52 - 60}{5} = -1.6$, và $\Phi(-1.6) = 1 - 0.9452 = 0.0548$, khoảng 5.5%. (b) Các điểm z là $-0.4$ và 1.6. Diện tích là $0.9452 - (1 - 0.6554) = 0.6006$, khoảng 60%.
:::

::: answer chk:zsc-percentiles
(a) Bách phân vị thứ 95 là $500 + 1.645 \times 100 = 664.5$. Theo phần 2 của @prop:zsc-normal-percentile, bách phân vị thứ 5 là $500 - 164.5 = 335.5$. (b) Các tứ phân vị là $500 \pm 0.674 \times 100$, tức là 432.6 và 567.4. Khoảng tứ phân vị là $1.349 \times 100 = 134.9$.
:::

::: answer chk:zsc-checking
(a) $\Phi(z_1) = \frac{0.5}{8} = 0.0625$. Bảng cho $\Phi(1.5) = 0.9332$ và $\Phi(1.6) = 0.9452$, và $1 - 0.0625 = 0.9375$ nằm giữa chúng. Vậy $z_1 \approx -1.53$ và $z_8 \approx 1.53$. (b) Theo quy tắc của S13, $Q_1 = 2$, trung vị là 3 và $Q_3 = 6.5$. Các giá trị chuẩn là $5 - 0.674 \times 4.74 = 1.8$, 5 và $5 + 0.674 \times 4.74 = 8.2$. Trung vị thấp hơn trung bình 2, và hai nửa của hộp có độ dài 1 và 3.5. Dãy có một đuôi dài bên phải và không gần chuẩn.
:::

## Bài tập

::: solution exr:zsc-compute
(a) $\frac{50 - 40}{5} = 2$, $\frac{32.5 - 40}{5} = -1.5$, và 40 có điểm z bằng 0. (b) $40 - 1.2 \times 5 = 34$ và $40 + 2.4 \times 5 = 52$.
:::

::: solution exr:zsc-five
Trung bình là $\frac{40}{5} = 8$. Các độ lệch bình phương là 16, 4, 0, 4, 16, có tổng 40, nên $\sigma = \sqrt{8} \approx 2.83$. Các điểm z khoảng $-1.41$, $-0.71$, 0, 0.71, 1.41. Chúng đi thành từng cặp $\pm z$, nên có tổng bằng 0.
:::

::: solution exr:zsc-iq-style
(a) $z = -1$: $\Phi(-1) = 1 - 0.8413 = 0.1587$, khoảng 15.9%. (b) $z = 2$: $1 - 0.9772 = 0.0228$, khoảng 2.3%. (c) $z = \pm 1$: $2 \times 0.8413 - 1 = 0.6826$, khoảng 68.3%.
:::

::: solution exr:zsc-rank
Hạng là $\frac{18}{25} = 72\%$, nên Minh ở bách phân vị thứ 72. Điều này không nói gì về số điểm của Minh. Nó nói rằng 72% của lớp có ít điểm hơn.
:::

::: solution exr:zsc-backwards
(a) $\Phi(0.8) = 0.7881$ và $\Phi(0.9) = 0.8159$. Giá trị 0.80 nằm ở $\frac{0.0119}{0.0278} = 0.43$ quãng đường, nên $z \approx 0.84$. (b) 0.95 nằm giữa $\Phi(1.6) = 0.9452$ và $\Phi(1.7) = 0.9554$, ở $\frac{0.0048}{0.0102} = 0.47$ quãng đường, nên $z \approx 1.65$. Giá trị bổ sung của @sec:nor-areas cho 1.645. (c) Theo phần 2 của @prop:zsc-normal-percentile, $z_{10} = -z_{90} \approx -1.28$.
:::

::: solution exr:zsc-inches
(a) Phép đổi là $y = \frac{x}{2.54}$, nên trung bình là $\frac{165}{2.54} = 64.96$ inch và độ lệch chuẩn là $\frac{8}{2.54} = 3.15$ inch. (b) Tính bằng xentimét, $\frac{181 - 165}{8} = 2$. Tính bằng inch, $\frac{71.26 - 64.96}{3.15} = 2$. Thừa số dương, nên @prop:zsc-change cho cùng một điểm z.
:::

::: solution exr:zsc-saved
(a) Phép đổi là $y = -x + 30$. Trung bình là $-20 + 30 = 10$ phút và độ lệch chuẩn là $|-1| \times 4 = 4$ phút. (b) Thời gian cần dùng có điểm z bằng $\frac{26 - 20}{4} = 1.5$. Thời gian tiết kiệm được là 4 phút, với điểm z bằng $\frac{4 - 10}{4} = -1.5$.
:::

::: solution exr:zsc-sprint
Lượt chạy có $z = \frac{12.1 - 12.9}{0.4} = -2$, nhanh hơn trung bình hai độ lệch chuẩn. Lượt nhảy có $z = \frac{5.9 - 5.2}{0.35} = 2$, xa hơn trung bình hai độ lệch chuẩn. So với những người khác, hai kết quả tốt như nhau.
:::

::: solution exr:zsc-eggs
(a) $z = \frac{63 - 60}{5} = 0.6$, và $1 - \Phi(0.6) = 1 - 0.7257 = 0.2743$, khoảng 27%. (b) $60 + 2.326 \times 5 = 71.6$ g.
:::

::: solution exr:zsc-cutoff
Ngưỡng là bách phân vị thứ 95, $500 + 1.645 \times 100 = 664.5$. Với điểm số nguyên, một ứng viên cần từ 665 điểm trở lên.
:::

::: solution exr:zsc-squares
Các điểm z có trung bình 0, nên độ lệch chuẩn của chúng là căn bậc hai của $\frac{1}{n} \sum z_i^2$. Theo @prop:zsc-mean-sd, độ lệch chuẩn này bằng 1. Vậy $\frac{1}{n} \sum z_i^2 = 1$ và $\sum z_i^2 = n$.
:::

::: solution exr:zsc-list-percentiles
(a) Ta cần ít nhất 9 giá trị $\le c$ và ít nhất 3 giá trị $\ge c$. Giá trị thứ chín là 35 và giá trị thứ mười là 37. Vậy mọi $c$ từ 35 đến 37 đều là một bách phân vị thứ 75, và 36 là một trong số đó. (b) Bảy giá trị nhỏ hơn 33, nên hạng là $\frac{7}{12} \approx 58\%$.
:::

::: solution exr:zsc-rank-check
(a) 18 điểm số nhỏ hơn 75, nên hạng của nó là 90. Chỉ có 41 nhỏ hơn 50, nên hạng của nó là 5. (b) Các điểm z là 1.5 và $-1$. Các ước lượng là $100\,\Phi(1.5) = 93.3$ và $100\,\Phi(-1) = 15.9$. (c) Ước lượng cho 50 kém hơn. Các điểm số 50, 50 và 51 nằm sát nhau, nên hạng nhảy từ 5 tại 50 lên 20 tại 52. Trong một dãy 20 giá trị, mỗi giá trị làm thay đổi hạng 5 đơn vị, và các giá trị bằng nhau làm cho hạng nhảy vọt.
:::

::: solution exr:zsc-quartile-test
Các giá trị chuẩn là $50 - 0.674 \times 12 = 41.9$, 50 và $50 + 0.674 \times 12 = 58.1$. Dãy có 42, 50 và 58. Các cặp khớp nhau đến 0.1, và hộp đối xứng qua trung vị. Theo phép kiểm tra này, dãy gần chuẩn.
:::

::: solution exr:zsc-iqr
Với một dãy chuẩn, IQR bằng $1.349\sigma$ theo @prop:zsc-normal-box. Vậy $\sigma \approx \frac{27}{1.349} \approx 20$.
:::

::: solution exr:zsc-plot-points
Các diện tích là $\frac{0.5}{10} = 0.05$, $\frac{4.5}{10} = 0.45$ và $\frac{9.5}{10} = 0.95$. Vậy $z_{10} = 1.645$ và $z_1 = -1.645$. Với $z_5$, diện tích 0.55 nằm giữa $\Phi(0.1) = 0.5398$ và $\Phi(0.2) = 0.5793$, tại khoảng 0.13. Vậy $z_5 \approx -0.13$.
:::

::: hint exr:zsc-samuelson
Cố định $i$. Theo @prop:zsc-mean-sd và @exr:zsc-squares, $n - 1$ điểm z còn lại có tổng $-z_i$ và tổng các bình phương $n - z_i^2$. Với $m$ số $a_j$ bất kỳ có trung bình $\bar{a}$, bất đẳng thức $\sum (a_j - \bar{a})^2 \ge 0$ cho $\left(\sum a_j\right)^2 \le m \sum a_j^2$. Hãy dùng nó với $m = n - 1$.
:::

::: hint exr:zsc-far-out
Các ngưỡng ngoài là $Q_3 + 3 \cdot \text{IQR}$ và $Q_1 - 3 \cdot \text{IQR}$. Làm theo chứng minh của @prop:zsc-normal-box. Bạn sẽ được $\mu \pm 4.72\sigma$, với khoảng 2 giá trị trong một triệu nằm bên ngoài.
:::

::: hint exr:zsc-uniform-plot
Các giá trị tăng 1 ở mỗi bước. Hãy so sánh các bước giữa các $z_i$ liền nhau ở giữa và ở hai đầu. Các $z_i$ gần nhau ở giữa và cách xa nhau ở hai đầu. Điều này tác động thế nào lên hệ số góc của biểu đồ?
:::

::: hint exr:zsc-probable-error
(a) Dùng phần 4 của @prop:nor-rules, với $\Phi(0.6745) = 0.75$. (b) Các bát phân vị là các bách phân vị thứ 12.5, 25, 50, 75 và 87.5. Máy tính cho $z_{87.5} = 1.150$. (c) So sánh $2 \times 0.6745$ với $2 \times 1.150$.
:::
