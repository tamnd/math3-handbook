---
title: Định lý cơ bản của lý thuyết đường cong
source: content/G3-curves-and-surfaces/01-space-curves/05-scv-fundamental.md
source_hash: "947e4119"
translator: agent
reviewed_by: ""
---

Trong một nhận xét, cuốn N2 đã phát biểu rằng độ cong và độ xoắn xác định một đường cong (@rem:cur-fundamental-theorem). Bây giờ ta chứng minh điều đó. Chứng minh đảo ngược các phương trình Frenet. Thay vì đọc $\kappa$ và $\tau$ từ một hệ khung cho trước, ta giải các phương trình để tìm hệ khung khi $\kappa$ và $\tau$ đã cho, rồi lấy tích phân vectơ tiếp tuyến để được đường cong. Có hai điểm cần cẩn thận. Nghiệm của các phương trình phải là một hệ khung trực chuẩn, và đường cong dựng từ nó phải có độ cong và độ xoắn đã cho.

## Hệ khung vẫn trực chuẩn

Viết hệ khung dưới dạng ma trận $F$ có các hàng là $\mathbf{T}$, $\mathbf{N}$ và $\mathbf{B}$. Các phương trình Frenet @eq:cur-frenet nói rằng $F' = KF$ với
$$ K = \begin{pmatrix} 0 & \kappa & 0 \\ -\kappa & 0 & \tau \\ 0 & -\tau & 0 \end{pmatrix} , \qquad K^{\mathsf T} = -K . $$ {#eq:scv-frenet-matrix}
Một hệ khung là trực chuẩn đúng khi $F$ là một ma trận trực giao, tức là $FF^{\mathsf T} = I$. Một $K$ phản đối xứng giữ nguyên tính chất này.

::: lemma lem:scv-skew-orthonormal (Hệ phản đối xứng giữ các hệ khung trực chuẩn)
Cho $K : [a, b] \to \mathbb{R}^{3 \times 3}$ liên tục với $K(s)^{\mathsf T} = -K(s)$ với mọi $s$, và cho $F$ là nghiệm của $F' = KF$ với $F(s_0)$ trực giao. Khi đó $F(s)$ trực giao và $\det F(s) = \det F(s_0)$ với mọi $s \in [a, b]$.
:::

::: proof
Đặt $P = FF^{\mathsf T}$. Theo quy tắc đạo hàm của tích và $K^{\mathsf T} = -K$,
$$ P' = F'F^{\mathsf T} + F(F')^{\mathsf T} = KFF^{\mathsf T} + FF^{\mathsf T}K^{\mathsf T} = KP - PK . $$
Đây là một hệ tuyến tính cho chín phần tử của $P$, với các hệ số liên tục, và $P(s_0) = I$. Hàm hằng $I$ là nghiệm của cùng hệ đó, vì $KI - IK = 0$. Theo phần duy nhất của @thm:scv-linear-ode, $P(s) = I$ với mọi $s$. Vậy $F(s)$ trực giao, và $\det F(s) = \pm 1$. Một hàm liên tục nhận giá trị trong $\{1, -1\}$ trên một khoảng thì là hằng, theo định lý giá trị trung gian.
:::

## Định lý

::: theorem thm:scv-fundamental (Định lý cơ bản của lý thuyết địa phương của đường cong)
Cho $I$ là một khoảng, $\kappa : I \to \mathbb{R}$ thuộc lớp $C^1$ với $\kappa > 0$, và $\tau : I \to \mathbb{R}$ liên tục.

1. Có một đường cong tốc độ đơn vị $\boldsymbol{\beta} : I \to \mathbb{R}^3$ thuộc lớp $C^3$ với độ cong $\kappa$ và độ xoắn $\tau$.
2. Với $s_0 \in I$, một điểm $\mathbf{p}_0$ và một cơ sở trực chuẩn $\mathbf{T}_0, \mathbf{N}_0, \mathbf{B}_0$ với $\mathbf{B}_0 = \mathbf{T}_0 \times \mathbf{N}_0$, có đúng một đường cong như vậy với $\boldsymbol{\beta}(s_0) = \mathbf{p}_0$ và hệ khung $\mathbf{T}_0, \mathbf{N}_0, \mathbf{B}_0$ tại $s_0$.
3. Hai đường cong tốc độ đơn vị trên $I$ có độ cong $\kappa$ và độ xoắn $\tau$ sai khác nhau một phép dời hình thuận: $\boldsymbol{\beta}_2 = M \circ \boldsymbol{\beta}_1$.
:::

::: proof
*Tồn tại.* Trước hết cho $I = [a, b]$. Cho $F$ là nghiệm của $F' = KF$ trên $I$ với $K$ lấy từ @eq:scv-frenet-matrix và $F(s_0)$ là ma trận có các hàng $\mathbf{T}_0, \mathbf{N}_0, \mathbf{B}_0$ (@thm:scv-linear-ode). Gọi các hàng của nó là $\mathbf{T}, \mathbf{N}, \mathbf{B}$. Theo @lem:scv-skew-orthonormal chúng tạo thành một cơ sở trực chuẩn với mỗi $s$, với $\det F = \det F(s_0) = 1$, nên $\mathbf{B} = \mathbf{T} \times \mathbf{N}$. Đặt
$$ \boldsymbol{\beta}(s) = \mathbf{p}_0 + \int_{s_0}^s \mathbf{T}(u)\,du . $$
Khi đó $\boldsymbol{\beta}' = \mathbf{T}$ có độ dài $1$, và $\boldsymbol{\beta}'' = \mathbf{T}' = \kappa\mathbf{N}$. Vì $\kappa$ và $\mathbf{N}$ thuộc lớp $C^1$ nên $\boldsymbol{\beta}$ thuộc lớp $C^3$. Độ cong của nó là $\lVert \kappa\mathbf{N} \rVert = \kappa$, pháp tuyến chính của nó là $\mathbf{T}'/\kappa = \mathbf{N}$, và trùng pháp tuyến của nó là $\mathbf{T} \times \mathbf{N} = \mathbf{B}$. Từ $\mathbf{B}' = -\tau\mathbf{N}$, độ xoắn của nó là $\tau$ (@def:torsion).

*Duy nhất.* Cho $\tilde{\boldsymbol{\beta}}$ là một đường cong thứ hai như vậy, có cùng điểm và cùng hệ khung tại $s_0$. Theo @thm:frenet-equations, hệ khung $\tilde F$ của nó thỏa mãn $\tilde F' = K\tilde F$ với cùng $K$ và cùng giá trị tại $s_0$. Theo @thm:scv-linear-ode, $\tilde F = F$. Vậy $\tilde{\boldsymbol{\beta}}' = \mathbf{T} = \boldsymbol{\beta}'$, và hai đường cong trùng nhau tại $s_0$, nên chúng trùng nhau ở mọi nơi.

*Khoảng bất kỳ.* Nếu $I$ không đóng và bị chặn thì nó là hợp của các khoảng đóng $[a_n, b_n]$ chứa $s_0$ và lớn dần theo $n$. Các đường cong trên những khoảng này trùng nhau trên phần chung, theo tính duy nhất, và gộp lại chúng tạo thành đường cong trên $I$.

*Phép dời hình.* Cho $\boldsymbol{\beta}_1$ và $\boldsymbol{\beta}_2$ có độ cong $\kappa$ và độ xoắn $\tau$, với các hệ khung $F_1$ và $F_2$. Cho $Q$ là ma trận biến hệ khung của $\boldsymbol{\beta}_1$ tại $s_0$ thành hệ khung của $\boldsymbol{\beta}_2$: $Q = F_2(s_0)^{\mathsf T}F_1(s_0)$. Nó trực giao, và $\det Q = 1 \cdot 1 = 1$. Đặt $M(\mathbf{x}) = Q\mathbf{x} + \boldsymbol{\beta}_2(s_0) - Q\boldsymbol{\beta}_1(s_0)$. Theo @prop:scv-invariance, đường cong $M \circ \boldsymbol{\beta}_1$ có độ cong $\kappa$, độ xoắn $\tau$, và hệ khung $QF_1(s_0)$, viết theo hàng, tại $s_0$. Đây là hệ khung của $\boldsymbol{\beta}_2$ tại $s_0$, và $M(\boldsymbol{\beta}_1(s_0)) = \boldsymbol{\beta}_2(s_0)$. Theo phần 2, $M \circ \boldsymbol{\beta}_1 = \boldsymbol{\beta}_2$.
:::

Định lý nói rằng hình dạng của một đường cong trong không gian với $\kappa > 0$ được xác định bởi hai hàm số, độ cong và độ xoắn của nó, xem như hàm của độ dài cung. Đó là các [phương trình tự nhiên]{.idx} của nó. Hai đường cong có cùng $\kappa$ và $\tau$ ngược dấu là ảnh gương của nhau. Ảnh gương của đường thứ nhất có độ xoắn $-\tau$ theo @prop:scv-invariance, và theo phần 3 nó sai khác đường thứ hai một phép dời hình thuận. Vậy hai đường cong sai khác nhau một phép dời hình nghịch.

## Độ cong và độ xoắn hằng

::: corollary cor:scv-helix-unique (Các đường cong có độ cong và độ xoắn hằng)
Cho $\kappa > 0$ và $\tau$ là các hằng số. Mọi đường cong tốc độ đơn vị có độ cong $\kappa$ và độ xoắn $\tau$, sai khác một phép dời hình thuận, là đường đinh ốc
$$ \boldsymbol{\beta}(s) = \big(r\cos(s/w), \, r\sin(s/w), \, cs/w\big) , \qquad r = \frac{\kappa}{\kappa^2 + \tau^2} , \quad c = \frac{\tau}{\kappa^2 + \tau^2} , \quad w = \sqrt{r^2 + c^2} . $$
Với $\tau = 0$ nó là một đường tròn bán kính $1/\kappa$.
:::

::: proof
Theo @ex:cur-helix-frenet, đường đinh ốc này có độ cong $r/w^2$ và độ xoắn $c/w^2$, kể cả khi $c \le 0$. Với $r$ và $c$ đã cho, $w^2 = r^2 + c^2 = 1/(\kappa^2 + \tau^2)$, nên $r/w^2 = \kappa$ và $c/w^2 = \tau$. Phần 3 của @thm:scv-fundamental làm nốt phần còn lại.
:::

Vậy đường đinh ốc đóng vai trò trong các đường cong trong không gian như đường tròn trong các đường cong phẳng: nó là đường cong duy nhất trông như nhau tại mọi điểm. Một phép dời hình di chuyển đường đinh ốc dọc theo chính nó, một phép chuyển động xoắn, mang điểm tại $s$ đến điểm tại $s + \ell$ với mỗi $\ell$. @fig:scv-helix-family cho thấy các đường đinh ốc với $\kappa = 1$. Khi $\tau$ tăng từ $0$, đường tròn mở ra thành một đường đinh ốc có bán kính co lại và bước xoắn lúc đầu tăng rồi sau đó giảm.

::: figure fig:scv-helix-family {fig=g3-scv-helix-family width=1.0}
Năm đường cong tốc độ đơn vị có cùng độ dài với độ cong $\kappa = 1$ và các độ xoắn $0$, $0.3$, $0.7$, $1.2$ và $2$. Mỗi đường là một đường đinh ốc bán kính $\kappa/(\kappa^2 + \tau^2)$, và đường đầu tiên là đường tròn đơn vị.
:::

Cùng ý tưởng đó áp dụng cho các hàm tuần hoàn. Nếu $\kappa$ và $\tau$ có chu kỳ $\ell$ thì đường cong $s \mapsto \boldsymbol{\beta}(s + \ell)$ có cùng độ cong và độ xoắn như $\boldsymbol{\beta}$.

::: corollary cor:scv-periodic (Độ cong và độ xoắn tuần hoàn)
Nếu $\kappa$ và $\tau$ xác định trên $\mathbb{R}$ và có chu kỳ $\ell > 0$ thì có một phép dời hình thuận $M$ với $\boldsymbol{\beta}(s + \ell) = M(\boldsymbol{\beta}(s))$ với mọi $s$. Đường cong là đóng với chu kỳ $\ell$ khi và chỉ khi $M$ là phép đồng nhất.
:::

::: proof
Phần 3 của @thm:scv-fundamental, áp dụng cho $\boldsymbol{\beta}$ và $s \mapsto \boldsymbol{\beta}(s + \ell)$, cho ta $M$. Nếu $M$ là phép đồng nhất thì $\boldsymbol{\beta}(s + \ell) = \boldsymbol{\beta}(s)$. Ngược lại, giả sử đường cong đóng với chu kỳ $\ell$. Khi đó $M$ giữ cố định điểm $\boldsymbol{\beta}(s_0)$, và phần tuyến tính $Q$ của nó giữ cố định hệ khung tại $s_0$. Vậy $Q = I$, và $M$ là phép đồng nhất.
:::

Với hầu hết các $\kappa$ và $\tau$ tuần hoàn, phép dời hình $M$ không phải phép đồng nhất, và đường cong không đóng. Các mảnh của nó trên các chu kỳ là những bản sao tương đẳng của nhau, như đường cong của @fig:scv-rebuild cho thấy.

::: check chk:scv-fundamental
1. Những đường cong tốc độ đơn vị nào có $\kappa = 2$ và $\tau = 0$? Những đường nào có $\kappa = 1$ và $\tau = -1$?
2. Trong chứng minh của @lem:scv-skew-orthonormal, đẳng thức $K^{\mathsf T} = -K$ được dùng ở đâu?
3. Một đường cong tốc độ đơn vị có $\kappa(s) = 1$ và $\tau(s) = 0$ với $s \le 0$, và $\kappa(s) = 1$, $\tau(s) = 1$ với $s > 0$. Hãy mô tả nó.
:::
