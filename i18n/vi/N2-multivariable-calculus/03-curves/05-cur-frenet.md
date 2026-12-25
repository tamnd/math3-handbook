---
title: Hệ khung Frenet và độ xoắn
source: content/N2-multivariable-calculus/03-curves/05-cur-frenet.md
source_hash: "953c76ab"
translator: agent
reviewed_by: ""
---

Một đường cong trong không gian có thể uốn, và nó còn có thể xoắn ra khỏi một mặt phẳng. Một đường đinh ốc làm cả hai: nó uốn quanh trục của nó và đi lên. Trong mục này ta gắn vào mỗi điểm của một đường cong trong không gian ba vectơ trực chuẩn di chuyển cùng với nó, và cách chúng quay cho hai con số, độ cong và độ xoắn.

## Hệ khung

Cho $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị trong $\mathbb{R}^3$ lớp $C^3$, với độ cong $\kappa(s) > 0$ với mọi $s$. Như trong mặt phẳng, $\mathbf{T} = \boldsymbol{\beta}'$ là vectơ tiếp tuyến đơn vị và $\mathbf{T}'$ trực giao với $\mathbf{T}$, với $\lVert \mathbf{T}' \rVert = \kappa$.

::: definition def:frenet-frame (Hệ khung Frenet)
**Hệ khung Frenet** của $\boldsymbol{\beta}$ tại $s$ là bộ ba vectơ
$$ \mathbf{T} = \boldsymbol{\beta}' , \qquad \mathbf{N} = \frac{\mathbf{T}'}{\kappa} , \qquad \mathbf{B} = \mathbf{T} \times \mathbf{N} , $$
tất cả lấy tại $s$. Vectơ $\mathbf{N}$ là [pháp tuyến chính]{.idx} và $\mathbf{B}$ là [trùng pháp tuyến]{.idx}.
:::

::: lean def:frenet-frame
:::

Các vectơ $\mathbf{T}$ và $\mathbf{N}$ là vectơ đơn vị và trực giao. Theo @prop:cross-orthogonal, $\mathbf{B}$ trực giao với cả hai, và $\lVert \mathbf{B} \rVert^2 = \lVert \mathbf{T} \rVert^2 \lVert \mathbf{N} \rVert^2 - (\mathbf{T} \cdot \mathbf{N})^2 = 1$. Vậy hệ khung Frenet là một cơ sở trực chuẩn của $\mathbb{R}^3$ tại mỗi điểm, cùng hướng với cơ sở chính tắc. Các vectơ $\mathbf{T}$ và $\mathbf{N}$ sinh ra [mặt phẳng mật tiếp]{.idx}, mặt phẳng chứa đường tròn mật tiếp. Với một đường cong chính quy có tham số bất kỳ, hệ khung Frenet tại $t$ là hệ khung của tham số hóa lại theo độ dài cung của nó tại $s(t)$.

Hệ khung cần $\kappa > 0$. Trên một mảnh của một đường thẳng, $\mathbf{T}' = \mathbf{0}$ và không có hướng nào là hướng pháp tuyến.

## Độ xoắn

Trùng pháp tuyến $\mathbf{B}$ trực giao với mặt phẳng mật tiếp. Nếu đường cong nằm trong một mặt phẳng, $\mathbf{B}$ là một vectơ pháp tuyến không đổi của mặt phẳng đó. Vậy sự thay đổi của $\mathbf{B}$ đo đường cong rời khỏi mặt phẳng mật tiếp của nó nhanh đến đâu. Ta tính nó. Theo quy tắc tích cho tích có hướng @eq:cur-product-rules,
$$ \mathbf{B}' = \mathbf{T}' \times \mathbf{N} + \mathbf{T} \times \mathbf{N}' = \kappa \, \mathbf{N} \times \mathbf{N} + \mathbf{T} \times \mathbf{N}' = \mathbf{T} \times \mathbf{N}' . $$
Vậy $\mathbf{B}'$ trực giao với $\mathbf{T}$. Nó cũng trực giao với $\mathbf{B}$, vì $\lVert \mathbf{B} \rVert = 1$. Trong cơ sở trực chuẩn $\mathbf{T}, \mathbf{N}, \mathbf{B}$ điều này chỉ còn lại hướng của $\mathbf{N}$, và $\mathbf{B}'$ là một bội của $\mathbf{N}$.

::: definition def:torsion (Độ xoắn)
**Độ xoắn** của $\boldsymbol{\beta}$ tại $s$ là số $\tau(s)$ sao cho
$$ \mathbf{B}'(s) = -\tau(s) \, \mathbf{N}(s) . $$
:::

::: lean def:torsion
:::

Dấu trừ làm cho độ xoắn của một đường đinh ốc quay như một con vít thông thường là dương, như @ex:cur-helix-frenet cho thấy. Khác với độ cong, độ xoắn có dấu. Một đường cong và ảnh đối xứng gương của nó có độ xoắn trái dấu.

::: theorem thm:frenet-equations (Các phương trình Frenet) {lean="none: thư viện này chỉ có phương trình thứ nhất, chưa có các phương trình cho vectơ pháp tuyến và vectơ trùng pháp tuyến"}
Cho $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị trong $\mathbb{R}^3$ lớp $C^3$ với $\kappa > 0$. Khi đó
$$ \mathbf{T}' = \kappa \mathbf{N} , \qquad \mathbf{N}' = -\kappa \mathbf{T} + \tau \mathbf{B} , \qquad \mathbf{B}' = -\tau \mathbf{N} . $$ {#eq:cur-frenet}
:::

::: proof
Phương trình thứ nhất là định nghĩa của $\mathbf{N}$, và phương trình thứ ba là định nghĩa của $\tau$. Với phương trình thứ hai ta viết $\mathbf{N}'$ trong cơ sở trực chuẩn, $\mathbf{N}' = (\mathbf{N}' \cdot \mathbf{T})\mathbf{T} + (\mathbf{N}' \cdot \mathbf{N})\mathbf{N} + (\mathbf{N}' \cdot \mathbf{B})\mathbf{B}$. Ta lấy đạo hàm các tích không đổi $\mathbf{N} \cdot \mathbf{T} = 0$, $\mathbf{N} \cdot \mathbf{N} = 1$ và $\mathbf{N} \cdot \mathbf{B} = 0$:
$$ \mathbf{N}' \cdot \mathbf{T} = -\mathbf{N} \cdot \mathbf{T}' = -\kappa , \qquad \mathbf{N}' \cdot \mathbf{N} = 0 , \qquad \mathbf{N}' \cdot \mathbf{B} = -\mathbf{N} \cdot \mathbf{B}' = \tau . $$
Đây là ba hệ số.
:::

Dưới dạng ma trận, các phương trình nói rằng hệ khung quay theo một ma trận phản đối xứng:
$$ \frac{d}{ds} \begin{pmatrix} \mathbf{T} \\ \mathbf{N} \\ \mathbf{B} \end{pmatrix} = \begin{pmatrix} 0 & \kappa & 0 \\ -\kappa & 0 & \tau \\ 0 & -\tau & 0 \end{pmatrix} \begin{pmatrix} \mathbf{T} \\ \mathbf{N} \\ \mathbf{B} \end{pmatrix} . $$
Ma trận phản đối xứng vì hệ khung luôn trực chuẩn. Độ cong là tốc độ quay của $\mathbf{T}$ về phía $\mathbf{N}$, và độ xoắn là tốc độ quay của $\mathbf{N}$ về phía $\mathbf{B}$, một phép quay quanh tiếp tuyến.

::: example ex:cur-helix-frenet (Hệ khung Frenet của một đường đinh ốc)
Lấy đường đinh ốc theo độ dài cung từ @ex:cur-arc-length-examples, $\boldsymbol{\beta}(s) = (r\cos(s/w), \, r\sin(s/w), \, cs/w)$ với $r > 0$ và $w = \sqrt{r^2 + c^2}$. Đặt $\theta = s/w$. Khi đó
$$ \mathbf{T} = \tfrac{1}{w}(-r\sin\theta, \, r\cos\theta, \, c) , \qquad \mathbf{T}' = \tfrac{1}{w^2}(-r\cos\theta, \, -r\sin\theta, \, 0) . $$
Vậy $\kappa = r/w^2 = r/(r^2 + c^2)$, và $\mathbf{N} = (-\cos\theta, -\sin\theta, 0)$ chĩa từ đường cong vào trục, theo phương nằm ngang. Trùng pháp tuyến là
$$ \mathbf{B} = \mathbf{T} \times \mathbf{N} = \tfrac{1}{w}(c\sin\theta, \, -c\cos\theta, \, r) , \qquad \mathbf{B}' = \tfrac{c}{w^2}(\cos\theta, \sin\theta, 0) = -\tfrac{c}{w^2}\mathbf{N} . $$
Vậy $\tau = c/(r^2 + c^2)$. Cả độ cong và độ xoắn đều không đổi. Với $c > 0$ đường đinh ốc quay ngược chiều kim đồng hồ khi nó đi lên, như một con vít thông thường, và độ xoắn của nó dương. Với $c = 0$ đường đinh ốc là một đường tròn bán kính $r$, với $\kappa = 1/r$ và $\tau = 0$. @fig:cur-helix-frenet cho thấy hệ khung tại ba điểm.
:::

::: figure fig:cur-helix-frenet {fig=n2-helix-frenet width=0.7}
Hai vòng của đường đinh ốc $(\cos t, \sin t, 0.25\,t)$ với hệ khung Frenet của nó tại ba điểm. Tiếp tuyến $\mathbf{T}$ đi theo đường cong, pháp tuyến chính $\mathbf{N}$ chĩa theo phương nằm ngang vào trục, và trùng pháp tuyến $\mathbf{B}$ gần với hướng của trục. Mọi hệ khung đều tương đẳng, vì $\kappa$ và $\tau$ không đổi.
:::

## Đường cong phẳng

Độ xoắn đo cách một đường cong rời khỏi một mặt phẳng. Mệnh đề tiếp theo làm điều này chính xác theo một chiều, và @exr:cur-planar-torsion yêu cầu chiều kia.

::: proposition prop:cur-torsion-zero-planar (Độ xoắn bằng 0 cho một đường cong phẳng) {lean="none: chứng minh cần các phương trình Frenet thứ hai và thứ ba, mà thư viện này chưa phát biểu"}
Cho $\boldsymbol{\beta}$ là một đường cong tốc độ đơn vị trong $\mathbb{R}^3$ lớp $C^3$ trên một khoảng, với $\kappa > 0$ và $\tau = 0$ tại mọi điểm. Khi đó $\boldsymbol{\beta}$ nằm trong một mặt phẳng.
:::

::: proof
Vì $\mathbf{B}' = -\tau \mathbf{N} = \mathbf{0}$, trùng pháp tuyến là một vectơ không đổi $\mathbf{B}_0$ theo @prop:zero-derivative-constant, áp dụng cho từng tọa độ. Cố định một tham số $s_0$ và đặt $g(s) = (\boldsymbol{\beta}(s) - \boldsymbol{\beta}(s_0)) \cdot \mathbf{B}_0$. Khi đó $g' = \mathbf{T} \cdot \mathbf{B}_0 = 0$, nên $g$ không đổi, và $g(s_0) = 0$. Vậy mỗi điểm $\boldsymbol{\beta}(s)$ nằm trong mặt phẳng đi qua $\boldsymbol{\beta}(s_0)$ với vectơ pháp tuyến $\mathbf{B}_0$.
:::

Với một đường cong có tham số bất kỳ có một công thức giống @eq:cur-curvature-space,
$$ \tau = \frac{(\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'') \cdot \boldsymbol{\gamma}'''}{\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert^2} , $$ {#eq:cur-torsion-formula}
mà @exr:cur-torsion-formula chứng minh. Tử số là một định thức với các cột $\boldsymbol{\gamma}'$, $\boldsymbol{\gamma}''$, $\boldsymbol{\gamma}'''$. Nó bằng 0 khi ba đạo hàm nằm trong một mặt phẳng, nên một đường cong nằm trong một mặt phẳng có độ xoắn bằng 0.

::: remark rem:cur-fundamental-theorem (Độ cong và độ xoắn xác định đường cong)
Các phương trình Frenet @eq:cur-frenet là một hệ phương trình vi phân tuyến tính cho hệ khung. Một định lý về các hệ như vậy cho thấy với các hàm liên tục $\kappa > 0$ và $\tau$ trên một khoảng có một đường cong tốc độ đơn vị với độ cong và độ xoắn này. Hai đường cong như vậy sai khác nhau bởi một phép quay rồi một phép tịnh tiến. Đây là định lý cơ bản của lý thuyết địa phương của đường cong. Đặc biệt, một đường cong với $\kappa > 0$ không đổi và $\tau \ne 0$ không đổi là một đường đinh ốc.
:::

::: check chk:cur-frenet
1. Với đường đinh ốc $(\cos t, \sin t, t)$ hãy tìm $\mathbf{T}$, $\mathbf{N}$, $\mathbf{B}$, $\kappa$ và $\tau$ tại $t = 0$.
2. Một đường cong tốc độ đơn vị có $\mathbf{N}' = -\kappa\mathbf{T}$ tại mọi điểm. Độ xoắn của nó bằng bao nhiêu, và bạn có thể nói gì về hình dạng của nó?
:::
