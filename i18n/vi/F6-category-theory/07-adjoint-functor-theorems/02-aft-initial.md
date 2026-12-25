---
title: Vật đầu từ tập đầu yếu
source: content/F6-category-theory/07-adjoint-functor-theorems/02-aft-initial.md
source_hash: "550805a2"
translator: agent
reviewed_by: ""
---

Một vật đầu là một giới hạn của toàn bộ phạm trù. Mục này thay toàn bộ phạm trù bằng một tập các vật, và chứng minh rằng một phạm trù đầy đủ có một tập như vậy thì có một vật đầu. Mục này cũng chỉ ra vì sao cần một tập: một phạm trù nhỏ đầy đủ là một tiền thứ tự.

## Tập đầu yếu

::: definition def:aft-weakly-initial (Tập đầu yếu)
Cho $\mathcal{C}$ là một phạm trù. Một tập $W$ các vật của $\mathcal{C}$ là một **tập đầu yếu** khi mỗi vật $X$ của $\mathcal{C}$ có ít nhất một cấu xạ $w \to X$ từ một $w \in W$ nào đó.
:::

::: lean def:aft-weakly-initial
:::

Một vật đầu $I$ cho tập đầu yếu $\{I\}$. Điểm khác biệt là các cấu xạ từ $W$ không nhất thiết duy nhất. Sau đây là ba ví dụ.

1. Trong phạm trù các tập khác rỗng, $\{\{0\}\}$ là đầu yếu, vì mỗi tập khác rỗng nhận một ánh xạ từ $\{0\}$. Phạm trù này không có vật đầu. Một vật đầu $I$ sẽ khác rỗng, và khi đó nó có hai ánh xạ khác nhau đến $\{0, 1\}$. Phạm trù này có mọi tích, với tích rỗng là $\{0\}$. Nhưng không có tập khác rỗng nào có một ánh xạ đến $\{0\}$ cân bằng hai ánh xạ hằng $\{0\} \to \{0, 1\}$, nên bộ cân bằng này không tồn tại.
2. Trong một tiền thứ tự, một tập $W$ là đầu yếu khi mỗi vật nằm trên một phần tử nào đó của $W$. Trong phần cắt hữu hạn $\{0, 1, \dots, n\}$ của $\mathsf{Ord}^{\mathrm{op}}$ ở @fig:aft-question, một tập là đầu yếu khi và chỉ khi nó chứa $n$.
3. Cho $\mathcal{E}$ là phạm trù các cặp $(G, g)$ gồm một nhóm hữu hạn $G$ mà mọi phần tử đều thỏa mãn $x^6 = 1$ và một phần tử $g \in G$. Một cấu xạ $(G, g) \to (H, h)$ là một đồng cấu gửi $g$ đến $h$. Cấp của mỗi $g$ chia hết $6$, nên nhóm cyclic $\langle g \rangle$ đẳng cấu với $\mathbb{Z}/d$ với $d \in \{1, 2, 3, 6\}$. Đồng cấu $\mathbb{Z}/d \to G$ với $1 \mapsto g$ là một cấu xạ $(\mathbb{Z}/d, 1) \to (G, g)$. Vậy bốn cặp $(\mathbb{Z}/d, 1)$ tạo thành một tập đầu yếu.

## Định lý vật đầu

Chứng minh lấy tích của một tập đầu yếu, rồi thu nhỏ nó bằng một bộ cân bằng. @fig:aft-weakly-initial cho thấy hai bước này, trong trường hợp tổng quát và trong ví dụ thứ ba ở trên.

::: figure fig:aft-weakly-initial {fig=f6-aft-weakly-initial width=0.95}
Một vật đầu từ một tập đầu yếu, bằng một tích và một bộ cân bằng. Bên trái: chứng minh của định lý. Một tập đầu yếu $w_1, \dots, w_k$, tích $P$ của nó cùng các phép chiếu, các tự đồng cấu $s$ của $P$, và bộ cân bằng $e \colon E \to P$ của tất cả chúng. Mỗi vật $X$ nhận một cấu xạ từ một $w_i$ nào đó, và do đó từ $P$ và từ $E$. Bên phải: các bước tương tự trong phạm trù các cặp $(G, g)$ gồm một nhóm hữu hạn $G$ có số mũ chia hết $6$ và một phần tử $g$ của $G$. Một cấu xạ $(G, g) \to (H, h)$ là một đồng cấu gửi $g$ đến $h$. Bốn nhóm cyclic $\mathbb{Z}/1$, $\mathbb{Z}/2$, $\mathbb{Z}/3$ và $\mathbb{Z}/6$, mỗi nhóm với phần tử sinh $1$, tạo thành một tập đầu yếu, vì mỗi $(G, g)$ nhận một cấu xạ từ nhóm cyclic mà $g$ sinh ra. Tích của chúng là $P = \mathbb{Z}/2 \times \mathbb{Z}/3 \times \mathbb{Z}/6$ với $p = (1, 1, 1)$, và bộ cân bằng của các tự đồng cấu của $(P, p)$ là nhóm con sinh bởi $p$, một bản sao của $\mathbb{Z}/6$. Chương trình liệt kê $1296$ tự đồng cấu của nhóm $P$, giữ lại $36$ tự đồng cấu cố định $p$, và kiểm tra rằng các phần tử được tất cả chúng cố định là $6$ bội của $p$. Sau đó nó kiểm tra rằng $(\mathbb{Z}/6, 1)$ có đúng một cấu xạ đến mỗi cặp $(G, g)$ với $G$ là tích của nhiều nhất hai trong các nhóm $\mathbb{Z}/2$, $\mathbb{Z}/3$ và $\mathbb{Z}/6$.
:::

Định lý cần các tự đồng cấu của một vật tạo thành một tập. Điều này đúng vì mọi phạm trù trong sách này đều nhỏ địa phương (@def:cat-small).

::: theorem thm:aft-initial (Vật đầu từ tập đầu yếu)
Cho $\mathcal{C}$ là một phạm trù đầy đủ có một tập đầu yếu $W$. Khi đó $\mathcal{C}$ có một vật đầu.
:::

::: proof
Cho $P = \prod_{w \in W} w$, với các phép chiếu $\pi_w$. Với mỗi vật $X$, có một cấu xạ $f \colon w \to X$ với $w \in W$, và khi đó có $f \circ \pi_w \colon P \to X$. Vậy $\{P\}$ là đầu yếu.

Các tự đồng cấu của $P$ tạo thành một tập $\mathcal{C}(P, P)$. Cho $e \colon E \to P$ là bộ cân bằng chung của chúng: giới hạn của biểu đồ có hai vật $P$, $P$ và mọi tự đồng cấu của $P$ làm các mũi tên. Vậy $s \circ e = e$ với mỗi $s \colon P \to P$, và $e$ là phổ dụng với tính chất này. Một cấu xạ $f \colon P \to X$ cho cấu xạ $f \circ e \colon E \to X$, nên $\{E\}$ là đầu yếu. Hơn nữa, $e$ là một đơn cấu, vì hai cấu xạ $a, b$ với $e \circ a = e \circ b$ là hai cách phân tích của cùng một nón qua giới hạn.

Cho $h, k \colon E \to X$. Cho $m \colon M \to E$ là bộ cân bằng của $h$ và $k$, và cho $r \colon P \to M$ là một cấu xạ, cấu xạ này tồn tại vì $\{P\}$ là đầu yếu. Khi đó $e \circ m \circ r$ là một tự đồng cấu của $P$, nên
$$ e \circ (m \circ r \circ e) = (e \circ m \circ r) \circ e = e = e \circ 1_E . $$
Vì $e$ là một đơn cấu, $m \circ r \circ e = 1_E$. Khi đó
$$ h = h \circ m \circ r \circ e = k \circ m \circ r \circ e = k , $$
vì $h \circ m = k \circ m$. Vậy mỗi vật nhận đúng một cấu xạ từ $E$, và $E$ là vật đầu.
:::

::: lean thm:aft-initial
:::

Trong ví dụ thứ ba, tích của tập đầu yếu là $(P, p)$ với $P = \mathbb{Z}/1 \times \mathbb{Z}/2 \times \mathbb{Z}/3 \times \mathbb{Z}/6$ và $p = (0, 1, 1, 1)$, sai khác một đẳng cấu, đây chính là cặp $(\mathbb{Z}/2 \times \mathbb{Z}/3 \times \mathbb{Z}/6, (1, 1, 1))$ trong hình. Một tự đồng cấu của $(P, p)$ cố định $p$, nên nó cố định mỗi bội của $p$. Chương trình đứng sau @fig:aft-weakly-initial tìm ra rằng $6$ bội này là các điểm bất động chung duy nhất. Vậy $E = \langle p \rangle$, và $(E, p) \cong (\mathbb{Z}/6, 1)$, đây là vật đầu: một đồng cấu $\mathbb{Z}/6 \to G$ với $1 \mapsto g$ tồn tại và duy nhất, vì $g^6 = 1$. Phạm trù $\mathcal{E}$ không đầy đủ. Một tích $(Q, q)$ của một họ đếm được các bản sao của $(\mathbb{Z}/2, 0)$ sẽ cho một song ánh từ tập hữu hạn $\mathcal{E}((\mathbb{Z}/2, 0), (Q, q))$ lên $\prod_n \mathcal{E}((\mathbb{Z}/2, 0), (\mathbb{Z}/2, 0))$. Tích các tập này có $2^{\aleph_0}$ phần tử, vì mỗi nhân tử có $2$ phần tử, là $0$ và ánh xạ đồng nhất. Vậy không có tích như vậy trong $\mathcal{E}$. Chứng minh chỉ dùng tích của bốn cặp và một bộ cân bằng của một tập hữu hạn các cấu xạ, và những thứ này tồn tại trong $\mathcal{E}$.

## Một phạm trù nhỏ đầy đủ là một tiền thứ tự

Tại sao không lấy $W$ là tập mọi vật? Một phạm trù đầy đủ có các vật tạo thành một tập thì có ít cấu xạ. Định lý sau của Freyd [@freyd1964] chỉ ra rằng chỉ các tiền thứ tự thỏa mãn điều này.

::: theorem thm:aft-freyd-preorder (Freyd)
Cho $\mathcal{C}$ là một phạm trù nhỏ đầy đủ. Khi đó giữa hai vật bất kỳ của $\mathcal{C}$ có nhiều nhất một cấu xạ, nên $\mathcal{C}$ là một tiền thứ tự.
:::

::: proof
Giả sử $f \ne g$ là hai cấu xạ $X \to Y$. Cho $I$ là tập mọi cấu xạ của $\mathcal{C}$, và cho $Y^I = \prod_{i \in I} Y$. Với mỗi tập con $T \subseteq I$, cho $u_T \colon X \to Y^I$ là cấu xạ có thành phần tại $i$ là $f$ khi $i \in T$ và là $g$ khi $i \notin T$. Các tập con khác nhau cho các thành phần khác nhau, nên $T \mapsto u_T$ là đơn ánh, theo tính duy nhất trong @def:lim-product. Mỗi $u_T$ là một cấu xạ của $\mathcal{C}$, nên điều này cho một đơn ánh $j \colon \mathcal{P}(I) \to I$. Ánh xạ $I \to \mathcal{P}(I)$ gửi $j(T)$ đến $T$ và mỗi phần tử khác đến $\varnothing$ là toàn ánh, điều này mâu thuẫn với @thm:cantor-power-set.
:::

::: lean thm:aft-freyd-preorder
:::

Vậy tập đầu yếu trong @thm:aft-initial không thể là tập mọi vật, trừ khi phạm trù là một tiền thứ tự. Một phạm trù đầy đủ không phải là tiền thứ tự có một lớp thực sự các vật, và định lý cần một tập trong số đó có cấu xạ đến mọi vật. Trong $\mathsf{Ord}^{\mathrm{op}}$ không có tập nào như vậy: một tập $W$ các số thứ tự có cận trên $\gamma = \bigcup W$, và số thứ tự $\gamma + 1$ không nhận cấu xạ nào từ $W$ trong $\mathsf{Ord}^{\mathrm{op}}$.

## Trường hợp tiền thứ tự hữu hạn

Trong một tiền thứ tự, mỗi tự đồng cấu là một cấu xạ đồng nhất, nên bước bộ cân bằng của @thm:aft-initial không thay đổi gì. Vật đầu là cận dưới lớn nhất của $W$, nếu nó tồn tại. Gói `aft` tìm nó trong một tập sắp thứ tự bộ phận hữu hạn.

::: algorithm alg:aft-initial (Vật đầu của một tập sắp thứ tự bộ phận hữu hạn từ một tập đầu yếu)
1. với mỗi $x \in P$
2. | nếu không có $w \in W$ nào với $w \le x$, dừng: $W$ không đầu yếu
3. cho $m$ là cận dưới lớn nhất của $W$; nếu nó không tồn tại, dừng
4. nếu có $x \in P$ với $m \not\le x$, dừng
5. trả về $m$
:::

::: lean alg:aft-initial
:::

Khi $W$ đầu yếu và $m$ tồn tại, mỗi $x$ nằm trên một $w \in W$ nào đó, và do đó nằm trên $m$. Vậy bước 4 không bao giờ dừng, nhưng chương trình vẫn kiểm tra nó. Bước 2 cần $O(|P| \, |W|)$ phép so sánh, và hàm `Meet` cần thêm $O(|P| \, |W|)$. Đây là vòng lặp.

```go file=examples/F6/aft/aft.go region=initial
for x := 0; x < P.N; x++ { // W must be weakly initial
    hit := false
    for _, w := range W {
        if P.Leq[w][x] {
            hit = true
            break
        }
    }
    if !hit {
        return -1, false
    }
}
m, ok := Meet(P, W) // the product of W in the preorder
if !ok {
    return -1, false
}
for x := 0; x < P.N; x++ {
    if !P.Leq[m][x] {
        return -1, false
    }
}
```

::: check chk:aft-initial
1. Trong tập sắp thứ tự bộ phận các ước của $12$, sắp thứ tự theo quan hệ chia hết, $\{2, 3\}$ có đầu yếu không? Còn $\{1\}$ thì sao?
2. Trong phạm trù $\mathcal{E}$, $\{(\mathbb{Z}/6, 1)\}$ có đầu yếu không? Còn $\{(\mathbb{Z}/2, 1), (\mathbb{Z}/3, 1)\}$ thì sao?
3. Trong chứng minh của @thm:aft-initial, vì sao bộ cân bằng chung của mọi tự đồng cấu của $P$ là giới hạn của một biểu đồ nhỏ?
:::
