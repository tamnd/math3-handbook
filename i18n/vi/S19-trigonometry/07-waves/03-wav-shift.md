---
title: "Đường trung bình và độ lệch pha"
source: content/S19-trigonometry/07-waves/03-wav-shift.md
source_hash: "cf131216"
translator: agent
reviewed_by: ""
---

Làn sóng của vòng quay dao động quanh đường thẳng $h = 12$, chứ không quanh trục. Một làn sóng thủy triều có thể bắt đầu dâng lúc 3 giờ sáng, chứ không lúc nửa đêm. Để mô tả những làn sóng như vậy, ta dời đồ thị của $y = A\sin Bx$ lên hoặc xuống và sang trái hoặc sang phải.

## Hàm sin tổng quát

::: definition def:wav-sinusoid (Hàm sin tổng quát, đường trung bình và độ lệch pha)
Cho $A \ne 0$, $B > 0$, $h$ và $D$ là các số. Một hàm số có dạng
$$ f(x) = A\sin\big(B(x - h)\big) + D $$
là một **hàm sin tổng quát**. Đường thẳng $y = D$ là **đường trung bình** của nó, và số $h$ là một **độ lệch pha** của $f$.
:::

Theo @thm:tr-combined, đồ thị của hàm sin tổng quát là đồ thị của $y = A\sin Bx$ dời sang phải $h$ và lên trên $D$. Khi $h < 0$ thì phép dời là sang trái, và khi $D < 0$ thì phép dời là xuống dưới. Các phép dời không thay đổi hình dạng của làn sóng, nên chúng không thay đổi chu kỳ hay biên độ.

::: theorem thm:wav-sinusoid (Các thành phần của một hàm sin tổng quát)
Cho $f(x) = A\sin\big(B(x - h)\big) + D$ với $A \ne 0$ và $B > 0$. Khi đó:

(a) $f$ là hàm số tuần hoàn với chu kỳ $\frac{2\pi}{B}$;

(b) giá trị lớn nhất của $f$ là $D + |A|$ và giá trị nhỏ nhất là $D - |A|$, nên biên độ bằng $|A|$;

(c) đường trung bình $y = D$ nằm chính giữa giá trị lớn nhất và giá trị nhỏ nhất;

(d) nếu $A > 0$, đồ thị cắt đường trung bình theo hướng đi lên tại $x = h$, và một làn sóng trọn chạy từ $h$ đến $h + \frac{2\pi}{B}$.
:::

::: proof
Đặt $g(x) = A\sin Bx$, để $f(x) = g(x - h) + D$. Với (a), một số $p > 0$ là một chu kỳ của $f$ đúng khi $g(x - h + p) = g(x - h)$ với mọi $x$. Vì $x - h$ chạy khắp các số thực, điều này nói rằng $p$ là một chu kỳ của $g$. Vậy các chu kỳ của $f$ và $g$ là như nhau, và @thm:wav-stretch cho chu kỳ nhỏ nhất.

Với (b), theo @thm:wav-stretch, các giá trị của $g$ lấp đầy $[-|A|, |A|]$. Cộng thêm $D$ dời mọi giá trị lên $D$. Từ đó suy ra phần (c): $\frac{(D + |A|) + (D - |A|)}{2} = D$. Với (d), $f(h) = A\sin 0 + D = D$. Với $h < x < h + \frac{\pi}{B}$, số $B(x - h)$ nằm giữa 0 và $\pi$. Vậy $\sin B(x - h) > 0$, và $f(x) > D$ khi $A > 0$. Đồ thị nằm trên đường trung bình tại $h$ và nằm phía trên nó ở bên phải $h$.
:::

Độ lệch pha không duy nhất. Các số $h$ và $h + \frac{2\pi}{B}$ cho cùng một hàm số, vì $\sin$ có chu kỳ $2\pi$. Thông thường ta chọn độ lệch pha có độ lớn $|h|$ nhỏ nhất.

Một làn sóng côsin cũng là một hàm sin tổng quát. Theo @prop:rad-symmetry (e), $\cos u = \sin\left(u + \frac{\pi}{2}\right)$, nên
$$ A\cos\big(B(x - h)\big) + D = A\sin\left(B\left(x - h + \frac{\pi}{2B}\right)\right) + D . $$
Hàm sin tổng quát này có độ lệch pha $h - \frac{\pi}{2B}$. Trong thực hành, ta viết một làn sóng bằng sin hoặc bằng côsin, tùy theo cách nào cho $h$ đơn giản hơn.

::: example ex:wav-shift (Đọc một hàm sin tổng quát)
Vẽ $y = 3\sin\left(2x - \frac{\pi}{3}\right) + 1$.

Đưa thừa số 2 ra ngoài ngoặc: $2x - \frac{\pi}{3} = 2\left(x - \frac{\pi}{6}\right)$. Vậy $A = 3$, $B = 2$, $h = \frac{\pi}{6}$ và $D = 1$. Chu kỳ là $\pi$, biên độ bằng 3, đường trung bình là $y = 1$, giá trị lớn nhất là 4 và giá trị nhỏ nhất là $-2$. Một làn sóng bắt đầu tại $x = \frac{\pi}{6}$ trên đường trung bình, đi lên. Sau đó một phần tư chu kỳ, tại $x = \frac{\pi}{6} + \frac{\pi}{4} = \frac{5\pi}{12}$, nó đạt 4. @fig:wav-shift vẽ đồ thị.
:::

::: figure fig:wav-shift {fig=s19-wav-shift width=0.6}
Đồ thị của $y = 3\sin\big(2\left(x - \frac{\pi}{6}\right)\big) + 1$, với đường trung bình $y = 1$ vẽ nét đứt và biên độ 3 được đánh dấu. Các chấm cho thấy điểm bắt đầu của hai làn sóng, tại $\frac{\pi}{6}$ và $\frac{7\pi}{6}$.
:::

::: pitfall pit:wav-phase (Đưa thừa số ra ngoài trước)
Đồ thị của $y = \sin\left(2x - \frac{\pi}{3}\right)$ không phải là đồ thị của $y = \sin 2x$ dời sang phải $\frac{\pi}{3}$. Phép dời là $\frac{\pi}{6}$, vì $\sin\left(2x - \frac{\pi}{3}\right) = \sin\big(2\left(x - \frac{\pi}{6}\right)\big)$. Nói chung, $\sin(Bx - c)$ có độ lệch pha $\frac{c}{B}$. Hãy kiểm tra tại một điểm: làn sóng bắt đầu ở chỗ $Bx - c = 0$.
:::

## Công thức từ một đồ thị

Giả sử một làn sóng có hình dạng của sin, và từ đồ thị của nó ta đọc được giá trị lớn nhất $M$, giá trị nhỏ nhất $m$ và chu kỳ $T$. Khi đó ta có một công thức $y = A\sin\big(B(x - h)\big) + D$ với $A > 0$ qua bốn bước.

1. Biên độ là $A = \frac{M - m}{2}$.
2. Đường trung bình là $y = D$ với $D = \frac{M + m}{2}$.
3. Chu kỳ cho $B = \frac{2\pi}{T}$.
4. Để tìm $h$, hãy lấy một điểm mà tại đó đồ thị cắt đường trung bình theo hướng đi lên. Điểm này nằm trước một điểm cao nhất một phần tư chu kỳ.

::: example ex:wav-from-graph (Một làn sóng từ hai điểm)
Một làn sóng có hình dạng của sin có một điểm cao nhất tại $(1, 5)$, và điểm thấp nhất tiếp theo là $(4, -1)$. Tìm một công thức.

Biên độ là $A = \frac{5 - (-1)}{2} = 3$ và đường trung bình là $D = \frac{5 + (-1)}{2} = 2$. Từ một điểm cao nhất đến điểm thấp nhất tiếp theo là nửa chu kỳ, nên $T = 2 \cdot 3 = 6$ và $B = \frac{2\pi}{6} = \frac{\pi}{3}$. Làn sóng cắt đường trung bình theo hướng đi lên trước đỉnh một phần tư chu kỳ, tại $h = 1 - \frac{6}{4} = -\frac12$. Vậy
$$ y = 3\sin\left(\frac{\pi}{3}\left(x + \frac12\right)\right) + 2 . $$
Kiểm tra: tại $x = 1$, biểu thức trong ngoặc bằng $\frac{\pi}{3} \cdot \frac32 = \frac{\pi}{2}$ và $y = 3 + 2 = 5$. Tại $x = 4$, nó bằng $\frac{3\pi}{2}$ và $y = -3 + 2 = -1$. Với côsin, công thức ngắn hơn, $y = 3\cos\left(\frac{\pi}{3}(x - 1)\right) + 2$, vì côsin bắt đầu tại điểm cao nhất của nó.
:::

::: check chk:wav-shift
1. Cho biết biên độ, chu kỳ, đường trung bình và một độ lệch pha của $y = 2\sin\left(3x + \frac{\pi}{2}\right) - 4$.
2. Giá trị lớn nhất và giá trị nhỏ nhất của $y = 5 - 3\cos 2x$ là bao nhiêu?
3. Một làn sóng có một điểm thấp nhất tại $(0, 1)$ và điểm cao nhất tiếp theo tại $(5, 9)$. Viết một công thức bằng côsin.
:::
