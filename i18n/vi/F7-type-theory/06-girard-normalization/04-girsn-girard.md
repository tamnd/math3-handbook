---
title: "Định lý của Girard"
source: content/F7-type-theory/06-girard-normalization/04-girsn-girard.md
source_hash: "d2accde5"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng mọi hạng thức có kiểu nằm trong diễn giải của kiểu của nó, và suy ra tính chuẩn hóa mạnh. Chứng minh đi theo bước 2 đến bước 4 của @sec:stlc-tait, với một trường hợp cho mỗi quy tắc của $\forall$.

## Tính thích đáng

Trường hợp ${\to}\mathrm{I}$ cần bổ đề về phép trừu tượng hóa của Chương 2 cho các ứng viên.

::: lemma lem:girsn-abstraction (Phép trừu tượng hóa trong một mũi tên)
Cho $R$ và $S$ là các ứng viên. Nếu $P[x := N] \in S$ với mọi $N \in R$, thì $\lambda x.P \in R \to S$.
:::

::: proof
Chứng minh của @lem:stlc-abstraction chỉ dùng CR1, CR2 và CR3 cho $\mathrm{Red}_A$ và $\mathrm{Red}_B$, và @lem:stlc-subst-step. Với $R$ và $S$ ở vị trí của chúng, nó chứng minh bổ đề.
:::

::: lean lem:girsn-abstraction
:::

Như trong @thm:stlc-tait, phát biểu đặt các hạng thức vào mọi biến tự do cùng một lúc, với phép thế đồng thời $M[\vec{x} := \vec{N}]$ của @sec:stlc-tait và tính chất @eq:stlc-simultaneous của nó.

::: theorem thm:girsn-adequacy (Tính thích đáng)
Cho $x_1 : A_1, \dots, x_n : A_n \vdash M : B$ trong Hệ F theo phong cách Curry. Cho $\rho$ là một phép gán, và cho $N_i \in [\![A_i]\!]\rho$ với $i = 1, \dots, n$. Khi đó $M[x_1 := N_1, \dots, x_n := N_n] \in [\![B]\!]\rho$.
:::

::: proof
Quy nạp theo phép suy dẫn, cho mọi phép gán $\rho$ và mọi danh sách $\vec{N}$ cùng một lúc. Cho $\Gamma = x_1 : A_1, \dots, x_n : A_n$.

Nếu quy tắc cuối là var, thì $M = x_i$ và $B = A_i$, và $M[\vec{x} := \vec{N}] = N_i \in [\![A_i]\!]\rho$.

Nếu quy tắc cuối là ${\to}\mathrm{E}$, thì $M = P Q$ với $\Gamma \vdash P : C \to B$ và $\Gamma \vdash Q : C$. Giả thiết quy nạp cho $P[\vec{x} := \vec{N}] \in [\![C]\!]\rho \to [\![B]\!]\rho$ và $Q[\vec{x} := \vec{N}] \in [\![C]\!]\rho$, nên phép áp dụng $M[\vec{x} := \vec{N}]$ của chúng thuộc $[\![B]\!]\rho$.

Nếu quy tắc cuối là ${\to}\mathrm{I}$, thì $M = \lambda y.P$ và $B = C \to D$ với $\Gamma, y : C \vdash P : D$, trong đó $y$ được đổi tên để khác mỗi $x_i$ và không tự do trong $N_i$ nào. Với mỗi $N \in [\![C]\!]\rho$, @eq:stlc-simultaneous và giả thiết quy nạp với danh sách $\vec{N}, N$ cho $P[\vec{x} := \vec{N}][y := N] \in [\![D]\!]\rho$. Các tập $[\![C]\!]\rho$ và $[\![D]\!]\rho$ là các ứng viên theo @thm:girsn-candidates, nên @lem:girsn-abstraction cho $M[\vec{x} := \vec{N}] = \lambda y.P[\vec{x} := \vec{N}] \in [\![C \to D]\!]\rho$.

Nếu quy tắc cuối là ${\forall}\mathrm{I}$, thì $B = \forall X.A$ với $\Gamma \vdash M : A$ và $X \notin \operatorname{FTV}(\Gamma)$. Cho $R$ là một ứng viên. Các phép gán $\rho$ và $\rho[X \mapsto R]$ trùng nhau trên các biến tự do của mỗi $A_i$, nên $N_i \in [\![A_i]\!]\rho[X \mapsto R]$ theo @prop:girsn-substitution. Giả thiết quy nạp, với phép gán $\rho[X \mapsto R]$, cho $M[\vec{x} := \vec{N}] \in [\![A]\!]\rho[X \mapsto R]$. Điều này đúng với mọi $R$, nên $M[\vec{x} := \vec{N}]$ thuộc giao $[\![\forall X.A]\!]\rho$.

Nếu quy tắc cuối là ${\forall}\mathrm{E}$, thì $B = A[X := C]$ với $\Gamma \vdash M : \forall X.A$. Giả thiết quy nạp cho $M[\vec{x} := \vec{N}] \in [\![\forall X.A]\!]\rho$. Tập $[\![C]\!]\rho$ là một ứng viên theo @thm:girsn-candidates, nên nó là một trong các $R$ của phép giao, và $M[\vec{x} := \vec{N}] \in [\![A]\!]\rho[X \mapsto [\![C]\!]\rho] = [\![A[X := C]]\!]\rho$ theo @prop:girsn-substitution.
:::

::: lean thm:girsn-adequacy
:::

Trường hợp ${\forall}\mathrm{E}$ là chỗ tính phi vị từ đi vào. Ứng viên $[\![C]\!]\rho$ có thể là diễn giải của một kiểu lớn hơn $\forall X.A$, thậm chí của chính $\forall X.A$, và phép giao bao được nó vì phép giao chạy trên mọi ứng viên. Mệnh đề @eq:girsn-tait-forall của Tait thất bại đúng tại chỗ này.

@fig:girsn-adequacy theo dõi phép quy nạp trên một phép suy dẫn của $\vdash \lambda x.x : \mathrm{Nat} \to \mathrm{Nat}$, mà quy tắc cuối lấy $C = \mathrm{Nat}$.

::: figure fig:girsn-adequacy {fig=f7-girsn-adequacy width=1.0}
Tính thích đáng trên một phép suy dẫn của $\vdash \lambda x.x : \mathrm{Nat} \to \mathrm{Nat}$, mỗi phán đoán một dòng, với quy tắc của nó và sự kiện mà @thm:girsn-adequacy chứng minh cho nó. Hai dòng đầu ở dưới $\rho[X \mapsto R]$ với một ứng viên $R$. Dòng cuối được đánh dấu dùng giao trên mọi $R$ tại ứng viên $R = [\![\mathrm{Nat}]\!]\rho$, bản thân nó là một giao trên mọi ứng viên.
:::

## Tính chuẩn hóa mạnh

::: theorem thm:girsn-girard (Định lý chuẩn hóa của Girard)
Mọi hạng thức định kiểu được trong Hệ F, theo phong cách Church hay phong cách Curry, đều chuẩn hóa mạnh.
:::

::: proof
Cho $x_1 : A_1, \dots, x_n : A_n \vdash M : B$ theo phong cách Curry. Cho $\rho$ gửi mọi biến kiểu tới SN, một ứng viên theo @prop:girsn-sn-candidate. Mỗi $[\![A_i]\!]\rho$ là một ứng viên theo @thm:girsn-candidates, nên nó chứa biến $x_i$. @thm:girsn-adequacy với $N_i = x_i$ cho $M \in [\![B]\!]\rho$, và $[\![B]\!]\rho \subseteq \mathrm{SN}$ theo CR1. Một phép suy dẫn theo phong cách Church khi xóa kiểu cho một phép suy dẫn theo phong cách Curry của hạng thức đã xóa kiểu. Vậy một hạng thức $M$ theo phong cách Church có $|M| \in \mathrm{SN}$, và $M$ chuẩn hóa mạnh theo @lem:girsn-erasure.
:::

::: lean thm:girsn-girard
:::

Đây là **định lý chuẩn hóa của Girard**. Cùng với @thm:sysf-church-rosser, mỗi hạng thức có kiểu có đúng một dạng chuẩn, và mọi phép rút gọn đều đạt tới nó. Vậy các hạng thức đóng của $\mathrm{Bool}$ rút gọn về $\mathrm{true}$ hoặc về $\mathrm{false}$, như @sec:sysf-encodings đã báo trước, và hai hạng thức có kiểu là β-bằng nhau đúng khi các dạng chuẩn của chúng bằng nhau, điều mà một chương trình quyết định được.

## Các phép rút gọn dài nhất

Định lý nói rằng $\nu(M)$ xác định với mỗi hạng thức có kiểu, và không cho cận nào cho nó. Kiểu $\mathrm{Nat}$ của @sec:sysf-encodings cho thấy $\nu$ lớn đến đâu. Số Church đã xóa kiểu $\overline{m}$ áp dụng vào $\overline{n}$ là số Church của $n^m$ với $m \ge 1$, qua $m$ lần lặp phép nhân với $n$. `Longest` tính $\nu$ bằng đệ quy trên các kết quả rút gọn, với một bảng ghi nhớ, nên một hạng thức mà nhiều phép rút gọn đạt tới chỉ được tìm kiếm một lần:

```go file=examples/F7/girsn/nu.go region=girsn-longest
// Longest computes ν(M) = 0 for a normal M, and ν(M) = 1 + max ν(M') over the
// one-step reducts M' of M. The memo table keeps ν of each term met, so a term
// that many reductions reach is searched once. Terms keeps the size of the table.
type Longest struct {
    memo   map[string]int
    active map[string]bool
    Limit  int // the largest number of terms to search
}

func NewLongest(limit int) *Longest {
    return &Longest{memo: map[string]int{}, active: map[string]bool{}, Limit: limit}
}

// Nu gives ν(m), or an error if a reduction of m comes back to a term on
// the current path, so that m is not strongly normalizing, or if the search
// meets more than Limit terms.
func (l *Longest) Nu(m *ulc.Term) (int, error) {
    k := ulc.Key(m)
    if v, ok := l.memo[k]; ok {
        return v, nil
    }
    if l.active[k] {
        return 0, fmt.Errorf("a cycle at %s", ulc.Show(m))
    }
    if len(l.memo)+len(l.active) >= l.Limit {
        return 0, fmt.Errorf("more than %d terms", l.Limit)
    }
    l.active[k] = true
    v := 0
    for _, n := range ulc.Reducts(m, false) {
        w, err := l.Nu(n)
        if err != nil {
            return 0, err
        }
        v = max(v, w+1)
    }
    delete(l.active, k)
    l.memo[k] = v
    return v, nil
}
```

`ExampleLongest` cho $\nu$ của $\overline{m}\,\overline{n}$ đã xóa kiểu, số bước của thứ tự chuẩn, và số hạng thức trong bảng ghi nhớ:

| $m$ | $n$ | giá trị $n^m$ | $\nu$ | thứ tự chuẩn | hạng thức |
|---|---|---|---|---|---|
| 1 | 0 đến 3 | $n$ | 2 | 2 | 3 |
| 2 | 0 | 0 | 3 | 2 | 4 |
| 2 | 1 | 1 | 4 | 4 | 6 |
| 2 | 2 | 4 | 6 | 6 | 12 |
| 2 | 3 | 9 | 8 | 8 | 30 |
| 3 | 0 | 0 | 4 | 2 | 5 |
| 3 | 1 | 1 | 6 | 6 | 13 |
| 3 | 2 | 8 | 14 | 14 | 412 |

Trong bảng, với $n \ge 1$, thứ tự chuẩn tìm được một phép rút gọn dài nhất. Với $n = 0$ và $m \ge 2$ thì không: $\overline{0}$ bỏ đi đối số thứ nhất của nó, và thứ tự chuẩn bỏ đi các redex bên trong đối số đó trước khi rút gọn chúng. Số hạng thức tăng nhanh hơn $\nu$ (@fig:girsn-longest). Lệnh `girsn -nu` với hạng thức $\overline{3}\,\overline{3}$ và giới hạn $300000$ cho $\nu = 26$ sau khi tìm kiếm $175646$ hạng thức, việc này mất vài phút.

::: figure fig:girsn-longest {fig=f7-girsn-longest width=1.0}
Bảng được vẽ thành đồ thị, có thêm dòng $\overline{3}\,\overline{3}$. Bên trái, $\nu(\overline{m}\,\overline{n})$ theo $n$ với $m = 1, 2, 3$. Bên phải, số hạng thức trong đồ thị rút gọn, theo thang logarit. Với $m = 3$, từ $n = 2$ đến $n = 3$, số này đi từ $412$ đến $175646$ trong khi $\nu$ đi từ $14$ đến $26$.
:::
