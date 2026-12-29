---
title: "Radon và Helly"
source: content/G26-convex-geometry/01-helly/04-cvxh-radon-helly.md
source_hash: "f6ca598a"
translator: agent
reviewed_by: ""
---

Bốn điểm trong mặt phẳng có thể nằm theo hai cách (@fig:cvxh-radon). Lấy hình vuông $x_1 = (0, 0)$, $x_2 = (2, 0)$, $x_3 = (0, 2)$ và $x_4 = (2, 2)$. Hệ thức afin của nó là $x_1 - x_2 - x_3 + x_4 = 0$. Các điểm có hệ số dương là $x_1$ và $x_4$, và các điểm còn lại là $x_2$ và $x_3$. Vậy hai đường chéo cắt nhau: $\frac12(x_1 + x_4) = (1, 1) = \frac12(x_2 + x_3)$. Bây giờ lấy tam giác $x_1 = (0, 0)$, $x_2 = (3, 0)$, $x_3 = (1, 3)$ với điểm $x_4 = (1, 1)$ nằm bên trong nó. Hệ thức afin là
$$4x_1 + 2x_2 + 3x_3 - 9x_4 = 0, \qquad 4 + 2 + 3 - 9 = 0.$$
Ở đây một phía chỉ có một điểm, và $x_4 = \frac49 x_1 + \frac29 x_2 + \frac13 x_3$.

::: figure fig:cvxh-radon {fig=g26-cvxh-radon width=0.9}
Hai kiểu phân hoạch Radon của bốn điểm trong mặt phẳng. Trái: các đỉnh của một hình vuông chia thành hai đường chéo, cắt nhau tại $(1, 1)$. Phải: điểm $x_4 = (1, 1)$ bên trong tam giác $x_1 x_2 x_3$ là điểm duy nhất ở phía của nó.
:::

::: theorem thm:cvxh-radon (Định lý Radon) {lean="none: Mathlib có kết quả này dưới tên Convex.radon_partition"}
Cho $x_1, \dots, x_m$ là các điểm của $\mathbb{R}^n$ với $m \ge n + 2$, và cho phép các điểm trùng nhau. Khi đó có một phân hoạch $\{1, \dots, m\} = I \cup J$ thành hai tập rời nhau với
$$\operatorname{conv}\{x_i : i \in I\} \cap \operatorname{conv}\{x_j : j \in J\} \ne \varnothing.$$
Cho $m = n + 2$, và giả sử $n + 1$ điểm bất kỳ trong số đó độc lập afin. Khi đó cặp $\{I, J\}$ và điểm chung của hai bao lồi là duy nhất.
:::

Phân hoạch này là một **phân hoạch Radon**, và một điểm chung của hai bao lồi là một điểm Radon. Định lý là **định lý Radon**.

::: proof
Theo @lem:cvxh-affine-relation các điểm có một hệ thức afin $(\mu_i)$ với không phải mọi $\mu_i = 0$. Gọi $I$ là tập các $i$ với $\mu_i > 0$, và $J$ là phần còn lại. Vì $\sum_i \mu_i = 0$ và $\mu \ne 0$, tập $I$ khác rỗng, và $s = \sum_{i \in I} \mu_i > 0$. Hệ thức nói rằng $\sum_{i \in I} \mu_i x_i = \sum_{j \in J} (-\mu_j) x_j$, và $\sum_{j \in J} (-\mu_j) = s$. Vậy điểm
$$p = \sum_{i \in I} \frac{\mu_i}{s} x_i = \sum_{j \in J} \frac{-\mu_j}{s} x_j$$
nằm trong cả hai bao lồi.

Bây giờ cho $m = n + 2$ với giả thiết về $n + 1$ điểm. Ánh xạ $\mu \mapsto \sum_i \mu_i (x_i, 1)$ từ $\mathbb{R}^{n+2}$ vào $\mathbb{R}^{n+1}$ là tuyến tính. Ảnh của nó chứa $n + 1$ vectơ độc lập tuyến tính, nên hạt nhân của nó có số chiều $1$ theo @thm:rank-nullity-maps. Hạt nhân là tập các hệ thức afin. Một hệ thức $\mu \ne 0$ có mọi $\mu_i \ne 0$, vì nếu không thì $n + 1$ trong số các điểm sẽ có một hệ thức. Cho $\{I', J'\}$ là một phân hoạch Radon với một điểm chung $q = \sum_{I'} \alpha_i x_i = \sum_{J'} \beta_j x_j$, hai tổ hợp lồi. Đặt $\nu_i = \alpha_i$ với $i \in I'$ và $\nu_j = -\beta_j$ với $j \in J'$. Khi đó $\nu$ là một hệ thức afin, và $\nu \ne 0$, nên $\nu = c\mu$ với $c \ne 0$. Do đó mọi $\nu_i \ne 0$, và $I'$ là tập các chỉ số tại đó $c\mu_i > 0$. Vậy $I' = I$ hoặc $I' = J$, và các hệ số $\alpha_i$ là $\mu_i/s$ hoặc $-\mu_j/s$. Do đó $q = p$.
:::

Không có giả thiết về $n + 1$ điểm, phân hoạch không nhất thiết duy nhất. Ba điểm $x_1 = 0$, $x_2 = 0$ và $x_3 = 1$ trên một đường thẳng cho phép các phân hoạch $\{x_1\} \cup \{x_2, x_3\}$ và $\{x_2\} \cup \{x_1, x_3\}$.

Chương trình tìm hệ thức như trong @sec:cvxh-caratheodory và chia các điểm theo dấu.

```go file=examples/G26/helly/helly.go region=radon
// Radon returns a partition of the indices of pts into pos and rest and a
// point p in the hulls of both parts. The indices i with c_i > 0 form
// pos, and p = sum_{c_i>0} c_i pts[i] / sum_{c_i>0} c_i. It returns
// ok = false when the points are affinely independent.
func Radon(pts []Vec) (pos, rest []int, p Vec, ok bool) {
    c := AffineRelation(pts)
    if c == nil {
        return nil, nil, nil, false
    }
    s := new(big.Rat)
    p = make(Vec, len(pts[0]))
    for j := range p {
        p[j] = new(big.Rat)
    }
    for i, ci := range c {
        if ci.Sign() <= 0 {
            rest = append(rest, i)
            continue
        }
        pos = append(pos, i)
        s.Add(s, ci)
        for j := range p {
            p[j].Add(p[j], new(big.Rat).Mul(ci, pts[i][j]))
        }
    }
    for j := range p {
        p[j].Quo(p[j], s)
    }
    return pos, rest, p, true
}
```

Với hình vuông, nó lại tìm được điểm $(1, 1)$, và với tam giác có điểm bên trong, nó tìm được $(1, 1)$ là điểm duy nhất ở phía của nó.

## Định lý Helly

Xét bốn tập lồi $C_1, \dots, C_4$ trong mặt phẳng, mà ba tập bất kỳ trong số chúng có điểm chung. Với mỗi $i$, chọn một điểm $x_i$ trong ba tập $C_j$ với $j \ne i$. Bốn điểm có một phân hoạch Radon, chẳng hạn $\{x_1, x_3\}$ và $\{x_2, x_4\}$, và một điểm Radon $p$ (@fig:cvxh-helly). Cả $x_1$ và $x_3$ đều nằm trong $C_2$ và trong $C_4$, nên đoạn thẳng nối chúng cũng nằm ở đó, và $p \in C_2 \cap C_4$. Tương tự, $p \in C_1 \cap C_3$. Vậy $p$ nằm trong cả bốn tập.

::: figure fig:cvxh-helly {fig=g26-cvxh-helly width=0.6}
Chứng minh định lý Helly cho bốn tập trong mặt phẳng. Điểm $x_i$ nằm trong mọi tập, có thể trừ $C_i$. Bốn tam giác là các tập $C_i = \operatorname{conv}\{x_j : j \ne i\}$, các tập lồi nhỏ nhất mà chứng minh cho phép. Các cạnh của chúng được vẽ lùi vào trong một chút, để có thể thấy được tất cả. Điểm Radon $p$ của bốn điểm nằm trong cả bốn tam giác.
:::

::: theorem thm:cvxh-helly (Định lý Helly) {lean="none: Mathlib có kết quả này dưới tên Convex.helly_theorem"}
Cho $C_1, \dots, C_m$ là các tập lồi trong $\mathbb{R}^n$ với $m \ge n + 1$. Giả sử $n + 1$ tập bất kỳ trong số chúng có một điểm chung. Khi đó cả $m$ tập có một điểm chung.
:::

Đây là **định lý Helly về tập lồi**. Các tập không cần đóng hay bị chặn.

::: proof
Ta quy nạp theo $m$. Với $m = n + 1$, khẳng định chính là giả thiết. Cho $m \ge n + 2$. Mỗi $m - 1$ tập trong số đó thỏa giả thiết, nên theo giả thiết quy nạp chúng có một điểm chung. Với mỗi $i$, chọn một điểm
$$x_i \in \bigcap_{j \ne i} C_j.$$
Một số điểm này có thể trùng nhau. Theo @thm:cvxh-radon có một phân hoạch $I \cup J$ của các chỉ số và một điểm $p$ nằm trong cả hai bao lồi. Cố định $k$. Nếu $k \notin I$, thì $x_i \in C_k$ với mọi $i \in I$, và $p \in \operatorname{conv}\{x_i : i \in I\} \subseteq C_k$, vì $C_k$ là tập lồi. Nếu $k \in I$, thì $k \notin J$, và tương tự $p \in C_k$. Vậy $p$ nằm trong mọi tập.
:::

Mỗi giả thiết đều cần thiết.

- Tính lồi: các tập $\{0, 1\}$, $\{1, 2\}$ và $\{0, 2\}$ trong $\mathbb{R}$ cắt nhau từng đôi một, nhưng cả ba thì không.
- Hữu hạn tập: các nửa đường thẳng đóng $[k, \infty)$ với $k = 1, 2, \dots$ là tập lồi, và hữu hạn tập bất kỳ trong số chúng có điểm chung, nhưng không có điểm nào nằm trong tất cả.

Với các họ vô hạn, chỉ cần một tập compact và các tập còn lại đóng.

::: corollary cor:cvxh-helly-infinite (Định lý Helly cho họ vô hạn) {lean="none: Mathlib có dạng compact dưới tên Convex.helly_theorem_compact"}
Cho $\mathcal{F}$ là một họ các tập lồi đóng trong $\mathbb{R}^n$ có ít nhất $n + 1$ phần tử, và cho một phần tử $K$ của họ là tập compact. Giả sử $n + 1$ phần tử bất kỳ của $\mathcal{F}$ có một điểm chung. Khi đó mọi phần tử của $\mathcal{F}$ có một điểm chung.
:::

::: proof
Mỗi họ con hữu hạn có một điểm chung. Nếu họ con có ít nhất $n + 1$ phần tử, đây là @thm:cvxh-helly. Nếu nó có ít hơn, ta thêm các phần tử khác cho đến khi có đủ $n + 1$, và các phần tử này có điểm chung.

Giả sử không có điểm nào nằm trong mọi phần tử. Khi đó mỗi $x \in K$ nằm ngoài một phần tử $C$ nào đó. Vậy các tập $K \setminus C$ với $C \in \mathcal{F}$ phủ $K$. Chúng mở trong $K$, vì mỗi $C$ là tập đóng. Tập $K$ compact theo dãy, nên theo @thm:cpt-sequential-equivalence nó compact đối với các phủ mở. Do đó hữu hạn tập trong số này phủ $K$, chẳng hạn $K \setminus C_1, \dots, K \setminus C_p$. Khi đó $K \cap C_1 \cap \dots \cap C_p = \varnothing$. Điều này mâu thuẫn với đoạn đầu.
:::

Ở đây tính đóng của các tập còn lại cũng cần thiết. Lấy $K = [0, 1]$ và các tập $(0, 1/k]$. Hữu hạn tập bất kỳ trong số chúng có điểm chung, nhưng tất cả chúng không có điểm chung.

::: check chk:cvxh-radon-helly

1. Tìm một hệ thức afin của các điểm $0$, $2$ và $5$ trên đường thẳng, phân hoạch Radon và điểm Radon.
2. Ba cạnh của một tam giác là các tập lồi, và hai cạnh bất kỳ cắt nhau. Vì sao điều này không mâu thuẫn với @thm:cvxh-helly?
3. Vì sao các nửa đường thẳng $[k, \infty)$ không mâu thuẫn với @cor:cvxh-helly-infinite?
:::
