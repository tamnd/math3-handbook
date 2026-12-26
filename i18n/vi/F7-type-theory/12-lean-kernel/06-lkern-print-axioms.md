---
title: Một khai báo dùng những gì
source: content/F7-type-theory/12-lean-kernel/06-lkern-print-axioms.md
source_hash: "085e4596"
translator: agent
reviewed_by: ""
---

F4 đã đọc đầu ra của `#print axioms` như một sự kiện về một chứng minh (@fig:tac-axioms). Ở đây ta định nghĩa nó tính gì, chứng minh rằng câu trả lời có đúng nghĩa như vẻ ngoài của nó, và tính lại nó bên ngoài Lean, từ một tệp mà Lean ghi ra.

## Các tiên đề của một khai báo

Lệnh `#print axioms` là hàm `CollectAxioms.collect` của tệp `Lean/Util/CollectAxioms.lean`. Nó duyệt các hằng mà một khai báo nêu tên, theo các cạnh sau.

::: definition def:lkern-axiom-dependency (Các tiên đề của một khai báo)
Trong một môi trường, một khai báo $d$ *dùng* một hằng $c$ nếu $c$ xuất hiện trong kiểu của $d$. Nó cũng dùng $c$ nếu $d$ là một định nghĩa, một định lý hay một hằng mờ và $c$ xuất hiện trong giá trị của nó, hoặc nếu $d$ là một kiểu quy nạp và $c$ là một trong các hàm tạo của nó. Một hàm đệ quy nguyên thủy chỉ dùng các hằng trong kiểu của nó, và bốn hằng của kiểu thương không dùng gì cả. Ta gọi **các tiên đề của một khai báo** $d$, ký hiệu $D(d)$, là các tiên đề đạt tới được từ $d$ qua một chuỗi gồm không hoặc nhiều lần dùng.
:::

::: lean def:lkern-axiom-dependency
:::

::: proposition prop:lkern-print-axioms (Những gì #print axioms in ra) {lean="none: phát biểu nói về kết quả của một lệnh, điều mà một phát biểu trong Lean không diễn đạt được"}
Với một khai báo $d$ của môi trường, `#print axioms d` in ra tên các phần tử của $D(d)$, sắp theo thứ tự `Name.lt`, dưới dạng `'d' depends on axioms: [a, b, c]`, hoặc in `'d' does not depend on any axioms` nếu $D(d)$ rỗng.
:::

::: proof
Hàm `collect` thăm mỗi hằng nhiều nhất một lần. Với mỗi hằng, nó đọc loại khai báo của hằng đó và thăm các hằng của kiểu, các hằng của giá trị với `defnInfo`, `thmInfo` và `opaqueInfo`, và các hàm tạo với `inductInfo`. Với `ctorInfo` và `recInfo` nó chỉ thăm kiểu, và với `quotInfo` thì không thăm gì. Đây chính là các lần dùng của @def:lkern-axiom-dependency. Một tiên đề thêm tên của chính nó vào một tập. Khi lần thăm một hằng kết thúc, tập của hằng đó được thêm vào tập của hằng đã gọi nó. Vậy khi kết thúc, tập của $d$ chứa mọi tiên đề đạt tới được từ $d$, và không chứa tên nào khác. Trước khi thăm các lần dùng của một hằng, `collect` đánh dấu hằng đó bằng một danh sách rỗng, nên một chu trình, chẳng hạn một kiểu quy nạp và các hàm tạo của nó, sẽ dừng lại thay vì lặp mãi. Tập được sắp theo `Name.lt` rồi in ra. Các hằng của các tệp trước được tra trong một bảng đã được tính theo cùng cách khi các tệp đó được biên dịch.
:::

Thứ tự `Name.lt` xếp một tên có ít phần hơn lên trước, và so sánh các tên có cùng số phần từ trái sang phải. Vì vậy dòng của F4 là `[propext, Classical.choice, Quot.sound]`.

::: theorem thm:lkern-axiom-closure (Các tiên đề của một khai báo là đủ) {lean="none: thư viện này chỉ có tính đóng của tập hằng, chưa có khẳng định rằng nhân chấp nhận môi trường nhỏ hơn"}
Cho $E$ là một môi trường mà nhân kiểm tra chấp nhận, và $d$ là một khai báo của $E$. Bỏ khỏi $E$ mọi khai báo $e$ với $D(e) \not\subseteq D(d)$, và gọi kết quả là $E'$. Khi đó $d$ thuộc $E'$, và nhân kiểm tra chấp nhận $E'$, với các khai báo theo thứ tự của $E$. Vậy $d$ là một định lý của Lean với các tiên đề $D(d)$ và không tiên đề nào khác.
:::

::: proof
Vì $D(d) \subseteq D(d)$, khai báo $d$ thuộc $E'$. Nếu $e$ dùng $c$ thì $D(c) \subseteq D(e)$, vì một chuỗi xuất phát từ $c$ là một chuỗi xuất phát từ $e$; vậy nếu $e$ thuộc $E'$ thì $c$ thuộc $E'$. Một hàm đệ quy nguyên thủy $R$ của một kiểu quy nạp $I$ thuộc $E'$ nếu $I$ cũng vậy. Kiểu của nó nêu tên $I$ và, trong các tiền đề phụ, nêu tên các hàm tạo của $I$ và các hằng trong kiểu của chúng, và tất cả các hằng này đều được $I$ hoặc các hàm tạo của nó dùng. Gọi $K$ là các hằng mà nhân kiểm tra đưa vào bằng mã của chính nó: `Nat`, `Nat.zero`, `Nat.succ`, `String`, `String.ofList`, `Char`, `Char.ofNat`, `List`, `List.nil`, `List.cons`, `Bool`, `Bool.true`, `Bool.false` và `Eq`. Trong Lean 4.36.0, `#print axioms` không cho tiên đề nào với mỗi hằng trong số đó, nên $D(k) = \emptyset$ và $K$ nằm trong $E'$. Các phép toán của @prop:lkern-nat-literals không thuộc $K$, vì nhân kiểm tra chỉ tính toán với một phép toán ở nơi hạng thức nêu tên nó: `Nat.land`, `Nat.lor` và `Nat.xor` phụ thuộc vào `propext`.

Bây giờ kiểm tra $E'$ theo thứ tự, và gọi $e$ là khai báo tiếp theo của nó. Phép kiểm tra $e$ trong $E$ chỉ tham khảo các khai báo đứng trước $e$, và ta chứng minh rằng nó chỉ tham khảo các khai báo của $E'$. Phép kiểm tra suy ra kiểu, đưa các hạng thức về dạng chuẩn tắc đầu yếu và so sánh chúng (@def:lkern-defeq), bắt đầu từ kiểu và giá trị của $e$. Mỗi bước chỉ đưa vào các hằng thuộc ba loại. Loại thứ nhất là các hằng trong kiểu hoặc giá trị của một hằng đã có mặt (qua phép suy ra kiểu hoặc một bước δ). Loại thứ hai là các hằng trong quy tắc của một hàm đệ quy nguyên thủy đã có mặt và của hàm tạo mà nó gặp (qua một bước ι). Loại thứ ba là các hằng của $K$ (qua một literal, số học của @prop:lkern-nat-literals, bước 2 của @def:lkern-defeq, hoặc quy tắc của kiểu thương). Bằng quy nạp theo các bước, mỗi hằng đều thuộc $E'$. Một khai báo của $E'$ có cùng kiểu và giá trị như trong $E$, nên mỗi bước cho cùng một câu trả lời, và phép kiểm tra $e$ thành công trong $E'$ như nó đã thành công trong $E$.
:::

Định lý này là lý do `#print axioms` có thể được tin cậy như một danh sách: một tiên đề nằm ngoài danh sách có thể bị xóa đi mà chứng minh vẫn được chấp nhận. Nó không nói rằng mỗi tiên đề trong danh sách là cần thiết: `Classical.em` liệt kê `Quot.sound` chỉ vì `funext` được chứng minh từ nó. @fig:lkern-axioms cho thấy bao đóng này với ba định lý của Mathlib.

::: figure fig:lkern-axioms {fig=f7-lkern-axioms width=1.0}
Các tiên đề của ba định lý của Mathlib, được tính bằng `#print axioms` trong math3-lean, với một chuỗi các lần dùng cho mỗi tiên đề. `Nat.Prime.two_le` dùng `propext` qua một bổ đề của `simp`. `Nat.gcd_comm` cũng dùng `Quot.sound`, qua bổ đề phương trình của `Nat.gcd` và `funext`. `Nat.exists_infinite_primes` dùng cả ba, và `Classical.choice` đến qua `Classical.propDecidable`.
:::

Cuốn sách này kiểm tra điều đó cho mỗi liên kết với Lean của nó: bước `checkaxioms` của math3-lean đọc đầu ra của `#print axioms` và báo thất bại khi gặp một tên nằm ngoài ba tiên đề (@prop:m3l-axioms-check).

## Định dạng xuất

Công cụ `lean4export` ghi môi trường của một tệp Lean ra một tệp văn bản, mỗi dòng một đối tượng JSON. Mỗi tên, mỗi cấp vũ trụ và mỗi biểu thức nhận một số, và một dòng sau tham chiếu tới nó bằng số đó, nên một hạng thức xuất hiện nhiều lần chỉ được ghi một lần. Một dòng `"in"` thêm một tên, `"il"` thêm một cấp và `"ie"` thêm một biểu thức, tức là một trong các hàm tạo của @def:lkern-expression với các số thay cho các thành phần của nó. Các dòng khác thêm các khai báo: `axiom`, `def`, `thm`, `opaque`, `quot`, hoặc `inductive` cùng các hàm tạo và hàm đệ quy nguyên thủy của nó. @fig:lkern-export đặt các dòng bên cạnh hạng thức mà chúng mã hóa.

::: figure fig:lkern-export {fig=f7-lkern-export width=1.0}
Các dòng cuối của bản xuất của định nghĩa `twice` bên cạnh cây của giá trị $\lambda f.\,\lambda x.\,f\,(f\,x)$ của nó. Các dòng 9 đến 14 của bảng biểu thức dựng cây từ dưới lên: hai chỉ số de Bruijn, hai phép áp dụng và hai λ-hạng thức, mỗi dòng tham chiếu tới các số trước đó. Dòng `def` nêu kiểu 8 và giá trị 14, với độ cao 1.
:::

Ta đã viết tệp Lean `Tiny.lean` với prelude được tắt: các tiên đề `N`, `z`, `s`, `P` và `p0`, các định nghĩa `twice` và `two` của @fig:lkern-lazy, và hai định lý. `leanexport` của Lean 4.36.0, tức là `lean4export` 3.1.0, ghi bản xuất của tệp này trong 60 dòng.

::: algorithm alg:lkern-export (Đọc một bản xuất) {lean="none: thuật toán phân tích các tệp xuất dạng JSON, và Lean chưa có bộ phân tích như vậy"}
Đầu vào: một tệp xuất. Đầu ra: môi trường mà tệp mô tả, hoặc dòng hỏng đầu tiên.

1. Khởi tạo ba bảng, với số 0 cho tên rỗng và cho cấp không.
2. Với mỗi dòng, phân tích đối tượng JSON.
3. Nếu nó có trường `in`, `il` hoặc `ie`, dựng tên, cấp hoặc biểu thức từ các số trong đó, và lưu kết quả dưới số ghi trong trường đó. Mỗi số trong các số này phải đã có trong bảng của nó.
4. Nếu không, nó là một khai báo: dựng khai báo từ các bảng, kiểm tra rằng tên của nó là mới, và thêm nó vào môi trường, theo thứ tự của tệp.
:::

```go file=examples/F7/lkern/export.go region=lkern-read
// Read reads an export in the format of lean4export 3.1, one JSON object
// a line, in which each line refers only to numbers of earlier lines.
func Read(r io.Reader) (*Env, error) {
    rd := &reader{
        names:  map[int]Name{0: {}},
        levels: map[int]*Level{0: {Op: "zero"}},
        exprs:  map[int]Expr{},
        env:    &Env{ByName: map[string]*Decl{}},
    }
    sc := bufio.NewScanner(r)
    sc.Buffer(make([]byte, 1<<20), 1<<26)
    for sc.Scan() {
        rd.env.Lines++
        line := strings.TrimSpace(sc.Text())
        if line == "" {
            continue
        }
        var o rec
        if err := json.Unmarshal([]byte(line), &o); err != nil {
            return nil, fmt.Errorf("line %d: %v", rd.env.Lines, err)
        }
        if err := rd.line(o); err != nil {
            return nil, fmt.Errorf("line %d: %v", rd.env.Lines, err)
        }
    }
    return rd.env, sc.Err()
}
```

Các bước 3 và 4 là hàm `line`. Một dòng tham chiếu tới một số chưa được định nghĩa sẽ dừng bộ đọc, nên tệp không thể chứa một chu trình. Trên `Tiny.lean`, bộ đọc tìm thấy chín khai báo theo thứ tự phụ thuộc, với `P` và `p0` đứng trước `s`.

::: algorithm alg:lkern-axioms (Các tiên đề của mỗi khai báo) {lean="none: thuật toán dùng phương pháp của Tarjan trên đồ thị sử dụng, một việc dài khi viết bằng Lean"}
Đầu vào: một môi trường. Đầu ra: $D(d)$ với mỗi khai báo $d$, dưới dạng của `#print axioms`.

1. Dựng đồ thị các lần dùng của @def:lkern-axiom-dependency, bằng hàm `Deps` dưới đây.
2. Tìm các thành phần liên thông mạnh của đồ thị bằng phương pháp của Tarjan, sao cho mỗi thành phần được hoàn tất sau các thành phần mà nó dùng.
3. Với mỗi thành phần, theo thứ tự đó, lấy hợp của các tiên đề trong thành phần và các tập của các thành phần mà nó dùng, và gán tập này cho mỗi phần tử của thành phần.
4. Sắp mỗi tập theo `Name.lt` và in nó ra như `#print axioms` làm.
:::

```go file=examples/F7/lkern/axioms.go region=lkern-deps
// Deps gives the constants that the declaration d uses, as #print axioms
// follows them.
func Deps(d *Decl) []Name {
    var out []Name
    add := func(n Name) { out = append(out, n) }
    if d.Kind != Quot {
        Consts(d.Type, add)
    }
    switch d.Kind {
    case Def, Thm, Opaque:
        Consts(d.Value, add)
    case Inductive:
        out = append(out, d.Ctors...)
    }
    return out
}
```

Trên bản xuất của `Tiny.lean`, lệnh `lkern -axioms tiny.ndjson` in ra

```text
read 60 lines, 9 declarations
'N' depends on axioms: [N]
'z' depends on axioms: [N, z]
'P' depends on axioms: [N, P]
'p0' depends on axioms: [N, P, p0, z]
's' depends on axioms: [N, s]
'twice' depends on axioms: [N]
'two' depends on axioms: [N, s, z]
'two_eq' depends on axioms: [N, P, s, z]
'lets' depends on axioms: [N, P, s, z]
```

và `#print axioms` trong Lean in ra đúng chín dòng đó. Ta cũng đã xuất một tệp dùng `Classical.em`, `Nat.add_comm`, `funext` và `native_decide`, gồm 13 637 dòng. Trên tệp này chương trình khớp với `#print axioms` ở mỗi khai báo trong 397 khai báo có tên mà một lệnh có thể viết ra.

## Các trình kiểm tra độc lập

Một **trình kiểm tra độc lập** là một chương trình đọc một bản xuất và kiểm tra lại mỗi khai báo trong đó, bằng mã riêng của nó cho các quy tắc của @sec:lkern-checking. Nó không dùng chung mã nào với nhân kiểm tra của Lean, nên một lỗi trong nhân kiểm tra chỉ lọt qua nếu trình kiểm tra có cùng lỗi đó. Sổ tay tham khảo của Lean liệt kê các trình sau [@leanreference2026]:

- `con-leche`, viết bằng Lean, và `con-ron`, viết bằng Rust, mà tài liệu tham khảo gọi là các nhân kiểm tra đã được kiểm chứng. Văn bản trợ giúp của `con-leche` phát biểu định lý `ConLeche.no_proof_of_False` của nó: một môi trường mà nó chấp nhận không có hằng nào có kiểu `False`;
- `nanoda`, của Chris Bailey, viết bằng Rust;
- `lean4lean`, nhân kiểm tra của Lean được Carneiro viết lại bằng Lean, với một số phần được kiểm chứng theo một đặc tả của lý thuyết kiểu [@carneiro2024].

Thư mục `bin` của bộ công cụ Lean 4.36.0 chứa cả bốn trình này, và cả `leanchecker`, chương trình chạy lại các tệp của một dự án trong chính nhân kiểm tra của Lean.

Ta đã chạy `con-leche`, `con-ron` và `nanoda` trên bản xuất của `Classical.em`, `Nat.add_comm`, `funext`, `propext` và `Quot.sound` cùng mọi phụ thuộc của chúng, gồm 3 981 dòng. `con-leche` và `con-ron` mỗi trình chấp nhận 126 khai báo: 69 định nghĩa, 37 định lý, 3 tiên đề và 17 kiểu quy nạp. `nanoda` kiểm tra 166 khai báo mà không có lỗi kiểu nào, vì nó còn đếm cả 19 hàm tạo, 17 hàm đệ quy nguyên thủy và 4 hằng của kiểu thương. `lean4lean` từ chối các tệp của Lean 4.36.0 vì phần đầu tệp không tương thích. Trên `Tiny.lean`, `con-leche` và `con-ron` từ chối tiên đề `N` vì đó là một tiên đề không chuẩn.

::: algorithm alg:lkern-check (Kiểm tra một bản xuất trong nhân kiểm tra của Chương 9) {lean="none: thuật toán cần bộ đọc tệp xuất, alg:lkern-export, mà Lean chưa có"}
Đầu vào: một môi trường do @alg:lkern-export đọc. Đầu ra: một vết của phép kiểm tra mỗi khai báo, hoặc khai báo đầu tiên không được chấp nhận hoặc không nằm trong mảnh được xét.

1. Với mỗi khai báo $d$, theo thứ tự, dừng lại nếu $d$ có tham số vũ trụ hoặc không phải là một tiên đề, một định nghĩa, một định lý hay một hằng mờ.
2. Dịch kiểu của $d$ sang một hạng thức của Chương 9: các chỉ số trở thành tên, `forallE` và `lam` trở thành Π và λ, và `letE x A v b` trở thành redex β $(\lambda x{:}A.\,b)\,v$. Một literal hay một phép chiếu sẽ dừng việc chạy lại.
3. Nếu $d$ là một tiên đề, kiểm tra rằng kiểu của nó là một kiểu và thêm nó vào.
4. Nếu không, dịch giá trị, kiểm tra nó theo kiểu bằng nhân kiểm tra của Chương 9, ghi lại vết, và thêm $d$ như một định nghĩa, hoặc như một tiên đề nếu nó là hằng mờ.
:::

```go file=examples/F7/lkern/check.go region=lkern-check
val, err := Translate(d.Value, used)
if err != nil {
    return log, fmt.Errorf("%s: %v", name, err)
}
k := cic.NewKernel(env)
if err := k.Run(cic.Show(val), cic.Show(ty)); err != nil {
    return log, fmt.Errorf("%s %s rejected: %v", d.Kind, name, err)
}
log = append(log, fmt.Sprintf("%s %s : %s", d.Kind, name, cic.Show(ty)))
for _, l := range k.Log {
    log = append(log, "  "+l)
}
```

Trên `Tiny.lean`, lệnh `lkern -check tiny.ndjson` in ra, sau các tiên đề và hai định nghĩa,

```text
theorem two_eq : P (s (s z)) → P two
  λ(h : P (s (s z))). h : P (s (s z)) → P (s (s z))
  P (s (s z)) → P (s (s z)) ≡ P (s (s z)) → P two by δ two, δ twice, β, β
  ⊢ λ(h : P (s (s z))). h : P (s (s z)) → P two
theorem lets : P ((λ(y : N). s y) (s z)) → P two
  λ(h : P ((λ(y : N). s y) (s z))). h : P ((λ(y : N). s y) (s z)) → P ((λ(y : N). s y) (s z))
  P ((λ(y : N). s y) (s z)) → P ((λ(y : N). s y) (s z)) ≡ P ((λ(y : N). s y) (s z)) → P two by β, δ two, δ twice, β, β
  ⊢ λ(h : P ((λ(y : N). s y) (s z))). h : P ((λ(y : N). s y) (s z)) → P two
all declarations checked
```

Các định lý được kiểm tra bằng quy tắc chuyển đổi, với các bước của bảng bên trái của @fig:lkern-lazy. Bước 2 chặt hơn Lean: nó đọc một `let` như một redex β. Vì vậy nó từ chối một giá trị cần định nghĩa của biến của nó để định kiểu tốt, như trong ví dụ của @sec:lkern-checking. Định lý `lets` không có `let` như vậy, và qua được với thêm một bước β.

::: check chk:lkern-print-axioms
1. Vì sao `twice` phụ thuộc vào tiên đề `N`, dù giá trị của nó không dùng tiên đề nào?
2. @thm:lkern-axiom-closure nói gì về một định lý mà `#print axioms` không in ra tiên đề nào?
:::
