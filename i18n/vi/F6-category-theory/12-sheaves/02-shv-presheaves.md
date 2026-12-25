---
title: Tiền bó trên một không gian
source: content/F6-category-theory/12-sheaves/02-shv-presheaves.md
source_hash: "0a349f9e"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa tiền bó trên một không gian tôpô là tiền bó trên phạm trù các tập mở của không gian đó. Nó đưa ra các tiền bó hàm, tiền bó hằng, tiền bó lát cắt và tiền bó các tập con mở, và lưu các tiền bó trên không gian hữu hạn trong một chương trình.

## Phạm trù các tập mở

Các tập mở của một không gian được sắp thứ tự theo quan hệ bao hàm, và một thứ tự là một phạm trù (@ex:cat-preorder-category).

::: definition def:shv-open-sets (Phạm trù các tập mở)
Cho $X$ là một [[topological-space|không gian tôpô]]. **Phạm trù các tập mở** $\mathsf{Open}(X)$ có các vật là các tập mở của $X$, có đúng một cấu xạ $U \to V$ khi $U \subseteq V$, và không có cấu xạ nào trong trường hợp ngược lại.
:::

::: lean def:shv-open-sets
:::

Phép hợp thành là tính bắc cầu của quan hệ bao hàm, và cấu xạ đồng nhất của $U$ là $U \subseteq U$. Tập rỗng là một vật đầu và $X$ là một vật cuối. Hai tập mở $U$ và $V$ có tích $U \cap V$ và đối tích $U \cup V$, vì một tập mở nằm trong cả hai đúng khi nó nằm trong $U \cap V$, và chứa cả hai đúng khi nó chứa $U \cup V$.

::: example ex:shv-open-sets (Ba phạm trù các tập mở)
1. *Đường thẳng.* Trong $\mathsf{Open}(\mathbb{R})$ có các cấu xạ $(0, 1) \to (0, 2) \to \mathbb{R}$ và không có cấu xạ nào từ $(0, 2)$ đến $(0, 1)$. Mỗi họ tập mở có một đối tích, chính là hợp của họ. Các khoảng $(-1/n, 1/n)$ có giao là $\{0\}$, tập này không mở, và tích của chúng trong $\mathsf{Open}(\mathbb{R})$ là $\varnothing$, tập mở lớn nhất nằm trong tất cả các khoảng đó.
2. *Một không gian rời rạc.* Với không gian rời rạc $\{p, q\}$, mọi tập con đều mở, nên $\mathsf{Open}(\{p, q\})$ là phạm trù của tập lũy thừa. Nó có $4$ vật và $9$ cấu xạ, mỗi cấu xạ ứng với một cặp $U \subseteq V$.
3. *Không gian Sierpiński.* Không gian $S = \{0, 1\}$ với các tập mở $\varnothing$, $\{1\}$ và $S$ (@ex:tmap-sierpinski) có phạm trù $\varnothing \to \{1\} \to S$, với $3$ vật và $6$ cấu xạ.
:::

Trong một không gian hữu hạn, mỗi điểm $x$ nằm trong một tập mở nhỏ nhất $U_x$, là giao của hữu hạn tập mở chứa $x$. Khi đó các tập mở chính là các hợp của các tập $U_x$. *Không gian span* là tập $X = \{a, b, c\}$ với các tập mở $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ và $X$, nên $U_a = \{a\}$, $U_b = \{b\}$ và $U_c = X$. @fig:shv-open-sets vẽ không gian này cùng với phạm trù các tập mở của nó. Không gian có tên này là do @prop:shv-finite, nơi các bó trên nó hóa ra là các span tập hợp.

::: figure fig:shv-open-sets {fig=f6-shv-open-sets width=0.95}
Không gian span và phạm trù các tập mở của nó. Bên trái: tập $X = \{a, b, c\}$ với các tập mở $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ và $X$. Tập mở nhỏ nhất chứa $c$ là $X$. Bên phải: phạm trù $\mathsf{Open}(X)$, với một mũi tên $U \to V$ cho mỗi bao hàm $U \subseteq V$. Hình vẽ $5$ mũi tên không phải là hợp thành. Cùng với $5$ cấu xạ đồng nhất và $4$ hợp thành, có tất cả $14$ cấu xạ.
:::

## Tiền bó

::: definition def:shv-presheaf (Tiền bó trên một không gian)
Một tiền bó trên một không gian $X$ là một [[presheaf|tiền bó]] trên $\mathsf{Open}(X)$ (@def:yon-presheaf), tức một hàm tử $F \colon \mathsf{Open}(X)^{\mathrm{op}} \to \mathsf{Set}$. Một phần tử $s \in F(U)$ là một **lát cắt của tiền bó** $F$ trên $U$, và một phần tử của $F(X)$ là một lát cắt toàn cục. Với các tập mở $V \subseteq U$, ánh xạ $F(U) \to F(V)$ là **ánh xạ thu hẹp**, được viết $s \mapsto s|_V$. Một cấu xạ $\varphi \colon F \to G$ giữa các tiền bó là một phép biến đổi tự nhiên. Các tiền bó trên $X$ tạo thành phạm trù $\mathsf{PSh}(X)$.
:::

::: lean def:shv-presheaf
:::

Vì $\mathsf{Open}(X)$ có nhiều nhất một cấu xạ giữa hai vật, các tiên đề hàm tử chỉ nói rằng
$$ s|_U = s , \qquad (s|_V)|_W = s|_W \quad \text{với } W \subseteq V \subseteq U . $$ {#eq:shv-restriction}
Một cấu xạ $\varphi$ có một ánh xạ $\varphi_U \colon F(U) \to G(U)$ với mỗi tập mở $U$, và tính tự nhiên nói rằng $\varphi_U(s)|_V = \varphi_V(s|_V)$. Theo @thm:fnt-componentwise-iso, $\varphi$ là một đẳng cấu đúng khi mỗi $\varphi_U$ là một song ánh. Một tiền bó nhóm abel có các nhóm abel $F(U)$ và có các đồng cấu nhóm làm ánh xạ thu hẹp. Các tiền bó vành hay tiền bó không gian vectơ được định nghĩa theo cùng cách.

::: example ex:shv-presheaves (Tiền bó hàm, tiền bó hằng và tiền bó lát cắt)
1. *Ánh xạ liên tục.* Với một không gian $Y$, gọi $C(U, Y)$ là tập các ánh xạ liên tục $U \to Y$ (@def:tmap-continuous), cùng với phép thu hẹp ánh xạ. Các tiên đề hàm tử đúng, vì thu hẹp hai lần cũng là thu hẹp một lần. Với $Y = \mathbb{R}$, đây là tiền bó $C$ của @sec:shv-opening, một tiền bó vành. Các hàm khả vi tạo thành một tiền bó $D$ trên $\mathbb{R}$ theo cùng cách.
2. *Hằng.* Với một tập $A$, tiền bó hằng $P_A$ có $P_A(U) = A$ với mỗi tập mở khác rỗng $U$, và $P_A(\varnothing)$ là một tập một điểm. Các ánh xạ thu hẹp của nó là các ánh xạ đồng nhất giữa các tập mở khác rỗng và các ánh xạ duy nhất đến $P_A(\varnothing)$.
3. *Lát cắt của một ánh xạ.* Với một ánh xạ liên tục $p \colon E \to X$, gọi $\Gamma(U, p)$ là tập các ánh xạ liên tục $s \colon U \to E$ với $p(s(x)) = x$ với mỗi $x \in U$. Đây là các lát cắt của $p$ trên $U$, và chúng cho từ lát cắt ý nghĩa của nó. Với phép chiếu $p \colon X \times Y \to X$, một lát cắt trên $U$ là $x \mapsto (x, g(x))$ với đúng một ánh xạ liên tục $g \colon U \to Y$, nên $\Gamma(-, p) \cong C(-, Y)$.
:::

Tiền bó của ví dụ tiếp theo có các tập hữu hạn trên các không gian hữu hạn, nên một chương trình có thể lưu nó. Gọi $O(U)$ là tập các tập mở $W \subseteq U$, với phép thu hẹp $W \mapsto W \cap V$. Các tiên đề hàm tử đúng, vì $W \cap U = W$ và $(W \cap V) \cap W' = W \cap W'$ với $W' \subseteq V$. Theo @prop:yon-sierpinski, một ánh xạ liên tục $\chi \colon U \to S$ đến không gian Sierpiński tương ứng với tập mở $\chi^{-1}(1)$. Thu hẹp $\chi|_V$ tương ứng với $\chi^{-1}(1) \cap V$, nên các song ánh này tạo thành một đẳng cấu $C(-, S) \cong O$. @fig:shv-presheaf vẽ $O$ trên không gian span.

::: figure fig:shv-presheaf {fig=f6-shv-presheaf width=0.95}
Tiền bó các tập con mở trên không gian span. Bên trái: tiền bó $F$ với $F(U)$ là tập các tập mở $W \subseteq U$, và phép thu hẹp $W \mapsto W \cap V$ với $V \subseteq U$. Các mũi tên đi từ $F(U)$ đến $F(V)$, ngược chiều các bao hàm, và các tập có $1$, $2$, $2$, $4$ và $5$ phần tử. Bên phải: phép thu hẹp $F(X) \to F(\{a, b\})$ gửi $5$ tập mở $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$, $X$ đến $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$, $\{a, b\}$.
:::

Các cấu xạ tiền bó đến từ các ánh xạ tác động theo từng tập mở và giao hoán với phép thu hẹp.

::: example ex:shv-morphisms (Cấu xạ giữa các tiền bó)
1. Một ánh xạ liên tục $g \colon Y \to Y'$ cho cấu xạ $C(-, Y) \to C(-, Y')$ với các thành phần $h \mapsto g \circ h$. Nó tự nhiên, vì $(g \circ h)|_V = g \circ (h|_V)$.
2. Trên $\mathbb{R}$, mỗi hàm khả vi đều liên tục, nên các bao hàm $D(U) \subseteq C(U)$ tạo thành một cấu xạ $D \to C$. Đạo hàm không phải là một cấu xạ $D \to C$: đạo hàm của một hàm khả vi không nhất thiết liên tục.
3. Với một tập $A$ mang tôpô rời rạc, các ánh xạ $P_A(U) \to C(U, A)$ gửi $a$ đến ánh xạ hằng có giá trị $a$ tạo thành một cấu xạ $P_A \to C(-, A)$. Các thành phần của nó là đơn ánh trên các tập mở khác rỗng. Trên $U = (0, 1) \cup (2, 3)$, chúng không là toàn ánh, vì một ánh xạ liên tục $U \to A$ có thể nhận một giá trị trên mỗi khoảng.
:::

## Tiền bó trên một không gian hữu hạn

Gói `sheaf` lưu một không gian hữu hạn bằng các tập $U_x$, dưới dạng mặt nạ bit, giống như gói `finitetop` của G1 (@alg:tsp-count). Hàm `Opens` liệt kê các tập mở, hàm `New` dựng một tiền bó, và hàm `Check` kiểm tra @eq:shv-restriction.

::: algorithm alg:shv-presheaf (Lưu một tiền bó trên một không gian hữu hạn)
1. liệt kê các tập mở của $X$, tức các tập con $U$ với $U_x \subseteq U$ với mỗi $x \in U$
2. với mỗi tập mở $U$, gọi $F(U)$ là tập $\{0, \dots, n_U - 1\}$
3. với mỗi cặp tập mở $V \subseteq U$
4. | lưu ánh xạ thu hẹp $F(U) \to F(V)$ dưới dạng danh sách $n_U$ giá trị của nó
5. kiểm tra rằng mỗi ánh xạ từ $U$ đến $U$ là ánh xạ đồng nhất, và rằng thu hẹp từ $U$ về $V$ rồi về $W$ cũng là thu hẹp từ $U$ về $W$
:::

::: lean alg:shv-presheaf
:::

```go file=examples/F6/sheaf/sheaf.go region=presheaf
for i, u := range p.Opens {
    p.Res[i] = make([][]int, n)
    for j, v := range p.Opens {
        if v&^u != 0 {
            continue // v is not a subset of u
        }
        p.Res[i][j] = make([]int, p.Size[i])
        for x := range p.Res[i][j] {
            p.Res[i][j][x] = res(u, v, x)
        }
    }
}
```

Mặt nạ `v&^u` là tập các điểm của $V$ nằm ngoài $U$, nên nó bằng không đúng khi $V \subseteq U$. Với $m$ tập mở và nhiều nhất $n$ phần tử trong mỗi $F(U)$, dòng 5 cần $O(m^3 n)$ bước. Hàm `OpenSubsets` dựng tiền bó $O$, và trên không gian span nó cho các tập có $1$, $2$, $2$, $4$ và $5$ phần tử của @fig:shv-presheaf. Hàm `Constant` dựng $P_A$ với $A = \{0, \dots, k - 1\}$.

::: check chk:shv-presheaves
1. Với không gian rời rạc $X$ có $3$ điểm, $\mathsf{Open}(X)$ có bao nhiêu cấu xạ?
2. Phép gán $U \mapsto \{0, 1\}$ cho mọi tập mở $U$, kể cả $\varnothing$, với các ánh xạ thu hẹp đồng nhất, có là một tiền bó không?
3. Với tiền bó $O$ trên không gian span, những tập mở $W \subseteq X$ nào thu hẹp thành $\{a\}$ trên $\{a, b\}$?
:::
