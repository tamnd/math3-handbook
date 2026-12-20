---
title: Đa tạp và iđêan
source: content/A4-rings/11-noetherian-rings/05-noeth-varieties.md
source_hash: "2eda18b8"
translator: agent
reviewed_by: ""
---

## Tập không điểm

Các phương trình đa thức định nghĩa các tập điểm. Định lý cơ sở nói rằng mọi hệ phương trình như vậy, kể cả một hệ vô hạn, không nói gì hơn một hệ hữu hạn. Cho $F$ là một trường và viết $F^n$ cho tập các điểm $a = (a_1, \dots, a_n)$ với $a_i \in F$.

::: definition def:noeth-variety (Đa tạp affine)
Với một tập $S$ các đa thức trong $F[x_1, \dots, x_n]$, *tập không điểm* của $S$ là
$$ V(S) = \{ a \in F^n : f(a) = 0 \text{ với mọi } f \in S \} . $$
Một **đa tạp affine** trong $F^n$ là một tập có dạng $V(S)$. Với một tập $X \subseteq F^n$, ta viết
$$ I(X) = \{ f \in F[x_1, \dots, x_n] : f(a) = 0 \text{ với mọi } a \in X \} . $$
:::

::: lean def:noeth-variety
:::

Ta viết $V(f_1, \dots, f_m)$ cho $V(\{f_1, \dots, f_m\})$. Trong $\mathbb{R}^2$, đường tròn $V(x^2 + y^2 - 1)$, parabol $V(y - x^2)$, hai trục $V(xy)$ và một điểm $V(x - 1, y - 2)$ là các đa tạp affine. $F^n = V(0)$ và $\emptyset = V(1)$ cũng vậy. Trong $\mathbb{R}^1$, tập $V(x^2 + 1)$ là rỗng, còn trong $\mathbb{C}^1$ nó là $\{ i, -i \}$: đa tạp phụ thuộc vào trường.

Tập $I(X)$ là một iđêan. Nếu $f$ và $g$ triệt tiêu trên $X$, thì $f - g$ và $hf$ với mọi đa thức $h$ cũng vậy. Tương tự, một điểm mà tại đó mọi đa thức của $S$ triệt tiêu là một điểm mà tại đó mọi tổ hợp $h_1 f_1 + \dots + h_k f_k$ với $f_j \in S$ triệt tiêu. Vậy $V(S) = V((S))$: một đa tạp là tập không điểm của một iđêan.

::: proposition prop:noeth-variety-operations (Hợp và giao)
Cho $I$ và $J$ là các iđêan của $F[x_1, \dots, x_n]$. Khi đó
$$ V(I) \cup V(J) = V(IJ) , \qquad V(I) \cap V(J) = V(I + J) . $$
Hợp và giao của hai đa tạp affine là các đa tạp affine.
:::

::: proof
Iđêan $IJ$ được sinh bởi các tích $fg$ với $f \in I$ và $g \in J$. Nếu $a \in V(I)$, thì $f(a) g(a) = 0$ với mọi tích đó, nên $a \in V(IJ)$; điều tương tự đúng với $a \in V(J)$. Nếu $a$ không nằm trong tập nào, chọn $f \in I$ và $g \in J$ với $f(a) \neq 0$ và $g(a) \neq 0$. Khi đó $(fg)(a) \neq 0$, vì $F$ là một trường, và $a \notin V(IJ)$. Một điểm nằm trong $V(I + J)$ khi và chỉ khi mọi $f + g$ với $f \in I$ và $g \in J$ triệt tiêu tại đó, tức là khi nó nằm trong $V(I)$ và trong $V(J)$.
:::

::: lean prop:noeth-variety-operations
:::

Giao của đường tròn và parabol là $V(x^2 + y^2 - 1, y - x^2)$, và @fig:noeth-varieties vẽ nó. Thay $x^2 = y$ vào phương trình đầu: $y^2 + y - 1 = 0$, nên $y = (-1 \pm \sqrt5)/2$. Chỉ nghiệm $y = (\sqrt5 - 1)/2 \approx 0.618$ là bình phương của một số thực, và $x = \pm \sqrt{y} \approx \pm 0.786$. Giao có hai điểm.

::: figure fig:noeth-varieties {fig=a4-noeth-varieties width=0.9}
Ba đa tạp affine trong $\mathbb{R}^2$. Bên trái, đường tròn $V(x^2 + y^2 - 1)$. Ở giữa, parabol $V(y - x^2)$. Bên phải, cả hai đường cong, và giao của chúng $V(x^2 + y^2 - 1, \, y - x^2)$, gồm hai điểm với $y = (\sqrt5 - 1)/2$ và $x = \pm \sqrt{y}$.
:::

## Hữu hạn phương trình

::: proposition prop:noeth-varieties-stop (Đa tạp và điều kiện dây chuyền)
1. Mọi đa tạp affine trong $F^n$ đều là $V(f_1, \dots, f_m)$ với hữu hạn đa thức $f_1, \dots, f_m$.
2. Mọi dây chuyền giảm $V_1 \supseteq V_2 \supseteq V_3 \supseteq \cdots$ các đa tạp affine trong $F^n$ đều dừng: $V_k = V_{k+1} = \cdots$ với một $k$ nào đó.
:::

::: proof
1. Cho $V = V(S)$. Iđêan $(S)$ hữu hạn sinh theo @cor:noeth-polynomials, chẳng hạn bởi $f_1, \dots, f_m$. Vậy $V = V((S)) = V(f_1, \dots, f_m)$.
2. Trước hết, $V(I(V)) = V$ với mọi đa tạp affine $V$. Mỗi điểm của $V$ là một không điểm của mọi đa thức của $I(V)$, nên $V \subseteq V(I(V))$. Nếu $V = V(S)$, thì $S \subseteq I(V)$, và một tập đa thức nhỏ hơn có tập không điểm lớn hơn, nên $V(I(V)) \subseteq V(S) = V$. Bây giờ dây chuyền các đa tạp cho dây chuyền các iđêan $I(V_1) \subseteq I(V_2) \subseteq \cdots$, vì một đa thức triệt tiêu trên $V_k$ thì triệt tiêu trên tập nhỏ hơn $V_{k+1}$. Theo @cor:noeth-polynomials, dây chuyền này dừng, $I(V_k) = I(V_{k+1}) = \cdots$. Áp dụng $V$ để được $V_k = V_{k+1} = \cdots$.
:::

::: lean prop:noeth-varieties-stop
:::

Phần 1 có một dạng cụ thể. Lấy vô hạn phương trình, chẳng hạn $x^k y = 0$ với mọi $k \geq 1$ và $y^k = 0$ với mọi $k \geq 5$. Iđêan mà chúng sinh ra là $(xy, y^5)$, nên hai phương trình có cùng tập nghiệm: trục $x$. Chứng minh không cho tập hữu hạn đó. Sự tồn tại của nó đến từ điều kiện dây chuyền.

Iđêan $I(V)$ có thể lớn hơn một iđêan $J$ với $V = V(J)$. Với $J = (x^2)$ trong $F[x]$, đa tạp là $\{0\}$, và $I(\{0\}) = (x)$. Quan hệ chính xác giữa $J$ và $I(V(J))$ trên $\mathbb{C}$ là định lý không điểm của Hilbert (Nullstellensatz), mà A7 và kệ hình học đại số trình bày.

## Các thành phần bất khả quy

Hai trục $V(xy)$ là hợp của các đa tạp $V(x)$ và $V(y)$. Một đa tạp affine khác rỗng $V$ là *bất khả quy* nếu $V = W_1 \cup W_2$ với các đa tạp affine $W_1$ và $W_2$ buộc $V = W_1$ hoặc $V = W_2$. Một đường thẳng, một đường tròn và một điểm trong $\mathbb{R}^2$ là bất khả quy, còn $V(xy)$ thì không.

::: proposition prop:noeth-components (Hữu hạn thành phần)
Mọi đa tạp affine trong $F^n$ là hợp của hữu hạn đa tạp affine bất khả quy.
:::

::: proof
Mọi tập khác rỗng $\mathcal{S}$ các đa tạp affine có một phần tử tối tiểu, tức một phần tử không chứa phần tử nào khác của $\mathcal{S}$. Nếu không có, ta có thể chọn $V_1 \supsetneq V_2 \supsetneq \cdots$ trong $\mathcal{S}$, trái với @prop:noeth-varieties-stop. Đây là lập luận của @thm:noeth-equivalent với các quan hệ bao hàm đảo ngược. Cho $\mathcal{S}$ là tập các đa tạp không phải là hợp hữu hạn của các đa tạp bất khả quy, và giả sử nó khác rỗng. Cho $V$ là một phần tử tối tiểu. Khi đó $V$ khác rỗng, vì tập rỗng là hợp của không đa tạp nào, và $V$ không bất khả quy. Vậy $V = W_1 \cup W_2$ với các đa tạp affine $W_1, W_2$ nhỏ hơn $V$. Chúng không nằm trong $\mathcal{S}$, nên mỗi tập là hợp hữu hạn của các đa tạp bất khả quy, và $V$ cũng vậy. Đây là một mâu thuẫn.
:::

Dạng chứng minh này là *quy nạp Noether*: để chứng minh một mệnh đề cho mọi phần tử của một họ có điều kiện dây chuyền, xét một phản ví dụ tối tiểu hoặc tối đại. Các đa tạp bất khả quy trong một hợp ngắn nhất như vậy là các *thành phần bất khả quy* của $V$. @sec:noeth-primary tìm ra cùng cấu trúc đó trong các iđêan, với các iđêan nguyên sơ thay cho các đa tạp bất khả quy.

@fig:noeth-descending cho thấy một dây chuyền giảm thực sự các đa tạp. Mỗi bước thêm một phương trình, và sau vài bước không phương trình mới nào làm tập nhỏ đi được nữa, trừ khi làm nó thành rỗng.

::: figure fig:noeth-descending {fig=a4-noeth-descending width=0.95}
Một dây chuyền giảm các đa tạp trong $\mathbb{R}^2$. Từ trái sang phải: hợp $V(y(x^2 + y^2 - 1))$ của trục $x$ và đường tròn; đường tròn $V(x^2 + y^2 - 1)$; hai điểm $V(x^2 + y^2 - 1, y)$; một điểm $V(x^2 + y^2 - 1, y, x - 1)$. Bước tiếp theo chỉ có thể đến tập rỗng, và khi đó dây chuyền dừng.
:::

::: check chk:noeth-varieties
1. Vẽ $V(xy, x + y - 2)$ và $V(x^2 - y^2)$ trong $\mathbb{R}^2$.
2. Viết $V(x^2 - y^2)$ thành hợp của các đa tạp bất khả quy.
3. Tìm một đa thức $f$ duy nhất với $V(f) = V(x, y)$ trong $\mathbb{R}^2$. Trong $\mathbb{C}^2$ có đa thức như vậy không?
:::
