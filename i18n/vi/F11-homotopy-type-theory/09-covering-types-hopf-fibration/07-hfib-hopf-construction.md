---
title: "Phép dựng Hopf"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/07-hfib-hopf-construction.md
source_hash: "67e11c58"
translator: agent
reviewed_by: ""
---

Một họ trên một phép treo $\Sigma A$ gồm một kiểu trên mỗi cực và một tương đương dọc theo mỗi kinh tuyến. Nếu $A$ là một H-không gian, ta có thể lấy chính $A$ trên cả hai cực, và lấy phép tịnh tiến trái bởi $a$ dọc theo $\mathrm{merid}(a)$. Khi đó bổ đề làm phẳng tính không gian toàn phần. Mục này thực hiện kế hoạch đó.

::: theorem thm:hfib-hopf-construction (Phép dựng Hopf) {lean="none: Lean has no higher inductive types, and univalence is false in Lean, so families over a suspension have no such description there"}
Cho $(A, e, \mu, l, r)$ là một H-không gian với $A : \mathcal{U}_i$, và giả sử mỗi phép tịnh tiến trái và mỗi phép tịnh tiến phải là một tương đương. Chẳng hạn, $A$ có thể là một kiểu $0$-liên thông (@prop:hfib-translations).

1. Có một họ $H : \Sigma A \to \mathcal{U}_i$ với $H(\mathrm{N}) \equiv A$, $H(\mathrm{S}) \equiv A$ và, với mỗi $a, u : A$, một đường
$$ \mathrm{transport}^H(\mathrm{merid}(a), u) = \mu(a, u) . $$
2. Có một tương đương $\sum_{x : \Sigma A} H(x) \simeq A * A$.

Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$, và tính ngoại diên của hàm.
:::

Họ $H$ là **phép dựng Hopf** trên $A$. Không gian toàn phần $\sum_x H(x)$ đi kèm với phép chiếu $\mathrm{pr}_1$ tới $\Sigma A$, và thớ của phép chiếu này trên mỗi cực là $A$ theo @prop:eqvt-fibre-projection. @fig:hfib-construction cho thấy họ này và không gian toàn phần của nó.

::: proof
Kế hoạch của chứng minh có hai bước. Dữ liệu cho bổ đề làm phẳng cho $H$ và phần 1. Sau đó một tương đương giữa các span, với một ánh xạ trượt ở giữa, biến đối tích thớ của bổ đề làm phẳng thành phép nối.

Bước 1 (dữ liệu cho bổ đề làm phẳng). Phép treo là đối tích thớ của $\mathbf{1} \leftarrow A \rightarrow \mathbf{1}$ (@def:hits-suspension). Đặt $P_B(\star) := A$ và $P_C(\star) := A$. Với $a : A$, gọi $e_a : A \simeq A$ là phép tịnh tiến trái $\mu(a, -)$ kèm chứng minh rằng nó là một tương đương. Như trong @thm:hits-flattening, đặt
$$ H := \mathrm{rec}(P_B, P_C, \lambda a.\, \mathrm{ua}(e_a)) : \Sigma A \to \mathcal{U}_i . $$
Đệ quy trên một đối tích thớ cho $H(\mathrm{N}) \equiv P_B(\star) \equiv A$ và $H(\mathrm{S}) \equiv A$. Phép vận chuyển dọc theo $\mathrm{glue}(a) \equiv \mathrm{merid}(a)$ là $e_a$, chỉ sai khác đường $\tau_a$ của @sec:hits-flattening. Đó là phần 1.

Bước 2 (ánh xạ trượt). Bổ đề làm phẳng cho một tương đương từ $\sum_x H(x)$ tới đối tích thớ của span toàn phần
$$ \textstyle \sum_{t : \mathbf{1}} A \xleftarrow{\ \tilde f\ } \sum_{a : A} A \xrightarrow{\ \tilde g\ } \sum_{t : \mathbf{1}} A, \qquad \tilde f(a, u) := (\star, u), \quad \tilde g(a, u) := (\star, \mu(a, u)) . $$
Phép nối $A * A$ là đối tích thớ của $A \xleftarrow{\mathrm{pr}_1} A \times A \xrightarrow{\mathrm{pr}_2} A$ (@def:hits-join-wedge-cofiber). Ta đưa ra một tương đương giữa các span cho @prop:hits-pushout-equivalence. Lấy cả $\beta$ và $\gamma$ là phép chiếu $(\star, u) \mapsto u$. Nó là một tương đương, với nghịch đảo $u \mapsto (\star, u)$ và hai đồng luân là $\mathrm{refl}$ sau khi quy nạp trên $\mathbf{1}$. Ở giữa, đặt
$$ \alpha(a, u) := (u, \mu(a, u)) . $$
Ánh xạ $\alpha$ này là hợp thành của phép đổi chỗ $(a, u) \mapsto (u, a)$ và ánh xạ $(u, a) \mapsto (u, \mu(a, u))$. Ánh xạ thứ hai là $\mathrm{tot}(\rho)$ với $\rho_u := \mu(-, u)$, phép tịnh tiến phải bởi $u$. Mỗi $\rho_u$ là một tương đương theo giả thiết, nên $\mathrm{tot}(\rho)$ là một tương đương theo @thm:eqvt-total. Vậy $\alpha$ là một tương đương. Cả hai hình vuông giao hoán nhờ $\mathrm{refl}$:
$$ \beta(\tilde f(a, u)) \equiv u \equiv \mathrm{pr}_1(\alpha(a, u)), \qquad \gamma(\tilde g(a, u)) \equiv \mu(a, u) \equiv \mathrm{pr}_2(\alpha(a, u)) . $$
@prop:hits-pushout-equivalence cho một tương đương giữa hai đối tích thớ. Hợp thành của nó với tương đương của bổ đề làm phẳng là phần 2.
:::

::: figure fig:hfib-construction {fig=f11-hfib-construction width=0.9}
Phép dựng Hopf. Ở bên trái là phép treo $\Sigma A$ với thớ $A$ trên mỗi cực và kinh tuyến $\mathrm{merid}(a)$; dọc theo kinh tuyến này, thớ di chuyển theo $\mu(a, -)$. Ở bên phải là không gian toàn phần dưới dạng phép nối $A * A$: điểm $(\mathrm{N}, u)$ đi tới $\mathrm{inl}(u)$, điểm $(\mathrm{S}, v)$ đi tới $\mathrm{inr}(v)$, và đoạn trên $\mathrm{merid}(a)$ xuất phát từ $u$ trở thành $\mathrm{glue}(u, \mu(a, u))$.
:::

Trong chứng minh, các phép tịnh tiến trái làm cho $H$ là một họ, và các phép tịnh tiến phải làm cho ánh xạ trượt $\alpha$ là một tương đương. Với một phép nhân mà chỉ các phép tịnh tiến trái là tương đương, ta vẫn có họ $H$, nhưng chứng minh không nói gì về không gian toàn phần của nó.

::: example ex:hfib-xor (Phép dựng trên hai điểm)
Lấy H-không gian $(\mathbf{2}, \text{xor}, 0_{\mathbf{2}})$ của @sec:hfib-h-spaces. Các phép tịnh tiến của nó là tương đương, nên @thm:hfib-hopf-construction cho một họ $H$ trên $\Sigma \mathbf{2}$ với thớ $\mathbf{2}$ trên cả hai cực. Phép vận chuyển dọc theo $\mathrm{merid}(0_{\mathbf{2}})$ là ánh xạ đồng nhất, và phép vận chuyển dọc theo $\mathrm{merid}(1_{\mathbf{2}})$ là phép đổi chỗ. Không gian toàn phần là $\mathbf{2} * \mathbf{2}$, với bốn điểm $\mathrm{inl}(u)$, $\mathrm{inr}(v)$ và bốn đường $\mathrm{glue}(u, v)$. Các đường này tạo thành một chu trình
$$ \mathrm{inl}(0) \to \mathrm{inr}(0) \leftarrow \mathrm{inl}(1) \to \mathrm{inr}(1) \leftarrow \mathrm{inl}(0) . $$
Trên $\mathrm{merid}(a)$ là các đường $\mathrm{glue}(u, \mathrm{xor}(a, u))$, hai đường cho mỗi $a$. Vậy phép chiếu quấn chu trình gồm bốn đường hai vòng quanh chu trình $\Sigma \mathbf{2}$ gồm hai đường. Chương trình dưới đây dựng đồ thị này, và bài kiểm thử kiểm tra rằng nó là một chu trình đi qua cả bốn điểm và có hai cạnh trên mỗi kinh tuyến. Giống như mỗi mô hình hữu hạn trong chương này, nó cho thấy một ví dụ và không chứng minh định lý nào của lý thuyết kiểu. @exr:hfib-xor-double đồng nhất $H$ với phủ hai lá của đường tròn.
:::

```go file=examples/F11/coverings/coverings.go region=xor
// XorJoin returns the join 2 * 2 with the map to the suspension of 2 from the Hopf construction of (2, xor, 0), as
// a graph. The vertices are inl(u) = u and inr(v) = 2 + v, and the edge glue(a, u) joins inl(u) to inr(xor(a, u)),
// after the shear (a, u) -> (u, xor(a, u)). The suspension has the vertices N = 0 and S = 1 and the edges merid(a).
// The map sends inl(u) to N, inr(v) to S, and the edge glue(a, u) to merid(a).
func XorJoin() (edges [][2]int, overEdge []int) {
    for a := range 2 {
        for u := range 2 {
            edges = append(edges, [2]int{u, 2 + (a ^ u)})
            overEdge = append(overEdge, a)
        }
    }
    return edges, overEdge
}
```

::: check chk:hfib-hopf-construction

1. Các phép tịnh tiến nào làm cho $H$ là một họ, và các phép tịnh tiến nào làm cho $\alpha$ là một tương đương?
2. Trong @ex:hfib-xor, hai đường nào của $\mathbf{2} * \mathbf{2}$ nằm trên $\mathrm{merid}(1_{\mathbf{2}})$?
3. Vì sao hai hình vuông ở bước 2 giao hoán nhờ $\mathrm{refl}$ chứ không chỉ sai khác một đường?
:::
