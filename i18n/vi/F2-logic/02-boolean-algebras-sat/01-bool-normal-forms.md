---
title: Dạng chuẩn
source: content/F2-logic/02-boolean-algebras-sat/01-bool-normal-forms.md
source_hash: "26fecb8c"
translator: agent
reviewed_by: ""
---

Ở F1 bạn đọc một công thức từ một bảng chân trị, mỗi hàng có giá trị T cho một số hạng (@exr:stmt-dnf). Mục này chứng minh rằng phương pháp đó luôn đúng, và đưa ra một phương pháp thứ hai viết lại công thức bằng các luật logic. Mục này cũng cho thấy một trong hai dạng chuẩn có thể dài hơn công thức theo cấp mũ.

## Literal và mệnh đề tuyển

Một phép tuyển dài $\psi_1 \vee \psi_2 \vee \psi_3$ là cách viết tắt của $((\psi_1 \vee \psi_2) \vee \psi_3)$, và điều tương tự đúng với $\wedge$. Theo các luật kết hợp và giao hoán của @prop:stmt-laws, giá trị không phụ thuộc vào cách nhóm hay thứ tự của các phần. Phép tuyển của không công thức nào là $\bot$, và phép hội của không công thức nào là $\neg \bot$, để các quy tắc dưới đây cũng đúng với $k = 0$.

::: definition def:bool-literal (Literal và mệnh đề tuyển)
Một **literal** là một biến $p$ hoặc phủ định $\neg p$ của một biến. Hai literal $p$ và $\neg p$ là bù nhau, và ta viết $\overline{\ell}$ cho literal bù với $\ell$. Một **mệnh đề tuyển** là một phép tuyển $\ell_1 \vee \dots \vee \ell_k$ của các literal. Mệnh đề tuyển với $k = 0$ là mệnh đề tuyển rỗng $\bot$.
:::

::: lean def:bool-literal
:::

::: definition def:bool-cnf (Dạng chuẩn hội)
Một công thức ở **dạng chuẩn hội**, viết tắt CNF, khi nó là một phép hội $C_1 \wedge \dots \wedge C_m$ của các mệnh đề tuyển.
:::

::: lean def:bool-cnf
:::

::: definition def:bool-dnf (Dạng chuẩn tuyển)
Một công thức ở **dạng chuẩn tuyển**, viết tắt DNF, khi nó là một phép tuyển $D_1 \vee \dots \vee D_m$ trong đó mỗi $D_i$ là một phép hội của các literal.
:::

::: lean def:bool-dnf
:::

Ví dụ, $(p \vee \neg q) \wedge \neg r$ ở dạng CNF với hai mệnh đề tuyển, và $(p \wedge \neg q) \vee (\neg p \wedge q)$ ở dạng DNF. Một literal đơn lẻ ở cả hai dạng.

Một phép gán chân trị thỏa một mệnh đề tuyển khi nó cho giá trị 1 ít nhất một literal của mệnh đề tuyển đó, và nó thỏa một CNF khi nó thỏa từng mệnh đề tuyển. Vậy thứ tự các literal trong một mệnh đề tuyển và các lần lặp lại không quan trọng, và điều tương tự đúng với các mệnh đề tuyển của một CNF. Các chương trình lưu một mệnh đề tuyển dưới dạng một tập literal và một CNF dưới dạng một tập mệnh đề tuyển. Theo cách nhìn này, mệnh đề tuyển rỗng không có literal nào và không phép gán nào thỏa nó, còn CNF không có mệnh đề tuyển nào thì được mọi phép gán thỏa.

## Mọi công thức đều có cả hai dạng chuẩn

::: theorem thm:bool-normal-form (Dạng chuẩn)
Mỗi công thức $\varphi$ tương đương logic với một công thức ở dạng DNF và với một công thức ở dạng CNF, cả hai có các biến thuộc $\operatorname{var}(\varphi)$.
:::

::: proof
Cho $\operatorname{var}(\varphi) = \{p_1, \dots, p_n\}$. Với một phép gán $v$ trên các biến này, đặt $\mu_v = \ell_1 \wedge \dots \wedge \ell_n$, trong đó $\ell_i = p_i$ nếu $v(p_i) = 1$ và $\ell_i = \neg p_i$ nếu $v(p_i) = 0$. Một phép gán $w$ thỏa $\mu_v$ khi và chỉ khi $w$ trùng với $v$ trên $p_1, \dots, p_n$. Gọi $\delta$ là phép tuyển của các $\mu_v$ trên các phép gán $v$ có $\overline{v}(\varphi) = 1$. Khi đó $w$ thỏa $\delta$ khi và chỉ khi $w$ trùng trên $\operatorname{var}(\varphi)$ với một phép gán thỏa $\varphi$, và theo @prop:plf-coincidence điều này xảy ra khi và chỉ khi $w$ thỏa $\varphi$. Vậy $\delta$ là một DNF tương đương với $\varphi$. Nếu không có $v$ nào thỏa $\varphi$ thì $\delta = \bot$; để giữ các biến của $\varphi$ ta có thể dùng $p_1 \wedge \neg p_1$ thay thế.

Với CNF, áp dụng phần thứ nhất cho $\neg \varphi$: ta được một DNF $\mu_1 \vee \dots \vee \mu_m$ tương đương với $\neg \varphi$. Khi đó $\varphi$ tương đương với $\neg(\mu_1 \vee \dots \vee \mu_m)$, và theo luật De Morgan (@prop:de-morgan-logic) và phép thay thế (@prop:plf-replacement), tương đương với $\neg \mu_1 \wedge \dots \wedge \neg \mu_m$. Lại theo luật De Morgan, $\neg(\ell_1 \wedge \dots \wedge \ell_n)$ tương đương với mệnh đề tuyển $\overline{\ell_1} \vee \dots \vee \overline{\ell_n}$, vì $\neg \neg p$ tương đương với $p$.
:::

::: lean thm:bool-normal-form
:::

Chứng minh đọc DNF từ bảng, như ở F1: mỗi hàng có giá trị 1 cho một phép hội (@fig:bool-dnf-from-table). CNF có một mệnh đề tuyển cho mỗi hàng có giá trị 0, và mệnh đề tuyển đó loại hàng này ra.

::: figure fig:bool-dnf-from-table {fig=f2-bool-dnf-from-table width=0.8}
Bảng của hàm đa số của ba biến, có giá trị 1 khi ít nhất hai biến bằng 1. Mỗi hàng có giá trị 1 cho một phép hội các literal, và phép tuyển của bốn phép hội là một DNF cho bảng. Mỗi hàng có giá trị 0 cho một mệnh đề tuyển của một CNF.
:::

## Dạng chuẩn bằng phép viết lại

Một bảng có $2^n$ hàng, nên chứng minh thứ nhất chậm với một công thức có nhiều biến. Một phương pháp thứ hai biến đổi công thức từng bước, và mỗi bước thay một công thức con bằng một công thức tương đương, nên theo @prop:plf-replacement kết quả tương đương với $\varphi$.

::: algorithm alg:bool-cnf (CNF bằng phép viết lại)
1. thay mỗi $\psi \leftrightarrow \chi$ bằng $(\neg \psi \vee \chi) \wedge (\psi \vee \neg \chi)$, và mỗi $\psi \to \chi$ bằng $\neg \psi \vee \chi$
2. đưa mỗi $\neg$ vào trong bằng $\neg(\psi \wedge \chi) \equiv \neg \psi \vee \neg \chi$, $\neg(\psi \vee \chi) \equiv \neg \psi \wedge \neg \chi$ và $\neg \neg \psi \equiv \psi$, cho đến khi $\neg$ chỉ đứng trước các biến và $\bot$
3. thay $\neg \bot$ và $\bot$ bằng CNF rỗng và mệnh đề tuyển rỗng
4. phân phối: thay $\psi \vee (\chi_1 \wedge \chi_2)$ bằng $(\psi \vee \chi_1) \wedge (\psi \vee \chi_2)$, và trường hợp đối xứng, cho đến khi không còn $\wedge$ nào nằm trong một $\vee$
:::

Chương trình examples/F2/sat làm bốn bước trong một lần đệ quy. Hàm `cnf(f, pos, vs)` trả về một CNF của $f$ khi `pos` đúng và một CNF của $\neg f$ khi nó sai, nên bước 2 diễn ra trên đường đi xuống. Bước 4 là hàm `product`. Hàm này biến phép tuyển của hai CNF thành một CNF, có các mệnh đề tuyển là các hợp $C \cup D$ của một mệnh đề tuyển $C$ của CNF thứ nhất và một mệnh đề tuyển $D$ của CNF thứ hai.

```go file=examples/F2/sat/cnf.go region=cnf
switch f.Kind {
case formula.Var:
    return CNF{{vs.Lit(f.Name, !pos)}}
case formula.Bot:
    if pos {
        return CNF{{}} // the empty clause: value 0
    }
    return CNF{} // no clause: value 1
case formula.Not:
    return cnf(f.A, !pos, vs)
}
A := func(p bool) CNF { return cnf(f.A, p, vs) } // A(true) is a CNF of A, A(false) of ¬A
B := func(p bool) CNF { return cnf(f.B, p, vs) }
switch {
case f.Kind == formula.And && pos: // A ∧ B
    return append(A(true), B(true)...)
case f.Kind == formula.And: // ¬A ∨ ¬B
    return product(A(false), B(false))
case f.Kind == formula.Or && pos: // A ∨ B
    return product(A(true), B(true))
case f.Kind == formula.Or: // ¬A ∧ ¬B
    return append(A(false), B(false)...)
case f.Kind == formula.Imp && pos: // ¬A ∨ B
    return product(A(false), B(true))
case f.Kind == formula.Imp: // A ∧ ¬B
    return append(A(true), B(false)...)
case pos: // (¬A ∨ B) ∧ (A ∨ ¬B)
    return append(product(A(false), B(true)), product(A(true), B(false))...)
}
// ¬(A ↔ B) is (A ∨ B) ∧ (¬A ∨ ¬B)
return append(product(A(true), B(true)), product(A(false), B(false))...)
```

## Cái giá của phép phân phối

Bước 4 có thể nhân kích thước lên. Tích của một CNF có $a$ mệnh đề tuyển và một CNF có $b$ mệnh đề tuyển có $ab$ mệnh đề tuyển. Mệnh đề tiếp theo cho thấy không phương pháp nào khác làm tốt hơn trên một số công thức.

::: proposition prop:bool-cnf-blowup (CNF có thể dài theo cấp mũ)
Cho $\varphi_n = (p_1 \wedge q_1) \vee \dots \vee (p_n \wedge q_n)$, một DNF với $2n$ literal. Mỗi CNF tương đương với $\varphi_n$ có ít nhất $2^n$ mệnh đề tuyển.
:::

::: proof
Cho $\psi$ là một CNF tương đương với $\varphi_n$. Với mỗi cách chọn $x = (x_1, \dots, x_n)$ với $x_i \in \{p_i, q_i\}$, gọi $v_x$ là phép gán cho 0 cho $x_1, \dots, x_n$ và 1 cho $n$ biến còn lại. Khi đó $v_x$ làm mỗi $p_i \wedge q_i$ sai, nên $\overline{v_x}(\psi) = 0$, và một mệnh đề tuyển $C_x$ nào đó của $\psi$ có giá trị 0 dưới $v_x$.

Ta khẳng định rằng $C_x$ chứa literal $x_i$ với mọi $i$. Nếu không, gọi $w$ là $v_x$ với $x_i$ đổi thành 1. Khi đó $w$ làm $p_i \wedge q_i$ đúng, nên $w$ thỏa $\psi$ và $C_x$. Nhưng $w$ và $v_x$ chỉ khác nhau tại $x_i$, và $C_x$ không chứa $x_i$ (theo giả sử) cũng không chứa $\neg x_i$ (literal này có giá trị 1 dưới $v_x$). Vậy $C_x$ có cùng giá trị 0 dưới $w$, mâu thuẫn. Ngoài ra $C_x$ không chứa literal $y$ nào với $v_x(y) = 1$, vì $C_x$ sai dưới $v_x$. Vậy các biến xuất hiện trong $C_x$ dưới dạng literal dương đúng là $x_1, \dots, x_n$. Các cách chọn $x$ khác nhau cho các mệnh đề tuyển $C_x$ khác nhau, và có $2^n$ cách chọn.
:::

Phương pháp của `product` cho đúng $2^n$ mệnh đề tuyển với $\varphi_n$, nên cận này là chặt. @fig:bool-cnf-blowup so sánh hai kích thước. CNF là dạng mà các thuật toán thỏa được của @sec:bool-sat và @sec:bool-dpll cần, và @sec:bool-sat chỉ ra cách tránh sự bùng nổ này nếu ta đòi hỏi ít hơn sự tương đương.

::: figure fig:bool-cnf-blowup {fig=f2-bool-cnf-blowup width=0.5}
Kích thước của $\varphi_n = (p_1 \wedge q_1) \vee \dots \vee (p_n \wedge q_n)$ so với số mệnh đề tuyển của CNF ngắn nhất của nó, với $n$ từ 1 đến 10, trên thang lôgarit. Công thức có $2n$ literal, và CNF có $2^n$ mệnh đề tuyển.
:::

::: check chk:bool-normal-forms
1. Công thức nào sau đây ở dạng CNF, công thức nào ở dạng DNF: $p \wedge \neg q$, $(p \vee q) \wedge \neg r$, $\neg(p \vee q)$, $(p \wedge q) \vee r$?
2. Đọc một DNF và một CNF của $p \leftrightarrow q$ từ bảng của nó.
3. Hàm `product` cho bao nhiêu mệnh đề tuyển với phép tuyển của một CNF có 3 mệnh đề tuyển và một CNF có 4 mệnh đề tuyển?
:::
