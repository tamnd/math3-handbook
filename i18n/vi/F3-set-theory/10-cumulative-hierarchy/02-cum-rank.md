---
title: Hạng và tiên đề chính quy
source: content/F3-set-theory/10-cumulative-hierarchy/02-cum-rank.md
source_hash: "7fd251e9"
translator: agent
reviewed_by: ""
---

Mỗi tập có xuất hiện ở một tầng nào đó không? Các tầng được dựng từ tập rỗng, nên một tập có một dây giảm vô hạn $x_0 \ni x_1 \ni x_2 \ni \dots$ không bao giờ có thể xuất hiện. Tiên đề chính quy (@def:zfc-foundation) loại trừ những dây như thế, và mục này chỉ ra rằng nó đúng là điều ta cần. Chứng minh nhìn vào các phần tử của $x$, các phần tử của chúng, và cứ thế đi xuống.

::: definition def:cum-transitive-closure (Bao đóng bắc cầu)
Cho $x$ là một tập. Định nghĩa $x_0 = x$ và $x_{n+1} = \bigcup x_n$ bằng đệ quy theo $n$. **Bao đóng bắc cầu** của $x$ là tập $\operatorname{TC}(x) = \bigcup_{n \in \omega} x_n$.
:::

::: lean def:cum-transitive-closure
:::

Các tập $x_n$ tồn tại theo định lý đệ quy của Chương 2 (@thm:zrel-recursion), và hợp tồn tại theo tiên đề thay thế và tiên đề hợp. Vậy $\operatorname{TC}(x)$ chứa các phần tử của $x$, các phần tử của các phần tử, và cứ thế. Nó là bắc cầu: nếu $z \in y \in x_n$ thì $z \in x_{n+1}$. Nó chứa $x$, vì $x = x_0$. Nó là tập nhỏ nhất như thế. Nếu $T$ bắc cầu và $x \subseteq T$ thì bằng quy nạp mỗi $x_n \subseteq T$, nên $\operatorname{TC}(x) \subseteq T$. Một tập bắc cầu là bao đóng bắc cầu của chính nó. @fig:cum-transitive-closure cho một ví dụ.

::: figure fig:cum-transitive-closure {fig=f3-cum-transitive-closure width=0.85}
Tập $x = \{\{\{\emptyset\}\}, 2\}$ dưới dạng cây, với $2 = \{\emptyset, \{\emptyset\}\}$. Bao đóng bắc cầu $\operatorname{TC}(x)$ là tập các nút dưới gốc: $\{\emptyset\}$, $\{\{\emptyset\}\}$, $2$ và $\emptyset$. Các nút dưới gốc được tô màu. Các tập bằng nhau treo ở những chỗ khác nhau là một phần tử của $\operatorname{TC}(x)$.
:::

::: theorem thm:cum-foundation-hierarchy (Tiên đề chính quy đặt mỗi tập vào một tầng)
Dưới các tiên đề của ZF, mỗi tập là một phần tử của một tầng $V_\alpha$ nào đó. Vậy $V$ là lớp mọi tập.
:::

::: proof
Giả sử có một tập $x$ không nằm trong tầng nào. Đặt $T = \operatorname{TC}(\{x\})$, một tập bắc cầu với $x \in T$. Theo tiên đề tách, $Y = \{z \in T : z \text{ không nằm trong tầng nào}\}$ là một tập, và $x \in Y$. Theo tiên đề chính quy, $Y$ có một phần tử $z$ với $z \cap Y = \emptyset$. Mỗi $w \in z$ thuộc $T$, vì $T$ bắc cầu, và $w \notin Y$. Vậy mỗi $w \in z$ nằm trong một tầng nào đó; đặt $\alpha_w$ là $\alpha$ nhỏ nhất với $w \in V_\alpha$. Theo tiên đề thay thế, $\alpha = \sup\{\alpha_w : w \in z\}$ tồn tại. Khi đó $w \in V_{\alpha_w} \subseteq V_\alpha$ với mỗi $w \in z$, theo @prop:cum-stage-transitive. Vậy $z \subseteq V_\alpha$, và $z \in V_{\alpha + 1}$. Điều này mâu thuẫn với $z \in Y$.
:::

::: lean thm:cum-foundation-hierarchy
:::

Mỗi tập xuất hiện ở một tầng đầu tiên, và ta đo tập đó bằng tầng này.

::: definition def:cum-rank (Hạng)
**Hạng** của một tập $x$, ký hiệu $\operatorname{rank}(x)$, là số thứ tự $\alpha$ nhỏ nhất với $x \subseteq V_\alpha$.
:::

::: lean def:cum-rank
:::

Số $\alpha$ nhỏ nhất tồn tại theo @thm:cum-foundation-hierarchy: nếu $x \in V_\beta$ thì $x \subseteq V_\beta$ vì $V_\beta$ bắc cầu. Vì $x \subseteq V_\alpha$ nghĩa là $x \in V_{\alpha + 1}$, hạng của $x$ cũng là $\alpha$ nhỏ nhất với $x \in V_{\alpha + 1}$. Mathlib dùng định nghĩa này, như Mục 10.7 chỉ ra. Ví dụ, $\operatorname{rank}(\emptyset) = 0$ và $\operatorname{rank}(\{\emptyset\}) = 1$. @fig:cum-rank đánh dấu các hạng trong một tập nhỏ.

::: figure fig:cum-rank {fig=f3-cum-rank width=0.85}
Một tập và các phần tử của nó đặt ở độ cao bằng hạng của chúng. Một đường nối mỗi tập với các phần tử của nó. Hạng của mỗi tập lớn hơn một so với hạng lớn nhất của một phần tử, và tập $\{3, \{\{\emptyset\}\}\}$ ở trên cùng có hạng $4$.
:::

::: proposition prop:cum-rank-properties (Các tính chất của hạng)
Với mọi tập $x$, $y$ và mỗi số thứ tự $\alpha$:

1. $x \in V_\alpha$ đúng khi $\operatorname{rank}(x) < \alpha$; vậy $V_\alpha = \{x : \operatorname{rank}(x) < \alpha\}$;
2. nếu $y \in x$ thì $\operatorname{rank}(y) < \operatorname{rank}(x)$;
3. $\operatorname{rank}(x) = \sup\{\operatorname{rank}(y) + 1 : y \in x\}$;
4. $\operatorname{rank}(\alpha) = \alpha$.
:::

::: proof
Phần 1. Nếu $\operatorname{rank}(x) = \beta < \alpha$ thì $x \in V_{\beta + 1} \subseteq V_\alpha$. Ngược lại, cho $x \in V_\alpha$, và đặt $\beta$ là số thứ tự nhỏ nhất với $x \in V_\beta$. Khi đó $\beta$ không phải $0$, và không phải một số thứ tự giới hạn, vì một phần tử của một hợp $\bigcup_{\gamma < \beta} V_\gamma$ nằm trong một tầng sớm hơn. Vậy $\beta = \gamma + 1$, với $x \subseteq V_\gamma$, và $\operatorname{rank}(x) \le \gamma < \beta \le \alpha$.

Phần 2. Đặt $\alpha = \operatorname{rank}(x)$. Khi đó $y \in x \subseteq V_\alpha$, nên $\operatorname{rank}(y) < \alpha$ theo phần 1.

Phần 3. Đặt $\alpha$ là cận trên nhỏ nhất đó. Theo phần 2, $\operatorname{rank}(y) + 1 \le \operatorname{rank}(x)$ với mỗi $y \in x$, nên $\alpha \le \operatorname{rank}(x)$. Ngược lại, mỗi $y \in x$ có $\operatorname{rank}(y) < \alpha$, nên $y \in V_\alpha$ theo phần 1, và $x \subseteq V_\alpha$. Vậy $\operatorname{rank}(x) \le \alpha$.

Phần 4. Bằng quy nạp theo $\alpha$ và phần 3, $\operatorname{rank}(\alpha) = \sup\{\beta + 1 : \beta < \alpha\} = \alpha$.
:::

::: lean prop:cum-rank-properties
:::

Phần 4 chỉ ra rằng $V$ chứa mỗi số thứ tự. Vậy $V$ không phải là một tập, theo nghịch lý Burali-Forti của Chương 3. Phần 3 tính hạng từ hạng của các phần tử, không nhắc đến các tầng. Với một tập hữu hạn di truyền, cho bởi mã Ackermann của nó, đây là một phép đệ quy ngắn.

::: algorithm alg:cum-rank (Hạng của một tập được mã hóa)
1. đầu vào: mã Ackermann $x$ của một tập hữu hạn di truyền
2. $r \gets 0$
3. với mỗi bit $y$ được bật trong $x$:
4. | $r \gets \max(r, \operatorname{rank}(y) + 1)$
5. xuất ra $r$
:::

```go file=examples/F3/hfset/cum.go region=rank
r := 0 // the supremum of the empty set
for _, y := range Members(x) {
    if s := Rank(y) + 1; s > r {
        r = s // rank(x) = sup{rank(y) + 1 : y ∈ x}
    }
}
return r
```

Mỗi phần tử của $x$ có mã nhỏ hơn $x$, nên phép đệ quy dừng. Một phần tử $y$ của $x$ có mã nhỏ hơn độ dài bit của $x$, và bằng quy nạp $\operatorname{rank}(x)$ không vượt quá độ dài bit của $x$. Các phép kiểm thử kiểm tra chặn này với mọi mã nhỏ hơn $65536$. Chúng cũng kiểm tra @prop:cum-rank-properties, phần 1: mã $x$ là một tập con của $V_{\operatorname{rank}(x)}$ và không phải của tầng nào nhỏ hơn. Bao đóng bắc cầu của một tập được mã hóa đến từ một phép tìm kiếm gom các phần tử của các phần tử.

::: algorithm alg:cum-transitive-closure (Bao đóng bắc cầu của một tập được mã hóa)
1. đầu vào: mã $x$ của một tập hữu hạn di truyền
2. $t \gets x$; $s \gets$ danh sách các phần tử của $x$
3. trong khi $s$ khác rỗng:
4. | lấy một mã $y$ ra khỏi $s$
5. | với mỗi phần tử $z$ của $y$ với $z \notin t$:
6. | | thêm $z$ vào $t$ và vào $s$
7. xuất ra $t$
:::

```go file=examples/F3/hfset/cum.go region=closure
tc := x
todo := Members(x)
for len(todo) > 0 {
    y := todo[len(todo)-1]
    todo = todo[:len(todo)-1]
    for _, z := range Members(y) {
        if !In(z, tc) { // z is a member of a member: put it in
            tc |= 1 << z
            todo = append(todo, z)
        }
    }
}
return tc
```

Chương 4 đã tính hạng của một quan hệ bị chặn dưới tốt hữu hạn bằng @alg:tfr-rank. Quan hệ thuộc trên một tập bắc cầu là một quan hệ như thế, và hạng của nó là hạng của mục này. Các phép kiểm thử kiểm tra rằng hai chương trình cho cùng kết quả: với mỗi mã $x$ nhỏ hơn $4096$, chúng áp dụng @alg:tfr-rank cho $\in$ trên $\operatorname{TC}(x)$.

*Không có tiên đề chính quy.* Chứng minh của @thm:cum-foundation-hierarchy là chỗ duy nhất ta dùng tiên đề chính quy. Không có nó, lớp $\mathrm{WF} = \bigcup_\alpha V_\alpha$ các tập bị chặn dưới tốt có thể nhỏ hơn vũ trụ. Mỗi tiên đề của ZF vẫn đúng khi ta đọc các lượng từ của nó chỉ trên $\mathrm{WF}$, kể cả tiên đề chính quy. Vậy nếu ZF không có tiên đề chính quy là phi mâu thuẫn thì ZF cũng vậy [@kunen2011]. Do đó tiên đề chính quy không thêm nguy cơ nào dẫn tới mâu thuẫn.

::: check chk:cum-rank
1. Tìm hạng của $\{\{\emptyset\}\}$, $\{\emptyset, \{\{\emptyset\}\}\}$ và $\omega$.
2. Tìm $\operatorname{TC}(\{\{\{\emptyset\}\}\})$.
3. Nếu $\operatorname{rank}(x) = 5$ thì những tầng nào chứa $x$?
:::
