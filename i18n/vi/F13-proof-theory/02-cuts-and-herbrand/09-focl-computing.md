---
title: "Tính toán"
source: content/F13-proof-theory/02-cuts-and-herbrand/09-focl-computing.md
source_hash: "8054a952"
translator: agent
reviewed_by: ""
---

Một số chứng minh của chương này là các chương trình: đó là các chứng minh của @lem:focl-inversion, @lem:focl-reduction và @thm:focl-cut-elimination, và bước từ 1 tới 2 trong @thm:focl-herbrand. Mục này viết ra hai chương trình: phép khử cắt, và phép tìm kiếm các hạng thức Herbrand. Mã nằm trong các gói `cutelim` và `herbrand`.

## Phép suy dẫn dưới dạng dữ liệu

Một công thức trong chương trình luôn ở dạng chuẩn phủ định, và `Not` là phép toán của @def:focl-negation-normal-form. Một biến ràng buộc được lưu dưới dạng một số, là số các lượng từ nằm giữa nó và lượng từ của chính nó. Vì vậy hai công thức chỉ khác nhau ở tên của các biến ràng buộc là cùng một giá trị. Một dãy suy diễn là một danh sách đã sắp xếp, không có phần tử lặp lại. Một phép suy dẫn là một cây:

```go file=examples/F13/cutelim/derivation.go region=derivation
// A Rule is one of the six rules of the calculus.
type Rule int

// The six rules.
const (
    Ax Rule = iota
    AndR
    OrR
    AllR
    ExR
    Cut
)

// A Derivation is a tree. Seq is its last sequent and Rule its last rule. Main is the main formula of the rule, or
// the cut formula. Side is the part that OrR uses, Term the term of ExR, and Var the eigenvariable of AllR.
type Derivation struct {
    Rule Rule
    Seq  Sequent
    Main *Formula
    Side *Formula
    Term Term
    Var  string
    Prem []*Derivation
}
```

Hàm `Check` đi qua cây và kiểm tra từng bước theo @def:focl-calculus. Với một quy tắc có công thức chính $A$ và công thức phụ $M$, kết luận $\Gamma$ là cho trước, và tiền đề có thể là $\Gamma, M$ có $A$ hoặc không có $A$. Với $\forall$, hàm kiểm tra rằng biến riêng không tự do trong kết luận. Với một tiên đề, hàm dùng @lem:focl-axioms. Trong các phép kiểm thử, mỗi kết quả của các chương trình dưới đây đều đi qua `Check`.

## Khử các phép cắt

::: algorithm alg:focl-eliminate (Khử cắt) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Đầu vào: một phép suy dẫn của $\Gamma$. Đầu ra: một phép suy dẫn không có cắt của $\Gamma$.

1. Gọi $r$ là hạng lớn nhất của một công thức cắt. Nếu không có phép cắt nào, trả về phép suy dẫn.
2. Đi qua phép suy dẫn từ các tiên đề đi xuống. Ở mỗi phép cắt trên một công thức $C$ có hạng $r$, thay hai phép suy dẫn của các tiền đề bằng một phép suy dẫn của kết luận. Nếu $C$ là một phép tuyển hoặc bắt đầu bằng $\exists$, đổi chỗ $C$ và $\neg C$. Sau đó đi lên trong phép suy dẫn của $\Gamma, \neg C$ như trong chứng minh của @lem:focl-reduction.
3. Trở lại bước 1.
:::

Chứng minh của @lem:focl-reduction chỉ ra rằng bước 2 kết thúc và chỉ tạo ra các phép cắt có hạng nhỏ hơn $r$. Vì vậy $r$ giảm dần, và thuật toán kết thúc. Nếu đầu vào có chiều cao $d$ và hạng cắt $\rho$ thì đầu ra có chiều cao nhiều nhất là $2_\rho(d)$. Sau đây là phép rút gọn. Hàm `Weaken` và hàm `Invert` là các phần 1, 3 và 4 của @lem:focl-inversion, còn `avoid` đổi một biến riêng:

```go file=examples/F13/cutelim/eliminate.go region=reduce
// Reduce takes derivations of s, c and of s, Not(c), and derives s. It makes only cuts of a rank below the rank of c,
// and the height of the result is at most the sum of the two heights (Lemma lem:focl-reduction).
func Reduce(d, e *Derivation, c *Formula, s Sequent) *Derivation {
    if Axiom(s) {
        return AxOf(s)
    }
    if c.Op == Or || c.Op == Ex {
        return Reduce(e, d, Not(c), s)
    }
    nc := Not(c)
    if c.Rank() == 0 && e.Rule == Ax {
        if d.Rule == Ax {
            return AxOf(s)
        }
        d, e, c, nc = e, d, nc, c
    }
    e = avoid(e, s)
    if e.Rule != Cut && e.Main.Eq(nc) {
        // The last step of e makes nc from a part b of nc. First the cut on c goes up to its premise.
        b := e.minors()[0]
        up := Reduce(Weaken(d, s.Plus(b, c)), Weaken(e.Prem[0], s.Plus(b, nc)), c, s.Plus(b))
        return CutOf(s, Not(b), Invert(d, c, Not(b), e.Term, s.Plus(Not(b))), up)
    }
    f := *e
    f.Seq, f.Prem = s, nil
    for i, m := range e.minors() {
        t := s.Plus(m)
        f.Prem = append(f.Prem, Reduce(Weaken(d, t.Plus(c)), Weaken(e.Prem[i], t.Plus(nc)), c, t))
    }
    return &f
}
```

Phép kiểm tra đầu tiên không có trong chứng minh; nó tiết kiệm công việc khi kết luận là một tiên đề. Trường hợp ở giữa, khi bước cuối của `e` lập $\neg C$, là trường hợp 3 của chứng minh. Ở đó `up` có phép cắt cũ ở cao hơn một bước, và `CutOf` lập phép cắt mới trên công thức nhỏ hơn. Hai hàm còn lại đi qua các hạng:

```go file=examples/F13/cutelim/eliminate.go region=eliminate
// Lower removes the cuts of rank r from a derivation whose cuts all have a rank of at most r. A height h becomes at
// most 2 to the power h (Theorem thm:focl-cut-elimination).
func Lower(d *Derivation, r int) *Derivation {
    e := *d
    e.Prem = nil
    for _, p := range d.Prem {
        e.Prem = append(e.Prem, Lower(p, r))
    }
    if d.Rule == Cut && d.Main.Rank() == r {
        return Reduce(e.Prem[0], e.Prem[1], d.Main, d.Seq)
    }
    return &e
}

// Eliminate removes all cuts, the ones of the largest rank first.
func Eliminate(d *Derivation) *Derivation {
    for r := d.CutRank() - 1; r >= 0; r-- {
        d = Lower(d, r)
    }
    return d
}
```

Các phép kiểm thử so sánh các chiều cao với các cận $a + b$ và $2^d$ trên các phép suy dẫn ngẫu nhiên, và chúng tạo ra bảng của @sec:focl-lower-bound. Thời gian chạy phụ thuộc vào kích thước của các phép suy dẫn trung gian. Với $k = 3$, có nhiều nhất 901 dãy suy diễn ở cuối mỗi mức.

## Tìm kiếm các hạng thức

::: algorithm alg:focl-herbrand (Tìm một tuyển Herbrand) {lean="none: một phép tìm kiếm có thể không kết thúc không phải là một hàm Lean khi không có cận"}
Đầu vào: một tập hữu hạn $\Gamma$ gồm các câu $\exists \vec x \, A$ với $A$ không có lượng từ, và một cận $N$ cho độ sâu. Một tiên đề phổ dụng $\forall \vec y \, B$ được đưa vào $\Gamma$ dưới dạng $\exists \vec y \, \neg B$. Đầu ra: một danh sách các trường hợp riêng đóng cùng nhau hằng đúng mà ta không thể bỏ bớt trường hợp riêng nào, hoặc câu trả lời rằng độ sâu $N$ là không đủ.

1. Với $k = 0, 1, \dots, N$, thực hiện các bước từ 2 đến 4.
2. Liệt kê các hạng thức đóng có độ sâu nhiều nhất là $k$. Một hằng có độ sâu $0$.
3. Lấy mọi trường hợp riêng của các ma trận trong $\Gamma$ với các hạng thức này, và dùng @lem:focl-quantifier-free để kiểm tra xem chúng có cùng nhau hằng đúng hay không. Nếu không, đi tiếp với $k$ kế tiếp.
4. Lần lượt bỏ từng trường hợp riêng, nếu phần còn lại vẫn cùng nhau hằng đúng. Trả về những gì còn lại.
5. Trả về rằng độ sâu $N$ là không đủ.
:::

Theo @thm:focl-herbrand, phép tìm kiếm tìm được một danh sách với một $N$ nào đó nếu $\Gamma$ suy dẫn được.

```go file=examples/F13/herbrand/herbrand.go region=search
// Search tries the terms of depth 0, 1, ..., limit. It returns a list of instances that is valid together and from
// which no member can be left out. It returns nil when it finds none; then the problem may still have a solution
// with deeper terms.
func Search(p Problem, limit int) []*cutelim.Formula {
    for depth := 0; depth <= limit; depth++ {
        ts := Terms(p.Funcs, depth)
        var s cutelim.Sequent
        for _, f := range p.Gamma {
            s = s.Plus(Instances(f, ts)...)
        }
        if !cutelim.ValidQF(s) {
            continue
        }
        for _, f := range slices.Clone(s) {
            if r := s.Minus(f); cutelim.ValidQF(r) {
                s = r
            }
        }
        return s
    }
    return nil
}
```

Với một câu có nhiều lượng từ hơn, trước hết ta lấy dạng chuẩn Herbrand. Với câu về người uống rượu, phép tìm kiếm cho các hạng thức $c$ và $f(c)$, và với câu hỏi mở đầu, nó cho hai cặp của @sec:focl-opening. Với $G_0, \dots, G_3$ của @sec:focl-lower-bound, một phép kiểm thử lấy $1$, $2$, $4$ và $16$ trường hợp riêng của $\mathrm{Hyp}_1$ và các trường hợp riêng của hai công thức kia ứng với chúng. Các trường hợp riêng này cùng nhau hằng đúng, và không còn như vậy khi thiếu một trường hợp riêng của $\mathrm{Hyp}_1$.

Một danh sách mà ta không thể bỏ bớt phần tử nào chưa chắc là một danh sách ngắn nhất. Hàm `Fewest` thử mọi danh sách có một phần tử, rồi các danh sách có hai phần tử, và cứ thế tiếp tục. @exr:focl-fewest dùng hàm này.

::: check chk:focl-computing

1. Hàm `Reduce` dùng việc các dãy suy diễn là các tập ở chỗ nào?
2. Phép tìm kiếm cho $\exists x \, P(x)$ với hằng $c$ và ký hiệu $f$ không bao giờ tìm được một danh sách. Vì sao chương trình không thể báo điều này sau một thời gian hữu hạn bằng phương pháp ở trên?
3. Mệnh đề nào của chương bảo đảm rằng `Eliminate` kết thúc?
:::
