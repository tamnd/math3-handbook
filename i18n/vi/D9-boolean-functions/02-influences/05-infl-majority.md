---
title: "Hàm đa số có tổng độ ảnh hưởng lớn nhất trong các hàm tăng"
source: content/D9-boolean-functions/02-influences/05-infl-majority.md
source_hash: "7891b238"
translator: agent
reviewed_by: ""
---

Trong @sec:infl-opening, quy tắc đa số cho mỗi người bỏ phiếu nhiều quyền lực hơn quy tắc ủy ban. Trong tất cả các quy tắc tăng, không quy tắc nào làm tốt hơn: hàm đa số có tổng độ ảnh hưởng lớn nhất. Chứng minh so sánh tổng các hệ số ở mức 1 với trung bình của $|x_1 + \dots + x_n|$.

::: theorem thm:infl-majority (Hàm đa số có tổng độ ảnh hưởng lớn nhất) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Cho $n \ge 1$.

1. Mọi hàm $f \colon \{-1, 1\}^n \to [-1, 1]$ có $\sum_{i=1}^n \hat{f}(\{i\}) \le \mathbb{E}|x_1 + \dots + x_n|$. Nếu $n$ lẻ, dấu bằng chỉ xảy ra với $f = \mathrm{Maj}_n$.
2. Cho $n$ lẻ. Mọi hàm Boole tăng $f$ có $\mathbf{I}[f] \le \mathbf{I}[\mathrm{Maj}_n]$, dấu bằng chỉ xảy ra với $f = \mathrm{Maj}_n$, và
$$ \mathbf{I}[\mathrm{Maj}_n] = n \, \frac{\binom{n-1}{(n-1)/2}}{2^{n-1}} . $$ {#eq:infl-majority-total}
3. Với $n$ lẻ, $\sqrt{n/2} \le \mathbf{I}[\mathrm{Maj}_n] \le \sqrt{n}$, và $\mathbf{I}[\mathrm{Maj}_n] / \sqrt{2n/\pi} \to 1$ khi $n \to \infty$.
:::

::: proof
Ta viết $s(x) = x_1 + \dots + x_n$. Với phần 1, $\sum_i \hat{f}(\{i\}) = \sum_i \mathbb{E}[f(x) x_i] = \mathbb{E}[f(x) s(x)]$. Tại mỗi điểm, $f(x) s(x) \le |f(x)| \, |s(x)| \le |s(x)|$. Vậy $\mathbb{E}[f s] \le \mathbb{E}|s|$. Nếu $n$ lẻ thì $s(x)$ là số lẻ và không bao giờ bằng $0$. Dấu bằng giữa hai trung bình đòi hỏi dấu bằng tại mỗi điểm, vì mỗi điểm có trọng số dương. Tại một điểm có $s(x) \ne 0$, đẳng thức $f(x) s(x) = |s(x)|$ buộc $f(x) = \operatorname{sgn} s(x)$. Vậy $f = \mathrm{Maj}_n$. Ngược lại, $\mathrm{Maj}_n(x) s(x) = |s(x)|$ tại mỗi điểm, nên hàm đa số đạt dấu bằng.

Với phần 2, $\mathrm{Maj}_n$ là hàm tăng. Theo @prop:infl-monotone, $\mathbf{I}[f] = \sum_i \hat{f}(\{i\})$ với mỗi hàm Boole tăng $f$, và điều này cũng đúng với $\mathrm{Maj}_n$. Phần 1 cho $\mathbf{I}[f] \le \mathbb{E}|s| = \mathbf{I}[\mathrm{Maj}_n]$, và dấu bằng chỉ xảy ra với $f = \mathrm{Maj}_n$. Theo @prop:wcub-majority với $k = 1$, mỗi hệ số $\widehat{\mathrm{Maj}_n}(\{i\})$ là $\binom{n-1}{m} / 2^{n-1}$, trong đó $m = (n-1)/2$. Tổng của $n$ hệ số cho @eq:infl-majority-total. Ta cũng có thể thấy trực tiếp độ ảnh hưởng: tọa độ $1$ là tọa độ then chốt khi và chỉ khi $n - 1 = 2m$ tọa độ kia có tổng $0$, và điều này có xác suất $\binom{2m}{m} / 4^m$.

Với phần 3, đặt $a_m = \binom{2m}{m} 4^{-m}$, nên $\mathbf{I}[\mathrm{Maj}_n] = (2m + 1) a_m$. Với $n = 1$, giá trị là $1$ và cả hai cận đều đúng. Với $m \ge 1$, @lem:markov-central-binomial cho $\frac{1}{2\sqrt{m}} \le a_m \le \frac{1}{\sqrt{2m + 1}}$. Cận trên cho $\mathbf{I}[\mathrm{Maj}_n] \le \sqrt{2m + 1} = \sqrt{n}$. Cận dưới cho $\mathbf{I}[\mathrm{Maj}_n] \ge \frac{2m + 1}{2 \sqrt{m}}$, và số này ít nhất bằng $\sqrt{(2m+1)/2}$, vì khi so sánh các bình phương ta có $\frac{(2m+1)^2}{4m} \ge \frac{2m+1}{2}$, tức là $2m + 1 \ge 2m$.

Với giới hạn, đặt $r_k = k! / (\sqrt{2 \pi k} \, (k/e)^k)$, khi đó $r_k \to 1$ theo công thức Stirling (@thm:stirling). Ta có

$$ a_m = \frac{(2m)!}{(m!)^2 \, 4^m} = \frac{r_{2m}}{r_m^2} \cdot \frac{\sqrt{4 \pi m} \, (2m/e)^{2m}}{2 \pi m \, (m/e)^{2m} \, 4^m} = \frac{r_{2m}}{r_m^2} \cdot \frac{1}{\sqrt{\pi m}} . $$

Vậy $\sqrt{\pi m} \, a_m \to 1$. Khi đó $\mathbf{I}[\mathrm{Maj}_n] / \sqrt{2n/\pi} = \sqrt{\pi m} \, a_m \cdot \frac{2m + 1}{\sqrt{m} \sqrt{2(2m+1)}}$, và thừa số cuối là $\sqrt{(2m+1)/(2m)} \to 1$.
:::

Với $n$ chẵn, phần 1 vẫn đúng, nhưng $s(x) = 0$ tại một số điểm. Khi đó dấu bằng xảy ra khi và chỉ khi $f$ là dấu của $s$ tại các điểm khác, còn tại các điểm này $f$ có thể nhận giá trị bất kỳ trong $[-1, 1]$.

Bảng dưới đây so sánh @eq:infl-majority-total với $\sqrt{2n/\pi}$. Một chương trình tính các phân số chính xác và các thương.

| $n$ | $\mathbf{I}[\mathrm{Maj}_n]$ | số thập phân | thương khi chia cho $\sqrt{2n/\pi}$ |
| --- | --- | --- | --- |
| $1$ | $1$ | $1$ | $1.2533$ |
| $3$ | $\frac{3}{2}$ | $1.5$ | $1.0854$ |
| $5$ | $\frac{15}{8}$ | $1.875$ | $1.0509$ |
| $7$ | $\frac{35}{16}$ | $2.1875$ | $1.0362$ |
| $9$ | $\frac{315}{128}$ | $2.4609$ | $1.0281$ |
| $11$ | $\frac{693}{256}$ | $2.7070$ | $1.0230$ |
| $21$ | | $3.7001$ | $1.0120$ |
| $101$ | | $8.0385$ | $1.0025$ |
| $1001$ | | $25.2502$ | $1.00025$ |

Thương giảm về $1$ từ phía trên. Sai số vào khoảng $\frac{1}{4n}$ ở các hàng cuối, vì $\frac{1}{4 \cdot 101} \approx 0.0025$.

@fig:infl-total đặt hàm đa số cạnh các hàm khác. Hàm chẵn lẻ của cả $n$ bit có tổng độ ảnh hưởng lớn nhất trong mọi hàm Boole, bằng $n$, vì mỗi tọa độ là tọa độ then chốt tại mỗi điểm. Hàm này không tăng. Một hàm độc tài có tổng $1$, và $\mathrm{AND}_n$ có tổng $n 2^{1-n}$, dần tới $0$. Các hàm bộ lạc trong @sec:infl-tribes có tổng độ ảnh hưởng cỡ $\ln n$.

::: figure fig:infl-total {fig=d9-infl-total width=0.9}
Tổng độ ảnh hưởng theo $n$ của năm hàm. Đó là hàm chẵn lẻ $\chi_{[n]}$ (đường thẳng $\mathbf{I} = n$, chỉ vẽ đến $6$) và hàm đa số với $n$ lẻ, cùng đường cong nét đứt $\sqrt{2n/\pi}$. Các hàm còn lại là các hàm bộ lạc trong @sec:infl-tribes với $n = 4, 15, 40$ (hình vuông), hàm độc tài ($\mathbf{I} = 1$), và $\mathrm{AND}_n$ (các chấm rỗng).
:::

::: check chk:infl-majority

1. Dùng @eq:infl-majority-total để tìm $\mathbf{I}[\mathrm{Maj}_7]$, và so sánh với bảng.
2. Cận ở phần 1 có đạt dấu bằng không với $f = x_1$ và $n = 1$? Với $n = 3$ thì sao?
3. Quy tắc ủy ban trong @sec:infl-opening là hàm tăng. Kiểm tra rằng tổng độ ảnh hưởng $\frac{9}{4}$ của nó nhỏ hơn $\mathbf{I}[\mathrm{Maj}_9]$.
:::
