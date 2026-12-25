---
title: "Bất đẳng thức Wirtinger"
source: content/N8-fourier-analysis/04-series-at-work/02-fwrk-wirtinger.md
source_hash: "c5bbf9b9"
translator: agent
reviewed_by: ""
---

Một hàm có trung bình $0$ phải đổi dấu, và một hàm đổi dấu không thể lớn trừ khi đạo hàm của nó lớn ở đâu đó. Chuỗi Fourier làm cho điều này trở nên chính xác. Nếu $f$ có các hệ số $\hat f(n)$, thì $f'$ có các hệ số $in \hat f(n)$, và thừa số $n$ có giá trị tuyệt đối ít nhất $1$ với mọi $n \ne 0$.

::: theorem thm:fwrk-wirtinger (Bất đẳng thức Wirtinger) {lean="none: Mathlib has no Wirtinger inequality and no piecewise C1 functions on the circle"}
Cho $f$ liên tục trên $\mathbb{T}$ và thuộc lớp $C^1$ từng khúc, với trung bình $\hat f(0) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\theta) \, d\theta = 0$. Khi đó
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} |f(\theta)|^2 \, d\theta \le \frac{1}{2\pi} \int_{-\pi}^{\pi} |f'(\theta)|^2 \, d\theta , $$ {#eq:fwrk-wirtinger}
tức là $\lVert f \rVert_2 \le \lVert f' \rVert_2$. Dấu bằng xảy ra đúng khi $f(\theta) = a \cos\theta + b \sin\theta$ với các hằng số $a, b \in \mathbb{C}$ nào đó.
:::

::: proof
Đạo hàm $f'$ liên tục từng khúc, nên $f$ và $f'$ thuộc $L^2(\mathbb{T})$. Theo @prop:fser-derivative, $\widehat{f'}(n) = in \hat f(n)$ với mọi $n$. Đẳng thức Parseval (@thm:hilb-parseval, cùng với @thm:hilb-trig-complete) áp dụng được cho cả hai hàm, và $\hat f(0) = 0$, nên
$$ \lVert f' \rVert_2^2 - \lVert f \rVert_2^2 = \sum_{n \ne 0} n^2 |\hat f(n)|^2 - \sum_{n \ne 0} |\hat f(n)|^2 = \sum_{|n| \ge 2} (n^2 - 1) |\hat f(n)|^2 . $$ {#eq:fwrk-wirtinger-gap}
Mọi số hạng ở vế phải đều lớn hơn hoặc bằng $0$, và điều này chứng minh @eq:fwrk-wirtinger. Dấu bằng xảy ra đúng khi mọi số hạng bằng $0$. Vì $n^2 - 1 > 0$ với $|n| \ge 2$, điều này có nghĩa là $\hat f(n) = 0$ với $|n| \ge 2$. Khi đó $f$ và $g = \hat f(1) e^{i\theta} + \hat f(-1) e^{-i\theta}$ là các hàm liên tục có cùng các hệ số, nên $f = g$ theo @thm:fser-uniqueness. Với $a = \hat f(1) + \hat f(-1)$ và $b = i(\hat f(1) - \hat f(-1))$, ta được $g = a \cos\theta + b \sin\theta$. Ngược lại, $f = a \cos\theta + b \sin\theta$ có $\hat f(n) = 0$ với $|n| \ne 1$, và tổng @eq:fwrk-wirtinger-gap bằng $0$.
:::

Bất đẳng thức @eq:fwrk-wirtinger được gọi là **bất đẳng thức Wirtinger**. Điều kiện về trung bình loại trừ các hằng số, vốn có $f' = 0$. Chứng minh chỉ dùng quy tắc $\widehat{f'}(n) = in \hat f(n)$, nên nó áp dụng được cho mọi $f$ có đạo hàm trong $L^2$, tức không gian Sobolev cấp $1$ của Chương 3.

Để lấy ví dụ, xét sóng tam giác của Chương 1 trừ đi trung bình của nó, $f(\theta) = |\theta| - \frac{\pi}{2}$ trên $[-\pi, \pi]$. Hàm này liên tục và thuộc lớp $C^1$ từng khúc, với $f' = -1$ trên $(-\pi, 0)$ và $f' = 1$ trên $(0, \pi)$. Vậy $\lVert f' \rVert_2 = 1$, và
$$ \lVert f \rVert_2^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} \Big( |\theta| - \frac{\pi}{2} \Big)^2 d\theta = \frac{\pi^2}{12} , $$
nên $\lVert f \rVert_2 = \pi/\sqrt{12} = 0.90690$. Các hệ số là $\hat f(n) = -\frac{2}{\pi n^2}$ với $n$ lẻ và $0$ trong các trường hợp còn lại. Hai sóng với $n = \pm 1$ mang phần $8/\pi^2 = 0.81057$ của $\lVert f' \rVert_2^2$, và đó là lý do hai chuẩn gần nhau. @fig:fwrk-wirtinger vẽ $f$ và $f'$.

::: figure fig:fwrk-wirtinger {fig=n8-fwrk-wirtinger width=0.95}
Hàm $f(\theta) = |\theta| - \frac{\pi}{2}$ trên $[-\pi, \pi]$, có trung bình $0$ (nét liền), và đạo hàm $f' = \pm 1$ của nó (nét đứt). Các đường nằm ngang đánh dấu các chuẩn $\lVert f \rVert_2 = 0.90690$ và $\lVert f' \rVert_2 = 1$. Đường nét chấm là $-\frac{4}{\pi} \cos\theta$, phần của $f$ ứng với $n = \pm 1$, mà với nó dấu bằng xảy ra.
:::

## Chu kỳ khác và một khoảng

Cho $f$ có chu kỳ $\ell > 0$ và trung bình $0$ trên một chu kỳ, đồng thời liên tục và thuộc lớp $C^1$ từng khúc. Hàm $g(\theta) = f(\ell\theta/2\pi)$ có chu kỳ $2\pi$ và $g'(\theta) = \frac{\ell}{2\pi} f'(\ell\theta/2\pi)$. Áp dụng @thm:fwrk-wirtinger cho $g$, sau phép đổi biến $x = \ell\theta/2\pi$, ta được
$$ \int_0^\ell |f(x)|^2 \, dx \le \Big( \frac{\ell}{2\pi} \Big)^2 \int_0^\ell |f'(x)|^2 \, dx . $$ {#eq:fwrk-wirtinger-period}
Một hàm trên một khoảng không nhất thiết tuần hoàn, nhưng giá trị bằng không ở hai đầu mút cũng có tác dụng như trung bình bằng không.

::: proposition prop:fwrk-wirtinger-interval (Bất đẳng thức Wirtinger với hai đầu mút bằng không) {lean="none: Mathlib has no Wirtinger inequality and no piecewise C1 functions"}
Cho $g$ liên tục trên $[0, \pi]$ và thuộc lớp $C^1$ từng khúc, với $g(0) = g(\pi) = 0$. Khi đó
$$ \int_0^\pi |g(x)|^2 \, dx \le \int_0^\pi |g'(x)|^2 \, dx , $$
với dấu bằng đúng khi $g(x) = c \sin x$ với một hằng số $c$. Trên $[0, \ell]$, hằng số là $(\ell/\pi)^2$.
:::

::: proof
Thác triển $g$ thành một hàm lẻ trên $[-\pi, \pi]$ bằng $f(-x) = -g(x)$, rồi thác triển tuần hoàn với chu kỳ $2\pi$. Vì $g(0) = 0$, hai nửa khớp nhau tại $0$, và vì $g(\pi) = 0$, các giá trị tại $\pm\pi$ khớp nhau. Vậy $f$ liên tục trên $\mathbb{T}$ và thuộc lớp $C^1$ từng khúc. Nó là hàm lẻ, nên trung bình của nó bằng $0$. Các tích phân của $|f|^2$ và $|f'|^2$ trên $[-\pi, \pi]$ gấp đôi các tích phân của $|g|^2$ và $|g'|^2$ trên $[0, \pi]$, và @thm:fwrk-wirtinger cho bất đẳng thức. Trong trường hợp dấu bằng, $f = a \cos x + b \sin x$, và $f(0) = 0$ buộc $a = 0$. Với $[0, \ell]$, áp dụng kết quả cho $g(\ell x/\pi)$.
:::

Các hằng số $(\ell/2\pi)^2$ và $(\ell/\pi)^2$ khác nhau một thừa số $4$, vì thác triển lẻ làm độ dài của khoảng tăng gấp đôi.

## Trị riêng đầu tiên

Bất đẳng thức Wirtinger là một phát biểu về các [[eigenvalue|trị riêng]] của $-\frac{d^2}{d\theta^2}$. Trên các hàm có chu kỳ $2\pi$, các sóng là hàm riêng, $-e_n'' = n^2 e_n$, nên các trị riêng là $0, 1, 4, 9, \dots$. Với $f$ thuộc lớp $C^2$, tích phân từng phần trên một chu kỳ cho $\lVert f' \rVert_2^2 = \langle f, -f'' \rangle$. Khi đó bất đẳng thức nói rằng thương $\langle f, -f'' \rangle / \lVert f \rVert_2^2$ ít nhất bằng trị riêng nhỏ nhất còn lại, tức $1$. Đây là dạng cho hàm của định lý Rayleigh (@thm:rayleigh), và chứng minh cũng giống vậy: theo @eq:fwrk-wirtinger-gap, thương là một trung bình của các số $n^2$, $n \ne 0$, với các trọng $|\hat f(n)|^2$.

Trên $[0, \pi]$ với hai đầu mút bằng không, các hàm riêng là $\sin nx$, $n \ge 1$, với các trị riêng $n^2$, và trị riêng nhỏ nhất lại là $1$. Trên $[0, \ell]$, trị riêng nhỏ nhất là $(\pi/\ell)^2$, nghịch đảo của hằng số của @prop:fwrk-wirtinger-interval.

::: check chk:fwrk-wirtinger
1. Kiểm tra @eq:fwrk-wirtinger với $f(\theta) = \sin 2\theta$. Tỉ số $\lVert f \rVert_2 / \lVert f' \rVert_2$ bằng bao nhiêu?
2. Vì sao $f(\theta) = 1 + \cos\theta$ không mâu thuẫn với @thm:fwrk-wirtinger?
3. @eq:fwrk-wirtinger-period cho hằng số nào với các hàm có chu kỳ $1$?
:::
