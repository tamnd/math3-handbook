---
title: Bài toán thỏa được
source: content/F2-logic/02-boolean-algebras-sat/07-bool-sat.md
source_hash: "1c5c14bc"
translator: agent
reviewed_by: ""
---

Giờ ta chuyển từ cấu trúc sang tính toán. Nhiều câu hỏi của logic quy về một câu hỏi: một tập mệnh đề tuyển cho trước có thỏa được không? Theo @prop:plf-consequence-unsat, $\Gamma \models \varphi$ khi và chỉ khi $\Gamma \cup \{\neg \varphi\}$ không thỏa được, và một công thức là hằng đúng khi và chỉ khi phủ định của nó không thỏa được.

::: definition def:bool-sat (Bài toán thỏa được)
**Bài toán thỏa được**, viết tắt SAT, hỏi: cho một tập hữu hạn $S$ các mệnh đề tuyển, có phép gán chân trị nào thỏa mọi mệnh đề tuyển của $S$ không?
:::

::: lean def:bool-sat
:::

Bảng chân trị trả lời câu hỏi này trong thời gian cỡ $2^n \ell$, với $n$ biến và tổng độ dài $\ell$. Chưa biết thuật toán nào trả lời nó trong thời gian bị chặn bởi một đa thức theo $\ell$. Mục này xét một lớp đầu vào có một thuật toán nhanh, và một cách quy mỗi công thức về SAT mà không bị bùng nổ như ở @prop:bool-cnf-blowup.

## Công thức Horn

::: definition def:bool-horn (Công thức Horn)
Một **công thức Horn** là một CNF trong đó mỗi mệnh đề tuyển có tối đa một literal dương.
:::

::: lean def:bool-horn
:::

Một mệnh đề tuyển Horn đọc như một quy tắc. Mệnh đề tuyển $\neg p_1 \vee \dots \vee \neg p_k \vee q$ tương đương với $p_1 \wedge \dots \wedge p_k \to q$: nếu tất cả $p_1, \dots, p_k$ đều đúng thì $q$ đúng. Với $k = 0$ nó là sự kiện $q$. Một mệnh đề tuyển không có literal dương, $\neg p_1 \vee \dots \vee \neg p_k$, nói rằng $p_1, \dots, p_k$ không đồng thời đúng; gọi nó là một mục tiêu. Thuật toán đánh dấu các biến mà mọi phép gán thỏa công thức đều phải làm cho đúng.

::: algorithm alg:bool-horn (Thuật toán đánh dấu)
1. đánh dấu biến của mỗi sự kiện
2. khi có một quy tắc $p_1 \wedge \dots \wedge p_k \to q$ với $p_1, \dots, p_k$ đã được đánh dấu và $q$ chưa được đánh dấu: đánh dấu $q$
3. nếu có một mục tiêu với mọi biến của nó đã được đánh dấu: trả về “không thỏa được”
4. ngược lại: trả về phép gán cho 1 các biến đã đánh dấu và 0 các biến còn lại
:::

::: theorem thm:bool-horn-sat (Tính thỏa được của công thức Horn)
@alg:bool-horn là đúng. Nếu $H$ thỏa được thì phép gán $v_M$ mà nó trả về thỏa $H$, và mỗi phép gán thỏa $H$ cho giá trị 1 mỗi biến mà $v_M$ làm cho đúng. Với một bộ đếm cho mỗi mệnh đề tuyển, thuật toán chạy trong thời gian tuyến tính theo độ dài của $H$.
:::

::: proof
Cho $w$ thỏa $H$. Ta chứng minh bằng quy nạp theo thứ tự đánh dấu rằng $w$ cho giá trị 1 mỗi biến đã được đánh dấu. Một biến $q$ được đánh dấu bởi một quy tắc mà các biến khác của nó đã được đánh dấu trước đó; $w$ cho chúng giá trị 1, và $w$ thỏa quy tắc đó, nên $w(q) = 1$. Do đó nếu một mục tiêu có mọi biến đã được đánh dấu thì $w$ không thỏa nó, và $H$ không có phép gán nào thỏa nó.

Giả sử không mục tiêu nào có mọi biến đã được đánh dấu. Khi đó mỗi mục tiêu có một biến chưa được đánh dấu $p$, và $\neg p$ có giá trị 1 dưới $v_M$. Một quy tắc có đầu $q$ được thỏa nếu $q$ đã được đánh dấu. Nếu $q$ chưa được đánh dấu thì có một $p_i$ chưa được đánh dấu, vì nếu không thì bước 2 đã đánh dấu $q$; khi đó $\neg p_i$ có giá trị 1. Vậy $v_M$ thỏa $H$.

Về thời gian, với mỗi mệnh đề tuyển, giữ số literal âm của nó có biến chưa được đánh dấu, và với mỗi biến, giữ danh sách các mệnh đề tuyển mà nó xuất hiện âm trong đó. Đánh dấu một biến làm giảm các bộ đếm này, và một quy tắc được kích hoạt khi bộ đếm của nó về 0. Mỗi literal được xử lý một lần.
:::

@fig:bool-horn-marking chạy thuật toán trên năm mệnh đề tuyển. Chương trình examples/F2/sat/horn.go cài đặt nó với các bộ đếm của chứng minh.

::: figure fig:bool-horn-marking {fig=f2-bool-horn-marking width=0.9}
Thuật toán đánh dấu trên công thức Horn với các mệnh đề tuyển $p$, $p \to q$, $p \wedge q \to r$, $r \wedge s \to t$ và mục tiêu $\neg t$. Bước 1 đánh dấu $p$, và bước 2 đánh dấu $q$ rồi $r$. Quy tắc cho $t$ không bao giờ được kích hoạt, vì $s$ chưa được đánh dấu. Mục tiêu được thỏa, và câu trả lời là $p = q = r = 1$, $s = t = 0$.
:::

## Phép biến đổi Tseitin

Để quyết định một công thức $\varphi$ có thỏa được không, ta có thể đưa nó về CNF, nhưng theo @prop:bool-cnf-blowup CNF có thể dài theo cấp mũ. Lối thoát là đòi hỏi ít hơn sự tương đương. Gán một biến mới $x_\psi$ cho mỗi công thức con $\psi$ của $\varphi$ không phải là biến, và viết $x_p = p$ với một biến $p$. Với mỗi $\psi$ như vậy, viết các mệnh đề tuyển nói rằng $x_\psi \leftrightarrow \psi$ theo các biến mới của các phần của nó. Ví dụ, với $\psi = \alpha \wedge \beta$, công thức $x_\psi \leftrightarrow (x_\alpha \wedge x_\beta)$ tương đương với ba mệnh đề tuyển
$$ \neg x_\psi \vee x_\alpha, \quad \neg x_\psi \vee x_\beta, \quad x_\psi \vee \neg x_\alpha \vee \neg x_\beta. $$
**Phép biến đổi Tseitin** $T(\varphi)$ của $\varphi$ là tập tất cả các mệnh đề tuyển này cùng với mệnh đề tuyển $x_\varphi$, nói rằng $\varphi$ đúng (@fig:bool-tseitin).

::: figure fig:bool-tseitin {fig=f2-bool-tseitin width=0.9}
Phép biến đổi Tseitin của $(p \wedge q) \vee \neg r$. Mỗi nút trong của cây nhận một biến mới: $x_1$ cho gốc, $x_2$ cho $p \wedge q$ và $x_3$ cho $\neg r$. Các mệnh đề tuyển bên cạnh mỗi nút nói rằng biến của nút có giá trị của nút đó. Mệnh đề tuyển đơn vị $x_1$ đòi gốc phải đúng. Tổng cộng có 9 mệnh đề tuyển.
:::

::: algorithm alg:bool-tseitin (Phép biến đổi Tseitin)
1. duyệt cây cấu tạo của $\varphi$ từ các lá lên
2. | tại một biến $p$: literal của nó là $p$
3. | tại một nút $\psi$ có các phần với literal $a$ (và $b$): lấy một biến mới $x$, và thêm các mệnh đề tuyển của $x \leftrightarrow \psi$ theo $a$ và $b$; literal của $\psi$ là $x$
4. thêm mệnh đề tuyển đơn vị gồm literal của gốc
:::

Đây là thân của hàm `tseitin` trong examples/F2/sat, hàm này trả về literal của một nút. Các literal là số nguyên, và `-x` là $\neg x$.

```go file=examples/F2/sat/tseitin.go region=tseitin
if f.Kind == formula.Var {
    return vs.Lit(f.Name, false)
}
x := vs.Fresh()
add := func(cs ...Clause) { *out = append(*out, cs...) }
switch f.Kind {
case formula.Bot: // x ↔ ⊥
    add(Clause{-x})
    return x
case formula.Not: // x ↔ ¬a
    a := tseitin(f.A, vs, out)
    add(Clause{-x, -a}, Clause{x, a})
    return x
}
a, b := tseitin(f.A, vs, out), tseitin(f.B, vs, out)
switch f.Kind {
case formula.And: // x ↔ (a ∧ b)
    add(Clause{-x, a}, Clause{-x, b}, Clause{x, -a, -b})
case formula.Or: // x ↔ (a ∨ b)
    add(Clause{-x, a, b}, Clause{x, -a}, Clause{x, -b})
case formula.Imp: // x ↔ (a → b)
    add(Clause{-x, -a, b}, Clause{x, a}, Clause{x, -b})
case formula.Iff: // x ↔ (a ↔ b)
    add(Clause{-x, -a, b}, Clause{-x, a, -b}, Clause{x, a, b}, Clause{x, -a, -b})
}
return x
```

::: proposition prop:bool-tseitin (Phép biến đổi Tseitin)
Cho cây cấu tạo của $\varphi$ có $m$ nút. Khi đó $T(\varphi)$ có tối đa $4m + 1$ mệnh đề tuyển, mỗi mệnh đề tuyển có tối đa 3 literal, và nó thỏa được khi và chỉ khi $\varphi$ thỏa được. Chính xác hơn, mỗi phép gán thỏa $\varphi$ mở rộng theo đúng một cách thành một phép gán thỏa $T(\varphi)$, và mỗi phép gán thỏa $T(\varphi)$ thì thỏa $\varphi$.
:::

Chứng minh là @exr:bool-tseitin. $T(\varphi)$ không tương đương với $\varphi$, vì nó có nhiều biến hơn, nhưng nó thỏa được khi và chỉ khi $\varphi$ thỏa được, và SAT chỉ cần có vậy. Vậy SAT cho các CNF khó như bài toán thỏa được cho mọi công thức, sai khác một chi phí tuyến tính. Với cùng ý tưởng, mỗi mệnh đề tuyển có thể được cắt thành các mệnh đề tuyển 3 literal, nên SAT cho các mệnh đề tuyển có tối đa 3 literal, tức 3-SAT, khó như SAT. Với các mệnh đề tuyển có tối đa 2 literal có một thuật toán tuyến tính (@exr:bool-2sat).

## Định lý Cook

Năm 1971 S. Cook chứng minh rằng SAT khó như mọi bài toán trong một lớp rộng [@cook1971]. Một bài toán thuộc lớp NP nếu một câu trả lời được đề xuất, chẳng hạn một phép gán thỏa công thức, có thể được kiểm tra trong thời gian đa thức. Cook chỉ ra rằng mọi bài toán trong NP quy về SAT: một chương trình chạy trong thời gian đa thức biến mỗi đầu vào của bài toán thành một CNF thỏa được khi và chỉ khi câu trả lời là có. Vậy một thuật toán đa thức cho SAT sẽ cho một thuật toán đa thức cho mọi bài toán trong NP. Chưa biết thuật toán nào như vậy, và câu hỏi liệu có tồn tại một thuật toán như vậy hay không là bài toán P và NP. F5 định nghĩa máy và thời gian, và chứng minh định lý Cook.

::: check chk:bool-sat
1. Mệnh đề tuyển nào là Horn: $\neg p \vee q$, $p \vee q$, $\neg p \vee \neg q$, $r$?
2. Chạy thuật toán đánh dấu trên $p$, $p \to q$, $q \wedge r \to s$, $\neg p \vee \neg q$.
3. Viết các mệnh đề tuyển của $x \leftrightarrow (a \vee b)$.
:::
