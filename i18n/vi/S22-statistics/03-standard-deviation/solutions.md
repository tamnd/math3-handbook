---
title: Lời giải
source: content/S22-statistics/03-standard-deviation/solutions.md
source_hash: "ad56571d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sdv-rms
1. Các bình phương là 9, 16, 25 và 0, có trung bình 12.5. Căn bậc hai của trung bình bình phương là $\sqrt{12.5} \approx 3.54$. Trung bình của các giá trị tuyệt đối là $\frac{12}{4} = 3$.
2. Mỗi bình phương bằng 49, nên căn bậc hai của trung bình bình phương là 7.
3. Trung bình của các bình phương bằng 0, nên mỗi bình phương bằng 0, và mỗi số của dãy bằng 0.
:::

::: answer chk:sdv-sd
1. Trung bình là $\frac{40}{8} = 5$. Các bình phương độ lệch là 9, 1, 1, 1, 0, 0, 4 và 16, có trung bình $\frac{32}{8} = 4$. Vậy $\sigma = 2$.
2. Trung bình của các bình phương là $\frac{730}{5} = 146$ và trung bình là 12, nên $\sigma^2 = 146 - 144 = 2$ và $\sigma = \sqrt2 \approx 1.41$.
3. Không. Phương sai là trung bình của các bình phương độ lệch, và một trung bình không vượt quá số lớn nhất trong các số của nó. Vậy $\sigma^2$ không vượt quá bình phương độ lệch lớn nhất.
:::

::: answer chk:sdv-change
1. Trung bình là 66, và độ lệch chuẩn vẫn là 8.
2. Một centimét bằng 10 mm, nên độ lệch chuẩn là 42 mm.
3. Trung bình là 5, nên giá trị cần tìm là $\frac{26}{3} + (5 - 4)^2 = \frac{29}{3}$. Tính trực tiếp: $\frac{4 + 0 + 25}{3} = \frac{29}{3}$.
:::

::: answer chk:sdv-chebyshev
1. Hai đầu 30 và 70 nằm cách trung bình 2 độ lệch chuẩn. Nhiều nhất 25% của dãy nằm cách từ 2 độ lệch chuẩn trở lên, nên ít nhất 75% nằm thực sự giữa 30 và 70.
2. Dãy gồm $-3$, 3 và 16 số 0. Trung bình của nó là 0, phương sai là $\frac{18}{18} = 1$, và $\frac{2}{18} = \frac19$ của dãy nằm cách trung bình 3 độ lệch chuẩn.
3. Không. Theo @thm:sdv-chebyshev với $k = 2$, nhiều nhất là 25%.
:::

::: answer chk:sdv-sample
1. Trung bình là 6 và tổng các bình phương độ lệch là 8. Vậy $\sigma = \sqrt{4} = 2$ và $s = \sqrt{8} \approx 2.83$.
2. Trung bình là 15 và tổng các bình phương độ lệch là 18. Vậy $\sigma = \sqrt{4.5} \approx 2.12$ và $s = \sqrt6 \approx 2.45$.
3. Theo @prop:sdv-s-sigma, $s = 5 \sqrt{100/99} \approx 5.03$.
:::

## Bài tập

::: solution exr:sdv-rms-list
Cả hai dãy đều có căn bậc hai của trung bình bình phương bằng 2: $\sqrt{16/4} = 2$. Trung bình của các giá trị tuyệt đối lần lượt là 2 và 1. Dãy thứ nhất có độ lớn trung bình lớn hơn. Dãy thứ hai có một số lớn, và các bình phương cho nó trọng số lớn hơn.
:::

::: solution exr:sdv-small
(a) Trung bình là 5 và $\sigma = 0$. (b) Trung bình là 8, các bình phương độ lệch là 16, 4, 0, 4 và 16, và $\sigma = \sqrt8 \approx 2.83$. (c) Trung bình là 5 và $\sigma = 5$.
:::

::: solution exr:sdv-guess
Khoảng 2 năm. Tuổi trải dài khoảng 5 năm, nên khoảng cách điển hình đến trung bình là vài năm, và 0.2 năm là quá nhỏ. Độ lệch chuẩn không thể vượt quá một nửa khoảng biến thiên, tức 2.5 năm, theo @exr:sdv-range, nên 20 năm là không thể.
:::

::: solution exr:sdv-bonus
(a) Trung bình là 65 và độ lệch chuẩn là 11. (b) Trung bình là 87 và độ lệch chuẩn là $1.5 \cdot 11 = 16.5$. (c) Trung bình là 42 và độ lệch chuẩn là $|-1| \cdot 11 = 11$.
:::

::: solution exr:sdv-cheb-read
Nhiều nhất $\frac19 \approx 11.1$% nằm cách từ 3 độ lệch chuẩn trở lên. Với $k = 1.5$, nhiều nhất $\frac{1}{2.25} \approx 44.4$% nằm cách từ 1.5 độ lệch chuẩn trở lên, nên ít nhất 55.6% nằm trong phạm vi 1.5 độ lệch chuẩn.
:::

::: solution exr:sdv-buttons
Trung bình là 4 và tổng các bình phương độ lệch là 8. Vậy $\sigma = \sqrt{8/3} \approx 1.63$ và $s = \sqrt{8/2} = 2$. Phím cho $s$ cho số lớn hơn.
:::

::: solution exr:sdv-table
Trung bình là $\frac{0 + 8 + 10 + 6}{20} = 1.2$. Trung bình của các bình phương là $\frac{0 + 8 + 20 + 18}{20} = 2.3$. Vậy $\sigma^2 = 2.3 - 1.44 = 0.86$ và $\sigma \approx 0.93$ con.
:::

::: solution exr:sdv-add-mean
Tổng trở thành $270 + 30 = 300$, nên trung bình vẫn là 30. Tổng các bình phương độ lệch vẫn là $9 \cdot 16 = 144$, vì giá trị mới có độ lệch 0. Vậy $\sigma^2 = \frac{144}{10} = 14.4$ và $\sigma \approx 3.79$.
:::

::: solution exr:sdv-cheb-count
(a) Hai đầu nằm cách trung bình 2 độ lệch chuẩn. Nhiều nhất $\frac14 \cdot 200 = 50$ giá trị nằm ngoài.

(b) Khoảng cách 15 bằng 1.5 độ lệch chuẩn. Nhiều nhất $\frac{200}{2.25} \approx 88.9$ giá trị, nên nhiều nhất là 88.
:::

::: solution exr:sdv-q-min
Tính trực tiếp: $\frac{9 + 25 + 100}{3} = \frac{134}{3}$, $\frac{4 + 0 + 25}{3} = \frac{29}{3}$ và $\frac{9 + 1 + 16}{3} = \frac{26}{3}$. Trung bình là 6 và $\sigma^2 = \frac{26}{3}$. Theo @prop:sdv-min, các giá trị là $\frac{26}{3} + 36 = \frac{134}{3}$, $\frac{26}{3} + 1 = \frac{29}{3}$ và $\frac{26}{3} + 0$.
:::

::: solution exr:sdv-sample-est
Trung bình là $\frac{785}{5} = 157$ g. Các độ lệch là $-5$, 3, $-10$, 14 và $-2$, và các bình phương của chúng có tổng 334. Vậy $s = \sqrt{334/4} \approx 9.14$ g và $\sigma = \sqrt{334/5} \approx 8.17$ g. Độ lệch chuẩn mẫu $s$ ước lượng độ lệch chuẩn của vụ thu hoạch.
:::

::: solution exr:sdv-ozone-k
Nó nằm trên trung bình $\frac{168 - 42.13}{32.85} \approx 3.83$ độ lệch chuẩn. Theo @thm:sdv-chebyshev, nhiều nhất là phần $\frac{1}{3.83^2} \approx 0.068$ các số đo nằm xa như vậy, tức là nhiều nhất $0.068 \cdot 116 \approx 7.9$, vậy nhiều nhất 7 số đo. Thực tế chỉ có chính số đo 168.
:::

::: hint exr:sdv-two-groups
Dùng @prop:sdv-min cho mỗi lớp, với $c$ là trung bình của cả 20 điểm.
:::

::: solution exr:sdv-two-groups
Trung bình của cả 20 điểm là 65 (@prop:dst-groups). Với mỗi lớp, @prop:sdv-min cho $\frac{1}{10} \sum (x_i - 65)^2 = 25 + 5^2 = 50$. Vậy tổng trên mỗi lớp là 500, tổng trên cả 20 điểm là 1000, và $\sigma^2 = \frac{1000}{20} = 50$. Độ lệch chuẩn là $\sqrt{50} \approx 7.07$, lớn hơn 5, vì hai trung bình khác nhau.
:::

::: hint exr:sdv-range
Dùng @prop:sdv-min với $c$ là trung điểm $\frac{a + b}{2}$.
:::

::: solution exr:sdv-range
Cho $c = \frac{a + b}{2}$. Mỗi giá trị nằm từ $a$ đến $b$, nên $|x_i - c| \leq \frac{b - a}{2}$. Theo @prop:sdv-min, $\sigma^2 \leq \frac1n \sum (x_i - c)^2 \leq \left(\frac{b - a}{2}\right)^2$. Lấy căn bậc hai. Với dãy $a$, $b$, trung bình là $c$ và $\sigma = \frac{b - a}{2}$.
:::

::: hint exr:sdv-sharp
Tổng quát hóa dãy $-2$, 0, 0, 0, 0, 0, 0, 2 của Mục 4.
:::

::: solution exr:sdv-sharp
Cho $n = 2k^2 \geq 2$. Lấy các giá trị $-k$ và $k$, mỗi giá trị một lần, và $n - 2$ số 0. Trung bình là 0, và $\sigma^2 = \frac{k^2 + k^2}{2k^2} = 1$. Các giá trị cách trung bình ít nhất $k\sigma = k$ là $-k$ và $k$. Phần của chúng là $\frac{2}{2k^2} = \frac{1}{k^2}$.
:::

::: hint exr:sdv-largest
Giả sử mọi giá trị nằm cách trung bình ít hơn $\sigma$, và tính trung bình của các bình phương độ lệch.
:::

::: solution exr:sdv-largest
Nếu $\sigma = 0$, mỗi giá trị thỏa mãn $|x_i - \bar{x}| \geq 0 = \sigma$. Cho $\sigma > 0$, và giả sử $(x_i - \bar{x})^2 < \sigma^2$ với mỗi $i$. Khi đó trung bình của các bình phương này nhỏ hơn $\sigma^2$. Nhưng theo định nghĩa, trung bình đó bằng $\sigma^2$, mâu thuẫn.
:::

::: hint exr:sdv-bienayme
Trong chứng minh của @thm:sdv-chebyshev, thay $k\sigma$ bởi $t$.
:::

::: solution exr:sdv-bienayme
(a) Giả sử có $m$ giá trị thỏa mãn $|x_i - \bar{x}| \geq t$. Khi đó $n\sigma^2 = \sum (x_i - \bar{x})^2 \geq m t^2$, nên $\frac{m}{n} \leq \frac{\sigma^2}{t^2}$.

(b) Cận là $\frac{192.3}{900} \approx 0.214$, nên nhiều nhất $0.214 \cdot 299 \approx 63.9$ thời gian chờ, tức là nhiều nhất 63. Một thời gian chờ như vậy không quá 42.3 hoặc ít nhất 102.3 phút. Chỉ có thời gian chờ 108 phút thỏa mãn, nên có 1.

(c) Cận chỉ dùng trung bình và độ lệch chuẩn. Nó cũng phải đúng với một dãy có vài giá trị nằm rất xa. Các thời gian chờ nằm từ 43 đến 108 phút, không có đuôi dài, nên số đếm thật nhỏ hơn nhiều.
:::
