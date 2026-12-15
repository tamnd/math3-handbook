---
title: Đường cong
source: content/N2-multivariable-calculus/03-curves/index.md
source_hash: "c34b7c6e"
translator: agent
reviewed_by: ""
---

Một vệ tinh di chuyển trên quỹ đạo của nó, một cây bút di chuyển trên trang giấy, và một hạt trong một trường di chuyển trong không gian. Tại mỗi thời điểm $t$ điểm chuyển động có một vị trí $\boldsymbol{\gamma}(t)$ trong $\mathbb{R}^2$ hoặc $\mathbb{R}^3$. Ánh xạ $t \mapsto \boldsymbol{\gamma}(t)$ là một đường cong, và đạo hàm của nó là vận tốc của điểm. Từ vận tốc ta có độ dài của quãng đường, và từ sự thay đổi của hướng ta biết quãng đường uốn bao nhiêu. @fig:cur-curve-velocity cho thấy một đường cong cùng vận tốc của nó tại một vài thời điểm.

::: figure fig:cur-curve-velocity {fig=n2-curve-velocity width=0.7}
Đường cong $\boldsymbol{\gamma}(t) = (t^2, t^3 - t)$ với $-1.4 \le t \le 1.4$, cùng vận tốc $\boldsymbol{\gamma}'(t) = (2t, 3t^2 - 1)$ của nó được vẽ thành mũi tên tại năm thời điểm. Đường cong đi qua điểm $(1, 0)$ hai lần, tại $t = -1$ và tại $t = 1$, với hai vận tốc khác nhau.
:::

Chương này nói về các hàm một biến với giá trị trong $\mathbb{R}^n$. Phần lớn công việc được làm theo từng tọa độ với giải tích của N1, và chuẩn của Chương 1 ghép các tọa độ lại với nhau. Ta định nghĩa độ dài của một đường cong là cận trên đúng của độ dài các đường gấp khúc nội tiếp nó. Với một đường cong có đạo hàm liên tục, ta chứng minh rằng độ dài là tích phân của tốc độ. Sau đó ta đo độ uốn của một đường cong bằng độ cong của nó, và mức xoắn của một đường cong trong không gian bằng độ xoắn của nó. Mục cuối cùng khép lại một vòng với N1. Tham số $t$ của điểm $(\cos t, \sin t)$ là độ dài của cung tính từ $(1, 0)$, nên số $\pi$ của N1 là một nửa chu vi của đường tròn đơn vị.

## Mục tiêu

Sau chương này bạn có thể:

- tính vận tốc, tốc độ và tiếp tuyến của một đường cong tham số hóa, và xác định nó có chính quy hay không;
- tính độ dài của một đường cong bằng tích phân của tốc độ, và giải thích vì sao định nghĩa bằng các đường gấp khúc nội tiếp cho tích phân này;
- tham số hóa lại một đường cong chính quy theo độ dài cung;
- tính độ cong của các đường cong phẳng và đường cong trong không gian, đường tròn mật tiếp, hệ khung Frenet và độ xoắn.

## Kiến thức cần có

Từ N1 bạn cần đạo hàm và quy tắc dây chuyền (@def:derivative, @thm:chain-rule), đạo hàm của hàm ngược (@thm:inverse-derivative), tích phân Riemann và các tổng của nó (@def:riemann-integral, @thm:riemann-sums-converge), và định lý cơ bản của giải tích (@thm:ftc-first, @thm:ftc-second). Mục cuối cùng dùng sin, côsin và số $\pi$ của N1 (@def:sin, @def:cos, @def:pi).

Từ A1 bạn cần tích có hướng (@def:cross-product). Từ Chương 1 bạn cần chuẩn và bất đẳng thức Cauchy-Schwarz (@def:euclidean-norm, @eq:rn-cauchy-schwarz), và từ Chương 2 tính liên tục đều của các hàm liên tục trên một khoảng đóng (@thm:uniform-continuity-rn).
