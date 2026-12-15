---
title: Thuật toán DPLL
source: content/F2-logic/02-boolean-algebras-sat/08-bool-dpll.md
source_hash: "99e64b38"
translator: agent
reviewed_by: ""
---

Bảng chân trị thử cả $2^n$ phép gán. Một phép tìm kiếm gán giá trị cho từng biến một có thể dừng ngay khi một mệnh đề tuyển sai, và thường có thể suy ra giá trị của một biến thay vì đoán. Đây là ý tưởng của thủ tục của M. Davis và H. Putnam năm 1960 [@davis1960] theo dạng của M. Davis, G. Logemann và D. Loveland năm 1962 [@davis1962], gọi là **thuật toán DPLL** theo bốn cái tên đó. Các bộ giải đang được dùng ngày nay đều phát triển từ nó.

## Ba quy tắc

Với một tập $S$ các mệnh đề tuyển và một literal $\ell$, gọi $S|_\ell$ là phần còn lại của $S$ khi $\ell$ được làm cho đúng: xóa mỗi mệnh đề tuyển chứa $\ell$, và xóa $\overline{\ell}$ khỏi mỗi mệnh đề tuyển còn lại. Biến của $\ell$ không xuất hiện trong $S|_\ell$. Một phép gán $w$ với $w(\ell) = 1$ thỏa $S$ khi và chỉ khi nó thỏa $S|_\ell$.

1. Nếu $S$ chứa mệnh đề tuyển đơn vị $\{\ell\}$, mỗi phép gán thỏa $S$ đều làm $\ell$ đúng, nên $S$ thỏa được khi và chỉ khi $S|_\ell$ thỏa được. Thay $S$ bằng $S|_\ell$ với một mệnh đề tuyển đơn vị $\{\ell\}$, chừng nào còn một mệnh đề tuyển như vậy, là **lan truyền đơn vị**.
2. Một literal $\ell$ là thuần trong $S$ nếu $\overline{\ell}$ không xuất hiện trong mệnh đề tuyển nào. Khi đó $S|_\ell$ là một tập con của $S$, và một phép gán thỏa $S|_\ell$ vẫn thỏa nó khi $\ell$ được làm cho đúng, và khi đó nó thỏa $S$. Vậy $S$ thỏa được khi và chỉ khi $S|_\ell$ thỏa được.
3. Với mỗi literal $\ell$, $S$ thỏa được khi và chỉ khi $S|_\ell$ hoặc $S|_{\overline{\ell}}$ thỏa được. Đây là phép tách nhánh.

Hai quy tắc đầu không làm mất gì và không tốn phép tìm kiếm nào. Chỉ có quy tắc thứ ba phải đoán.

::: algorithm alg:bool-dpll (DPLL)
1. khi $S$ có một mệnh đề tuyển đơn vị $\{\ell\}$ hoặc một literal thuần $\ell$: thay $S$ bằng $S|_\ell$ và đặt $\ell$ đúng
2. nếu $S$ rỗng: trả về “thỏa được”
3. nếu $S$ chứa mệnh đề tuyển rỗng: trả về “không thỏa được”
4. chọn một literal $\ell$ của $S$; nếu DPLL trên $S|_\ell$ trả về “thỏa được”: trả về “thỏa được”
5. trả về câu trả lời của DPLL trên $S|_{\overline{\ell}}$
:::

::: proposition prop:bool-dpll-correct (Tính đúng của DPLL)
Trên mỗi tập hữu hạn $S$ các mệnh đề tuyển, @alg:bool-dpll dừng, và nó trả về “thỏa được” khi và chỉ khi $S$ thỏa được. Các literal mà nó đặt đúng trên đường đi tới câu trả lời “thỏa được”, với giá trị tùy ý cho các biến còn lại, cho một phép gán thỏa $S$.
:::

::: proof
Quy nạp mạnh theo số biến $n$ của $S$. Mỗi lần thay $S$ bằng $S|_\ell$ loại bỏ một biến, nên bước 1 kết thúc sau tối đa $n$ vòng, và theo quy tắc 1 và 2 nó không làm thay đổi câu trả lời. Nếu kết quả rỗng thì nó được mọi phép gán thỏa; nếu nó chứa mệnh đề tuyển rỗng thì không phép gán nào thỏa nó. Ngược lại, bước 4 và 5 gọi DPLL trên các tập có ít biến hơn, các lời gọi này cho câu trả lời đúng theo giả thiết quy nạp, và quy tắc 3 cho thấy câu trả lời cho $S$ là đúng. Tập các literal được làm cho đúng ở mỗi bước thỏa các mệnh đề tuyển bị xóa ở bước đó, điều này cho khẳng định thứ hai.
:::

## Một lần chạy

Lấy sáu mệnh đề tuyển của @fig:bool-opening:
$$ p \vee q, \quad \neg p \vee r, \quad \neg p \vee \neg r, \quad \neg q \vee s, \quad \neg q \vee \neg s \vee r, \quad q \vee \neg r \vee s. $$
Không có mệnh đề tuyển đơn vị nào, và mỗi biến đều xuất hiện cả dương lẫn âm, nên không literal nào thuần. Tách nhánh theo $p$. Với $p$ đúng, mệnh đề tuyển thứ nhất biến mất và hai mệnh đề tuyển tiếp theo trở thành $r$ và $\neg r$. Lan truyền đơn vị đặt $r$ đúng, và $\neg r$ trở thành mệnh đề tuyển rỗng: nhánh này thất bại. Với $p$ sai, mệnh đề tuyển thứ nhất trở thành mệnh đề tuyển đơn vị $q$, và hai mệnh đề tuyển tiếp theo biến mất. Lan truyền đơn vị đặt $q$ đúng, và để lại các mệnh đề tuyển $s$ và $\neg s \vee r$. Nó đặt $s$ đúng, để lại $r$, rồi đặt $r$ đúng, không để lại mệnh đề tuyển nào. Câu trả lời là “thỏa được”, với $p = 0$ và $q = r = s = 1$. Lần chạy đoán một lần và gọi DPLL 3 lần.

Chương trình examples/F2/sat làm theo @alg:bool-dpll. Nó giữ các mệnh đề tuyển dưới dạng các slice gồm các literal số nguyên, và `v` ghi lại các giá trị đã đặt cho tới lúc đó; `assign(c, l, v)` tính $S|_\ell$ và đặt $\ell$ đúng trong `v`.

```go file=examples/F2/sat/dpll.go region=dpll
st.Calls++
for {
    if len(c) == 0 {
        return true // no clause is left: each clause is satisfied
    }
    l, ok := Lit(0), false
    for _, cl := range c {
        if len(cl) == 0 {
            return false // an empty clause: this branch fails
        }
        if len(cl) == 1 {
            l, ok = cl[0], true // a unit clause
        }
    }
    if !ok {
        l, ok = pure(c)
    }
    if !ok {
        break
    }
    c = assign(c, l, v) // unit propagation, or a pure literal
}
l := c[0][0] // split on a literal of the first clause
w := append([]int{}, v...)
if dpll(assign(c, l, w), w, st) {
    copy(v, w)
    return true
}
return dpll(assign(c, -l, v), v, st)
```

Các bài kiểm thử của gói kiểm tra DPLL so với bảng chân trị của examples/F2/formula trên các công thức ngẫu nhiên có tối đa 12 biến. Chúng chạy DPLL trên CNF của @alg:bool-cnf và trên phép biến đổi Tseitin, và kiểm tra thuật toán đánh dấu so với DPLL trên các công thức Horn.

## Các đầu vào khó

Nguyên lý chuồng bồ câu nói rằng $n + 1$ con chim bồ câu không vừa vào $n$ chuồng nếu mỗi chuồng có tối đa một con (@cor:card-pigeonhole). Dưới dạng CNF, với một biến $x_{ij}$ cho “chim $i$ ở chuồng $j$”, nó là tập $P_n$ gồm các mệnh đề tuyển
$$ x_{i1} \vee \dots \vee x_{in} \quad (1 \leq i \leq n + 1), \qquad \neg x_{ij} \vee \neg x_{kj} \quad (1 \leq j \leq n, \ 1 \leq i < k \leq n + 1). $$
Các mệnh đề tuyển thứ nhất đặt mỗi con chim vào một chuồng, và các mệnh đề tuyển thứ hai không cho hai con chim ở cùng một chuồng. $P_n$ không thỏa được, và nó có $n(n + 1)$ biến. Trên $P_n$, chương trình ở trên thực hiện $2 \cdot n! - 1$ lời gọi với $n \leq 8$, và thời gian chạy của nó tăng theo cùng cách (@fig:bool-pigeonhole). Với $n = 8$ nó thực hiện 80639 lời gọi.

::: figure fig:bool-pigeonhole {fig=f2-bool-pigeonhole width=0.5}
Số lời gọi của DPLL trên các công thức chuồng bồ câu $P_n$ với $n$ từ 1 đến 8, trên thang logarit, đo bằng examples/F2/sat. Các số đếm là $2 \cdot n! - 1$: 1, 3, 11, 47, 239, 1439, 10079 và 80639. Thời gian tăng từ vài micro giây với $n \leq 2$ tới 7 giây với $n = 8$.
:::

Đây không phải là điểm yếu của cách ta chọn literal. A. Haken chứng minh năm 1985 rằng mỗi phép bác bỏ $P_n$ bằng phép hợp giải, một quy tắc kết hợp hai mệnh đề tuyển, có số bước mũ theo $n$ [@haken1985]. Một lần chạy DPLL kết thúc với “không thỏa được” có thể biến thành một phép bác bỏ bằng hợp giải có cỡ gần như vậy, nên mỗi lần chạy DPLL trên $P_n$ tốn thời gian mũ, bất kể thứ tự tách nhánh.

Các bộ giải hiện đại thêm vào DPLL việc học các mệnh đề tuyển mới từ mỗi nhánh thất bại, các quy tắc chọn biến tiếp theo, và việc khởi động lại. Chúng giải được nhiều đầu vào lớn từ việc kiểm tra phần cứng và phần mềm, nhưng các công thức chuồng bồ câu vẫn khó đối với chúng.

::: check chk:bool-dpll
1. Tính $S|_p$ với $S = \{p \vee q, \ \neg p \vee r, \ \neg q \vee \neg r\}$.
2. Những literal nào là thuần trong $\{p \vee \neg q, \ \neg q \vee r, \ q \vee \neg r\}$?
3. $P_2$ có bao nhiêu mệnh đề tuyển?
:::
