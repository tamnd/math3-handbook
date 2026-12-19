---
title: Mô hình hạng thức
source: content/F2-logic/07-first-order-completeness/04-henk-term-model.md
source_hash: "d64f1f68"
translator: agent
reviewed_by: ""
---

Bước thứ ba dựng một cấu trúc từ lý thuyết. Một cấu trúc cần các phần tử, còn một lý thuyết chỉ cho ta các ký hiệu. Ý tưởng của Henkin là dùng chính các hạng thức đóng làm phần tử. Hai hạng thức đóng phải cho cùng một phần tử khi lý thuyết chứng minh được chúng bằng nhau, nên miền là một tập gồm các lớp hạng thức đóng.

## Đẳng thức chứng minh được giữa các hạng thức đóng

Trong mục này $T$ là một lý thuyết trong một ngôn ngữ $\mathcal{L}'$ có ít nhất một ký hiệu hằng, để có các hạng thức đóng. Viết $C$ cho tập các hạng thức đóng của $\mathcal{L}'$. Với một hạng thức đóng $t$ và một cấu trúc $\mathfrak{A}$, giá trị $t^{\mathfrak{A}}[s]$ không phụ thuộc vào phép gán $s$, vì $t$ không có biến, và ta viết $t^{\mathfrak{A}}$ cho giá trị đó.

::: definition def:henk-closed-term (Đẳng thức chứng minh được giữa các hạng thức đóng)
Với các hạng thức đóng $t$ và $u$ của $\mathcal{L}'$, đặt $t \sim_T u$ nếu $T \vdash t = u$.
:::

::: lean def:henk-closed-term
:::

::: proposition prop:henk-congruence (Đẳng thức chứng minh được là một quan hệ tương đẳng)
1. Quan hệ $\sim_T$ là một quan hệ tương đương trên $C$ (@def:equivalence-relation).
2. Cho $f$ là một ký hiệu hàm $n$ ngôi, và cho $t_i \sim_T u_i$ với $i = 1, \dots, n$. Khi đó $f(t_1, \dots, t_n) \sim_T f(u_1, \dots, u_n)$.
3. Cho $R$ là một ký hiệu quan hệ $n$ ngôi, và cho $t_i \sim_T u_i$ với $i = 1, \dots, n$. Khi đó $T \vdash R(t_1, \dots, t_n)$ khi và chỉ khi $T \vdash R(u_1, \dots, u_n)$.
:::

::: proof
1. Tính phản xạ là quy tắc ${=}\mathrm{I}$. Tính đối xứng và tính bắc cầu là các phần của @prop:fnd-equality-derived: từ các phép suy dẫn của $t = u$ và $u = v$ từ $T$, ta có các phép suy dẫn của $u = t$ và $t = v$ từ $T$.
2. và 3. Đây là các phần về tính tương đẳng của @prop:fnd-equality-derived, áp dụng cho $n$ phép suy dẫn của $t_i = u_i$ từ $T$. Với phần 3, chiều ngược lại dùng tính đối xứng.
:::

::: lean prop:henk-congruence
:::

Một quan hệ có các phần 2 và 3 là một *quan hệ tương đẳng*: nó tôn trọng các ký hiệu hàm và ký hiệu quan hệ. Các phần này làm cho định nghĩa tiếp theo không phụ thuộc vào tên mà ta chọn cho các lớp.

::: definition def:henk-term-model (Mô hình hạng thức)
**Mô hình hạng thức** của $T$ là cấu trúc $\mathfrak{A}_T$ gồm các phần sau. Viết $[t]$ cho lớp của $t$ theo $\sim_T$.

1. Miền là tập thương $C / {\sim_T}$ (@def:quotient-set).
2. Với một ký hiệu hằng $c$, $c^{\mathfrak{A}_T} = [c]$.
3. Với một ký hiệu hàm $n$ ngôi $f$, $f^{\mathfrak{A}_T}([t_1], \dots, [t_n]) = [f(t_1, \dots, t_n)]$.
4. Với một ký hiệu quan hệ $n$ ngôi $R$, $([t_1], \dots, [t_n]) \in R^{\mathfrak{A}_T}$ khi và chỉ khi $T \vdash R(t_1, \dots, t_n)$.
:::

::: lean def:henk-term-model
:::

::: proposition prop:henk-well-defined (Mô hình hạng thức xác định tốt)
1. Các phần 3 và 4 của @def:henk-term-model không phụ thuộc vào các hạng thức $t_i$ mà ta chọn trong các lớp $[t_i]$.
2. Với mỗi hạng thức đóng $t$, $t^{\mathfrak{A}_T} = [t]$.
3. Với các hạng thức đóng $t$ và $u$, $\mathfrak{A}_T \models t = u$ khi và chỉ khi $T \vdash t = u$. Với một ký hiệu quan hệ $n$ ngôi $R$ và các hạng thức đóng $t_1, \dots, t_n$, $\mathfrak{A}_T \models R(t_1, \dots, t_n)$ khi và chỉ khi $T \vdash R(t_1, \dots, t_n)$.
:::

::: proof
1. Cho $[t_i] = [u_i]$ với mỗi $i$, tức là $t_i \sim_T u_i$. Phần 2 của @prop:henk-congruence cho $[f(t_1, \dots, t_n)] = [f(u_1, \dots, u_n)]$, và phần 3 chỉ ra rằng điều kiện của phần 4 không thay đổi.
2. Bằng quy nạp theo $t$. Với một ký hiệu hằng, $c^{\mathfrak{A}_T} = [c]$ theo định nghĩa. Với $t = f(t_1, \dots, t_n)$, giá trị là $f^{\mathfrak{A}_T}(t_1^{\mathfrak{A}_T}, \dots, t_n^{\mathfrak{A}_T}) = f^{\mathfrak{A}_T}([t_1], \dots, [t_n]) = [f(t_1, \dots, t_n)]$, theo giả thiết quy nạp và phần 3 của định nghĩa.
3. Theo phần 2, $\mathfrak{A}_T \models t = u$ khi và chỉ khi $[t] = [u]$, tức là $T \vdash t = u$. Và $\mathfrak{A}_T \models R(t_1, \dots, t_n)$ khi và chỉ khi $([t_1], \dots, [t_n]) \in R^{\mathfrak{A}_T}$, theo phần 2, và đó là điều kiện $T \vdash R(t_1, \dots, t_n)$.
:::

::: lean prop:henk-well-defined
:::

Vậy mô hình hạng thức làm một câu nguyên tử đúng khi và chỉ khi $T$ suy dẫn ra nó. Với các câu khác, điều này nói chung sai. Lý thuyết $T = \{P(c) \vee Q(c)\}$ không suy dẫn ra $P(c)$ cũng không suy dẫn ra $Q(c)$, nên cả hai đều sai trong $\mathfrak{A}_T$, và $\mathfrak{A}_T$ không phải là một mô hình của $T$. Bổ đề chân trị của mục sau chỉ ra rằng mô hình hạng thức của một lý thuyết Henkin phi mâu thuẫn tối đại không mắc lỗi này. Mỗi phần tử của một mô hình hạng thức là giá trị của một hạng thức đóng. Trong @exr:henk-numerals, mô hình hạng thức của lý thuyết rỗng trong ngôn ngữ $\{0, S\}$ là một bản sao của $\mathbb{N}$.

## Một ví dụ

::: example ex:henk-term-model (Một mô hình hạng thức có chu trình)
Cho $\mathcal{L}' = \{c, f\}$ với một ký hiệu hằng $c$ và một ký hiệu hàm một ngôi $f$, và viết $f^n(c)$ cho hạng thức có $n$ bản sao của $f$. Cho $T = \{f^4(c) = f(c)\}$. Áp dụng $f$ cho cả hai vế $n$ lần, theo phần 2 của @prop:henk-congruence, cho $T \vdash f^{n + 4}(c) = f^{n + 1}(c)$ với mỗi $n$. Theo tính bắc cầu, $f^m(c) \sim_T f^{m'}(c)$ mỗi khi $m, m' \geq 1$ và $m - m'$ chia hết cho $3$. Vậy $\mathfrak{A}_T$ có nhiều nhất bốn phần tử $[c]$, $[f(c)]$, $[f^2(c)]$ và $[f^3(c)]$.

Bốn lớp này khác nhau. Cho $\mathfrak{B}$ có miền $\{0, 1, 2, 3\}$, với $c^{\mathfrak{B}} = 0$ và $f^{\mathfrak{B}}$ cho bởi $0 \mapsto 1$, $1 \mapsto 2$, $2 \mapsto 3$ và $3 \mapsto 1$. Khi đó $(f^4(c))^{\mathfrak{B}} = 1 = (f(c))^{\mathfrak{B}}$, nên $\mathfrak{B}$ là một mô hình của $T$. Các hạng thức $c$, $f(c)$, $f^2(c)$ và $f^3(c)$ có bốn giá trị khác nhau $0$, $1$, $2$ và $3$ trong $\mathfrak{B}$. Nếu $T \vdash f^i(c) = f^j(c)$ với $i \neq j$ nào đó mà $i, j \leq 3$, thì tính đúng đắn sẽ cho $\mathfrak{B} \models f^i(c) = f^j(c)$, điều này sai. Vậy $\mathfrak{A}_T$ có bốn phần tử: $f^{\mathfrak{A}_T}$ đưa $[c]$ vào một chu trình độ dài $3$, và nó đẳng cấu với $\mathfrak{B}$. Theo phần 3 của @prop:henk-well-defined, nó là một mô hình của $T$. @fig:henk-quotient cho thấy các lớp.
:::

::: figure fig:henk-quotient {fig=f2-henk-quotient width=0.9}
Mô hình hạng thức của $\{f^4(c) = f(c)\}$. Bên trái: các hạng thức đóng $c, f(c), f^2(c), \dots$ trên một đường thẳng, mỗi hạng thức nối với hạng thức kế tiếp bằng $f$. Đẳng thức nối $f^4(c)$ với $f(c)$, và theo tính tương đẳng, nối mỗi $f^{n + 4}(c)$ với $f^{n + 1}(c)$. Bên phải: bốn lớp, với $f^{\mathfrak{A}_T}$ vẽ thành các mũi tên. Lớp $[c]$ dẫn vào một chu trình độ dài $3$.
:::

Ví dụ đã dùng tính đúng đắn để chỉ ra rằng hai hạng thức không bằng nhau một cách chứng minh được. Với một tập hữu hạn các đẳng thức đóng, việc này có thể làm bằng một chương trình, mà ta trình bày ngay sau đây.

## Bao đóng tương đẳng

Cho $E$ là một tập hữu hạn các đẳng thức đóng trong một ngôn ngữ hữu hạn. $E$ suy dẫn ra những đẳng thức đóng nào? Cố định một số $d$, và cho $S$ là tập các hạng thức đóng có độ sâu nhiều nhất $d$. Ở đây độ sâu của một ký hiệu hằng là $0$, và độ sâu của $f(t_1, \dots, t_n)$ lớn hơn độ sâu lớn nhất của các $t_i$ một đơn vị. Tập $S$ hữu hạn, và nó chứa mỗi hạng thức con của mỗi hạng thức của nó. Ta lấy $d$ ít nhất bằng độ sâu của mỗi hạng thức trong $E$, để các hạng thức này nằm trong $S$. Thuật toán tính các lớp của $\sim_E$ trên $S$: hai hạng thức của $S$ rơi vào cùng một lớp khi và chỉ khi $E$ suy dẫn ra đẳng thức giữa chúng.

::: algorithm alg:henk-congruence-closure (Bao đóng tương đẳng)
Đầu vào: một tập hữu hạn $E$ các đẳng thức đóng và tập $S$ các hạng thức đóng có độ sâu nhiều nhất $d$, với mỗi hạng thức của $E$ nằm trong $S$. Đầu ra: một phân hoạch của $S$.

1. bắt đầu với mỗi hạng thức của $S$ nằm trong một lớp riêng
2. với mỗi đẳng thức $t = u$ của $E$: gộp lớp của $t$ và lớp của $u$
3. lặp lại: với mỗi hai hạng thức $f(t_1, \dots, t_n)$ và $f(u_1, \dots, u_n)$ của $S$ mà $t_i$ và $u_i$ nằm trong cùng một lớp với mỗi $i$, gộp các lớp của chúng. Dừng khi một lượt duyệt không gộp gì
4. trả về các lớp
:::

Các lớp được giữ trong một cấu trúc union-find. Mỗi lớp là một cây gồm các hạng thức, được đánh số theo vị trí của chúng trong $S$, và gốc của cây là tên của lớp. `Find` đi theo các nút cha tới gốc, rồi cho mỗi hạng thức trên đường đi trỏ thẳng tới gốc, để các lần gọi sau ngắn hơn. `Union` nối hai cây:

```go file=examples/F2/termmodel/termmodel.go region=uf
// A UF is a union-find structure on the numbers 0 to n-1. Each class is a tree, parent[i] is the parent of i, and
// the root of the tree is the representative of the class.
type UF struct{ parent []int }

func NewUF(n int) *UF {
    u := &UF{parent: make([]int, n)}
    for i := range u.parent {
        u.parent[i] = i
    }
    return u
}

// Find returns the representative of the class of i, and then points each number on the path from i at it.
func (u *UF) Find(i int) int {
    r := i
    for u.parent[r] != r {
        r = u.parent[r]
    }
    for u.parent[i] != r {
        u.parent[i], i = r, u.parent[i]
    }
    return r
}

// Union merges the classes of i and j, with the smaller representative as the new one, and reports whether the
// classes were different.
func (u *UF) Union(i, j int) bool {
    a, b := u.Find(i), u.Find(j)
    if a == b {
        return false
    }
    u.parent[max(a, b)] = min(a, b)
    return true
}
```

Bước 3 không so sánh mọi cặp hạng thức. Với mỗi hạng thức $f(t_1, \dots, t_n)$, nó lập một chữ ký: ký hiệu $f$ cùng các gốc của các lớp của các $t_i$. Hai hạng thức có cùng chữ ký phải được gộp, và một bảng tìm hạng thức đầu tiên có mỗi chữ ký:

```go file=examples/F2/termmodel/termmodel.go region=closure
for _, e := range eqs {
    uf.Union(index[e[0].String()], index[e[1].String()])
}
for changed := true; changed; {
    changed = false
    // sig maps a function symbol with the classes of the arguments to the first term with them
    sig := make(map[string]int)
    for i, t := range terms {
        if len(t.Args) == 0 {
            continue
        }
        key := t.Fun
        for _, a := range t.Args {
            key += " " + strconv.Itoa(uf.Find(index[a.String()]))
        }
        if j, ok := sig[key]; !ok {
            sig[key] = i
        } else if uf.Union(i, j) {
            changed = true
        }
    }
}
```

Mỗi lần gộp làm số lớp giảm đi một, nên có ít hơn $|S|$ lần gộp, và vòng lặp dừng sau nhiều nhất $|S|$ lượt duyệt. Trong lượt cuối không có lần gộp nào, nên các gốc không thay đổi trong lượt đó. Khi đó mọi hai hạng thức có cùng chữ ký đều nằm trong cùng một lớp.

::: proposition prop:henk-closure-correct (Bao đóng tương đẳng là đúng)
Với các hạng thức $t$ và $u$ của $S$, @alg:henk-congruence-closure đặt $t$ và $u$ vào cùng một lớp khi và chỉ khi $E \vdash t = u$.
:::

::: proof
Viết $t \approx u$ nếu đầu ra đặt $t$ và $u$ vào cùng một lớp.

Nếu $t \approx u$, thì $E \vdash t = u$. Mỗi lần gộp ở bước 2 nối hai hạng thức với $E \vdash t = u$. Mỗi lần gộp ở bước 3 nối hai hạng thức có các đối số nằm trong cùng một lớp. Nếu các đối số này bằng nhau một cách chứng minh được, thì hai hạng thức cũng vậy, theo phần 2 của @prop:henk-congruence. Hai hạng thức của cùng một lớp được nối bằng một chuỗi các lần gộp, và tính bắc cầu cho khẳng định, bằng quy nạp theo số lần gộp.

Nếu $E \vdash t = u$, thì $t \approx u$. Ta dựng một mô hình $\mathfrak{B}$ của $E$ trong đó $t$ và $u$ có giá trị $[t]$ và $[u]$, các lớp của $\approx$. Miền của nó là tập các lớp của $\approx$ cùng với một phần tử nữa $\star$. Đặt $c^{\mathfrak{B}} = [c]$. Đặt $f^{\mathfrak{B}}(x_1, \dots, x_n) = [f(t_1, \dots, t_n)]$ nếu có một hạng thức $f(t_1, \dots, t_n)$ của $S$ với $[t_i] = x_i$ với mỗi $i$, và $\star$ trong trường hợp còn lại. Điều này không phụ thuộc vào hạng thức được chọn, vì lượt cuối của bước 3 đã đặt mọi hạng thức như vậy vào cùng một lớp. Cho mỗi quan hệ là rỗng. Với mỗi hạng thức $v$ của $S$, $v^{\mathfrak{B}} = [v]$, bằng quy nạp theo $v$, vì các hạng thức con của $v$ nằm trong $S$. Mỗi đẳng thức $t' = u'$ của $E$ có $t' \approx u'$ nhờ bước 2, nên $\mathfrak{B} \models E$. Nếu $E \vdash t = u$, thì $\mathfrak{B} \models t = u$ theo tính đúng đắn, nên $[t] = [u]$.
:::

Vậy các lớp của đầu ra là các lớp của $\sim_E$ thu hẹp trên $S$, và chúng cho phần của mô hình hạng thức $\mathfrak{A}_E$ mà các hạng thức có độ sâu nhiều nhất $d$ gọi tên. Cấu trúc $\mathfrak{B}$ là một mô hình của $E$ bác bỏ mỗi đẳng thức mà $E$ không suy dẫn ra. Hàm `Structure` của gói dựng nó, và các bài kiểm thử kiểm tra rằng nó là một mô hình của $E$. Với $E = \{f^n(c) = c\}$ và $d = 3n$, các bài kiểm thử xác nhận $n$ lớp của $f^i(c)$ với $i$ theo môđun $n$. Với $E = \{f^2(c) = c, f^3(c) = c\}$ chúng tìm được một lớp, vì $f(c) = f^3(c) = f(f^2(c))$ và $f^2(c) = c$ cho $f(c) = c$.

::: check chk:henk-term-model
1. Trong @ex:henk-term-model, lớp nào chứa $f^{10}(c)$?
2. Cho $T = \{c = d\}$ trong ngôn ngữ $\{c, d, f\}$ với $f$ một ngôi. $\mathfrak{A}_T$ có bao nhiêu phần tử? Hãy nêu các lớp.
3. Trong chứng minh của @prop:henk-closure-correct, vì sao ta cần phần tử $\star$? Hãy tìm một hạng thức $f(v)$ với $v \in S$ và $f(v) \notin S$.
:::
