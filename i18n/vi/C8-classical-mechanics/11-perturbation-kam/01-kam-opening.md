---
title: "Gần một hệ khả tích"
source: content/C8-classical-mechanics/11-perturbation-kam/01-kam-opening.md
source_hash: "6e44e9bd"
translator: agent
reviewed_by: ""
---

Ít hệ trong tự nhiên là khả tích. Nhưng nhiều hệ ở gần một hệ khả tích. Các hành tinh làm nhiễu nhau một chút, và một chiếc đồng hồ đung đưa trên một giá đỡ rung nhẹ. Chương này hỏi một thay đổi nhỏ làm gì với các xuyến của Chương 10.

## Bài toán

Cho $T^n \times D$ là một tập các biến tác dụng-góc như trong @thm:larn-action-angle, với các góc $\varphi$ và các tác dụng $I \in D \subseteq \mathbb{R}^n$. Ta nghiên cứu hàm Hamilton
$$ H(\varphi, I) = H_0(I) + \varepsilon H_1(\varphi, I) , \qquad 0 < \varepsilon \ll 1 , $$ {#eq:kam-perturbed}
trong đó $H_0$ và $H_1$ trơn. Hàm $H_0$ là phần khả tích, và $\varepsilon H_1$ là nhiễu. Với ánh xạ tần số $\nu(I) = \partial H_0/\partial I$ của @def:larn-frequency-map, các phương trình Hamilton là
$$ \varphi' = \nu(I) + \varepsilon\frac{\partial H_1}{\partial I} , \qquad I' = -\varepsilon\frac{\partial H_1}{\partial\varphi} . $$ {#eq:kam-equations}
Với $\varepsilon = 0$ các tác dụng là hằng số, và mỗi xuyến $I = \text{const}$ là bất biến. Với $\varepsilon > 0$ các tác dụng di chuyển, nhưng chậm. Nếu $\lvert\partial H_1/\partial\varphi\rvert \le C$, thì
$$ \lvert I(t) - I(0)\rvert \le C\varepsilon t . $$ {#eq:kam-trivial}
Chặn này nói rằng không có gì xảy ra trong những thời gian ngắn so với $1/\varepsilon$. Tại thời điểm $1/\varepsilon$ nó cho phép một thay đổi cỡ $1$. Vậy có hai câu hỏi.

1. Các tác dụng làm gì cho đến thời điểm $1/\varepsilon$? Các trung bình trả lời câu này, trong @sec:kam-averaging và @sec:kam-adiabatic.
2. Chúng làm gì với mọi thời gian? Định lý KAM trả lời câu này cho phần lớn các xuyến, trong @sec:kam-theorem.

## Hai mô hình

::: example ex:kam-planets (Các hành tinh)
Cho hai hành tinh có khối lượng $\varepsilon m_1$ và $\varepsilon m_2$ chuyển động quanh một mặt trời có khối lượng $1$. Nếu các hành tinh không tác dụng lên nhau, mỗi hành tinh sẽ chuyển động trên một elip Kepler. Điều này cho $H_0$, trong các biến Delaunay của @prop:hjac-delaunay. Lực giữa các hành tinh nhỏ hơn lực của mặt trời theo thừa số $\varepsilon$. Với Sao Mộc thừa số này khoảng $1/1000$. Mô hình có một khó khăn: theo @prop:hjac-delaunay năng lượng của một elip Kepler phụ thuộc vào $\Lambda$, nhưng không phụ thuộc vào hai tác dụng kia. Vậy $H_0$ suy biến.
:::

::: example ex:kam-extended (Một lực có chu kỳ)
Cho $H(q, p, t)$ có chu kỳ $2\pi$ theo $t$. Ta thêm một góc $s$ và một động lượng $P$, và đặt
$$ \hat H(q, s, p, P) = H(q, p, s) + P . $$ {#eq:kam-extended}
Các phương trình Hamilton cho $s' = 1$, và với $s(0) = 0$ các phương trình của $q$ và $p$ là các phương trình cũ. Vậy một bậc tự do với một lực tuần hoàn là một hệ có hai bậc tự do không phụ thuộc vào thời gian. Lực làm rung con lắc trong Mục 11.2, và nó kích rôto trong Mục 11.6.
:::

## Vì sao các chuỗi lũy thừa thất bại

Ý tưởng đầu tiên là viết nghiệm thành một chuỗi lũy thừa theo $\varepsilon$. Ví dụ sau cho thấy rằng điều này có thể vừa đúng vừa vô dụng.

::: example ex:kam-secular (Một số hạng trường kỳ)
Dao động tử $x'' + (1 + \varepsilon)^2x = 0$ với $x(0) = 1$ và $x'(0) = 0$ có nghiệm
$$ x(t) = \cos\bigl( (1 + \varepsilon)t \bigr) = \cos t - \varepsilon t\sin t - \tfrac12\varepsilon^2t^2\cos t + \cdots $$ {#eq:kam-secular}
Chuỗi hội tụ với mọi $t$ và $\varepsilon$. Nhưng nghiệm bị chặn, còn mỗi tổng hữu hạn sau tổng đầu tiên thì không. Tại $t = \pi/\varepsilon$ hai số hạng đầu có thể có cỡ $\pi$. Thừa số $t$ đến từ một sai số nhỏ của tần số.
:::

Một số hạng tăng theo $t$ như vậy được gọi là số hạng trường kỳ. Cách chữa là sửa tần số cùng lúc với nghiệm, và ta làm điều này trong @sec:kam-small-divisors. Với hai tần số trở lên xuất hiện một khó khăn thứ hai. Khi đó chuỗi có các mẫu số $\langle z, \nu\rangle$ với $z \in \mathbb{Z}^n$. Chúng bằng $0$ tại một [[resonant-torus|xuyến cộng hưởng]], và với một $H_0$ không suy biến các xuyến cộng hưởng trù mật theo @prop:larn-resonant-dense. Vậy trên mỗi tập mở các tác dụng có vài số hạng vô hạn, trừ khi tử số của chúng triệt tiêu.

::: check chk:kam-opening
1. Giải @eq:kam-equations với $H_0 = \nu I$, $H_1 = \cos\varphi$ và $n = 1$. @eq:kam-trivial có phải là một chặn tốt với $t$ lớn không?
2. Giải chúng với $H_0 = I_1$, $H_1 = \cos\varphi_2$ và $n = 2$. Bây giờ @eq:kam-trivial nói gì?
3. Bao nhiêu số hạng của @eq:kam-secular là đủ để có sai số dưới $10^{-3}$ tại $t = 1/\varepsilon$?
:::
