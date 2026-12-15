---
title: Kiểm tra các suy diễn bậc nhất
source: content/F2-logic/06-first-order-deduction/07-fnd-checking.md
source_hash: "ba0d4c06"
translator: agent
reviewed_by: ""
---

Bộ kiểm tra của @sec:pnd-checking được mở rộng cho các suy diễn bậc nhất. Các quy tắc cho các phép nối không cần thay đổi. Các quy tắc mới cần hai phép thử trên công thức, một cho một thể hiện $\varphi[t/x]$ và một cho một phép viết lại bằng một đẳng thức, và điều kiện biến riêng cần một phép thử trên các giả thiết mở của mỗi tiền đề.

## Định dạng văn bản

Gói examples/F2/nd đọc các suy diễn bậc nhất theo định dạng của Chương 3, với các công thức của gói examples/F2/fol của Chương 5. Các tên quy tắc mới là `allI`, `allE`, `exI`, `exE`, `eqI` và `eqE`. Quy tắc `exE` nhận một nhãn, cho giả thiết $\varphi$ của tiền đề thứ hai của nó, và các quy tắc mới khác không nhận nhãn nào. Phép suy dẫn của @fig:fnd-opening là

```text
(impI 1 {∀x (P(x) ∧ Q(x)) → ∀x P(x)} (allI {∀x P(x)} (andE1 {P(x)}
    (allE {P(x) ∧ Q(x)} (hyp 1 {∀x (P(x) ∧ Q(x))})))))
```

Một bước ${\forall}\mathrm{E}$ không nêu tên hạng thức $t$ của nó: bộ kiểm tra tự tìm. Cho $\varphi$, $x$ và $\psi$, hàm `Instance` duyệt $\varphi$ và $\psi$ cùng nhau. Ở chỗ $\varphi$ có một lần xuất hiện tự do của $x$, phần của $\psi$ ở cùng chỗ đó phải là $t$, và mọi phần như vậy phải bằng nhau. Ở các chỗ khác hai công thức phải khớp nhau. Cuối cùng, `Instance` kiểm tra rằng $t$ thế được cho $x$ trong $\varphi$ (@def:fol-substitutable). Nếu $x$ không tự do trong $\varphi$, thì $\psi$ phải là $\varphi$ và hạng thức nào cũng được. Một bước ${=}\mathrm{E}$ cũng không nêu tên công thức $\varphi$ của nó. Hàm `Rewrites` kiểm tra rằng kết luận đến từ tiền đề thứ hai khi một số lần xuất hiện của $t$ được thay bằng $u$. Nó cũng kiểm tra rằng không lần xuất hiện được thay nào nằm trong phạm vi của một lượng từ trên một biến của $t$ hoặc $u$. Một tập các lần xuất hiện như vậy cho $\varphi$: đặt một biến mới vào những chỗ được thay.

## Phép thử biến riêng

Điều kiện của một bước ${\forall}\mathrm{I}$ hoặc ${\exists}\mathrm{E}$ liên quan đến các giả thiết mở của một tiền đề. Một lá giả thiết là mở trong tiền đề của một bước $S$ khi và chỉ khi $S$ nằm trên đường đi từ lá tới gốc, bên dưới lá. Nếu một bước rút bỏ lá đó, thì $S$ cũng phải nằm phía trên bước đó. Bộ kiểm tra duyệt từ gốc, như trong @alg:pnd-check, và giữ một ngăn xếp các điều kiện đang có hiệu lực. Mỗi nhãn trong phạm vi ghi lại chiều cao của ngăn xếp tại bước rút bỏ nó. Tại một lá, các điều kiện ở trên chiều cao này chính là các điều kiện của các bước nằm giữa lá và bước rút bỏ nó.

::: algorithm alg:fnd-eigenvariable (Kiểm tra một suy diễn bậc nhất)
Đầu vào: một cây $D$ các nút. Đầu ra: danh sách các giả thiết mở của nó, hoặc một lỗi.

1. walk$(D)$ với phạm vi rỗng và ngăn xếp rỗng $C$; trả về danh sách các giả thiết mở mà phép duyệt thu thập được
2. tại một giả thiết $\gamma$ với nhãn $n$: cho $k = h$ nếu $n$ nằm trong phạm vi với công thức $\gamma$ và chiều cao $h$, ngược lại $k = 0$. Với mỗi $(R, x)$ trong $C$ ở trên chiều cao $k$: nếu $x$ tự do trong $\gamma$, lỗi
3. tại một bước ${\forall}\mathrm{I}$ trên $x$: đẩy $(\forall\mathrm{I}, x)$ vào, duyệt tiền đề, lấy ra
4. tại một bước ${\exists}\mathrm{E}$ trên $x$ với kết luận $\psi$ và nhãn $n$: nếu $x$ tự do trong $\psi$, lỗi. Duyệt tiền đề thứ nhất. Đẩy $(\exists\mathrm{E}, x)$ vào, duyệt tiền đề thứ hai với $n$ trong phạm vi cho $\varphi$ tại chiều cao $|C|$, lấy ra
5. tại một bước khác: kiểm tra quy tắc như trong @alg:pnd-check, với `Instance` cho ${\forall}\mathrm{E}$ và ${\exists}\mathrm{I}$ và `Rewrites` cho ${=}\mathrm{E}$; duyệt các tiền đề, với các nhãn của các quy tắc rút bỏ nằm trong phạm vi tại chiều cao $|C|$
:::

Ở bước 4, nhãn của ${\exists}\mathrm{E}$ vào phạm vi sau điều kiện của chính nó, nên phép thử bỏ qua giả thiết được rút bỏ $\varphi$, trong đó $x$ có thể tự do. Trong chương trình, `test` là bước 2, và `with` đẩy một điều kiện vào, duyệt một tiền đề rồi lấy điều kiện ra:

```go file=examples/F2/nd/focheck.go region=fcheck
var conds []condition
// test checks the open assumption f against the conditions that came into force after the first k
test := func(f *fol.Formula, k int) error {
    for _, c := range conds[k:] {
        if f.IsFree(c.x) {
            return fmt.Errorf("nd: %s on %s breaks the eigenvariable condition: %s is free in the open "+
                "assumption %s", c.rule, c.x, c.x, f)
        }
    }
    return nil
}
```

Tiếp theo là các trường hợp của các quy tắc mới. Mỗi chú thích phát biểu quy tắc, và các điều kiện của ${\forall}\mathrm{E}$, ${\exists}\mathrm{I}$ và ${=}\mathrm{E}$ nằm bên trong `Instance` và `Rewrites`:

```go file=examples/F2/nd/focheck.go region=quantifiers
case "allI": // ∀x φ from φ; x is not free in an open assumption of the premise
    if c.Kind != fol.All || !fol.Equal(c.A, s[0]) {
        return bad()
    }
    return with(d.Sub[0], "allI", c.Var, 0, nil)
case "allE": // φ[t/x] from ∀x φ, for a term t substitutable for x in φ
    if s[0].Kind != fol.All {
        return bad()
    }
    if _, ok := Instance(s[0].A, s[0].Var, c); !ok {
        return bad()
    }
case "exI": // ∃x φ from φ[t/x], for a term t substitutable for x in φ
    if c.Kind != fol.Ex {
        return bad()
    }
    if _, ok := Instance(c.A, c.Var, s[0]); !ok {
        return bad()
    }
case "exE": // ψ from ∃x φ and a derivation of ψ from [φ]; x is not free in ψ nor in another open assumption
    if s[0].Kind != fol.Ex || !fol.Equal(s[1], c) {
        return bad()
    }
    x := s[0].Var
    if c.IsFree(x) {
        return fmt.Errorf("nd: exE on %s breaks the eigenvariable condition: %s is free in the "+
            "conclusion %s", x, x, d.Concl)
    }
    if err := walk(d.Sub[0]); err != nil {
        return err
    }
    return with(d.Sub[1], "exE", x, d.Labels[0], s[0].A)
case "eqI": // t = t
    if c.Kind != fol.Eq || !fol.EqualTerms(c.Args[0], c.Args[1]) {
        return bad()
    }
case "eqE": // φ[u/x] from t = u and φ[t/x]
    if s[0].Kind != fol.Eq || !Rewrites(s[1], c, s[0].Args[0], s[0].Args[1]) {
        return bad()
    }
```

Với phép suy dẫn sai của @fig:fnd-faulty-forall, bộ kiểm tra dừng ở lá $P(x)$. Nhãn 1 của nó vào phạm vi tại chiều cao 1, bên dưới bước ${\forall}\mathrm{I}$ bên trong, và thông báo là

```text
nd: allI on x breaks the eigenvariable condition: x is free in the open assumption P(x)
```

::: proposition prop:fnd-check (Bộ kiểm tra đúng)
@alg:fnd-eigenvariable chấp nhận một cây $D$ khi và chỉ khi $D$ là một suy diễn bậc nhất, và khi đó nó trả về các giả thiết mở của $D$. Cho $n$ là tổng độ dài các công thức của $D$, và $q$ là số lớn nhất các bước ${\forall}\mathrm{I}$ và ${\exists}\mathrm{E}$ trên một đường đi từ một lá tới gốc. Nếu $D$ không có bước ${=}\mathrm{E}$ nào, thuật toán dùng nhiều nhất $c \cdot n (1 + q)$ bước với một hằng số $c$. Một bước ${=}\mathrm{E}$ thêm vào nhiều nhất $c$ lần tích các độ dài các công thức của nó.
:::

::: proof
Các phép thử của các quy tắc là các phép thử của @def:fnd-forall-rules, @def:fnd-exists-rules và @def:fnd-equality-rules, và phạm vi hoạt động như trong @prop:pnd-check. Với các điều kiện, bằng quy nạp theo phép duyệt, ngăn xếp chứa các điều kiện của các bước trên đường đi từ gốc tới nút hiện tại, theo thứ tự. Một nhãn trong phạm vi ghi lại số các bước như vậy nằm bên dưới bước đã nhận nhãn đó. Vậy tại một lá, các điều kiện ở trên chiều cao được ghi lại, hoặc tất cả các điều kiện với một lá mở trong $D$, là các điều kiện của các bước mà lá đó mở trong tiền đề của chúng. Bước 2 kiểm tra từng điều kiện đó, và bước 4 kiểm tra kết luận của ${\exists}\mathrm{E}$.

Về chi phí, mỗi nút được thăm một lần. Phép thử của một quy tắc so sánh các công thức tại bước của nó. Các phép so sánh trong `Instance` và trong phép thử của các quy tắc khác là tuyến tính theo độ dài các công thức, vì mỗi phần của một công thức được so sánh một lần. Trong `Rewrites` mỗi chỗ của công thức có thể được so sánh với $t$, điều này cho tích. Tại một lá $\gamma$, bước 2 kiểm tra nhiều nhất $q$ điều kiện, mỗi điều kiện trong thời gian tuyến tính theo độ dài của $\gamma$.
:::

Với các phép suy dẫn của chương này $q$ nhiều nhất là 2, và phép thử rẻ. Một phép suy dẫn có $q$ lớn có các chuỗi dài các bước lượng từ, và khi đó phép thử đọc mỗi lá một lần cho mỗi bước.

::: check chk:fnd-checking
1. Viết phép suy dẫn của @prop:fnd-exchange theo định dạng văn bản.
2. Bộ kiểm tra loại bỏ cây của @ex:fnd-exists-faulty tại nút nào và với thông báo nào?
3. `Instance` trả về gì với $\varphi = P(x)$, $\psi = P(y)$, và với $\varphi = R(x, x)$, $\psi = R(c, y)$?
:::
