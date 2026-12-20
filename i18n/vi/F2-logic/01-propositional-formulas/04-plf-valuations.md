---
title: Phép gán chân trị
source: content/F2-logic/01-propositional-formulas/04-plf-valuations.md
source_hash: "665848c7"
translator: agent
reviewed_by: ""
---

Cho tới giờ, một công thức là một xâu không có ý nghĩa. Ý nghĩa xuất hiện khi ta cho mỗi biến một giá trị chân lý. Khi đó mỗi công thức cũng nhận một giá trị chân lý, được tính từ giá trị của các phần của nó như trong các bảng chân trị của F1. Trong cuốn sách này, các giá trị chân lý là các số 1 cho đúng và 0 cho sai, thay cho T và F của F1; các số làm cho các quy tắc ngắn gọn.

## Phép gán và sự mở rộng của nó

::: definition def:plf-truth-assignment (Phép gán chân trị)
Một **phép gán chân trị** là một hàm $v$ từ một tập các biến mệnh đề vào $\{0, 1\}$. Khi miền xác định của $v$ chứa $\operatorname{var}(\varphi)$, ta nói rằng $v$ là một phép gán cho $\varphi$.
:::

::: lean def:plf-truth-assignment
:::

Các quy tắc của các phép nối là các bảng chân trị của F1, Chương 1, được viết thành các hàm trên $\{0, 1\}$:
$$ \neg a = 1 - a, \quad a \wedge b = \min(a, b), \quad a \vee b = \max(a, b), \quad (a \to b) = \max(1 - a, b), \quad (a \leftrightarrow b) = \begin{cases} 1 & a = b \\ 0 & a \neq b. \end{cases} $$ {#eq:plf-truth-functions}
Chẳng hạn, $a \to b$ bằng 0 chỉ khi $a = 1$ và $b = 0$, như trong F1.

::: theorem thm:plf-valuation-extension (Mở rộng một phép gán)
Cho $v$ là một phép gán chân trị trên tập mọi biến. Có đúng một hàm $\overline{v}$ từ các công thức vào $\{0, 1\}$ sao cho $\overline{v}(p) = v(p)$ với mỗi biến $p$, $\overline{v}(\bot) = 0$, $\overline{v}(\neg \psi) = 1 - \overline{v}(\psi)$, và $\overline{v}((\psi \circ \chi)) = \overline{v}(\psi) \circ \overline{v}(\chi)$ với các hàm của @eq:plf-truth-functions.
:::

::: proof
Đây là @thm:plf-recursion-formulas với $X = \{0, 1\}$, $a(p) = v(p)$, $a(\bot) = 0$, $g_\neg(x) = 1 - x$, và $g_\circ$ là hàm của $\circ$ trong @eq:plf-truth-functions.
:::

::: lean thm:plf-valuation-extension
:::

Số $\overline{v}(\varphi)$ là *giá trị* của $\varphi$ dưới $v$. Khi $\overline{v}(\varphi) = 1$, ta nói rằng $v$ thỏa $\varphi$. Giá trị chảy ngược lên cây từ các lá, như @fig:plf-valuation-flow cho thấy.

::: figure fig:plf-valuation-flow {fig=f2-plf-valuation-flow width=0.5}
Giá trị của các nút của cây của $((p \wedge q) \to \neg r)$ dưới $p = q = r = 1$. Các giá trị đi lên từ các lá. Gốc nhận $1 \to 0 = 0$.
:::

## Giá trị phụ thuộc vào các biến của công thức

Một phép gán chân trị cho mỗi biến một giá trị, nhưng giá trị của $\varphi$ chỉ dùng các biến xuất hiện trong $\varphi$. Đây là lý do một bảng chân trị chỉ liệt kê các biến đó.

::: proposition prop:plf-coincidence (Sự trùng khớp)
Cho $v$ và $w$ là các phép gán chân trị trùng nhau trên $\operatorname{var}(\varphi)$. Khi đó $\overline{v}(\varphi) = \overline{w}(\varphi)$.
:::

::: proof
Bằng quy nạp theo $\varphi$, ta chứng minh khẳng định cho mọi $v$ và $w$ cùng lúc. Nếu $\varphi$ là một biến $p$ thì $p \in \operatorname{var}(\varphi)$, nên $\overline{v}(p) = v(p) = w(p) = \overline{w}(p)$. Nếu $\varphi = \bot$, cả hai giá trị đều bằng 0. Nếu $\varphi = \neg \psi$ thì $\operatorname{var}(\psi) = \operatorname{var}(\varphi)$, nên $v$ và $w$ trùng nhau trên $\operatorname{var}(\psi)$, và theo giả thiết quy nạp $\overline{v}(\psi) = \overline{w}(\psi)$; vậy $\overline{v}(\varphi) = 1 - \overline{v}(\psi) = \overline{w}(\varphi)$. Nếu $\varphi = (\psi \circ \chi)$ thì $v$ và $w$ trùng nhau trên $\operatorname{var}(\psi)$ và trên $\operatorname{var}(\chi)$, vì cả hai đều là tập con của $\operatorname{var}(\varphi)$. Giả thiết quy nạp cho các giá trị bằng nhau với $\psi$ và với $\chi$, và do đó với $\varphi$.
:::

::: lean prop:plf-coincidence
:::

Vậy ta có thể nói về giá trị của $\varphi$ dưới một phép gán mà miền xác định là một tập bất kỳ chứa $\operatorname{var}(\varphi)$. Hãy mở rộng nó theo một cách bất kỳ cho mọi biến; theo @prop:plf-coincidence, giá trị không phụ thuộc vào cách chọn.

## Tính giá trị và bảng

Định nghĩa của $\overline{v}$ là một phép đệ quy, và việc tính nó cũng vậy.

::: algorithm alg:plf-eval (Giá trị của một công thức)
1. cho $\varphi$ là một công thức, được cho bởi cây của nó, và $v$ là một phép gán cho $\varphi$
2. nếu $\varphi$ là một biến $p$: trả về $v(p)$
3. nếu $\varphi$ là $\bot$: trả về 0
4. nếu $\varphi$ là $\neg \psi$: tính $a$, giá trị của $\psi$, và trả về $1 - a$
5. nếu $\varphi$ là $(\psi \circ \chi)$: tính giá trị $a$ của $\psi$ và $b$ của $\chi$, và trả về $a \circ b$ theo @eq:plf-truth-functions
:::

Mỗi nút của cây được thăm một lần, nên thời gian chạy tuyến tính theo độ dài của $\varphi$. Đây là phương thức `Eval` của gói examples/F2/formula. Kiểu `Assignment` ánh xạ tên của một biến tới 0 hoặc 1.

```go file=examples/F2/formula/eval.go region=eval
switch f.Kind {
case Var:
    return v[f.Name]
case Bot:
    return 0
case Not:
    return 1 - f.A.Eval(v)
}
a, b := f.A.Eval(v), f.B.Eval(v)
switch f.Kind {
case And:
    return min(a, b)
case Or:
    return max(a, b)
case Imp:
    return max(1-a, b)
}
if a == b { // Iff
    return 1
}
return 0
```

Bảng chân trị của F1 (@alg:truth-table) giờ là danh sách các giá trị $\overline{v}(\varphi)$ với mọi phép gán cho $\operatorname{var}(\varphi)$.

::: algorithm alg:plf-truth-table (Bảng chân trị của một công thức)
1. cho $p_1, \dots, p_n$ là các biến của $\varphi$ theo thứ tự lần xuất hiện đầu tiên của chúng
2. với $r = 0, 1, \dots, 2^n - 1$
3. | với $i = 1, \dots, n$: đặt $v(p_i) = 0$ nếu bit thứ $i$ của $r$, đếm từ trái sang trong $n$ bit, bằng 1, và $v(p_i) = 1$ nếu bit đó bằng 0
4. | tính $\overline{v}(\varphi)$ bằng @alg:plf-eval, và in dòng $v(p_1), \dots, v(p_n), \overline{v}(\varphi)$
:::

Dòng đầu tiên cho mỗi biến giá trị 1, như trong các bảng của F1. Trong gói Go, vòng lặp là:

```go file=examples/F2/formula/eval.go region=table
for r := 0; r < 1<<n; r++ {
    v := Assignment{}
    row := make([]int, 0, n+1)
    for i, x := range vars {
        v[x] = 1 - (r>>(n-1-i))&1
        row = append(row, v[x])
    }
    t.Rows = append(t.Rows, append(row, f.Eval(v)))
}
```

Bảng có $2^n$ dòng, và mỗi dòng tốn thời gian tuyến tính theo độ dài $\ell$ của $\varphi$, nên cả bảng tốn thời gian cỡ $2^n \ell$. @sec:plf-counting quay lại với cái giá này.

::: example ex:plf-table (Một bảng đọc ra từ cây)
Với $\varphi = ((p \wedge q) \to \neg r)$, các biến là $p$, $q$ và $r$, và bảng là bảng trong @fig:plf-opening. Giá trị bằng 0 đúng khi $p \wedge q$ bằng 1 và $\neg r$ bằng 0, tức là khi $p = q = r = 1$. Vậy bảng có một số 0 ở dòng đầu tiên và số 1 ở bảy dòng còn lại.
:::

::: check chk:plf-valuations
1. Cho $v(p) = 1$, $v(q) = 0$ và $v(r) = 0$. Hãy tính $\overline{v}(\varphi)$ với $\varphi = ((p \to q) \to (\neg p \vee r))$, từng nút một.
2. Bảng chân trị của $(p_1 \wedge p_2) \vee (p_3 \to p_1)$ có bao nhiêu dòng?
3. Cho $v(p) = 1$ và $w(p) = 0$, và cho cả hai gán cho $q$ giá trị 1. Hãy tìm một công thức $\varphi$ với $\overline{v}(\varphi) \neq \overline{w}(\varphi)$, và một công thức chứa $p$ với $\overline{v}(\varphi) = \overline{w}(\varphi)$.
:::
