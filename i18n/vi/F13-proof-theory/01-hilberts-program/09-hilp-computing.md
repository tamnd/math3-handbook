---
title: "Tính toán"
source: content/F13-proof-theory/01-hilberts-program/09-hilp-computing.md
source_hash: "b80b8e3a"
translator: agent
reviewed_by: ""
---

Chương này nhiều lần nói “máy có thể kiểm tra”. Đây là cái máy đó, cho hai hệ nhỏ nhất của chương: phép tính về tổng từ @sec:hilp-opening và các đẳng thức đúng của $\mathsf{PRA}$ giữa các số hạng số từ @sec:hilp-arithmetization.

## Chương trình kiểm tra

::: algorithm alg:hilp-check (Kiểm tra một phép suy dẫn)
Đầu vào: một danh sách các dòng. Mỗi dòng có một đẳng thức $t = u$, tên của một quy tắc, và số của các dòng mà quy tắc sử dụng.

Đầu ra: “đúng”, hoặc dòng đầu tiên không suy ra được.

1. Với mỗi dòng, tra các đẳng thức của các dòng mà nó nêu ra. Nếu một trong các số được nêu không nhỏ hơn số của chính dòng này thì dừng và báo dòng này.
2. So sánh đẳng thức của dòng với mẫu của quy tắc. Nếu không khớp thì dừng và báo dòng này.
3. Sau dòng cuối cùng, trả lời “đúng”.
:::

Một hạng thức là một cây với các ký hiệu $0$, $S$ và $+$ ở các nút, và `Same` so sánh hai cây từng ký hiệu một. Hàm `follows` có một trường hợp cho mỗi quy tắc trong tám quy tắc. Chương trình kiểm tra không đếm các ký hiệu $S$ và không biết số là gì.

```go file=examples/F13/checker/check.go region=check
// Check tests a derivation of the calculus. It returns nil if each line follows by its rule from earlier lines.
func Check(d []Line) error {
    for i, l := range d {
        var p []Eq // the premises of line i
        for _, j := range l.From {
            if j < 0 || j >= i {
                return fmt.Errorf("line %d uses line %d", i, j)
            }
            p = append(p, d[j].Eq)
        }
        if !follows(l.Rule, p, l.Eq) {
            return fmt.Errorf("line %d: %v does not follow by %s", i, l.Eq, l.Rule)
        }
    }
    return nil
}

// follows decides whether the equation e comes from the premises p by one rule.
func follows(rule string, p []Eq, e Eq) bool {
    l, r := e.L, e.R
    switch {
    case rule == "refl" && len(p) == 0:
        return Same(l, r)
    case rule == "sym" && len(p) == 1:
        return Same(l, p[0].R) && Same(r, p[0].L)
    case rule == "trans" && len(p) == 2:
        return Same(l, p[0].L) && Same(p[0].R, p[1].L) && Same(r, p[1].R)
    case rule == "succ" && len(p) == 1:
        return Same(l, S(p[0].L)) && Same(r, S(p[0].R))
    case rule == "left" && len(p) == 1:
        return l.Op == '+' && Same(l.L, p[0].L) && Same(r, Add(p[0].R, l.R))
    case rule == "right" && len(p) == 1:
        return l.Op == '+' && Same(l.R, p[0].L) && Same(r, Add(l.L, p[0].R))
    case rule == "add0" && len(p) == 0:
        return Same(l, Add(r, Zero))
    case rule == "addS" && len(p) == 0:
        return l.Op == '+' && l.R.Op == 'S' && Same(r, S(Add(l.L, l.R.L)))
    }
    return false
}
```

Chương trình kiểm tra đọc mỗi dòng một lần và so sánh một số lượng cố định các hạng thức. Vì vậy thời gian của nó nhiều nhất là một hằng số nhân với số dòng và với kích thước của dòng dài nhất. Điều kiện đầu tiên của bước 1 có vai trò quan trọng. Nếu không có điều kiện này, một dòng có thể dùng chính nó làm lý do, và $0 = S0$ sẽ được chấp nhận.

Kiểm tra thì dễ, còn tìm ra thì khó hơn. Chương trình có hai cách tìm phép suy dẫn. Hàm `Derive` làm theo đoạn văn sau @prop:hilp-toy-consistent và suy dẫn $t = \bar{n}$ với $n$ là số ký hiệu $S$ trong $t$. Với $SS0 + SS0$, nó cần 17 dòng, trong khi phép suy dẫn làm bằng tay có 7 dòng. Phương pháp này tổng quát, và nó không nhìn ra các lối tắt.

Hàm `Search` làm việc mà không cần ý tưởng nào. Nó liệt kê mọi hạng thức với nhiều nhất $n$ ký hiệu, viết ra các trường hợp riêng của ba quy tắc không có tiền đề, và áp dụng các quy tắc còn lại cho đến khi không có gì mới xuất hiện. Với $n = 5$, nó tìm được 83 trong 289 đẳng thức, đúng bằng số lượng mà @prop:hilp-toy-consistent cho phép. Với $n = 6$, nó tìm được 384 trong 1444 đẳng thức. @exr:hilp-seven-signs hỏi về trường hợp tiếp theo. Với các kích thước này, phép tìm kiếm tìm được mọi đẳng thức đúng, dù nó chỉ dùng các hạng thức trong phạm vi của cận. Chúng tôi nêu điều này như một kết quả của các lần chạy, chứ không phải như một định lý cho mọi $n$.

## Chứng minh cho các giá trị

Chương trình thứ hai làm theo các chứng minh của @lem:hilp-computes và @thm:hilp-provable-completeness. Nó nhận một định nghĩa $f$ và các số $n_1, \dots, n_k$, rồi viết các dòng có dạng $f(\bar{n}_1, \dots, \bar{n}_k) = \bar{m}$. Mỗi dòng suy ra từ một đẳng thức xác định và từ các dòng mà nó nêu ra.

```go file=examples/F13/checker/pra.go region=prove
// Prove returns lines that end with f(args) = val. It follows the proof of Theorem thm:hilp-provable-completeness:
// one case for each way to define a function, and a recursion on the last argument for "rec".
func Prove(f *Fun, args ...int) []Value {
    var d []Value
    prove(f, args, &d)
    return d
}

// prove adds lines for f(args) and returns the number of the last one and its value.
func prove(f *Fun, args []int, d *[]Value) (int, int) {
    val, from := 0, []int(nil)
    n := len(args)
    switch f.Kind {
    case "succ":
        val = args[0] + 1
    case "proj":
        val = args[f.I-1]
    case "comp":
        var mid []int
        for _, h := range f.Fs {
            i, v := prove(h, args, d)
            from, mid = append(from, i), append(mid, v)
        }
        i, v := prove(f.G, mid, d)
        from, val = append(from, i), v
    case "rec", "recA":
        x, y := slices.Clone(args[:n-1]), args[n-1]
        if y > 0 {
            i, v := prove(f, append(x, y-1), d)
            j, w := prove(f.G, append(x, y-1, v), d)
            from, val = []int{i, j}, w
        } else if f.Kind == "recA" {
            val = f.K
        } else {
            i, v := prove(f.Fs[0], x, d)
            from, val = []int{i}, v
        }
    }
    *d = append(*d, Value{f, slices.Clone(args), val, from})
    return len(*d) - 1, val
}
```

Các trường hợp `zero` và `recA` với $y = 0$ dùng giá trị ban đầu của `val` hoặc giá trị bắt đầu của đệ quy. Một hàm thứ hai kiểm tra danh sách và không bao giờ tính một giá trị nào của $f$. Nó chỉ so sánh các số hạng số.

| Đẳng thức | Số dòng |
| --- | --- |
| $2 + 2 = 4$ | 10 |
| $20 + 30 = 50$ | 122 |
| $3 \cdot 4 = 12$ | 74 |
| $6 \cdot 7 = 42$ | 212 |
| $2^5 = 32$ | 342 |
| $2^{10} = 1024$ | 8368 |

Số dòng tăng theo độ lớn của các giá trị chứ không theo số chữ số của chúng, vì đệ quy đi xuống 0 từng bước một. Tuy vậy, hàm viết ra danh sách này là đệ quy nguyên thủy, và đó là tất cả những gì @thm:hilp-provable-completeness cần. Định lý nói rằng $\mathsf{PRA}$ biết chương trình này đúng, với mỗi $f$ cố định và cùng một lúc cho mọi đối số.

Những gì các chương trình không làm được cũng thú vị không kém. Không lần chạy nào cho thấy phép tính về tổng không bao giờ đi tới $0 = S0$. Phép tìm kiếm với nhiều nhất năm ký hiệu không đi tới đẳng thức này, nhưng một phép suy dẫn có thể dùng những hạng thức dài hơn. Chỉ có chứng minh của @prop:hilp-toy-consistent bao quát mọi phép suy dẫn. Đây là bước đi từ việc kiểm tra các trường hợp tới một chứng minh hữu hạn luận, và đó là bước mà Hilbert mong muốn cho toàn bộ toán học.

::: check chk:hilp-computing

1. Vì sao ta có thể tin vào một phép suy dẫn mà `Search` tìm được, ngay cả khi `Search` có lỗi?
2. Một phép tìm kiếm với nhiều nhất bảy ký hiệu không tìm thấy $0 = S0$. Kết quả này chứng minh mệnh đề nào?
3. Vì sao `Prove` cần nhiều dòng cho $2^5$ hơn là cho $6 \cdot 7$, dù 32 nhỏ hơn 42?
:::
