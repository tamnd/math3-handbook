---
title: "Các chữ số của π"
source: content/N16-ergodic-theory/06-continued-fraction-digits/01-gkm-opening.md
source_hash: "52ab21f6"
translator: agent
reviewed_by: ""
---

Lấy $x = \pi - 3 = 0.141593$. Phần nguyên của $\frac1x$ là $7$, và phần còn lại là $\frac1x - 7 = 0.062513$. Làm như vậy với phần còn lại, và cứ thế tiếp tục. Vậy các số $7, 15, 1, 292, \dots$ được đọc ra từ quỹ đạo của một ánh xạ.

::: definition def:gkm-map (Phép biến đổi Gauss)
**Phép biến đổi Gauss của liên phân số** là $G : [0, 1) \to [0, 1)$ với $G(0) = 0$ và
$$ Gx = \frac1x - \Big\lfloor \frac1x \Big\rfloor \qquad (0 < x < 1) . $$ {#eq:gkm-map}
Với $0 < x < 1$, chữ số đầu tiên của $x$ là $a_1(x) = \lfloor 1/x \rfloor$. Chữ số thứ $n$ là $a_n(x) = a_1(G^{n-1}x)$, chừng nào $G^{n-1}x \ne 0$.
:::

Theo @eq:gkm-map ta có $x = \frac{1}{a_1 + Gx}$. Ta thay công thức này vào chính nó nhiều lần và được
$$ x = \cfrac{1}{a_1 + \cfrac{1}{a_2 + \cfrac{1}{\ddots + \cfrac{1}{a_n + G^n x}}}} . $$ {#eq:gkm-expansion}
Đây là liên phân số của $x$, và ta viết $x = [0; a_1, a_2, a_3, \dots]$. Các số $a_n$ còn được gọi là các thương riêng. Ta gọi chúng là các chữ số, vì ánh xạ $G$ dịch chuyển chúng:
$$ G[0; a_1, a_2, a_3, \dots] = [0; a_2, a_3, a_4, \dots] . $$ {#eq:gkm-shift}

::: example ex:gkm-pi (Các chữ số đầu tiên của số pi)
Bắt đầu với $x = \pi - 3$. Quỹ đạo và các chữ số là:

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- |
| $G^{n-1}x$ | 0.141593 | 0.062513 | 0.996594 | 0.003417 | 0.634591 |
| $a_n$ | 7 | 15 | 1 | 292 | 1 |

Ta đếm các chữ số của $\pi$ sau chữ số $3$, nên $a_1 = 7$.
:::

## Những điểm nào có các chữ số?

Nếu $x$ là số vô tỉ, thì $Gx$ cũng là số vô tỉ. Quỹ đạo không bao giờ đến $0$, và $x$ có vô hạn chữ số. Nếu $x = \frac bd$ với các số nguyên $0 < b < d$, thì $Gx = \frac rb$, trong đó $r$ là số dư khi chia $d$ cho $b$. Đây là một bước của thuật toán Euclid. Các mẫu số nhỏ dần, nên một $G^n x$ nào đó bằng $0$ và các chữ số dừng lại.

Gọi $X$ là tập các số vô tỉ trong $(0, 1)$. Tập các số hữu tỉ là đếm được, nên $m(X) = 1$. Ánh xạ $G$ đưa $X$ lên $X$, vì $y \in X$ có các nghịch ảnh $\frac{1}{k + y}$ với $k = 1, 2, \dots$ trong $X$. Mỗi dãy số nguyên dương ứng với đúng một $x \in X$ (@prop:gkm-expansion). Vậy trên $X$ ánh xạ $G$ là phép dịch @eq:gkm-shift trên các dãy chữ số.

## Các câu hỏi

Chữ số đầu tiên là $k$ với các $x$ trong $(\frac{1}{k+1}, \frac1k]$, riêng với $k = 1$ thì bỏ điểm $1$. Vậy với một $x$ ngẫu nhiên, chữ số đầu tiên là $1$ với xác suất $\frac12$. Nhưng tỉ lệ của chữ số $1$ trong @fig:gkm-opening gần $0.415$, chứ không gần $0.5$. Lý do là $G$ không bảo toàn độ dài.

Năm 1812, Gauss nêu phân phối giới hạn của $G^n x$ trong một bức thư gửi Laplace [@shallit1992]. Ba câu hỏi nảy sinh từ đó. Những số nào có các tỉ lệ của luật ấy? Phân phối của $G^n x$ tới giới hạn của nó nhanh đến đâu? Các chữ số lớn đến đâu? Định lý ergodic trả lời câu hỏi thứ nhất bằng “hầu mọi số”.

Không phải số nào cũng tuân theo luật này. Số $e$ là $[2; 1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8, \dots]$, và hai phần ba các chữ số của nó là $1$ [@euler1744].

::: check chk:gkm-opening
1. Tính các chữ số của $\frac{5}{13}$ bằng ánh xạ $G$. Điều gì xảy ra ở cuối?
2. Cho $a_1(x) = 3$. Số $x$ nằm giữa những số nào?
3. Tìm một $x$ với $Gx = x$ và $a_1(x) = 1$.
:::
