---
title: "Tính phẳng trung thành"
source: content/A7-commutative-algebra/12-flatness/05-flt-faithful.md
source_hash: "db1dbbb2"
translator: agent
reviewed_by: ""
---

Đồng cấu $\mathbb{Z} \to \mathbb{Q}$ là phẳng, nhưng phép lấy tích tensor với $\mathbb{Q}$ quên đi nhiều thứ: $\mathbb{Z}/n \otimes \mathbb{Q} = 0$ với mọi $n \ge 1$. Trên các phổ, $\operatorname{Spec} \mathbb{Q}$ là một điểm, điểm này đi đến $(0)$, và mọi điểm đóng của $\operatorname{Spec} \mathbb{Z}$ đều bị bỏ sót (@fig:flt-faithful). Mục này cho thấy hai sự mất mát ấy là một.

::: figure fig:flt-faithful {fig=a7-flt-faithful width=0.9}
Ánh xạ $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$. Điểm duy nhất $(0)$ đi đến điểm tổng quát $(0)$, được vẽ là chấm đặc. Các điểm đóng $(2), (3), (5), \dots$, được vẽ rỗng, không nằm trong ảnh.
:::

## Đổi vành

Cho $\varphi : A \to B$ là một đồng cấu vành, $X$ là một $B$-môđun và $M$ là một $A$-môđun. Khi đó
$$ X \otimes_B (B \otimes_A M) \cong X \otimes_A M, \qquad x \otimes (b \otimes m) \mapsto xb \otimes m , $$ {#eq:flt-cancel}
với ánh xạ ngược $x \otimes m \mapsto x \otimes (1 \otimes m)$. Tương tự, $(N \otimes_A B) \otimes_B X \cong N \otimes_A X$ với một $A$-môđun $N$. Cả hai đẳng cấu đều tương thích với các đồng cấu của $X$, $M$ và $N$. Một đồng cấu $\varphi : A \to B$ giữa các vành địa phương là địa phương khi $\varphi(\mathfrak{m}_A) \subseteq \mathfrak{m}_B$, như trong @sec:kpit-fibres.

::: proposition prop:flt-base-change (Tính phẳng và phép đổi vành)
Cho $\varphi : A \to B$ là một đồng cấu vành.

1. Nếu $M$ là một $A$-môđun phẳng, thì $B \otimes_A M$ là một $B$-môđun phẳng. Vậy nếu $A \to C$ là một đồng cấu vành phẳng, thì $B \to B \otimes_A C$ phẳng.
2. Nếu $\varphi$ phẳng và $X$ là một $B$-môđun phẳng, thì $X$ là một $A$-môđun phẳng. Vậy hợp của các đồng cấu vành phẳng là phẳng.
3. Nếu $\varphi$ phẳng, $\mathfrak{q}$ là một iđêan nguyên tố của $B$ và $\mathfrak{p} = \varphi^{-1}(\mathfrak{q})$, thì đồng cấu địa phương $A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ phẳng.
:::

::: proof
1. Cho $X' \to X$ là một đồng cấu đơn ánh giữa các $B$-môđun. Theo @eq:flt-cancel, lấy tích tensor của nó với $B \otimes_A M$ trên $B$ ta được $X' \otimes_A M \to X \otimes_A M$, và đồng cấu này là đơn ánh.
2. Cho $N' \to N$ là một đồng cấu đơn ánh giữa các $A$-môđun. Khi đó $N' \otimes_A B \to N \otimes_A B$ là một đồng cấu đơn ánh giữa các $B$-môđun, và phép lấy tích tensor với $X$ trên $B$ cho đồng cấu đơn ánh $N' \otimes_A X \to N \otimes_A X$.
3. Phép địa phương hóa $B \to B_{\mathfrak{q}}$ là phẳng, nên $B_{\mathfrak{q}}$ là một $A$-môđun phẳng theo phần 2. Theo phần 1, $A_{\mathfrak{p}} \otimes_A B_{\mathfrak{q}}$ phẳng trên $A_{\mathfrak{p}}$. Đó là $B_{\mathfrak{q}}$ được địa phương hóa tại ảnh của $A \setminus \mathfrak{p}$. Các phần tử của ảnh này vốn đã khả nghịch trong $B_{\mathfrak{q}}$, nên nó chính là $B_{\mathfrak{q}}$.
:::

::: lean prop:flt-base-change
:::

## Các môđun phẳng trung thành

::: definition def:flt-faithfully-flat (Môđun phẳng trung thành)
Một $A$-môđun $M$ là một **môđun phẳng trung thành** khi nó phẳng và $N \otimes_A M \neq 0$ với mọi $A$-môđun $N \ne 0$. Một đồng cấu vành $A \to B$ là phẳng trung thành khi $B$ là một $A$-môđun phẳng trung thành.
:::

::: lean def:flt-faithfully-flat
:::

Một môđun tự do $A^{(J)}$ với $J \ne \emptyset$ là phẳng trung thành, vì $N \otimes_A A^{(J)} \cong N^{(J)}$. Vậy $A \to A[x]$ là phẳng trung thành. Môđun không thì phẳng trên mọi vành, và nó chỉ phẳng trung thành trên vành không.

::: proposition prop:flt-faithful-module (Các phép thử tính phẳng trung thành)
Với một $A$-môđun phẳng $M$, các điều sau tương đương.

1. Môđun $M$ là phẳng trung thành.
2. Ta có $\mathfrak{m}M \neq M$ với mọi iđêan tối đại $\mathfrak{m}$ của $A$.
3. Một dãy $N' \xrightarrow{f} N \xrightarrow{g} N''$ các $A$-môđun là khớp tại $N$ mỗi khi $N' \otimes_A M \to N \otimes_A M \to N'' \otimes_A M$ là khớp.
:::

::: proof
*Phần 1 kéo theo phần 2.* Ta có $M/\mathfrak{m}M \cong A/\mathfrak{m} \otimes_A M \ne 0$.

*Phần 2 kéo theo phần 1.* Cho $n \neq 0$ là một phần tử của $N$, và cho $I \neq A$ là iđêan gồm mọi $a$ với $an = 0$. Khi đó $A/I \cong An \subseteq N$. Chọn một iđêan tối đại $\mathfrak{m} \supseteq I$. Khi đó $IM \subseteq \mathfrak{m}M \ne M$, nên $An \otimes_A M \cong M/IM \neq 0$. Vì $M$ phẳng nên môđun này nhúng vào $N \otimes_A M$.

*Phần 1 kéo theo phần 3.* Vì $M$ phẳng, phép lấy tích tensor với $M$ bảo toàn hạt nhân, ảnh và thương. Ảnh $H$ của $gf$ có $H \otimes_A M \cong \operatorname{im}(gf \otimes 1) = 0$, nên $H = 0$ và $\operatorname{im} f \subseteq \ker g$. Khi đó $(\ker g/\operatorname{im} f) \otimes_A M \cong \ker(g \otimes 1)/\operatorname{im}(f \otimes 1) = 0$, nên $\ker g = \operatorname{im} f$.

*Phần 3 kéo theo phần 1.* Nếu $N \otimes_A M = 0$, thì $0 \to N \to 0$ trở thành khớp sau khi lấy tích tensor với $M$. Vậy nó khớp, và $N = 0$.
:::

::: lean prop:flt-faithful-module
:::

Với các đồng cấu vành, tính phẳng trung thành là một tính chất của ánh xạ giữa các phổ.

::: theorem thm:flt-faithful (Các đồng cấu vành phẳng trung thành)
Với một đồng cấu vành phẳng $\varphi : A \to B$, các điều sau tương đương.

1. Đồng cấu $\varphi$ là phẳng trung thành.
2. Ta có $\mathfrak{m}B \ne B$ với mọi iđêan tối đại $\mathfrak{m}$ của $A$.
3. Ánh xạ $\varphi^* : \operatorname{Spec} B \to \operatorname{Spec} A$ là toàn ánh.
:::

::: proof
Các phần 1 và 2 tương đương theo @prop:flt-faithful-module.

*Phần 1 kéo theo phần 3.* Cho $\mathfrak{p}$ là một iđêan nguyên tố của $A$. Vì $k(\mathfrak{p}) \neq 0$ nên vành $B \otimes_A k(\mathfrak{p})$ khác không, do đó nó có một iđêan nguyên tố. Theo @thm:lclz-fibre, điều này cho một iđêan nguyên tố của $B$ nằm trên $\mathfrak{p}$.

*Phần 3 kéo theo phần 2.* Cho $\mathfrak{q}$ là một iđêan nguyên tố của $B$ nằm trên $\mathfrak{m}$. Khi đó $\mathfrak{m}B \subseteq \mathfrak{q} \neq B$.
:::

::: lean thm:flt-faithful
:::

::: corollary cor:flt-local-faithful (Các đồng cấu địa phương phẳng)
Một đồng cấu địa phương phẳng $A \to B$ giữa các vành địa phương là phẳng trung thành, nên $\operatorname{Spec} B \to \operatorname{Spec} A$ là toàn ánh.
:::

::: proof
Cho $\mathfrak{m}$ và $\mathfrak{n}$ là các iđêan tối đại. Khi đó $\mathfrak{m}B \subseteq \mathfrak{n} \neq B$, và $\mathfrak{m}$ là iđêan tối đại duy nhất của $A$. Vậy phần 2 của @thm:flt-faithful đúng.
:::

::: lean cor:flt-local-faithful
:::

Hệ quả này sẽ cho tính đi xuống. Mệnh đề đảo của nó ở trong @exr:flt-local-faithful.

::: example ex:flt-faithful (Các đồng cấu từ vành số nguyên)
1. Đồng cấu $\mathbb{Z} \to \mathbb{Q}$ là phẳng, và $p\mathbb{Q} = \mathbb{Q}$ với mọi số nguyên tố $p$. Vậy nó không phẳng trung thành, như @fig:flt-faithful cho thấy.
2. Đồng cấu $\mathbb{Z} \to \mathbb{Z}[\frac12] \times \mathbb{Z}[\frac13]$ là phẳng. Ảnh của phổ là $D(2) \cup D(3) = \operatorname{Spec}\mathbb{Z}$, nên nó phẳng trung thành. Không nhân tử nào trong hai nhân tử $\mathbb{Z}[\frac12]$ và $\mathbb{Z}[\frac13]$ có tính chất này.
3. Đồng cấu $\mathbb{Z} \to \mathbb{Z}[i]$ là phẳng trung thành, vì $\mathbb{Z}[i]$ là tự do có hạng $2$. Vậy mỗi số nguyên tố $p$ có một iđêan nguyên tố của $\mathbb{Z}[i]$ nằm trên nó, và đó là tính nằm trên (@thm:intx-lying-over) trong trường hợp này.
4. Đồng cấu $\mathbb{Z} \to \mathbb{Z} \times \mathbb{Z}/2$ là toàn ánh trên các phổ và không phẳng trung thành, vì nó không phẳng. Định lý chỉ nói về các đồng cấu phẳng.
:::

Một đồng cấu phẳng trung thành không làm mất gì. Nếu $\varphi : A \to B$ là phẳng trung thành và $N$ là một $A$-môđun, thì $N \to N \otimes_A B$, $n \mapsto n \otimes 1$, là đơn ánh. Theo @prop:flt-faithful-module, chỉ cần thấy điều này sau khi lấy tích tensor với $B$. Ánh xạ $n \otimes b \mapsto n \otimes 1 \otimes b$ có nghịch đảo trái $n \otimes c \otimes b \mapsto n \otimes cb$, nên nó là đơn ánh. Với $N = A/I$, điều này nói rằng
$$ \varphi^{-1}(IB) = I \quad \text{với mọi iđêan } I \text{ của } A . $$ {#eq:flt-contract}
Nói riêng, $\varphi$ là đơn ánh. Hơn nữa, một hệ tuyến tính $Px = c$ trên $A$ có nghiệm trong $B$ thì có nghiệm trong $A$. Với một ma trận $P$ cỡ $m \times n$, lấy $N = A^m/PA^n$. Lớp của $c$ trở thành $0$ trong $N \otimes_A B = B^m/PB^n$, nên nó là $0$ trong $N$.

::: check chk:flt-faithful
1. Đồng cấu $\mathbb{Z} \to \mathbb{Z}_{(2)}$ có phẳng trung thành không? Nó bỏ sót những iđêan nguyên tố nào?
2. Cho $f \in A$. Khi nào $A \to A_f$ là phẳng trung thành?
3. Đồng cấu $\mathbb{Z} \to \mathbb{Q}$ là phẳng và đơn ánh. Chứng tỏ rằng @eq:flt-contract không đúng với nó.
:::
