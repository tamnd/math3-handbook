---
title: "Tính đi xuống và chiều"
source: content/A7-commutative-algebra/12-flatness/06-flt-going-down.md
source_hash: "e1faeb67"
translator: agent
reviewed_by: ""
---

Chương 5 đã định nghĩa tính đi xuống cho một mở rộng $A \subseteq B$ (@def:intx-lying-over). Với một đồng cấu vành bất kỳ $\varphi : A \to B$, ta cũng nói rằng một iđêan nguyên tố $\mathfrak{q}$ của $B$ nằm trên $\mathfrak{p} = \varphi^{-1}(\mathfrak{q})$. Đồng cấu $\varphi$ có tính đi xuống khi điều sau đúng. Với các iđêan nguyên tố $\mathfrak{p}' \subseteq \mathfrak{p}$ của $A$ và một iđêan nguyên tố $\mathfrak{q}$ của $B$ nằm trên $\mathfrak{p}$, có một iđêan nguyên tố $\mathfrak{q}' \subseteq \mathfrak{q}$ của $B$ nằm trên $\mathfrak{p}'$. Trong @thm:intx-going-down, điều này đến từ một đáy đóng nguyên. Tính phẳng cho điều này mà không cần điều kiện nào trên các vành.

::: theorem thm:flt-going-down (Các đồng cấu phẳng có tính đi xuống)
Mọi đồng cấu vành phẳng $\varphi : A \to B$ đều có tính đi xuống. Tổng quát hơn, cho $\mathfrak{p}_0 \subseteq \mathfrak{p}_1 \subseteq \dots \subseteq \mathfrak{p}_n$ là các iđêan nguyên tố của $A$ và $\mathfrak{q}_n$ là một iđêan nguyên tố của $B$ nằm trên $\mathfrak{p}_n$. Khi đó có các iđêan nguyên tố $\mathfrak{q}_0 \subseteq \mathfrak{q}_1 \subseteq \dots \subseteq \mathfrak{q}_n$ của $B$ sao cho $\mathfrak{q}_i$ nằm trên $\mathfrak{p}_i$ với mọi $i$.
:::

::: proof
Cho $\mathfrak{p}' \subseteq \mathfrak{p}$ và $\mathfrak{q}$ nằm trên $\mathfrak{p}$. Theo phần 3 của @prop:flt-base-change, đồng cấu địa phương $A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ là phẳng. Theo @cor:flt-local-faithful, nó là toàn ánh trên các phổ. Vậy có một iđêan nguyên tố của $B_{\mathfrak{q}}$ nằm trên $\mathfrak{p}'A_{\mathfrak{p}}$. Theo @thm:lclz-prime-correspondence, iđêan ấy là $\mathfrak{q}'B_{\mathfrak{q}}$ với một iđêan nguyên tố $\mathfrak{q}' \subseteq \mathfrak{q}$ của $B$. Các đồng cấu hợp $A \to A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ và $A \to B \to B_{\mathfrak{q}}$ trùng nhau. Lấy co dọc theo cả hai cho $\varphi^{-1}(\mathfrak{q}') = \mathfrak{p}'$. Với một xích, áp dụng bước này trước hết cho $\mathfrak{p}_{n - 1} \subseteq \mathfrak{p}_n$ và $\mathfrak{q}_n$, rồi cho $\mathfrak{p}_{n - 2} \subseteq \mathfrak{p}_{n - 1}$ và iđêan nguyên tố mới, và cứ thế tiếp tục (@fig:flt-going-down).
:::

::: lean thm:flt-going-down
:::

::: figure fig:flt-going-down {fig=a7-flt-going-down width=0.8}
Tính đi xuống cho đồng cấu phẳng $k[t] \to k[x, y]$ với $t \mapsto xy$. Xích $(0) \subset (t)$ ở dưới và iđêan nguyên tố $\mathfrak{q}_1 = (x, y)$ nằm trên $(t)$ là cho trước. Chấm rỗng là một iđêan nguyên tố mà tính đi xuống cung cấp, $\mathfrak{q}_0 = (0)$, và đường nét đứt là bao hàm thức mới.
:::

Tính đi xuống không kéo theo tính phẳng, kể cả với các đồng cấu hữu hạn giữa các miền nguyên (@exr:flt-cusp).

## Công thức chiều

::: proposition prop:flt-dimension-formula (Chiều của một đồng cấu địa phương phẳng)
Cho $\varphi : (A, \mathfrak{m}) \to (B, \mathfrak{n})$ là một đồng cấu địa phương giữa các vành địa phương Noether. Nếu $\varphi$ có tính đi xuống, nói riêng nếu $\varphi$ phẳng, thì
$$ \dim B = \dim A + \dim B/\mathfrak{m}B . $$ {#eq:flt-dimension}
:::

::: proof
Bất đẳng thức $\le$ đúng với mọi đồng cấu địa phương giữa các vành địa phương Noether, theo @prop:kpit-fibre-dimension. Với $\ge$, đặt $d = \dim A$ và $e = \dim B/\mathfrak{m}B$. Cả hai đều hữu hạn (@cor:kpit-local-finite), và $B/\mathfrak{m}B \neq 0$ vì $\mathfrak{m}B \subseteq \mathfrak{n}$. Vậy có một xích $\mathfrak{q}_0 \subsetneq \dots \subsetneq \mathfrak{q}_e$ các iđêan nguyên tố của $B$ chứa $\mathfrak{m}B$. Iđêan nguyên tố $\varphi^{-1}(\mathfrak{q}_0)$ chứa $\mathfrak{m}$, nên nó là $\mathfrak{m}$. Cho $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_d$ là một xích các iđêan nguyên tố của $A$ có độ dài $d$. Xích này kết thúc tại $\mathfrak{p}_d = \mathfrak{m}$. Theo tính đi xuống, xuất phát từ $\mathfrak{q}_0$ nằm trên $\mathfrak{p}_d$, có các iđêan nguyên tố $\mathfrak{q}'_0 \subseteq \dots \subseteq \mathfrak{q}'_{d - 1} \subseteq \mathfrak{q}_0$ với $\mathfrak{q}'_i$ nằm trên $\mathfrak{p}_i$. Mọi bao hàm thức đều ngặt, vì các co là khác nhau. Khi đó
$$ \mathfrak{q}'_0 \subsetneq \dots \subsetneq \mathfrak{q}'_{d - 1} \subsetneq \mathfrak{q}_0 \subsetneq \mathfrak{q}_1 \subsetneq \dots \subsetneq \mathfrak{q}_e $$
có độ dài $d + e$, nên $\dim B \ge d + e$.
:::

::: lean prop:flt-dimension-formula
:::

@fig:flt-dimension cho thấy công thức này với họ $xy = t$.

::: figure fig:flt-dimension {fig=a7-flt-dimension width=0.85}
Công thức chiều tại gốc tọa độ của họ $xy = t$. Không gian toàn phần: mặt phẳng, có chiều $2$, với hai trục là thớ trên $t = 0$. Đáy: đường thẳng $t$, có chiều $1$. Thớ tại gốc tọa độ có chiều $1$, và $2 = 1 + 1$.
:::

Đây là trường hợp đẳng thức mà Chương 7 để ngỏ. Nó đúng tại mọi iđêan nguyên tố của một đồng cấu phẳng $A \to B$ giữa các vành Noether. Nếu $\mathfrak{q}$ nằm trên $\mathfrak{p}$, thì theo @prop:flt-base-change và @prop:lclz-height
$$ \operatorname{ht}(\mathfrak{q}) = \operatorname{ht}(\mathfrak{p}) + \dim B_{\mathfrak{q}}/\mathfrak{p}B_{\mathfrak{q}} . $$ {#eq:flt-height}

::: example ex:flt-dimension (Ba đồng cấu tại một điểm đóng)
1. Với $k[t]_{(t)} \to k[x, y]_{(x, y)}$, $t \mapsto xy$, vành thớ là $k[x, y]_{(x, y)}/(xy)$, có chiều $1$, và $2 = 1 + 1$. Đồng cấu này phẳng theo @eq:flt-xy-basis.
2. Với phép nổ trong @eq:flt-blow-up tại các gốc tọa độ, vành thớ là $k[u]_{(u)}$, có chiều $1$, và $2 < 2 + 1$. Vậy $k[x, y] \to k[x, u]$ không phẳng. Đồng cấu này thậm chí không có tính đi xuống. Iđêan nguyên tố $(x)$ của $k[x, y]$ nằm trong $(x, y)$, và $(x, u)$ nằm trên $(x, y)$. Nhưng một iđêan nguyên tố của $k[x, u]$ chứa $x$ thì chứa $xu$, ảnh của $y$. Vậy không có iđêan nguyên tố nào của $k[x, u]$ nằm trên $(x)$.
3. Với $k[x^2, x^3] \to k[x]$ tại các gốc tọa độ, vành thớ là $k[x]/(x^2)$, có chiều $0$, và $1 = 1 + 0$. Công thức đúng, nhưng đồng cấu không phẳng (@exr:flt-cusp).
:::

Đồng cấu thứ ba cho thấy công thức là điều kiện cần cho tính phẳng mà không phải là điều kiện đủ.

::: check chk:flt-going-down
1. Kiểm tra @eq:flt-dimension với $\mathbb{Z}_{(p)} \to \mathbb{Z}_{(p)}[x]_{(p, x)}$.
2. Cho $A \to B$ là một đồng cấu địa phương phẳng giữa các vành địa phương Noether với $\mathfrak{m}B = \mathfrak{n}$. So sánh các chiều.
3. Đồng cấu $\mathbb{Z} \to \mathbb{Z}/2$ có tính đi xuống không?
:::
