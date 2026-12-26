---
title: Giới hạn từ tích và bộ cân bằng
source: content/F6-category-theory/05-limits/05-lim-construction.md
source_hash: "b3efcbef"
translator: agent
reviewed_by: ""
---

Có bao nhiêu phạm trù nhỏ thì có bấy nhiêu hình dạng biểu đồ, nhưng hai hình dạng là đủ để dựng mọi giới hạn. Một tích gom tất cả các vật của một biểu đồ, và một bộ cân bằng áp đặt tất cả các cấu xạ của nó. Mục này chứng minh điều đó, và dùng nó để xác định những phạm trù quen thuộc nào có mọi giới hạn.

## Phạm trù đầy đủ

::: definition def:lim-complete (Phạm trù đầy đủ và đối đầy đủ)
Một phạm trù $\mathcal{C}$ là một **phạm trù đầy đủ** khi mọi biểu đồ $D \colon J \to \mathcal{C}$ với $J$ nhỏ đều có giới hạn. Nó là một **phạm trù đối đầy đủ** khi mọi biểu đồ như vậy đều có đối giới hạn. Nó có các giới hạn hữu hạn khi mọi biểu đồ hữu hạn đều có giới hạn.
:::

::: lean def:lim-complete
:::

Hình dạng phải nhỏ, còn các phạm trù đầy đủ đáng quan tâm đều lớn. Chương 7 chỉ ra rằng một phạm trù nhỏ có mọi giới hạn nhỏ là một tiền thứ tự.

## Cách dựng

Cho $D \colon J \to \mathcal{C}$ là một biểu đồ. Trong $\mathsf{Set}$, một họ tương thích là một phần tử của tích $\prod_i D(i)$ thỏa một phương trình $D(u)(x_i) = x_j$ cho mỗi cấu xạ $u \colon i \to j$. Ta có thể gom các phương trình này thành một phương trình giữa hai phần tử của một tích thứ hai, có một thừa số $D(j)$ cho mỗi cấu xạ $u \colon i \to j$. Khi đó tập các họ tương thích là một bộ cân bằng. Cách dựng này dùng được trong mọi phạm trù có tích và bộ cân bằng.

::: theorem thm:lim-products-equalizers (Giới hạn từ tích và bộ cân bằng)
Cho $\mathcal{C}$ là một phạm trù có mọi tích của các họ được đánh chỉ số bởi tập hợp, và có mọi bộ cân bằng. Khi đó $\mathcal{C}$ đầy đủ. Cụ thể hơn, cho $D \colon J \to \mathcal{C}$ là một biểu đồ với $J$ nhỏ, và cho
$$ s, t \colon \prod_{i} D(i) \to \prod_{u \colon i \to j} D(j) $$
là các cấu xạ với $\pi_u \circ s = \pi_j$ và $\pi_u \circ t = D(u) \circ \pi_i$ cho mỗi cấu xạ $u \colon i \to j$ của $J$. Ở đây $\pi$ ký hiệu các phép chiếu của hai tích. Nếu $e \colon L \to \prod_i D(i)$ là một bộ cân bằng của $s$ và $t$, thì $L$ cùng với các cấu xạ $p_i = \pi_i \circ e$ là một giới hạn của $D$. Nếu $\mathcal{C}$ có các tích hữu hạn và các bộ cân bằng, thì nó có các giới hạn hữu hạn.
:::

::: proof
Các cấu xạ $s$ và $t$ tồn tại theo tính chất của tích thứ hai, từng thành phần một. Tích thứ nhất được đánh chỉ số bởi tập các vật của $J$, và tích thứ hai bởi tập các cấu xạ của nó. Đây là các tập hợp, vì $J$ nhỏ.

Các cấu xạ $p_i$ tạo thành một nón. Với $u \colon i \to j$,
$$ D(u) \circ p_i = D(u) \circ \pi_i \circ e = \pi_u \circ t \circ e = \pi_u \circ s \circ e = \pi_j \circ e = p_j . $$

Cho $(T, q)$ là một nón trên $D$. Theo tính chất của tích thứ nhất, có đúng một $h \colon T \to \prod_i D(i)$ với $\pi_i \circ h = q_i$ với mọi $i$. Với mỗi $u \colon i \to j$,
$$ \pi_u \circ s \circ h = q_j = D(u) \circ q_i = \pi_u \circ t \circ h . $$
Hai cấu xạ vào một tích có cùng các thành phần thì bằng nhau, nên $s \circ h = t \circ h$. Vậy có đúng một $m \colon T \to L$ với $e \circ m = h$, và khi đó $p_i \circ m = \pi_i \circ h = q_i$.

Về tính duy nhất, giả sử $m' \colon T \to L$ thỏa $p_i \circ m' = q_i$ với mọi $i$. Khi đó $e \circ m'$ có các thành phần $q_i$, nên $e \circ m' = h$. Vì $e$ là một đơn cấu, $m' = m$. Với một biểu đồ hữu hạn, cả hai tích đều hữu hạn, và điều này chứng minh khẳng định cuối.
:::

::: lean thm:lim-products-equalizers
:::

@fig:lim-construction vẽ hai cấu xạ song song.

::: figure fig:lim-construction {fig=f6-lim-construction width=0.8}
Giới hạn như bộ cân bằng của hai cấu xạ giữa các tích. Với một biểu đồ $D \colon J \to \mathcal{C}$, giới hạn $L$ là bộ cân bằng $e$ của $s, t \colon \prod_i D(i) \to \prod_{u \colon i \to j} D(j)$. Thành phần của $s$ tại $u \colon i \to j$ là phép chiếu lên $D(j)$, và thành phần của $t$ tại $u$ là $D(u)$ sau phép chiếu lên $D(i)$. Chương trình lấy $300$ biểu đồ ngẫu nhiên gồm các tập hữu hạn trên mỗi hình dạng, cospan và cặp song song. Nó tính giới hạn như tập các họ tương thích và như bộ cân bằng này, rồi kiểm tra rằng hai tập bằng nhau.
:::

Phát biểu đối ngẫu dựng các đối giới hạn. Một phạm trù có mọi đối tích và mọi bộ đối cân bằng là đối đầy đủ, với $\operatorname{colim} D$ là bộ đối cân bằng của hai cấu xạ $\coprod_{u \colon i \to j} D(i) \to \coprod_i D(i)$. Trên hạng tử ứng với $u \colon i \to j$, cấu xạ thứ nhất là phép nhúng của $D(i)$, còn cấu xạ thứ hai là $\iota_j \circ D(u)$. Trong $\mathsf{Set}$, đây là tập thương của @prop:lim-set.

Hàm `ByEqualizer` của gói `finlim` đi theo chứng minh. Nó duyệt qua tích của các tập $D(i)$, tính hai bộ $s(x)$ và $t(x)$, và giữ lại $x$ khi chúng bằng nhau.

```go file=examples/F6/finlim/finlim.go region=byequalizer
for _, x := range Tuples(d.Size) { // the product over the objects
    s := make([]int, C.Morphisms())
    t := make([]int, C.Morphisms())
    for f := range C.Src { // one entry for each morphism f: i → j
        s[f] = x[C.Tgt[f]]
        t[f] = d.Map[f][x[C.Src[f]]]
    }
    if equal(s, t) {
        out = append(out, x)
    }
}
```

Phép thử `TestByEqualizer` lấy $200$ biểu đồ ngẫu nhiên trên mỗi hình dạng, cặp song song, cospan và tháp $X_2 \to X_1 \to X_0$. Nó kiểm tra rằng `ByEqualizer` và `Limit` trả về cùng các họ. Các cấu xạ đồng nhất của $J$ cũng cho các thừa số trong tích thứ hai, nhưng các phương trình $x_i = x_i$ của chúng luôn đúng.

## Những phạm trù nào là đầy đủ

::: theorem thm:lim-top (Giới hạn và đối giới hạn của các không gian)
Phạm trù $\mathsf{Top}$ là đầy đủ và đối đầy đủ. Cho $D \colon J \to \mathsf{Top}$ là một biểu đồ với $J$ nhỏ, và cho $(L, p)$ và $(S, s)$ là giới hạn và đối giới hạn trong $\mathsf{Set}$ của các tập nền (@prop:lim-set). Trang bị cho $L$ tôpô đầu của các ánh xạ $p_i$, và cho $S$ tôpô cuối của các ánh xạ $s_i$. Khi đó $(L, p)$ là một giới hạn và $(S, s)$ là một đối giới hạn của $D$ trong $\mathsf{Top}$.
:::

::: proof
Với [[initial-topology|tôpô đầu]], mỗi $p_i$ liên tục, nên $(L, p)$ là một nón trong $\mathsf{Top}$. Cho $(T, t)$ là một nón gồm các ánh xạ liên tục. Nón tập nền của nó phân tích qua $L$ bởi đúng một ánh xạ $m$ với $p_i \circ m = t_i$. Mỗi $p_i \circ m$ liên tục, nên $m$ liên tục theo tính chất của tôpô đầu (G1, @thm:tmap-initial-universal). Vậy $m$ là cấu xạ duy nhất của $\mathsf{Top}$ phân tích nón đó.

Trường hợp đối giới hạn cũng vậy, với [[final-topology|tôpô cuối]]. Một ánh xạ đi ra từ $S$ liên tục khi và chỉ khi mỗi hợp thành của nó với $s_i$ liên tục (G1, @thm:tmap-final-universal).
:::

::: lean thm:lim-top
:::

Với một tích, tôpô đầu của các phép chiếu là tôpô tích. Với một bộ cân bằng, nó là tôpô con, và với một bộ đối cân bằng, tôpô cuối của một ánh xạ là tôpô thương. Vậy @thm:lim-top chứa ba tính chất phổ dụng của G1 mà các mục trước đã dùng.

Các phạm trù đại số suy ra từ @thm:lim-products-equalizers và đối ngẫu của nó.

1. *Tập hợp.* $\mathsf{Set}$ là đầy đủ và đối đầy đủ, theo @prop:lim-set.
2. *Nhóm.* $\mathsf{Grp}$ có tích của các họ (các tích trực tiếp, với phép toán theo từng tọa độ) và bộ cân bằng (@ex:lim-equalizers), nên nó đầy đủ. Tích tự do của @ex:lim-coproducts cũng dùng được cho một họ $(G_i)$, với các phần tử của $\coprod_i G_i$ làm phần tử sinh. Cùng với các bộ đối cân bằng của @ex:lim-coequalizers, $\mathsf{Grp}$ là đối đầy đủ.
3. *Nhóm abel và môđun.* $\mathsf{Ab}$ và $\mathsf{Mod}_R$ có tích và hạt nhân, nên chúng đầy đủ. Đối tích của chúng là các tổng trực tiếp, tức là các họ chỉ có hữu hạn số hạng khác không, và bộ đối cân bằng của chúng là các thương $B / \operatorname{im}(f - g)$. Vậy chúng đối đầy đủ.
4. *Vành.* $\mathsf{Ring}$ và $\mathsf{CRing}$ có tích và bộ cân bằng, nên chúng đầy đủ. Chúng cũng đối đầy đủ. Trong $\mathsf{CRing}$, đối tích của $A$ và $B$ là tích tensor $A \otimes_{\mathbb{Z}} B$ (@exr:lim-cring-coproduct). Ta không dựng đối tích của các vành không giao hoán.

## Tập sắp thứ tự bộ phận

Trong phạm trù của một tập sắp thứ tự bộ phận, giữa hai vật có nhiều nhất một cấu xạ, nên mọi biểu đồ đều giao hoán. Vậy giới hạn và đối giới hạn là các cận. Nhắc lại rằng một tập sắp thứ tự bộ phận là một dàn đầy đủ khi mọi tập con của nó đều có cận trên nhỏ nhất và cận dưới lớn nhất.

::: proposition prop:lim-complete-lattice (Tập sắp thứ tự bộ phận đầy đủ là dàn đầy đủ) {lean="none: thư viện này chỉ có một số phép suy ra, chưa có sự tương đương của bốn phát biểu"}
Cho $P$ là một tập sắp thứ tự bộ phận, xem như một phạm trù. Các điều sau là tương đương.

1. $P$ đầy đủ.
2. Mọi tập con của $P$ đều có cận dưới lớn nhất.
3. $P$ là một dàn đầy đủ.
4. $P$ đối đầy đủ.
:::

::: proof
Một nón trên một biểu đồ $D \colon J \to P$ với đỉnh $t$ tồn tại khi và chỉ khi $t$ là một cận dưới của tập các giá trị $\{D(i)\}$, và khi đó nón là duy nhất. Một cấu xạ nón từ $t$ tới $t'$ tồn tại khi và chỉ khi $t \le t'$. Vậy một giới hạn của $D$ là một cận dưới lớn nhất của tập các giá trị. Mỗi tập con $A \subseteq P$ là tập các giá trị của biểu đồ rời rạc trên $A$. Vậy 1 và 2 tương đương.

Giả sử có 2. Cho $A \subseteq P$, và cho $U$ là tập các cận trên của nó. Cho $b$ là cận dưới lớn nhất của $U$. Mỗi $a \in A$ là một cận dưới của $U$, nên $a \le b$, và $b$ là một cận trên của $A$. Mỗi cận trên $c$ của $A$ nằm trong $U$, nên $b \le c$. Vậy $b$ là cận trên nhỏ nhất của $A$, và 3 đúng. Điều kiện 3 kéo theo 2 theo định nghĩa. Lập luận đối ngẫu cho thấy 3 và 4 tương đương, vì đối giới hạn là các cận trên nhỏ nhất.
:::

Các tập con của một tập, sắp thứ tự theo quan hệ bao hàm, tạo thành một dàn đầy đủ, với giao và hợp là các cận. Các tập mở của một không gian cũng tạo thành một dàn đầy đủ, nhưng cận dưới lớn nhất trong dàn này là phần trong của giao, không phải giao. Tập sắp thứ tự bộ phận $\mathbb{R}$ không đầy đủ, vì chính $\mathbb{R}$ không có cận dưới lớn nhất. Đường thẳng thực mở rộng $[-\infty, \infty]$ là đầy đủ, theo tính chất [[least-upper-bound|cận trên nhỏ nhất]] của $\mathbb{R}$.

## Trường

Không phải phạm trù đại số nào cũng có giới hạn. Xét phạm trù các trường, với các đồng cấu vành làm cấu xạ. Một đồng cấu vành $f \colon K \to K'$ giữa hai trường là đơn ánh, vì hạt nhân của nó là một iđêan của $K$ không chứa $1$, nên nó là $\{0\}$. Vậy $f$ biến [[prime-field|trường nguyên tố]] của $K$ lên trường nguyên tố của $K'$, và $K$ và $K'$ có cùng đặc số.

::: proposition prop:lim-fields (Phạm trù các trường có ít giới hạn)
Phạm trù các trường không có tích của $\mathbb{F}_2$ và $\mathbb{F}_3$, không có đối tích của $\mathbb{F}_2$ và $\mathbb{F}_3$, không có vật đầu và không có vật cuối.
:::

::: proof
Một tích $P$ của $\mathbb{F}_2$ và $\mathbb{F}_3$ có các cấu xạ $P \to \mathbb{F}_2$ và $P \to \mathbb{F}_3$. Vậy đặc số của $P$ vừa là $2$ vừa là $3$, điều này không thể xảy ra. Một đối tích cần các cấu xạ từ $\mathbb{F}_2$ và $\mathbb{F}_3$ tới nó, và thất bại theo cùng cách. Một vật đầu có một cấu xạ tới $\mathbb{F}_2$ và một cấu xạ tới $\mathbb{F}_3$, còn một vật cuối có một cấu xạ từ mỗi trường đó, và điều này lại thất bại.
:::

::: lean prop:lim-fields
:::

Phạm trù các trường có cùng một đặc số $p$ có một vật đầu, đó là trường nguyên tố $\mathbb{F}_p$ (hoặc $\mathbb{Q}$ khi $p = 0$). Nó vẫn có ít tích: @exr:lim-fields-square chỉ ra rằng $\mathbb{F}_4$ và $\mathbb{F}_4$ không có tích. Vấn đề là một trường không có thương thực sự, và tích của hai trường không phải là một trường. Phạm trù $\mathsf{CRing}$, chứa các trường như một phạm trù con đầy, có mọi giới hạn, và tích $\mathbb{F}_2 \times \mathbb{F}_3$ trong đó là vành $\mathbb{Z}/6$, không phải là một trường.

::: check chk:lim-construction
1. Áp dụng @thm:lim-products-equalizers cho cặp song song $f, g \colon X \to Y$ trong $\mathsf{Set}$. Hai tích là gì, và bộ cân bằng của $s$ và $t$ là gì?
2. Tìm cận dưới lớn nhất và cận trên nhỏ nhất của tập $\{(0, 1), (2, 3)\}$ trong dàn các tập con mở của $\mathbb{R}$.
3. Chứng minh rằng tồn tại một đồng cấu trường $\mathbb{Q} \to K$ khi và chỉ khi $K$ có đặc số $0$.
:::
