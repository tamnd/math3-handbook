---
title: "Hai tiếng huýt sáo"
source: content/C6-signal-processing/06-time-frequency/01-tfrq-opening.md
source_hash: "93fd55b6"
translator: agent
reviewed_by: ""
---

Cho $f$ là một tín hiệu thực và $r(t) = f(-t)$ là cùng tín hiệu đó chạy ngược. Một phép đổi biến cho
$$ \hat r(\xi) = \int_{\mathbb{R}} f(-t) \, e^{-2\pi i t \xi} \, dt = \hat f(-\xi) = \overline{\hat f(\xi)} , $$ {#eq:tfrq-reversal}
trong đó bước cuối đúng vì $f$ là thực. Vậy $|\hat r| = |\hat f|$. Một tín hiệu thực và tín hiệu đảo ngược của nó có cùng năng lượng tại mỗi tần số, và chỉ các pha khác nhau.

Điều này cũng đúng với một bản ghi $x[0], \dots, x[N-1]$ gồm các số thực. Bản ghi đảo ngược $y[n] = x[N - 1 - n]$ có biến đổi rời rạc $Y[k] = e^{2\pi i k/N} \, \overline{X[k]}$, theo phép đổi biến $n \to N - 1 - n$. Tín hiệu khối $(3, 5, 4, 8, 13, 11, 7, 5)$ và tín hiệu đảo ngược $(5, 7, 11, 13, 8, 4, 5, 3)$ của nó có cùng tám môđun.

Biến đổi không làm mất gì: nó có nghịch đảo. Nhưng nó cất thời điểm của các nốt trong pha của tất cả các giá trị gộp lại, và ta không đọc được chúng ở đó. Để thấy các thời điểm, ta cắt.

::: example ex:tfrq-pieces (Cắt tiếng huýt sáo)
Lấy mẫu tiếng huýt sáo đi lên $\cos\big(2\pi (500 t + 500 t^2)\big)$ của @fig:tfrq-whistles $8000$ lần mỗi giây. Lấy các đoạn gồm $256$ mẫu, tức $32$ ms. Biến đổi của một đoạn có một giá trị cho mỗi bội của $\frac{8000}{256} = 31.25$ Hz. Khi nhân mỗi đoạn với cửa sổ Hann (@def:fftp-window), môđun lớn nhất nằm ở các tần số sau:

| Điểm giữa của đoạn | Tiếng huýt sáo đi lên | Tiếng huýt sáo đi xuống |
| --- | --- | --- |
| $0.266$ s | $781.25$ Hz | $1218.75$ Hz |
| $0.516$ s | $1031.25$ Hz | $968.75$ Hz |
| $0.766$ s | $1281.25$ Hz | $718.75$ Hz |

Pha của tiếng huýt sáo đi lên có đạo hàm $2\pi (500 + 1000 t)$, nên tần số của nó tại thời điểm $0.266$ s là $766$ Hz. Bảng đúng với sai lệch không quá một bước $31.25$ Hz.
:::

Một đoạn nên dài bao nhiêu? Trong một đoạn dài $L$ giây, tần số của tiếng huýt sáo này dịch đi $1000 L$ Hz, nên một đoạn dài trộn lẫn nhiều nốt. Nhưng một đoạn dài $L$ giây không phân biệt được các tần số gần nhau hơn $\frac1L$ Hz nhiều, nên một đoạn ngắn làm nhòe mỗi nốt. Hai hiệu ứng cân bằng khi $1000 L = \frac1L$, tức là $L = 0.0316$ s, hay $253$ mẫu. Mục tiếp theo thay ước lượng này bằng một mệnh đề chính xác.

::: check chk:tfrq-opening
1. Cho $r(t) = f(-t)$ với một tín hiệu phức $f$. $|\hat r| = |\hat f|$ còn đúng không?
2. Một bản ghi gồm hai nửa $u$ và $v$. Các biến đổi của $(u, v)$ và $(v, u)$, đều có độ dài $N$, khác nhau thế nào?
3. Một tiếng huýt sáo tăng $4000$ Hz trong một giây. Độ dài nào của các đoạn làm hai hiệu ứng cân bằng?
:::
