---
title: "Phức và phép đếm có dấu các mặt"
source: content/D13-posets-lattices-matroids/07-order-complexes/02-ocx-complexes.md
source_hash: "ff4be0ae"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa các đối tượng của chương và phép đếm có dấu các mặt của chúng. Ở đây chưa có tập sắp thứ tự nào. Mục này chứng minh ba quy tắc cho phép đếm: cho một nón, cho một phép nối và cho hai phức được dán với nhau.

Cho $V$ là một tập hữu hạn. Một *phức* trên $V$ là một họ $\Delta$ gồm các tập con của $V$, chứa $\varnothing$ và đóng đối với phép lấy tập con: nếu $F \in \Delta$ và $G \subseteq F$, thì $G \in \Delta$. Các tập của $\Delta$ là các *mặt* của nó. Một mặt $F$ có *số chiều* $\dim F = \lvert F \rvert - 1$, nên mặt rỗng có số chiều $-1$. Một *đỉnh* là một phần tử $v$ với $\{v\} \in \Delta$. Không phải mọi phần tử của $V$ đều phải là một đỉnh. Một *mặt tối đa* là một mặt không nằm trong mặt nào lớn hơn, và $\dim \Delta$ là số chiều lớn nhất của một mặt. Phức là *thuần túy* khi mọi mặt tối đa của nó có cùng số chiều.

Hai phức nhỏ cần được chú ý. Phức $\{\varnothing\}$ có một mặt, là mặt rỗng, và không có đỉnh nào. Mặt tối đa duy nhất của nó là $\varnothing$, và số chiều của nó là $-1$. Phức $\{\varnothing, \{v\}\}$ là một điểm. Trong cuốn sách này, họ không chứa tập nào thì không phải là một phức, vì một phức chứa $\varnothing$. Một số sách chấp nhận họ đó, với $\tilde{\chi} = 0$ [@stanley2012, Section 3.8]; ta không bao giờ cần đến nó.

Với một tập hữu hạn $F$, *đơn hình* $2^F$ là phức gồm mọi tập con của $F$. Với các tập $F_1, \dots, F_m$, phức *sinh bởi* chúng là $\langle F_1, \dots, F_m \rangle$, tức là họ gồm mọi tập con của các tập $F_i$. Với $m = 0$, phức đó là $\{\varnothing\}$. Mỗi phức được sinh bởi các mặt tối đa của nó. Ta vẽ một mặt có số chiều $0$, $1$ hoặc $2$ thành một điểm, một đoạn thẳng hoặc một tam giác tô kín.

::: definition def:ocx-euler (Đặc trưng Euler rút gọn) {lean="none: Mathlib has abstract complexes as `PreAbstractSimplicialComplex`, with nonempty faces only, and no Euler characteristic of a complex; planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $\Delta$ là một phức, và gọi $f_i$ là số các mặt có số chiều $i$ của nó. **Đặc trưng Euler rút gọn** của $\Delta$ là
$$ \tilde{\chi}(\Delta) = \sum_{F \in \Delta} (-1)^{\dim F} = -f_{-1} + f_0 - f_1 + f_2 - \dots . $$
:::

Mặt rỗng luôn cho $f_{-1} = 1$. Vậy $\tilde{\chi}(\{\varnothing\}) = -1$, và một điểm có $\tilde{\chi} = -1 + 1 = 0$. Một tập gồm $k$ điểm có $\tilde{\chi} = k - 1$. Lục giác của @fig:ocx-hexagon có $\tilde{\chi} = -1$. Đặc trưng Euler thông thường của tôpô bỏ mặt rỗng ra ngoài, và nó bằng $\tilde{\chi}(\Delta) + 1$. Trong chương này ta chỉ dùng $\tilde{\chi}$, và ta cố định dấu của nó một lần: một mặt có số chiều $d$ được đếm là $(-1)^d$.

Cho $F$ là một tập khác rỗng có $n$ phần tử. Theo định lý nhị thức, đơn hình $2^F$ có
$$ \tilde{\chi}(2^F) = \sum_{k=0}^{n} \binom{n}{k} (-1)^{k-1} = -(1 - 1)^n = 0 . $$
Với $F = \varnothing$, đơn hình là $\{\varnothing\}$, và tổng bằng $-1$.

Chương trình `examples/D13/ordercomplex` lưu một mặt dưới dạng mặt nạ bit của các đỉnh của nó. Phép đếm của @def:ocx-euler là một vòng lặp.

```go file=examples/D13/ordercomplex/ordercomplex.go region=euler
// Euler returns the reduced Euler characteristic: the sum of (-1)^dim F over all faces F, with dim F = |F| - 1.
// The empty face has dimension -1 and adds -1.
func Euler(c Complex) int {
    e := 0
    for _, f := range c {
        if bits.OnesCount64(f)%2 == 1 {
            e++ // dimension even
        } else {
            e--
        }
    }
    return e
}
```

## Nón và phép nối

Cho $\Delta$ là một phức trên $V$, và cho $a \notin V$. *Nón* trên $\Delta$ với *đỉnh nón* $a$ là phức
$$ a * \Delta = \Delta \cup \{F \cup \{a\} : F \in \Delta\} . $$
Nón trên $\{\varnothing\}$ là một điểm, và nón trên hai điểm là một đường đi có hai đoạn thẳng. Cho $\Gamma$ là một phức thứ hai, trên một tập $W$ rời với $V$. *Phép nối* của $\Delta$ và $\Gamma$ là phức
$$ \Delta * \Gamma = \{F \cup G : F \in \Delta, \ G \in \Gamma\} . $$
Nón $a * \Delta$ là phép nối của $\Delta$ với điểm $\{\varnothing, \{a\}\}$. Phép nối với hai điểm $\{\varnothing, \{a\}, \{b\}\}$ là *phép treo* của $\Delta$. @fig:ocx-cone cho thấy một nón và một phép nối.

::: figure fig:ocx-cone {fig=d13-ocx-cone width=0.85}
Bên trái: nón với đỉnh nón $a$ trên một đường đi có ba đỉnh $1$, $2$, $3$. Nón này có hai tam giác. Bên phải: phép nối của hai điểm $1$, $2$ với hai điểm $3$, $4$. Đó là một chu trình có bốn đoạn thẳng.
:::

::: proposition prop:ocx-cone (Một nón có số đếm bằng không) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Với mỗi phức $\Delta$ và mỗi đỉnh mới $a$, ta có $\tilde{\chi}(a * \Delta) = 0$.
:::

::: proof
Các mặt của $a * \Delta$ đi thành từng cặp $F$ và $F \cup \{a\}$, mỗi cặp ứng với một $F \in \Delta$. Hai mặt của một cặp có số chiều $\dim F$ và $\dim F + 1$, nên các hạng tử của chúng trong $\tilde{\chi}$ triệt tiêu nhau.
:::

::: proposition prop:ocx-join (Quy tắc cho phép nối) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $\Delta$ và $\Gamma$ là các phức trên hai tập rời nhau. Khi đó
$$ \tilde{\chi}(\Delta * \Gamma) = -\tilde{\chi}(\Delta) \, \tilde{\chi}(\Gamma) . $$
:::

::: proof
Các tập đỉnh rời nhau, nên mỗi mặt của $\Delta * \Gamma$ là $F \cup G$ với đúng một cặp $F \in \Delta$, $G \in \Gamma$. Số chiều của mặt đó là
$$ \lvert F \rvert + \lvert G \rvert - 1 = \dim F + \dim G + 1 . $$
Vậy
$$ \tilde{\chi}(\Delta * \Gamma) = \sum_{F \in \Delta} \sum_{G \in \Gamma} (-1)^{\dim F + \dim G + 1} = -\sum_{F \in \Delta} (-1)^{\dim F} \sum_{G \in \Gamma} (-1)^{\dim G} . $$
:::

Hãy kiểm tra dấu trên các trường hợp đặc biệt. Phép nối với $\{\varnothing\}$ lại là $\Delta$, và quy tắc cho $-\tilde{\chi}(\Delta) \cdot (-1) = \tilde{\chi}(\Delta)$. Phép nối với một điểm là một nón, và quy tắc cho $0$, như trong @prop:ocx-cone. Hai điểm có $\tilde{\chi} = 1$, nên một phép treo có $\tilde{\chi} = -\tilde{\chi}(\Delta)$. Phép nối của hai cặp điểm trong @fig:ocx-cone có $\tilde{\chi} = -1 \cdot 1 = -1$, và phép đếm trực tiếp cho $-1 + 4 - 4 = -1$.

## Phép dán

Cho $\Delta$ và $\Gamma$ là các phức trên cùng một tập $V$. Hợp $\Delta \cup \Gamma$ và giao $\Delta \cap \Gamma$ của chúng lại là các phức. Cả hai đều chứa mặt rỗng, vì $\Delta$ và $\Gamma$ chứa mặt rỗng. Giao có thể là $\{\varnothing\}$, khi hai phức không có đỉnh chung nào.

::: proposition prop:ocx-gluing (Quy tắc dán) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Với các phức $\Delta$ và $\Gamma$ trên cùng một tập,
$$ \tilde{\chi}(\Delta \cup \Gamma) + \tilde{\chi}(\Delta \cap \Gamma) = \tilde{\chi}(\Delta) + \tilde{\chi}(\Gamma) . $$
:::

::: proof
Một mặt nằm trong cả hai phức cho hạng tử của nó hai lần ở mỗi vế. Một mặt chỉ nằm trong một phức cho hạng tử của nó một lần ở mỗi vế.
:::

Ví dụ, hãy cắt lục giác tại hai điểm đối diện. Ta được hai đường đi, mỗi đường đi có bốn đỉnh và ba đoạn thẳng. Một đường đi là một nón trên một đường đi nhỏ hơn, nên nó có $\tilde{\chi} = 0$. Hai đường đi gặp nhau tại hai điểm, với $\tilde{\chi} = 1$. Vậy quy tắc dán cho lục giác $\tilde{\chi} = 0 + 0 - 1 = -1$. Hai tam giác tô kín không có đỉnh chung gặp nhau trong $\{\varnothing\}$. Hợp của chúng có $\tilde{\chi} = 0 + 0 - (-1) = 1$, và phép đếm trực tiếp cho $-1 + 6 - 6 + 2 = 1$.

::: check chk:ocx-complexes

1. Tìm $\tilde{\chi}$ của phép treo của lục giác theo hai cách: bằng @prop:ocx-join, và bằng cách đếm các mặt của nó.
2. Những phức $\Delta$ nào có $\Delta * \Delta'$ là một nón cho mọi phức $\Delta'$ trên một tập rời với tập của $\Delta$?
3. Một tam giác tô kín và một đoạn thẳng gặp nhau tại một đỉnh. Dùng @prop:ocx-gluing để tìm $\tilde{\chi}$ của hợp của chúng.
:::
