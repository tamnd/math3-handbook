---
title: "Tiền lãi nhiều lần trong một năm"
source: content/S18-exponentials-and-logarithms/05-compound-interest/02-cmpd-periods.md
source_hash: "dcc15271"
translator: agent
reviewed_by: ""
---

Ngân hàng B ở đầu chương cộng tiền lãi mỗi tháng. Nhiều ngân hàng làm như vậy, và có ngân hàng cộng tiền lãi mỗi quý hay thậm chí mỗi ngày. Lãi suất vẫn được cho theo năm, nhưng ngân hàng chia nó thành những phần bằng nhau. Trong mục này ta tìm số tiền với số phần bất kỳ, và ta chứng minh rằng nhiều phần hơn luôn trả nhiều hơn.

## Kỳ ghép lãi

::: definition def:cmpd-period (Kỳ ghép lãi)
Một ngân hàng cộng tiền lãi vào một tài khoản $n$ lần một năm, cách đều nhau. Mỗi khoảng thời gian như vậy là một **kỳ ghép lãi**. Với lãi suất năm $r$, lãi suất của một kỳ là $\frac{r}{n}$.
:::

Vậy một lãi suất 12 % một năm, cộng hằng tháng, có $n = 12$ và trả $\frac{0.12}{12} = 0.01$, tức 1 %, mỗi tháng. Cộng hằng quý, nó có $n = 4$ và trả 3 % mỗi quý. Lãi suất năm $r$ của một lời mời kiểu này là lãi suất danh nghĩa của nó: lãi suất mà ngân hàng công bố.

::: proposition prop:cmpd-periods (Tiền lãi $n$ lần một năm)
Một khoản tiền gốc $P$ được hưởng lãi suất năm $r$, cộng $n$ lần một năm. Sau $t$ năm, với $nt$ là một số tự nhiên, số tiền là
$$ A = P\left(1 + \frac{r}{n}\right)^{nt}. $$
:::

::: proof
Mỗi kỳ nhân số tiền với $1 + \frac{r}{n}$, nên số tiền tăng theo hệ số này, mỗi kỳ một bước. Trong $t$ năm có $nt$ kỳ, và @prop:dbl-formula cho số tiền $P\left(1 + \frac{r}{n}\right)^{nt}$.
:::

::: example ex:cmpd-quarterly
Kim gửi tiết kiệm 5000 trong 3 năm với lãi suất 4 % một năm, cộng hằng quý. Cuối cùng cô có bao nhiêu?

Ở đây $n = 4$, nên mỗi quý trả $\frac{0.04}{4} = 0.01$. Trong 3 năm có 12 quý. Số tiền là $5000 \cdot 1.01^{12} \approx 5634.13$. Với tiền lãi mỗi năm một lần, cô sẽ có $5000 \cdot 1.04^3 = 5624.32$.
:::

@fig:cmpd-steps cho thấy số tiền của 1000 với lãi suất 12 % trong hai năm, với tiền lãi cộng mỗi năm một lần, mỗi quý và mỗi tháng. Giữa hai kỳ, số tiền không đổi, nên mỗi đồ thị là một cầu thang.

::: figure fig:cmpd-steps {fig=s18-cmpd-steps width=0.9}
1000 với lãi suất 12 % một năm trong 2 năm. Cầu thang theo năm có 2 bậc và kết thúc ở 1254,40. Cầu thang theo quý có 8 bậc và kết thúc ở 1266,77. Cầu thang theo tháng có 24 bậc nhỏ và kết thúc ở 1269,73.
:::

::: pitfall pit:cmpd-rate-per-period (Lãi suất của một kỳ)
Ben gửi 1000 với lãi suất 6 % một năm, cộng hằng tháng, và tính được $1000 \cdot 1.06^{12} \approx 2012.20$ sau một năm. Bạn ấy đã dùng lãi suất năm cho mỗi tháng. Lãi suất mỗi tháng là $\frac{0.06}{12} = 0.005$, và số tiền là $1000 \cdot 1.005^{12} \approx 1061.68$. Hãy kiểm tra độ lớn của một đáp số: 6 % của 1000 là 60, nên số tiền sau một năm phải gần 1060.
:::

## Nhiều kỳ hơn trả nhiều hơn

Bảng cho thấy 1000 sau một năm với lãi suất 12 %, với một vài giá trị của $n$. Số tiền tăng theo $n$, nhưng ngày càng chậm.

| $n$ | 1 | 2 | 4 | 12 | 52 | 365 |
|---|---|---|---|---|---|---|
| số tiền | 1120,00 | 1123,60 | 1125,51 | 1126,83 | 1127,34 | 1127,47 |

Vì sao một kỳ ngắn hơn lại trả nhiều hơn? Chia một kỳ có lãi suất $s$ thành hai nửa, mỗi nửa có lãi suất $\frac{s}{2}$. Một kỳ cho hệ số $1 + s$. Hai nửa cho
$$ \left(1 + \frac{s}{2}\right)^2 = 1 + s + \frac{s^2}{4}. $$
Số hạng thêm $\frac{s^2}{4}$ là tiền lãi của nửa thứ hai trên tiền lãi của nửa thứ nhất. @fig:cmpd-split cho thấy nó như hình vuông nhỏ ở góc.

::: figure fig:cmpd-split {fig=s18-cmpd-split width=0.6}
Một hình vuông cạnh $1 + \frac{s}{2}$ cho một kỳ được chia thành hai nửa. Diện tích của nó $\left(1 + \frac{s}{2}\right)^2$ là hệ số của hai nửa. Nó gồm hình vuông 1, hai dải có diện tích $\frac{s}{2}$ và hình vuông nhỏ $\frac{s^2}{4}$, tiền lãi sinh ra từ tiền lãi bên trong kỳ đó.
:::

Bất đẳng thức Bernoulli biến hình vẽ này thành một chứng minh cho mọi cách chia.

::: proposition prop:cmpd-split (Kỳ ngắn hơn trả nhiều hơn)
Cho $r > 0$, và cho $n$ và $k$ là các số tự nhiên với $n \ge 1$ và $k \ge 2$. Khi đó
$$ \left(1 + \frac{r}{kn}\right)^{kn} > \left(1 + \frac{r}{n}\right)^{n}. $$
Vậy nếu mỗi kỳ được chia thành $k$ kỳ bằng nhau, thì số tiền sau một năm tăng lên.
:::

::: proof
Đặt $s = \frac{r}{kn} > 0$. Theo @prop:cmpd-beats-simple với $t = k \ge 2$, $(1 + s)^k > 1 + ks = 1 + \frac{r}{n}$. Cả hai vế đều dương, nên ta có thể nâng chúng lên lũy thừa $n$ mà vẫn giữ thứ tự (@prop:rtx-power-order):
$$ \left(1 + \frac{r}{kn}\right)^{kn} = \left((1 + s)^k\right)^n > \left(1 + \frac{r}{n}\right)^n. $$
:::

Vậy tiền lãi hằng tháng hơn tiền lãi hằng quý ($k = 3$), và tiền lãi hằng quý hơn tiền lãi hằng năm ($k = 4$). Tiền lãi hằng ngày với $n = 365$ hơn tiền lãi hằng năm, nhưng mệnh đề không so sánh nó với tiền lãi hằng tháng, vì 365 không phải là bội của 12. @exr:cmpd-not-multiple cho thấy thứ tự đó vẫn đúng ở đây.

@fig:cmpd-often vẽ số tiền sau một năm theo $n$. Các điểm đi lên, nhưng có vẻ chúng vẫn ở dưới 1128. Chúng có dừng lại ở một mức trần nào đó không, hay chúng tăng mãi nếu ngân hàng cộng tiền lãi mỗi giờ, mỗi giây, hay còn thường xuyên hơn nữa? Ta sẽ trở lại câu hỏi này ở cuối chương.

::: figure fig:cmpd-often {fig=s18-cmpd-often width=0.85}
Số tiền của 1000 sau một năm với lãi suất 12 %, cộng $n$ lần một năm, với $n = 1, 2, 3, \dots, 24$ và với $n = 52$ và $n = 365$. Các điểm đi lên ngày càng chậm. Đường nét đứt ở mức 1127,50.
:::

::: check chk:cmpd-periods
1. Tìm số tiền sau 2 năm của 8000 với lãi suất 6 % một năm, cộng hằng tháng.
2. Một tài khoản trả 5 % một năm, cộng mỗi nửa năm. Lãi suất của một kỳ là bao nhiêu, và trong 4 năm có bao nhiêu kỳ?
3. Số nào lớn hơn, $1.02^{6}$ hay $1.01^{12}$? Hãy trả lời bằng @prop:cmpd-split, rồi kiểm tra bằng máy tính.
4. Dùng số hạng thêm $\frac{s^2}{4}$ để giải thích vì sao phần lợi từ việc chia kỳ là nhỏ khi lãi suất nhỏ.
:::
