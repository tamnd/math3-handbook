---
title: "Tính thỏa được"
source: content/D12-algorithms/12-cook-levin/01-ckl-sat.md
source_hash: "3563976e"
translator: agent
reviewed_by: ""
---

## Công thức ở dạng chuẩn hội

Một biến Boole nhận giá trị đúng hoặc sai. Một literal là một biến $x_i$ hoặc phủ định $\neg x_i$ của nó. Một mệnh đề tuyển là một phép “hoặc” của các literal, như $(x_1 \vee \neg x_2 \vee x_3)$, và một công thức ở dạng chuẩn hội, gọi là công thức CNF, là một phép “và” của các mệnh đề tuyển. Một phép gán cho mỗi biến một giá trị. Nó thỏa mãn một mệnh đề tuyển nếu nó làm ít nhất một literal của mệnh đề tuyển đó đúng. Nó thỏa mãn công thức nếu nó thỏa mãn mọi mệnh đề tuyển.

::: definition def:ckl-cnf-sat (CNF-SAT)
**Bài toán CNF-SAT** là bài toán quyết định: cho một công thức $\varphi$ ở dạng chuẩn hội, có một phép gán nào thỏa mãn $\varphi$ không? Một công thức có một phép gán như vậy là thỏa được.
:::

::: lean def:ckl-cnf-sat
:::

Kích thước của $\varphi$ là số literal của nó, đếm trong mọi mệnh đề tuyển. Nó sai khác số bit của mã không quá một thừa số $O(\log n)$, với $n$ là số biến. Mệnh đề tuyển rỗng không có literal nào để làm đúng, nên không phép gán nào thỏa mãn nó. Công thức rỗng không có mệnh đề tuyển nào, và mọi phép gán đều thỏa mãn nó.

::: example ex:ckl-running (Một công thức với ba mệnh đề tuyển)
Ví dụ xuyên suốt của chương là công thức $\varphi = C_1 \wedge C_2 \wedge C_3$ với
$$
C_1 = (x_1 \vee \neg x_2 \vee x_3), \quad C_2 = (\neg x_1 \vee x_2 \vee x_3), \quad C_3 = (\neg x_1 \vee \neg x_2 \vee \neg x_3).
$$
Phép gán $x_1 = x_2 = 1$, $x_3 = 0$ thỏa mãn nó: $x_1$ đúng trong $C_1$, $x_2$ đúng trong $C_2$, và $\neg x_3$ đúng trong $C_3$. Phép gán $x_1 = 1$, $x_2 = x_3 = 0$ thì không, vì mọi literal của $C_2$ đều sai.
:::

Mọi hàm Boole của $n$ biến đều có một công thức CNF: lấy một mệnh đề tuyển cho mỗi phép gán mà tại đó hàm sai, với các literal mà phép gán này làm sai. Công thức này có thể có $2^n$ mệnh đề tuyển. Dù vậy, các công thức nhỏ vẫn diễn đạt được nhiều điều kiện, và đó là lý do tính thỏa được là một bài toán đầu tiên hữu ích.

::: proposition prop:ckl-sat-in-np (CNF-SAT thuộc NP) {lean="none: chứng minh cần một bộ kiểm chứng cho các công thức CNF dưới dạng một máy với nhiều ngăn xếp, và chứng minh này dài"}
CNF-SAT thuộc NP.
:::

::: proof
Chứng chỉ là một phép gán, một xâu $n$ bit, và $n$ không vượt quá kích thước của $\varphi$. Bộ kiểm chứng đọc lần lượt các mệnh đề tuyển và tra giá trị của mỗi literal. Đó là $O(|\varphi|)$ lần tra, nên thời gian là đa thức. Nếu $\varphi$ thỏa được, một phép gán thỏa mãn nó là một chứng chỉ. Nếu không, không xâu $n$ bit nào qua được phép kiểm tra.
:::

Trong Go một literal là một số: $2i$ chỉ $x_i$ và $2i + 1$ chỉ $\neg x_i$, với các biến đánh số từ 0. Đây là mã của hàm `TwoSAT` ở Chương 6. Phương thức `Eval` là bộ kiểm chứng của chứng minh trên.

```go file=examples/D12/sat/sat.go region=cnf-type
// CNF is a formula in conjunctive normal form over the variables 0, ..., N-1.
// Each clause is a list of literals, and the formula is the conjunction of its clauses.
type CNF struct {
    N       int
    Clauses [][]int
}

// Pos and Neg return the two literals of the variable i.
func Pos(i int) int { return 2 * i }
func Neg(i int) int { return 2*i + 1 }

// Eval reports whether the assignment x makes every clause of f true.
func (f CNF) Eval(x []bool) bool {
    for _, c := range f.Clauses {
        ok := false
        for _, l := range c {
            if x[l>>1] != (l&1 == 1) { // the literal 2i is true when x[i] is true
                ok = true
                break
            }
        }
        if !ok {
            return false
        }
    }
    return true
}
```

## Hai thuật toán

Thuật toán trực tiếp thử cả $2^n$ phép gán và kiểm tra mỗi phép gán trong $O(|\varphi|)$ bước, nên thời gian của nó là $O(2^n |\varphi|)$.

```go file=examples/D12/sat/sat.go region=brute-sat
x := make([]bool, f.N)
for mask := 0; mask < 1<<f.N; mask++ {
    for i := range x {
        x[i] = mask>>i&1 == 1
    }
    if f.Eval(x) {
        return x, true
    }
}
return nil, false
```

Quay lui làm tốt hơn trên hầu hết các công thức. Nó gán giá trị cho từng biến một, và dừng một nhánh ngay khi một mệnh đề tuyển có mọi literal sai. Nó cũng dùng một lựa chọn bắt buộc: khi mọi literal của một mệnh đề tuyển trừ một literal đều sai, literal cuối cùng phải đúng. Quy tắc này là lan truyền đơn vị. Phương pháp này là của M. Davis và H. Putnam [@davis1960] và, ở dạng có quay lui, của M. Davis, G. Logemann và D. Loveland [@davis1962], và nó được gọi là DPLL theo tên bốn tác giả.

::: algorithm alg:ckl-dpll (Quay lui với lan truyền đơn vị)
Đầu vào: một công thức CNF $\varphi$ và một phép gán bộ phận $a$.

1. lặp cho tới khi không mệnh đề tuyển nào thay đổi: nếu một mệnh đề tuyển có mọi literal sai dưới $a$, trả về sai; nếu mọi literal trừ một đều sai và literal đó còn tự do, đặt nó đúng trong $a$
2. nếu mọi biến đã có giá trị: trả về đúng
3. chọn một biến tự do $x$
4. với $v$ lần lượt là 1, 0: nếu lời gọi trên $\varphi$ và $a$ với $x = v$ trả về đúng, trả về đúng
5. hoàn tác các giá trị đã đặt trong lời gọi này và trả về sai
:::

Hàm `DPLL` của gói đi theo các bước này. Nó giữ một vết các biến mà nó đặt, để bước 5 hoàn tác chúng theo thứ tự.

Trên ví dụ xuyên suốt, lời gọi đặt $x_1 = 1$. Chưa mệnh đề tuyển nào bị buộc. Sau đó nó đặt $x_2 = 1$, và $C_3$ còn một literal tự do, nên lan truyền đơn vị đặt $x_3 = 0$. Mọi biến đã có giá trị và không mệnh đề tuyển nào sai, nên lời gọi trả về đúng sau hai lựa chọn.

Trong trường hợp xấu nhất thuật toán vẫn duyệt một cây có $2^n$ lá. Các phép kiểm thử so sánh `DPLL` với `BruteSAT` trên hàng nghìn công thức ngẫu nhiên, và chúng luôn khớp nhau. Không có thuật toán nào đã biết quyết định mọi công thức trong thời gian $O(c^n)$ với một $c < 2$ nào đó khi các mệnh đề tuyển có thể dài. Mục tiếp theo giải thích vì sao không trông đợi một thuật toán thời gian đa thức.

::: check chk:ckl-sat
1. Công thức $(x_1 \vee x_2) \wedge (\neg x_1 \vee x_2) \wedge (x_1 \vee \neg x_2) \wedge (\neg x_1 \vee \neg x_2)$ có thỏa được không?
2. Viết một công thức CNF đúng khi và chỉ khi nhiều nhất một trong $x_1, x_2, x_3$ đúng.
3. Chạy @alg:ckl-dpll trên $(x_1 \vee x_2) \wedge (\neg x_1) \wedge (\neg x_2 \vee x_3)$ bằng tay.
:::
