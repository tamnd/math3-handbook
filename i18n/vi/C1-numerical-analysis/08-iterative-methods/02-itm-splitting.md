---
title: Phép tách và sự hội tụ
source: content/C1-numerical-analysis/08-iterative-methods/02-itm-splitting.md
source_hash: "76a6bda2"
translator: agent
reviewed_by: ""
---

Giả sử ta có một phỏng đoán $x$ cho nghiệm của $Ax = b$, và một ma trận $M$ gần với $A$ nhưng dễ nghịch đảo, chẳng hạn đường chéo của $A$. Phần dư $r = b - Ax$ đo xem phỏng đoán còn cách việc giải được hệ bao xa. Sai số $e = x^{*} - x$ là nghiệm của $Ae = r$. Thay vào đó, ta giải $M d = r$ và lấy $x + d$ làm phỏng đoán tiếp theo. Nếu $M = A$, cách này cho đáp án sau một bước. Nếu $M$ chỉ gần với $A$, ta lặp lại.

## Phép tách

::: definition def:itm-splitting (Phép tách)
Một **phép tách** của một ma trận vuông $A$ là một cách viết $A = M - N$ với $M$ khả nghịch. Phép lặp của phép tách là
$$ M x_{k + 1} = N x_k + b , \qquad \text{tức là,} \qquad x_{k + 1} = x_k + M^{-1}(b - A x_k) , $$ {#eq:itm-splitting}
và $G = M^{-1} N = I - M^{-1} A$ là [ma trận lặp]{.idx} của nó.
:::

::: lean def:itm-splitting
:::

Hai dạng trong @eq:itm-splitting trùng nhau vì $N = M - A$. Nếu $Ax^{*} = b$ thì $M x^{*} = N x^{*} + b$, nên nghiệm là một điểm bất động. Trừ hai phương trình cho nhau để được sai số $e_k = x^{*} - x_k$:
$$ e_{k + 1} = G e_k , \qquad e_k = G^{k} e_0 . $$ {#eq:itm-error}
Mỗi bước nhân sai số với cùng một ma trận. Hai đòi hỏi kéo về hai hướng ngược nhau. Một hệ với ma trận $M$ phải giải được với chi phí thấp, nên $M$ nên là ma trận chéo hoặc tam giác. Và $G = I - M^{-1}A$ phải nhỏ, nên $M$ nên gần với $A$.

Ví dụ: lựa chọn đơn giản nhất là $M = \tau^{-1} I$ với một số $\tau > 0$. Khi đó @eq:itm-splitting là [phép lặp Richardson]{.idx}, $x_{k + 1} = x_k + \tau (b - A x_k)$, mà Richardson đã dùng năm 1910 cho các ứng suất trong một con đập [@richardson1911]. Ma trận lặp của nó là $G = I - \tau A$.

Phản ví dụ: $A = M - N$ với $M = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ không phải là một phép tách, dù $N$ là gì, vì $M$ này suy biến, và @eq:itm-splitting không xác định $x_{k + 1}$.

## Khi nào phép lặp hội tụ

::: theorem thm:itm-splitting-converges (Sự hội tụ của một phép tách) {lean="none: Mathlib có công thức Gelfand trong một đại số Banach, nhưng không có dạng của nó cho các trị riêng của một ma trận và cận với rho cộng epsilon"}
Cho $A = M - N$ là một phép tách của một ma trận khả nghịch và $G = M^{-1} N$. Phép lặp @eq:itm-splitting hội tụ đến $x^{*} = A^{-1} b$ với mọi $b$ và mọi điểm xuất phát $x_0$ khi và chỉ khi $\rho(G) < 1$. Khi đó, với mọi $\varepsilon > 0$, có một hằng số $C$ sao cho
$$ \lVert e_k \rVert \le C (\rho(G) + \varepsilon)^{k} \lVert e_0 \rVert \qquad \text{với mọi } k . $$
:::

::: proof
Giả sử $\rho(G) < 1$, và cho $\varepsilon > 0$ với $\rho(G) + \varepsilon < 1$. Theo công thức Gelfand (@thm:man-gelfand), $\lVert G^{k} \rVert^{1/k} \to \rho(G)$, nên $\lVert G^{k} \rVert \le (\rho(G) + \varepsilon)^{k}$ với mọi $k$ lớn hơn một $k_0$ nào đó. Cho $C$ là số lớn nhất trong số 1 và các số $\lVert G^{k} \rVert / (\rho(G) + \varepsilon)^{k}$ với $k \le k_0$. Khi đó @eq:itm-error cho cận trên, và $e_k \to 0$.

Ngược lại, giả sử $\rho(G) \ge 1$. Cho $\lambda$ là một trị riêng với $\lvert \lambda \rvert \ge 1$ và $v = a + \mathrm{i} c$ là một vectơ riêng, với $a, c$ thực. Khi đó $G^{k} v = \lambda^{k} v$ không tiến đến 0. Vì $G^{k} v = G^{k} a + \mathrm{i}\, G^{k} c$ và $G$ thực, $G^{k} a$ hoặc $G^{k} c$ không tiến đến 0. Lấy $x_0 = x^{*} - a$ hoặc $x_0 = x^{*} - c$ để có một điểm xuất phát thực mà với nó $e_k$ không tiến đến 0.
:::

Số $\rho(G)$ là [tốc độ tiệm cận]{.idx} của phép lặp: về lâu dài, mỗi bước nhân sai số với khoảng $\rho(G)$. Mỗi bước thu được khoảng $-\log_{10} \rho(G)$ chữ số thập phân, và $d$ chữ số cần khoảng
$$ k \approx \frac{d \ln 10}{-\ln \rho(G)} $$ {#eq:itm-steps}
bước. Nếu $\rho(G) = 1 - \delta$ với $\delta$ nhỏ thì $-\ln \rho(G) \approx \delta$, và số bước khoảng $2.3 d / \delta$. Khoảng cách $\delta = 1 - \rho(G)$ là đại lượng mà ta đo trong các mục tiếp theo.

::: example ex:itm-richardson (Bước Richardson tốt nhất)
Cho $A$ đối xứng xác định dương với các trị riêng $\lambda_1 \le \dots \le \lambda_n$. Các trị riêng của $G = I - \tau A$ là $1 - \tau\lambda_i$, nên
$$ \rho(G) = \max(\lvert 1 - \tau\lambda_1 \rvert, \lvert 1 - \tau\lambda_n \rvert) . $$
Khi $\tau$ tăng từ 0, số hạng thứ nhất giảm và số hạng thứ hai tăng. Phép lặp hội tụ với $0 < \tau < 2/\lambda_n$, và $\rho$ nhỏ nhất khi $1 - \tau\lambda_1 = \tau\lambda_n - 1$, tức là $\tau = 2/(\lambda_1 + \lambda_n)$. Khi đó
$$ \rho(G) = \frac{\lambda_n - \lambda_1}{\lambda_n + \lambda_1} = \frac{\kappa - 1}{\kappa + 1} , \qquad \kappa = \frac{\lambda_n}{\lambda_1} . $$
Vậy $1 - \rho \approx 2/\kappa$. Với bài toán mẫu khi $m = 64$, trong đó $\kappa \approx 1{,}712$, mười chữ số cần khoảng $2.3 \cdot 10 \cdot 1{,}712 / 2 \approx 20{,}000$ bước.
:::

Với một phép lặp đơn giản, khoảng cách $1 - \rho$ có bậc $1/\kappa$, và với bài toán mẫu, $\kappa \approx 0.4/h^{2}$. Chia đôi $h$ thì nhân số ẩn với 4 và nhân số bước với 4.

::: pitfall pit:itm-transient
Bán kính phổ chỉ mô tả hành vi về lâu dài. Một ma trận với $\rho(G) < 1$ có thể làm sai số tăng trong nhiều bước trước khi nó giảm. Với
$$ G = \begin{pmatrix} 0.5 & 10 \\ 0 & 0.5 \end{pmatrix} , \qquad G^{k} = \begin{pmatrix} 0.5^{k} & 20 k \, 0.5^{k} \\ 0 & 0.5^{k} \end{pmatrix} , $$
ta có $\rho(G) = 0.5$, nhưng $\lVert G \rVert_\infty = 10.5$, và $\lVert G^{k} \rVert_\infty$ vẫn lớn hơn 1 với $k \le 7$. Điểm xuất phát $e_0 = (0, 1)$ cho $e_1 = (10, 0.5)$, một sai số lớn gấp mười lần. Điều này xảy ra khi $G$ xa ma trận chuẩn tắc. Khi $G$ đối xứng, hoặc đồng dạng với một ma trận đối xứng qua một phép đổi cơ sở có điều kiện tốt, $\lVert G^{k} \rVert_2$ gần với $\rho(G)^{k}$ với mọi $k$.
:::

::: check chk:itm-splitting
1. Với phép lặp Richardson, $M$, $N$ và $G$ là gì?
2. Một phép lặp có $\rho(G) = 0.9$. Khoảng bao nhiêu bước thì thu được sáu chữ số?
3. Tìm một ma trận $G$ cỡ $2 \times 2$ với $\rho(G) = 0$ và $G \ne 0$. Phép lặp của nó cần bao nhiêu bước?
:::
