---
title: Kiểm tra chứng minh
source: content/F2-logic/03-propositional-deduction/08-pnd-checking.md
source_hash: "624fcbae"
translator: agent
reviewed_by: ""
---

Tính chất 2 của @sec:pnd-why đòi hỏi rằng một thuật toán có thể kiểm tra một chứng minh. Mục này đưa ra thuật toán cho suy diễn tự nhiên và chỉ ra rằng nó chạy trong thời gian tuyến tính. Mục này cũng đưa ra một cách trình bày thứ hai cho cùng các phép suy dẫn đó, theo các dòng đánh số, là dạng được dùng trong nhiều sách giáo khoa và một số trợ lý chứng minh.

## Phép suy dẫn như dữ liệu

Một chương trình lưu một phép suy dẫn như một cây các nút. Mỗi nút chứa tên quy tắc của nó, các nhãn của nó, kết luận của nó và danh sách các phép suy dẫn của các tiền đề của nó. Một giả thiết là một nút có quy tắc `hyp`, nhãn riêng của nó và không có tiền đề. Gói examples/F2/nd đọc các phép suy dẫn ở một định dạng văn bản với một cặp ngoặc đơn cho mỗi nút:

```text
(impI 1 {p → (q → p)} (impI 2 {q → p} (hyp 1 {p})))
```

Đây là phép suy dẫn của @ex:pnd-h1 với $p$ và $q$. Tên các quy tắc là `andI`, `andE1`, `andE2`, `impI`, `impE`, `orI1`, `orI2`, `orE`, `botE` và `raa`. Quy tắc `orE` nhận hai nhãn, các quy tắc rút bỏ khác nhận một nhãn, và các quy tắc còn lại không nhận nhãn nào.

## Bộ kiểm tra

Ý tưởng đầu tiên là tính các giả thiết mở từ các lá đi xuống, như bước 2 của @def:pnd-derivation làm. Bộ kiểm tra của gói đi theo chiều ngược lại, từ gốc đi lên. Nó giữ một phạm vi, một ánh xạ từ nhãn tới công thức. Khi nó đi vào một tiền đề mà trong đó một quy tắc rút bỏ $\psi$ với nhãn $n$, nó đặt $n$ thành $\psi$, và khi nó rời tiền đề đó nó khôi phục giá trị cũ. Một giả thiết có nhãn nằm trong phạm vi phải mang công thức của phạm vi, và nó được rút bỏ. Một giả thiết có nhãn không nằm trong phạm vi là mở.

::: algorithm alg:pnd-check (Kiểm tra một phép suy dẫn)
Đầu vào: một cây $D$ các nút. Đầu ra: danh sách các giả thiết mở của nó, hoặc một lỗi.

1. walk$(D, s)$ với phạm vi rỗng $s$; trả về danh sách các giả thiết mở mà phép duyệt thu thập được
2. walk$(D, s)$: nếu $D$ là một giả thiết $\varphi$ với nhãn $n$:
3. nếu $n \in s$ và $s(n) \neq \varphi$: lỗi; nếu $n \notin s$: thêm $(\varphi, n)$ vào danh sách
4. ngược lại: nếu kết luận của $D$ và các kết luận của các tiền đề của nó không tạo thành một thể hiện của quy tắc của nó: lỗi
5. với mỗi tiền đề $D_i$: nếu quy tắc rút bỏ $\psi$ với nhãn $n \geq 1$ trong đó, walk$(D_i, s[n \mapsto \psi])$, ngược lại walk$(D_i, s)$
:::

Chương trình đi theo thuật toán. Trong đó, `Norm` thay $\neg \varphi$ bằng $\varphi \to \bot$ và $\varphi \leftrightarrow \psi$ bằng phép hội của hai phép kéo theo, để các quy tắc chỉ thấy $\wedge$, $\vee$, $\to$ và $\bot$. Hàm `under` duyệt một tiền đề với thêm một nhãn trong phạm vi.

```go file=examples/F2/nd/check.go region=check
var open []*formula.Formula
scope := map[int]*formula.Formula{}
var walk func(d *Derivation) error
// under walks d with the label l in scope for the formula f, and then restores the scope
under := func(d *Derivation, l int, f *formula.Formula) error {
    if l == 0 {
        return fmt.Errorf("nd: label 0 cannot be discharged")
    }
    old, had := scope[l]
    scope[l] = f
    err := walk(d)
    if had {
        scope[l] = old
    } else {
        delete(scope, l)
    }
    return err
}
walk = func(d *Derivation) error {
    c := Norm(d.Concl)
    s := make([]*formula.Formula, len(d.Sub))
    for i, p := range d.Sub {
        s[i] = Norm(p.Concl)
    }
    bad := func() error { return fmt.Errorf("nd: the rule %s does not give %s", d.Rule, d.Concl) }
    switch d.Rule {
    case "hyp":
        if f, ok := scope[d.Labels[0]]; ok {
            if !formula.Equal(f, c) {
                return fmt.Errorf("nd: the assumption %s has label %d, which discharges %s", d.Concl,
                    d.Labels[0], f)
            }
            return nil
        }
        open = append(open, d.Concl)
        return nil
    case "andI":
        if !formula.Equal(c, formula.Conj(s[0], s[1])) {
            return bad()
        }
    case "andE1", "andE2":
        if s[0].Kind != formula.And || !formula.Equal(c, part(s[0], d.Rule == "andE1")) {
            return bad()
        }
    case "impI":
        if c.Kind != formula.Imp || !formula.Equal(c.B, s[0]) {
            return bad()
        }
        return under(d.Sub[0], d.Labels[0], c.A)
    case "impE":
        if !formula.Equal(s[0], formula.Impl(s[1], c)) {
            return bad()
        }
    case "orI1", "orI2":
        if c.Kind != formula.Or || !formula.Equal(s[0], part(c, d.Rule == "orI1")) {
            return bad()
        }
    case "orE":
        if s[0].Kind != formula.Or || !formula.Equal(s[1], c) || !formula.Equal(s[2], c) {
            return bad()
        }
        if err := walk(d.Sub[0]); err != nil {
            return err
        }
        if err := under(d.Sub[1], d.Labels[0], s[0].A); err != nil {
            return err
        }
        return under(d.Sub[2], d.Labels[1], s[0].B)
    case "botE":
        if !formula.Equal(s[0], bot) {
            return bad()
        }
    case "raa":
        if !formula.Equal(s[0], bot) {
            return bad()
        }
        return under(d.Sub[0], d.Labels[0], formula.Impl(c, bot))
    }
    for _, p := range d.Sub {
        if err := walk(p); err != nil {
            return err
        }
    }
    return nil
}
err := walk(d)
```

::: proposition prop:pnd-check (Bộ kiểm tra đúng và tuyến tính)
@alg:pnd-check báo một lỗi khi và chỉ khi $D$ không phải là một phép suy dẫn. Nếu $D$ là một phép suy dẫn, nó trả về các giả thiết mở của @def:pnd-open-assumption. Nó thăm mỗi nút một lần, và thời gian của nó tuyến tính theo tổng độ dài các công thức của $D$.
:::

::: proof
Bằng quy nạp trên $D$ ta chỉ ra rằng walk$(D, s)$ kết thúc không có lỗi khi và chỉ khi $D$ là một phép suy dẫn và mỗi cặp mở $(\chi, n)$ của $D$ với $n \in s$ có $\chi = s(n)$. Trong trường hợp đó nó thu thập các cặp mở của $D$ có nhãn không nằm trong $s$. Với một lá, đây là bước 3. Với một nút có quy tắc, bước 4 kiểm tra thể hiện. Cho quy tắc rút bỏ $\psi$ với nhãn $n$ trong tiền đề $D_i$. Theo giả thiết quy nạp, phép duyệt trên $D_i$ thành công đúng khi $D_i$ là một phép suy dẫn, các cặp mở của nó có nhãn $n$ có công thức $\psi$, và các cặp mở khác của nó khớp với $s$. Phần ở giữa chính là điều kiện của bước 2 của @def:pnd-derivation. Nó thu thập các cặp mở của $D_i$ không có nhãn $n$ và không có các nhãn của $s$, đó là các cặp vẫn mở trong $D$. Với phạm vi rỗng ở gốc, đây là khẳng định cần chứng minh. Mỗi nút được thăm một lần, và công việc tại một nút là một phép so sánh công thức, trong thời gian tuyến tính theo độ dài của chúng; một ánh xạ cho mỗi bước của phạm vi trong thời gian trung bình hằng số.
:::

@fig:pnd-checker cho thấy phạm vi tại mỗi hàng của phép suy dẫn của H2. Một chương trình kiểm tra một phép suy dẫn không cần tìm kiếm và không cần bảng chân trị. Phép suy dẫn mang mọi thông tin, và bộ kiểm tra chỉ xác nhận từng bước. Đây là điều làm cho các trợ lý chứng minh đáng tin cậy: chương trình kiểm tra chứng minh nhỏ, và mọi việc tìm kiếm chứng minh diễn ra bên ngoài nó.

::: figure fig:pnd-checker {fig=f2-pnd-checker width=0.95}
@alg:pnd-check trên phép suy dẫn của tiên đề H2. Từ kết luận đi lên, mỗi ${\to}\mathrm{I}$ thêm nhãn của nó vào phạm vi, được ghi ở bên phải theo từng hàng. Mỗi lá, được tô màu, tìm thấy nhãn của nó trong phạm vi của hàng của nó với cùng công thức, nên cả bốn lá đều được rút bỏ và phép suy dẫn không có giả thiết mở nào.
:::

## Các dòng có hộp

Một phép suy dẫn cũng có thể được viết thành các dòng đánh số. Mỗi dòng có một công thức và một lý do. Một giả thiết mở ra một hộp, được vẽ như một vạch dọc, và quy tắc rút bỏ giả thiết đó đóng hộp lại: nó dẫn ra cả hộp như một khoảng các dòng. Một dòng bên trong một hộp có thể dùng các dòng phía trên nó trong cùng hộp hoặc trong một hộp bao ngoài, nhưng không được dùng các dòng bên trong một hộp đã đóng. Đây là cách trình bày của F. B. Fitch, và @fig:pnd-fitch cho thấy cùng một phép suy dẫn theo cả hai cách.

::: figure fig:pnd-fitch {fig=f2-pnd-fitch width=0.95}
Phép suy dẫn của $(p \vee q) \to (q \vee p)$ dưới dạng một cây (bên trái) và dưới dạng bảy dòng có hộp (bên phải). Hộp của dòng 1 kéo dài tới dòng 6, và ${\to}\mathrm{I}$ ở dòng 7 đóng nó lại. Các hộp từ dòng 2 tới dòng 3 và từ dòng 4 tới dòng 5 là hai trường hợp của ${\vee}\mathrm{E}$ ở dòng 6.
:::

Hai cách trình bày mang cùng thông tin. Để biến các dòng thành một cây, hãy bắt đầu từ dòng cuối và vẽ phía trên mỗi dòng các cây của các dòng mà nó dẫn ra, với một giả thiết mà một hộp đóng lại được vẽ như một lá được rút bỏ. Một dòng được dẫn ra hai lần cho hai bản sao, nên cây có thể lớn hơn danh sách các dòng. Để biến một cây thành các dòng, hãy liệt kê các nút của nó sao cho mỗi tiền đề đứng trước kết luận của nó, và vẽ một hộp cho mỗi giả thiết được rút bỏ quanh các dòng phụ thuộc vào nó. Các dòng dễ viết tay hơn, vì chúng mọc từ trên xuống dưới. Cây cho thấy ngay mỗi công thức phụ thuộc vào những giả thiết nào.

::: check chk:pnd-checking
1. Hãy viết cây bên phải của @fig:pnd-discharge theo định dạng văn bản.
2. @alg:pnd-check báo gì với `(impI 1 {p → q} (hyp 1 {q}))`?
3. Trong @fig:pnd-fitch, dòng 5 có được dẫn ra dòng 3 không? Vì sao không?
:::
