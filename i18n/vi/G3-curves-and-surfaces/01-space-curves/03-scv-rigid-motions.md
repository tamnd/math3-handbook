---
title: Phép dời hình
source: content/G3-curves-and-surfaces/01-space-curves/03-scv-rigid-motions.md
source_hash: "8a61076f"
translator: agent
reviewed_by: ""
---

Một sợi dây thép bị uốn trông vẫn như nhau dù ta đặt nó ở đâu trên bàn và xoay nó thế nào. Vậy độ cong và độ xoắn, những đại lượng mô tả hình dạng của nó, không nên thay đổi khi đường cong được dời đi. Mục này làm chính xác các phép dời và kiểm tra khẳng định đó. Nó cũng tìm ra ngoại lệ duy nhất: một tấm gương giữ nguyên độ cong nhưng đổi dấu của độ xoắn, giống như tấm gương biến một con vít ren phải thành một con vít ren trái.

## Phép dời hình của không gian

Cuốn S12 gọi một ánh xạ của mặt phẳng là một phép dời hình khi nó giữ nguyên khoảng cách giữa hai điểm bất kỳ (@def:mov-rigid). Cùng định nghĩa đó dùng được trong không gian: một ánh xạ $M : \mathbb{R}^3 \to \mathbb{R}^3$ là một phép dời hình khi $\lVert M(\mathbf{x}) - M(\mathbf{y}) \rVert = \lVert \mathbf{x} - \mathbf{y} \rVert$ với mọi $\mathbf{x}, \mathbf{y}$. Các phép quay, phép tịnh tiến và phép phản xạ qua mặt phẳng là các phép dời hình, và mọi hợp thành của chúng cũng vậy.

::: proposition prop:scv-rigid-form (Dạng của một phép dời hình)
Một ánh xạ $M : \mathbb{R}^3 \to \mathbb{R}^3$ là một phép dời hình khi và chỉ khi $M(\mathbf{x}) = Q\mathbf{x} + \mathbf{b}$ với một ma trận trực giao $Q$ và một vectơ $\mathbf{b}$. Ma trận $Q$ và vectơ $\mathbf{b}$ là duy nhất.
:::

::: proof
Nếu $M(\mathbf{x}) = Q\mathbf{x} + \mathbf{b}$ thì $M(\mathbf{x}) - M(\mathbf{y}) = Q(\mathbf{x} - \mathbf{y})$, và $Q$ giữ nguyên độ dài theo @prop:orthogonal-matrix.

Ngược lại, cho $M$ là một phép dời hình, đặt $\mathbf{b} = M(\mathbf{0})$ và $F(\mathbf{x}) = M(\mathbf{x}) - \mathbf{b}$. Khi đó $F$ giữ nguyên khoảng cách và $F(\mathbf{0}) = \mathbf{0}$, nên $\lVert F(\mathbf{x}) \rVert = \lVert \mathbf{x} \rVert$. Ta khai triển hai vế của $\lVert F(\mathbf{x}) - F(\mathbf{y}) \rVert^2 = \lVert \mathbf{x} - \mathbf{y} \rVert^2$ và giản ước các bình phương độ dài, và ta được $F(\mathbf{x}) \cdot F(\mathbf{y}) = \mathbf{x} \cdot \mathbf{y}$. Vậy các vectơ $\mathbf{f}_i = F(\mathbf{e}_i)$ của cơ sở chính tắc tạo thành một cơ sở trực chuẩn, và ma trận $Q$ với các cột $\mathbf{f}_1, \mathbf{f}_2, \mathbf{f}_3$ là trực giao. Với mọi $\mathbf{x}$, các tọa độ của $F(\mathbf{x})$ trong cơ sở này là $F(\mathbf{x}) \cdot \mathbf{f}_i = \mathbf{x} \cdot \mathbf{e}_i = x_i$. Vậy $F(\mathbf{x}) = \sum x_i\mathbf{f}_i = Q\mathbf{x}$. Tính duy nhất: $\mathbf{b} = M(\mathbf{0})$, và khi đó $Q\mathbf{x} = M(\mathbf{x}) - \mathbf{b}$ với mọi $\mathbf{x}$.
:::

::: lean prop:scv-rigid-form
:::

Theo @prop:orth-matrix-group, $\det Q = \pm 1$. Dấu này chia các phép dời hình thành hai loại.

::: definition def:scv-rigid-motion (Phép dời hình thuận và phép dời hình nghịch)
Một phép dời hình $M(\mathbf{x}) = Q\mathbf{x} + \mathbf{b}$ của $\mathbb{R}^3$ là một **phép dời hình thuận** nếu $\det Q = 1$ và là một **phép dời hình nghịch** nếu $\det Q = -1$.
:::

::: lean def:scv-rigid-motion
:::

Các phép tịnh tiến và phép quay là thuận. Phép phản xạ $(x, y, z) \mapsto (-x, y, z)$ qua mặt phẳng $x = 0$ là nghịch, và ánh xạ $\mathbf{x} \mapsto -\mathbf{x}$ cũng vậy, vì $\det(-I) = (-1)^3$. Hợp thành của hai phép dời thuận, hoặc của hai phép dời nghịch, là thuận, theo quy tắc nhân của định thức. Trong @exr:scv-rigid-matrix bạn tìm phép dời hình đưa một hệ khung đến một hệ khung khác.

## Tích có hướng qua một ma trận trực giao

Một phép quay đưa tích có hướng của hai vectơ thành tích có hướng của các ảnh của chúng. Một phép phản xạ đảo ngược nó, vì tích có hướng phụ thuộc vào định hướng của không gian.

::: lemma lem:scv-cross-orthogonal (Tích có hướng và ma trận trực giao)
Với một ma trận trực giao $3 \times 3$ $Q$ và các vectơ $\mathbf{u}, \mathbf{v}$,
$$ Q\mathbf{u} \times Q\mathbf{v} = (\det Q)\, Q(\mathbf{u} \times \mathbf{v}) . $$
:::

::: proof
Cho $\mathbf{w}$ là một vectơ bất kỳ. Tích hỗn tạp là một định thức (@prop:triple-product), nên theo quy tắc nhân
$$ (Q\mathbf{u} \times Q\mathbf{v}) \cdot Q\mathbf{w} = \det(Q\mathbf{u}, Q\mathbf{v}, Q\mathbf{w}) = \det Q \, \det(\mathbf{u}, \mathbf{v}, \mathbf{w}) = (\det Q)\,(\mathbf{u} \times \mathbf{v}) \cdot \mathbf{w} . $$
Vì $Q$ giữ nguyên tích vô hướng, vế phải bằng $(\det Q)\, Q(\mathbf{u} \times \mathbf{v}) \cdot Q\mathbf{w}$. Vậy hai vectơ của bổ đề có cùng tích vô hướng với mọi vectơ $Q\mathbf{w}$. Khi $\mathbf{w}$ chạy khắp $\mathbb{R}^3$ thì $Q\mathbf{w}$ cũng vậy, và hai vectơ có cùng tích vô hướng với mọi vectơ thì bằng nhau.
:::

::: lean lem:scv-cross-orthogonal
:::

## Tính bất biến của độ cong và độ xoắn

::: proposition prop:scv-invariance (Độ cong và độ xoắn qua các phép dời hình)
Cho $\boldsymbol{\gamma}$ là một đường cong chính quy lớp $C^3$ với $\kappa > 0$, cho $M(\mathbf{x}) = Q\mathbf{x} + \mathbf{b}$ là một phép dời hình và $\tilde{\boldsymbol{\gamma}} = M \circ \boldsymbol{\gamma}$. Khi đó $\tilde{\boldsymbol{\gamma}}$ có cùng tốc độ và cùng độ cong với $\boldsymbol{\gamma}$, độ xoắn của nó là $\tilde\tau = (\det Q)\,\tau$, và hệ khung của nó là
$$ \tilde{\mathbf{T}} = Q\mathbf{T} , \qquad \tilde{\mathbf{N}} = Q\mathbf{N} , \qquad \tilde{\mathbf{B}} = (\det Q)\,Q\mathbf{B} . $$
:::

::: proof
Các đạo hàm là $\tilde{\boldsymbol{\gamma}}^{(k)} = Q\boldsymbol{\gamma}^{(k)}$ với $k = 1, 2, 3$, vì $\mathbf{b}$ là hằng. Vậy $\lVert \tilde{\boldsymbol{\gamma}}' \rVert = \lVert \boldsymbol{\gamma}' \rVert$, và theo @lem:scv-cross-orthogonal, $\tilde{\boldsymbol{\gamma}}' \times \tilde{\boldsymbol{\gamma}}'' = (\det Q)\,Q(\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'')$, một vectơ có cùng độ dài. Định thức trong độ xoắn nhận thêm thừa số $\det Q$. Giờ @eq:scv-frame-any và @eq:scv-kappa-tau-any cho mọi khẳng định, và $\tilde{\mathbf{N}} = \tilde{\mathbf{B}} \times \tilde{\mathbf{T}} = (\det Q)^2\, Q(\mathbf{B} \times \mathbf{T}) = Q\mathbf{N}$.
:::

::: lean prop:scv-invariance
:::

::: example ex:scv-mirror-helix (Ảnh qua gương của một đường đinh ốc)
Phép phản xạ $(x, y, z) \mapsto (-x, y, z)$ đưa đường đinh ốc $(r\cos t, r\sin t, ct)$ với $c > 0$ thành $(-r\cos t, r\sin t, ct)$. Theo @prop:scv-invariance, độ cong của nó là $r/(r^2 + c^2)$ và độ xoắn của nó là $-c/(r^2 + c^2) < 0$. Nhìn từ trên xuống, đường đinh ốc mới quay theo chiều kim đồng hồ khi nó leo lên: nó là một con vít ren trái. @fig:scv-rigid cho thấy một đường đinh ốc cùng một bản sao đã quay và một bản sao qua gương.
:::

::: figure fig:scv-rigid {fig=g3-scv-rigid width=0.85}
Một đường đinh ốc (giữa), ảnh của nó qua một phép dời hình thuận (phải) và ảnh của nó qua phép phản xạ qua một mặt phẳng (trái, mặt phẳng vẽ nét đứt). Hai đường đầu có cùng độ xoắn. Ảnh qua gương quay theo chiều ngược lại và có độ xoắn đối dấu.
:::

Vậy $\kappa$ là một tính chất của hình dạng đường cong, còn $\tau$ là một tính chất của hình dạng cùng với định hướng của không gian. Độ xoắn cũng không phụ thuộc vào chiều mà đường cong được chạy. Nếu $\tilde{\boldsymbol{\beta}}(s) = \boldsymbol{\beta}(-s)$ thì $\tilde{\mathbf{T}} = -\mathbf{T}$, $\tilde{\mathbf{N}} = \mathbf{N}$ và $\tilde{\mathbf{B}} = -\mathbf{B}$, và $\tilde{\mathbf{B}}' = \mathbf{B}'(-s) = -\tau\mathbf{N}$ cho thấy $\tilde\tau = \tau$. Một đường đinh ốc là ren phải khi nhìn từ cả hai đầu, giống như một con vít.

::: check chk:scv-rigid-motions
1. Ánh xạ $(x, y, z) \mapsto (y, x, z)$ là một phép dời hình thuận hay nghịch? Còn $(x, y, z) \mapsto (-x, -y, z + 1)$ thì sao?
2. Một ánh xạ $M$ thỏa mãn $\lVert M(\mathbf{x}) \rVert = \lVert \mathbf{x} \rVert$ với mọi $\mathbf{x}$. Nó có nhất thiết là một phép dời hình không?
3. Tìm độ xoắn của đường cong $(-t, t^2, t^3)$ tại $t = 0$ mà không cần tính toán.
:::
