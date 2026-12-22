---
title: "Các ứng viên khả quy"
source: content/F7-type-theory/06-girard-normalization/02-girsn-candidates.md
source_hash: "20e81ea7"
translator: agent
reviewed_by: ""
---

Một ứng viên là một tập các hạng thức có ba tính chất mà chứng minh của Tait dùng đến. Mục này định nghĩa các ứng viên, chứng minh rằng chúng đóng với hai phép dựng mà các kiểu cần đến, và tìm ứng viên nhỏ nhất.

## Hạng thức trung tính và ứng viên

::: definition def:girsn-neutral (Hạng thức trung tính)
Một **hạng thức trung tính** là một hạng thức không phải là một phép trừu tượng hóa: một biến hoặc một phép áp dụng, như trong @def:stlc-reducible.
:::

::: lean def:girsn-neutral
:::

Một hạng thức trung tính $M$ không tạo ra redex mới khi nó được đặt trước một đối số: các redex của $M N$ là các redex của $M$ và của $N$. Đây là lý do của điều kiện CR3 dưới đây, như trong chứng minh của @prop:stlc-reducible-sn.

::: definition def:girsn-candidate (Ứng viên khả quy)
Một **ứng viên khả quy** là một tập $R$ các hạng thức có ba tính chất.

1. (CR1) $R \subseteq \mathrm{SN}$.
2. (CR2) Nếu $M \in R$ và $M \to_\beta M'$, thì $M' \in R$.
3. (CR3) Nếu $M$ trung tính và mọi $M'$ với $M \to_\beta M'$ thuộc $R$, thì $M \in R$.

Ta viết $\mathcal{C}$ cho tập mọi ứng viên.
:::

::: lean def:girsn-candidate
:::

Một hạng thức trung tính ở dạng chuẩn không có kết quả rút gọn nào, nên CR3 đặt nó vào mọi ứng viên. Đặc biệt mọi ứng viên chứa mọi biến, và vì thế nó khác rỗng.

CR3 cũng lấp đầy một ứng viên từ dưới lên. Cho một hạng thức trung tính thuộc SN, và cho mọi hạng thức mà nó đạt tới đều trung tính. Khi đó CR3 đặt các hạng thức chuẩn vào trước, rồi đến mỗi hạng thức có mọi kết quả rút gọn đã ở trong, theo thứ tự của $\nu$ (@fig:girsn-conditions). Một phép trừu tượng hóa chặn quá trình này, vì CR3 không nói gì về nó.

::: figure fig:girsn-conditions {fig=f7-girsn-conditions width=1.0}
CR3 trên hai đồ thị rút gọn. Bên trái, bốn hạng thức mà $(\lambda x.x\,y)\,((\lambda z.z)\,w)$ đạt tới đều trung tính. Các con số cho thứ tự mà CR3 đặt chúng vào mọi ứng viên: trước tiên là $w\,y$, hạng thức không có kết quả rút gọn, rồi đến hai hạng thức với $\nu = 1$, theo thứ tự bất kỳ, rồi đến hạng thức trên cùng với $\nu = 2$. Bên phải, kết quả rút gọn duy nhất của $(\lambda x.x)\,(\lambda y.y)$ là phép trừu tượng hóa $\lambda y.y$, nên CR3 không buộc hạng thức nào trong hai hạng thức đó vào mọi ứng viên.
:::

::: proposition prop:girsn-sn-candidate (SN là một ứng viên)
Tập SN là một ứng viên, và nó chứa mọi ứng viên.
:::

::: proof
CR1 đúng theo định nghĩa. Với CR2, một phép rút gọn vô hạn của $M'$ sẽ cho một phép rút gọn vô hạn của $M$, với bước $M \to_\beta M'$ ở đầu. Với CR3, một phép rút gọn vô hạn của $M$ bắt đầu với một bước tới một $M'$ nào đó và tiếp tục như một phép rút gọn vô hạn của $M'$; nếu mọi $M'$ như vậy thuộc SN, thì không có phép rút gọn vô hạn nào. Mọi ứng viên là một tập con của SN theo CR1.
:::

::: lean prop:girsn-sn-candidate
:::

## Mũi tên và phép giao

Với các tập hạng thức $R$ và $S$, cho
$$ R \to S = \{ M \mid M N \in S \text{ for every } N \in R \}. $$
Với các ứng viên $R$ và $S$, đây là tập mà phương pháp của Tait gán cho một kiểu mũi tên, với $R$ và $S$ ở vị trí của $\mathrm{Red}_A$ và $\mathrm{Red}_B$.

::: proposition prop:girsn-arrow (Mũi tên của các ứng viên)
Nếu $R$ và $S$ là các ứng viên, thì $R \to S$ cũng vậy.
:::

::: proof
Chứng minh của @prop:stlc-reducible-sn cho kiểu $A \to B$ chỉ dùng CR1 đến CR3 cho $\mathrm{Red}_A$ và $\mathrm{Red}_B$. Ta lặp lại nó với $R$ và $S$. Với CR1, cho $M \in R \to S$. Một biến $x$ thuộc $R$, nên $M x \in S \subseteq \mathrm{SN}$, và một phép rút gọn vô hạn của $M$ sẽ cho một phép rút gọn vô hạn của $M x$. Với CR2, nếu $M \in R \to S$ và $M \to_\beta M'$, thì với $N \in R$ ta có $M N \in S$ và $M N \to_\beta M' N$, nên $M' N \in S$ theo CR2 cho $S$. Với CR3, cho $M$ trung tính với mọi kết quả rút gọn một bước của nó thuộc $R \to S$, và cho $N \in R$. Ta chứng minh $M N \in S$ bằng quy nạp theo $\nu(N)$, số này tồn tại theo CR1 cho $R$. Hạng thức $M N$ là trung tính, nên theo CR3 cho $S$ chỉ cần mỗi kết quả rút gọn một bước của $M N$ thuộc $S$. Vì $M$ không phải là một phép trừu tượng hóa, $M N$ không phải là một redex, nên một bước của $M N$ là một bước của $M$ hoặc của $N$. Một bước tới $M' N$ có $M' \in R \to S$, nên $M' N \in S$. Một bước tới $M N'$ có $N' \in R$ theo CR2 cho $R$ và $\nu(N') < \nu(N)$, nên $M N' \in S$ theo giả thiết quy nạp.
:::

::: lean prop:girsn-arrow
:::

::: proposition prop:girsn-forall (Giao của các ứng viên)
1. Giao của một họ khác rỗng các ứng viên là một ứng viên.
2. Cho $\mathrm{N}_0$ là tập các hạng thức $M \in \mathrm{SN}$ sao cho không phép rút gọn nào của $M$ kết thúc ở một phép trừu tượng hóa. Khi đó $\mathrm{N}_0$ là một ứng viên, và nó nằm trong mọi ứng viên. Vậy $\mathrm{N}_0$ là giao của mọi ứng viên.
:::

::: proof
1. Cho $R = \bigcap_i R_i$, với ít nhất một chỉ số $i_0$. Khi đó $R \subseteq R_{i_0} \subseteq \mathrm{SN}$. Nếu $M \in R$ và $M \to_\beta M'$, thì $M' \in R_i$ với mỗi $i$ theo CR2 cho $R_i$. Nếu $M$ trung tính và các kết quả rút gọn của nó thuộc $R$, thì chúng thuộc mỗi $R_i$, nên $M \in R_i$ theo CR3 cho $R_i$, với mỗi $i$.
2. CR1 đúng theo định nghĩa. Với CR2, các phép rút gọn của một kết quả rút gọn $M'$ của $M$ là các phần của các phép rút gọn của $M$. Với CR3, cho $M$ trung tính với mọi kết quả rút gọn một bước của nó thuộc $\mathrm{N}_0$. Khi đó $M \in \mathrm{SN}$, như trong @prop:girsn-sn-candidate. Một phép rút gọn của $M$ hoặc là rỗng, và kết thúc ở $M$ trung tính, hoặc bắt đầu với một bước tới một kết quả rút gọn, và khi đó nó không kết thúc ở một phép trừu tượng hóa. Vậy $M \in \mathrm{N}_0$. Bây giờ cho $R$ là một ứng viên. Ta chỉ ra rằng mỗi $M \in \mathrm{N}_0$ thuộc $R$, bằng quy nạp theo $\nu(M)$. Hạng thức $M$ là trung tính, vì phép rút gọn rỗng kết thúc ở $M$. Các kết quả rút gọn một bước của nó thuộc $\mathrm{N}_0$ theo CR2, với $\nu$ nhỏ hơn, nên chúng thuộc $R$ theo giả thiết quy nạp, và $M \in R$ theo CR3 cho $R$.
:::

::: lean prop:girsn-forall
:::

Vậy các ứng viên, sắp thứ tự theo bao hàm, nằm giữa ứng viên nhỏ nhất $\mathrm{N}_0$ và ứng viên lớn nhất SN (@fig:girsn-lattice). Mọi họ ứng viên có một cận dưới lớn nhất, là giao của họ, hoặc SN với họ rỗng. Mọi họ cũng có một cận trên nhỏ nhất, là giao của các ứng viên chứa mọi thành viên của họ, nên $\mathcal{C}$ là một dàn đầy đủ. @exr:girsn-reach cho nhiều ứng viên nằm giữa hai đầu.

::: figure fig:girsn-lattice {fig=f7-girsn-lattice width=1.0}
Các ứng viên nằm giữa $\mathrm{N}_0$ và SN. Tập trong cùng $\mathrm{N}_0$ chứa các biến, $x\,(\lambda y.y)$ và $(\lambda y.y)\,x$, các hạng thức trong SN không bao giờ đạt tới một phép trừu tượng hóa. Ứng viên $\mathrm{N}_0 \to \mathrm{N}_0$ của @prop:girsn-arrow thêm $\lambda y.y$ và $\lambda x.x\,x$, các hạng thức gửi mỗi hạng thức của $\mathrm{N}_0$ tới một hạng thức của $\mathrm{N}_0$. Ứng viên SN chứa mọi hạng thức chuẩn hóa mạnh, trong đó có $\lambda x.\lambda y.y$, hạng thức gửi $x$ tới $\lambda y.y$. Hạng thức $\Omega$ không thuộc ứng viên nào.
:::

## Kiểm tra các điều kiện

Một ứng viên là một tập vô hạn, nên một chương trình không thể kiểm tra nó. Chương trình có thể kiểm tra các điều kiện trên một tập hữu hạn $U$ các hạng thức trong SN đóng với phép rút gọn một bước. Nếu $R$ là một ứng viên, thì $R \cap U$ qua được các phép kiểm tra CR2 và CR3 bên trong $U$, vì các kết quả rút gọn của một hạng thức của $U$ nằm trong $U$. Hàm `Close` dựng một $U$ như vậy từ một danh sách hạng thức, cùng với $\nu$ của mỗi hạng thức. `Check` kiểm tra một tập con, và `Least` tính $\mathrm{N}_0 \cap U$ theo CR3, theo thứ tự của $\nu$:

```go file=examples/F7/girsn/cand.go region=girsn-neutral
// Neutral tells whether m is neutral: a variable or an application, and not
// an abstraction. Put in front of an argument, a neutral term makes no redex.
func Neutral(m *ulc.Term) bool { return m.Kind != ulc.Lam }

// Universe is a finite set of strongly normalizing terms that is closed under
// one-step reduction: Next[i] lists the reducts of Terms[i], and Nu[i] is ν.
type Universe struct {
    Terms []*ulc.Term
    Next  [][]int
    Nu    []int
}

// Check tests CR2 and CR3 for the subset r of u, where r[i] says whether
// Terms[i] is in it. CR1 holds since every term of u is strongly normalizing.
// It gives "" when r passes, or the first failure.
func (u *Universe) Check(r []bool) string {
    for i, m := range u.Terms {
        all := true
        for _, j := range u.Next[i] {
            if r[i] && !r[j] {
                return fmt.Sprintf("CR2 fails: %s is in, its reduct %s is not", ulc.Show(m), ulc.Show(u.Terms[j]))
            }
            all = all && r[j]
        }
        if !r[i] && Neutral(m) && all {
            return fmt.Sprintf("CR3 fails: %s is neutral, its reducts are in, it is not", ulc.Show(m))
        }
    }
    return ""
}

// Least gives the least subset of u that satisfies CR3: a term is in it when
// it is neutral and all its reducts are in it. The reducts of a term have a
// smaller ν, so the terms are decided in the order of ν.
func (u *Universe) Least() []bool {
    r := make([]bool, len(u.Terms))
    for v := 0; ; v++ {
        more := false
        for i, m := range u.Terms {
            if u.Nu[i] != v {
                more = more || u.Nu[i] > v
                continue
            }
            r[i] = Neutral(m)
            for _, j := range u.Next[i] {
                r[i] = r[i] && r[j]
            }
        }
        if !more {
            return r
        }
    }
}
```

`ExampleUniverse` lấy làm $U$ các hạng thức mà năm hạng thức đạt tới. Tập tất cả các hạng thức đó qua được. Tập các hạng thức chuẩn không qua được, tại hạng thức đầu tiên mà CR3 buộc phải đưa vào, và tập nhỏ nhất chứa các hạng thức trung tính không đạt tới phép trừu tượng hóa nào:

```text
U: (λx.x)y, (λx.x)(λy.y), (λx.xx)(λy.y), x(λy.y), λx.(λy.y)x, y, λy.y
all of U: passes
normal terms: CR3 fails: (λx.x)y is neutral, its reducts are in, it is not
least: (λx.x)y, x(λy.y), y
least set: passes
```

::: check chk:girsn-candidates
1. Hạng thức nào trong $(\lambda x.x)\,y$ và $(\lambda x.x)\,(\lambda y.y)$ thuộc $\mathrm{N}_0$?
2. Vì sao mọi ứng viên chứa $x\,y$?
3. Vì sao tập các hạng thức trung tính trong SN không phải là một ứng viên?
:::
