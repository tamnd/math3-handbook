---
title: "Mọi tập NP-đầy đủ có phải là cùng một tập?"
source: content/D14-computational-complexity/02-np-revisited/05-npcr-isomorphism.md
source_hash: "58df9f2f"
translator: agent
reviewed_by: ""
---

Công thức và đồ thị trông rất khác nhau. Nhưng các phép quy dẫn từ $\mathrm{SAT}$ về $\mathrm{CLIQUE}$ và ngược lại dịch mỗi câu hỏi ở phía này thành một câu hỏi ở phía kia. Liệu $\mathrm{CLIQUE}$ có thể chính là $\mathrm{SAT}$ với các từ mang tên khác không?

::: definition def:npcr-isomorphic (Các tập đẳng cấu) {lean="none: chưa có trong Mathlib"}
Hai tập $A, B \subseteq \{0, 1\}^*$ được gọi là [[polynomially-isomorphic-sets|**đẳng cấu trong thời gian đa thức**]] nếu có một song ánh $h : \{0, 1\}^* \to \{0, 1\}^*$ sao cho $x \in A$ khi và chỉ khi $h(x) \in B$, và cả $h$ lẫn $h^{-1}$ đều tính được trong thời gian đa thức.
:::

Theo định lý Schröder-Bernstein (@thm:schroeder-bernstein), hai đơn ánh theo hai chiều ngược nhau cho một song ánh. L. Berman và J. Hartmanis dùng điều này năm 1977 [@bermanhartmanis1977]. Hai ông làm cho hai phép quy dẫn trở thành đơn ánh rồi ghép chúng lại như trong định lý đó. Việc tính song ánh cần cẩn thận, vì chứng minh trong F1 đi theo một xích có thể vô hạn.

## Chèn thêm sao cho lấy lại được

Một phép quy dẫn có thể đưa nhiều từ tới cùng một từ. Ta sửa điều này bằng cách viết chính từ $x$ vào kết quả, ở một chỗ mà ta tìm lại được nó.

::: definition def:npcr-paddable (Tập chèn được) {lean="none: chưa có trong Mathlib"}
Một tập $A$ là một [[paddable-set|**tập chèn được**]] (paddable set) nếu có các hàm $\mathrm{pad} : \{0, 1\}^* \times \{0, 1\}^* \to \{0, 1\}^*$ và $\mathrm{dec} : \{0, 1\}^* \to \{0, 1\}^*$, cả hai đều tính được trong thời gian đa thức, sao cho với mọi từ $x$ và $y$

1. ta có $\mathrm{pad}(x, y) \in A$ khi và chỉ khi $x \in A$;
2. ta có $|\mathrm{pad}(x, y)| > |x| + |y|$;
3. ta có $\mathrm{dec}(\mathrm{pad}(x, y)) = y$.
:::

::: proposition prop:npcr-sat-paddable (Các bài toán đã biết là chèn được) {lean="none: đã được kiểm thử trong chương trình"}
Các tập $\mathrm{SAT}$, $\mathrm{3SAT}$ và $\mathrm{CLIQUE}$ là các tập chèn được.
:::

::: proof
Mã của một danh sách dài hơn tổng độ dài các mã của những phần tử trong danh sách. Vậy Tính chất 2 đúng nếu ta chỉ thêm vào. Một từ $x$ không phải là mã thì không thuộc tập. Ta thay từ này bằng một đối tượng dài hơn $x$ và có câu trả lời “không”.

*Tập $\mathrm{SAT}$.* Cho $x$ là mã của một công thức $\varphi$. Lấy các biến mới $u, v_1, \dots, v_{|y|}$ có số thứ tự lớn hơn mọi số thứ tự trong $\varphi$. Viết mệnh đề tuyển $(u)$ hai lần vào sau $\varphi$. Đây là một dấu mốc. Sau đó, với mỗi chữ cái của $y$, viết mệnh đề tuyển $(v_i)$ nếu $y_i = 1$ và $(\neg v_i)$ nếu $y_i = 0$. Các mệnh đề tuyển mới không có biến nào chung với $\varphi$ và có thể được thỏa mãn. Vậy công thức mới thỏa được khi và chỉ khi $\varphi$ thỏa được. Để giải mã, tìm mệnh đề tuyển cuối cùng được viết hai lần, bản này đứng ngay sau bản kia. Các mệnh đề tuyển đứng sau dấu mốc đôi một khác nhau, nên cách này tìm ra dấu mốc, và các dấu của những literal đứng sau đó cho $y$. Nếu không có dấu mốc nào, cho $\mathrm{dec}$ trả về từ rỗng. Nếu $x$ không phải là mã, thay cho $\varphi$ ta dùng công thức $(x_1) \wedge (\neg x_1) \wedge (x_1) \wedge \dots$ có $|x| + 2$ mệnh đề tuyển.

*Tập $\mathrm{3SAT}$.* Dùng ba biến mới cho mỗi mệnh đề tuyển mới. Dấu mốc là một mệnh đề tuyển $(u \vee u' \vee u'')$ được viết hai lần. Một chữ cái $1$ trở thành một mệnh đề tuyển có ba literal dương, và một chữ cái $0$ trở thành một mệnh đề tuyển có ba literal phủ định. Thay cho một từ $x$ không phải là mã, ta lấy tám mệnh đề tuyển trên ba biến, lặp lại theo thứ tự này $|x| + 1$ lần.

*Tập $\mathrm{CLIQUE}$.* Một cạnh mới là một clique có hai đỉnh, nên phải cẩn thận với $k$ nhỏ. Trước hết thêm ba đỉnh được nối với nhau và với mọi đỉnh cũ, và thay $k$ bằng $k + 3$. Sau đó, với mỗi chữ cái của một mã của $y$, thêm một cặp đỉnh, có cạnh nối nếu chữ cái là $1$ và không có cạnh nối nếu chữ cái là $0$. Một clique có $k + 3$ đỉnh không chứa đỉnh nào của một cặp như vậy. @exr:npcr-graph-padding trình bày các chi tiết, và xét cả các đường đi Hamilton.
:::

::: example ex:npcr-pad (Chèn thêm vào một công thức)
Với $\varphi = (x_1 \vee \neg x_2) \wedge (x_2)$ và $y = 101$, công thức mới là $\varphi \wedge (x_3) \wedge (x_3) \wedge (x_4) \wedge (\neg x_5) \wedge (x_6)$. Mệnh đề tuyển cuối cùng được viết hai lần là $(x_3)$, và sau nó ta đọc được các dấu $1, 0, 1$. Nếu chính $\varphi$ kết thúc bằng một mệnh đề tuyển được viết hai lần, thì cũng không có gì sai, vì dấu mốc đứng sau đó.
:::

Trong chương trình, một số âm là một biến bị phủ định. Hàm `Unpad` giải mã: nó tìm dấu mốc từ cuối lên và đọc các dấu đứng sau dấu mốc.

```go file=examples/D14/npsets/pad.go region=pad
// Pad appends the word y to the formula f. The marker is a clause with one new variable, written
// twice. Then comes one clause with a new variable for each letter: v for 1, and -v for 0.
func Pad(f CNF, y []int) CNF {
    g := CNF{f.Vars + 1 + len(y), slices.Clone(f.Clauses)}
    mark := f.Vars + 1
    g.clause(mark)
    g.clause(mark)
    for i, a := range y {
        g.clause((2*a - 1) * (mark + 1 + i))
    }
    return g
}
```

## Định lý Berman và Hartmanis

::: theorem thm:npcr-berman-hartmanis (Berman và Hartmanis) {lean="none: chưa có trong Mathlib"}
Cho $A$ và $B$ là các tập chèn được với $A \le_p B$ và $B \le_p A$. Khi đó $A$ và $B$ đẳng cấu trong thời gian đa thức. Nói riêng, mọi tập NP-đầy đủ chèn được đều đẳng cấu với nhau trong thời gian đa thức.
:::

::: proof
*Các phép quy dẫn tốt.* Cho $f_0$ là một phép quy dẫn từ $A$ về $B$. Đặt $f(x) = \mathrm{pad}_B(f_0(x), x)$. Theo Tính chất 1, đây là một phép quy dẫn từ $A$ về $B$, và theo Tính chất 2 ta có $|f(x)| > |x|$. Hàm $f$ là đơn ánh, vì $\mathrm{dec}_B(f(x)) = x$. Hàm ngược của $f$ cũng tính được: cho $z$, ta tính $x = \mathrm{dec}_B(z)$ và kiểm tra xem có $f(x) = z$ hay không. Nếu không, thì $z$ không phải là một giá trị của $f$. Theo cùng cách đó, ta được một phép quy dẫn $g$ từ $B$ về $A$ có các tính chất này.

*Các xích.* Lấy hai bản sao của $\{0, 1\}^*$, bản bên trái cho $A$ và bản bên phải cho $B$. Từ một từ $x$ ở bên trái, ta đi ngược lại xa nhất có thể: tới $g^{-1}(x)$, rồi tới $f^{-1}(g^{-1}(x))$, và cứ như thế. Mỗi bước đi ngược làm cho từ ngắn đi, vì $f$ và $g$ làm cho các từ dài ra. Vậy xích dừng sau không quá $|x|$ bước. Xích dừng ở bên trái nếu từ cuối cùng không phải là một giá trị của $g$, và dừng ở bên phải nếu từ cuối cùng không phải là một giá trị của $f$. Trong chứng minh tổng quát của @thm:schroeder-bernstein, xích có thể vô hạn. Bây giờ đặt $h(x) = f(x)$ nếu xích dừng ở bên trái, và $h(x) = g^{-1}(x)$ nếu xích dừng ở bên phải. @fig:npcr-zigzag cho thấy một số xích. Trong trường hợp thứ hai, $x$ là một giá trị của $g$, vì nếu không thì xích đã dừng ngay tại $x$ ở bên trái.

*Hàm $h$ là một song ánh.* Cho $z$ là một từ ở bên phải, và đi ngược lại từ $z$. Nếu xích của $z$ dừng ở bên trái, thì $z = f(x)$ với một $x$ nào đó, và xích của $x$ cũng dừng ở chỗ ấy, nên $h(x) = z$. Nếu xích dừng ở bên phải, đặt $x = g(z)$. Xích của $x$ đi qua $z$, nên $h(x) = z$. Vậy $h$ là toàn ánh, và quy tắc này tính $h^{-1}$. Nếu $h(x) = h(x') = z$, thì các xích của $x$, $z$ và $x'$ dừng ở cùng một bên. Vậy cả $x$ và $x'$ được tìm ra theo cùng một quy tắc, và $x = x'$ vì $f$ và $g$ là đơn ánh.

*Hàm $h$ là một phép quy dẫn.* Nếu $h(x) = f(x)$, thì $x \in A$ khi và chỉ khi $h(x) \in B$, vì $f$ là một phép quy dẫn. Nếu $h(x) = g^{-1}(x)$, đặt $z = h(x)$. Khi đó $z \in B$ khi và chỉ khi $g(z) = x \in A$.

*Thời gian.* Ta tính không quá $|x|$ giá trị của các hàm ngược trên các từ có độ dài không vượt quá $|x|$, rồi tính một giá trị của $f$ hoặc của $g^{-1}$. Thời gian này là đa thức, và với $h^{-1}$ cũng tương tự.
:::

::: figure fig:npcr-zigzag {fig=d14-npcr-zigzag width=0.85}
Ba xích giữa hai bản sao của tập các từ, trong đó độ cao của một điểm là độ dài của từ. Các mũi tên là các giá trị của $f$ và $g$. Các mũi tên đậm là các cặp mà $h$ lấy: các mũi tên của $f$ trong xích thứ nhất, xích này bắt đầu ở bên trái, và các mũi tên của $g$ đi ngược chiều trong hai xích kia.
:::

Vậy $\mathrm{SAT}$, $\mathrm{3SAT}$ và $\mathrm{CLIQUE}$ là một tập với ba tên. Mọi bài toán NP-đầy đủ tự nhiên khác mà Berman và Hartmanis đã kiểm tra cũng chèn được.

::: remark rem:npcr-conjecture (Giả thuyết đẳng cấu)
[[berman-hartmanis-conjecture|**Giả thuyết đẳng cấu của Berman và Hartmanis**]] nói rằng mọi tập NP-đầy đủ đều đẳng cấu với nhau trong thời gian đa thức. Vào ngày 24 tháng 12 năm 2026, giả thuyết này còn mở. Từ giả thuyết này suy ra $\mathrm{P} \neq \mathrm{NP}$. Thật vậy, nếu $\mathrm{P} = \mathrm{NP}$, thì tập hữu hạn $\{1\}$ là NP-đầy đủ, và tập này không đẳng cấu với tập vô hạn $\mathrm{SAT}$.
:::

Nhiều nhà nghiên cứu nghi ngờ giả thuyết này. Cho $f$ là một đơn ánh mà giá trị thì dễ tính còn hàm ngược thì khó tính, và $f$ không làm cho từ nào ngắn đi quá mức đa thức. Khi đó $f(\mathrm{SAT})$ là NP-đầy đủ, nhưng không rõ làm thế nào để chèn thêm vào tập này. Từ giả thuyết suy ra rằng không tập thưa nào là NP-đầy đủ. Thật vậy, số từ có độ dài không vượt quá $n$ của $\mathrm{SAT}$ tăng theo hàm mũ, còn $h$ làm cho các từ dài ra không quá mức đa thức. Hệ quả này là một định lý, nếu $\mathrm{P} \neq \mathrm{NP}$, và ta chứng minh định lý đó ngay sau đây.

::: check chk:npcr-isomorphism
1. Hãy giải mã $(x_1 \vee x_2) \wedge (x_1 \vee x_2) \wedge (x_5) \wedge (x_5) \wedge (\neg x_6) \wedge (x_7)$.
2. Cho $f(x) = x0$ và $g(x) = x1$ với mọi từ $x$. Tìm $h(1)$, $h(01)$ và $h(0)$.
3. Chứng minh dùng ở chỗ nào việc $f$ và $g$ làm cho các từ dài ra, chứ không chỉ việc chúng là đơn ánh?
:::
