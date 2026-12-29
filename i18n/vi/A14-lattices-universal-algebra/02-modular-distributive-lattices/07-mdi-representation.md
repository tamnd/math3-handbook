---
title: "Biểu diễn bằng các tập"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/07-mdi-representation.md
source_hash: "11e2440b"
translator: agent
reviewed_by: ""
---

Mỗi dàn con của một tập lũy thừa là phân phối, vì phép hợp và phép giao thỏa mãn @eq:mdi-d1. Mục này chứng minh chiều ngược lại: mỗi dàn phân phối đẳng cấu với một dàn các tập. Các điểm của các tập là các lọc nguyên tố. Với các đại số Boole, đây là định lý Stone của F2 (@thm:bool-stone), với các siêu lọc làm điểm.

::: proposition prop:mdi-two-element (Lọc nguyên tố và các ánh xạ lên 2) {lean="none: Mathlib at commit fc4f59e577f has no statement in this form; planned for Math3/A14/Ch02ModularDistributive.lean"}
Cho $L$ là một dàn, và cho $\mathbf{2}$ là dàn $\{0, 1\}$ với $0 < 1$. Với một lọc nguyên tố $F$ của $L$, ánh xạ $\chi_F$ với $\chi_F(a) = 1$ khi $a \in F$ và $\chi_F(a) = 0$ trong trường hợp còn lại là một đồng cấu từ $L$ lên $\mathbf{2}$. Mỗi đồng cấu $f$ từ $L$ lên $\mathbf{2}$ là $\chi_F$ với chỉ đúng một lọc nguyên tố, cụ thể là $F = f^{-1}(1)$.
:::

::: proof
Cho $F$ là một lọc nguyên tố. Vì $F$ là một tập trên đóng đối với phép giao, $a \wedge b \in F$ khi và chỉ khi $a \in F$ và $b \in F$; vậy $\chi_F(a \wedge b) = \chi_F(a) \wedge \chi_F(b)$. Vì $F$ là một tập trên và nguyên tố, $a \vee b \in F$ khi và chỉ khi $a \in F$ hoặc $b \in F$; vậy $\chi_F(a \vee b) = \chi_F(a) \vee \chi_F(b)$. Ánh xạ là toàn ánh, vì $F$ khác rỗng và thực sự.

Cho $f$ là một đồng cấu lên $\mathbf{2}$, và đặt $F = f^{-1}(1)$. Tập này khác rỗng và thực sự, vì $f$ là toàn ánh. Nó là một tập trên, vì $f$ bảo toàn thứ tự, và $f(a \wedge b) = f(a) \wedge f(b)$ cho thấy nó đóng đối với phép giao. Nếu $f(a \vee b) = 1$, thì $f(a) \vee f(b) = 1$, nên $f(a) = 1$ hoặc $f(b) = 1$. Vậy $F$ là một lọc nguyên tố, và $f = \chi_F$. Các lọc nguyên tố khác nhau cho các ánh xạ khác nhau.
:::

Stone phát biểu phép tương ứng này với các cặp gồm một iđêan nguyên tố và một lọc nguyên tố [@stone1938, Theorem 5]. Cho $\operatorname{PF}(L)$ là tập các lọc nguyên tố của $L$, và với $a \in L$ đặt
$$ \sigma(a) = \{F \in \operatorname{PF}(L) : a \in F\} . $$ {#eq:mdi-sigma}

::: theorem thm:mdi-representation (Biểu diễn dàn phân phối) {lean="none: Mathlib at commit fc4f59e577f has the finite case as exists_birkhoff_representation and LatticeHom.birkhoffSet; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Cho $L$ là một dàn phân phối. Khi đó ánh xạ $\sigma$ của @eq:mdi-sigma là một đồng cấu dàn đơn ánh từ $L$ vào tập lũy thừa $\mathcal{P}(\operatorname{PF}(L))$. Vậy một dàn là phân phối khi và chỉ khi nó đẳng cấu với một dàn con của một tập lũy thừa.
:::

Chứng minh có bốn bước.

1. Một lọc chứa $a \wedge b$ khi và chỉ khi nó chứa $a$ và $b$, nên $\sigma$ biến giao thành giao của các tập.
2. Một lọc nguyên tố chứa $a \vee b$ khi và chỉ khi nó chứa $a$ hoặc $b$, nên $\sigma$ biến hội thành hợp.
3. Với $a \ne b$, định lý iđêan nguyên tố cho một lọc nguyên tố chứa một trong hai phần tử và không chứa phần tử kia.
4. Một dàn con của một tập lũy thừa là phân phối, và điều này cho chiều ngược lại.

::: proof
Bước 1 và bước 2 là hai phép tính trong chứng minh của @prop:mdi-two-element, áp dụng cho mỗi $F \in \operatorname{PF}(L)$: chúng cho $\sigma(a \wedge b) = \sigma(a) \cap \sigma(b)$ và $\sigma(a \vee b) = \sigma(a) \cup \sigma(b)$. Với bước 3, cho $a \ne b$, chẳng hạn $a \not\le b$. Theo nhận xét sau @thm:mdi-prime-ideal, có một lọc nguyên tố $F$ với $a \in F$ và $b \notin F$. Khi đó $F \in \sigma(a) \setminus \sigma(b)$, nên $\sigma$ là đơn ánh. Vậy $L$ đẳng cấu với dàn con $\sigma(L)$ của $\mathcal{P}(\operatorname{PF}(L))$. Nếu $L$ có một phần tử, thì nó không có lọc nguyên tố nào, và $\sigma$ ánh xạ nó lên dàn một phần tử $\mathcal{P}(\varnothing)$. Với bước 4, phép hợp và phép giao các tập thỏa mãn @eq:mdi-d1, và do đó mỗi dàn con của một tập lũy thừa cũng thỏa mãn.
:::

Đây là **biểu diễn dàn phân phối** bằng các tập. Stone chứng minh kết quả này ở Định lý 13 của ông, và ông nói rằng Birkhoff đã tìm ra và công bố kết quả này trước ông [@stone1938, pp. 1-2 and Theorem 13].

::: example ex:mdi-sixty-represent (Các ước của 60 như các tập)
Các ước của $60$ lập thành một dàn phân phối (@exr:mdi-divisors). Các lọc nguyên tố của dàn là bốn tập gồm các bội của $2$, của $4$, của $3$ và của $5$; ta gọi tên chúng bằng bốn số này. Khi đó $\sigma(n)$ là tập các số trong $2, 4, 3, 5$ chia hết $n$. Ví dụ, $\sigma(12) = \{2, 4, 3\}$, $\sigma(10) = \{2, 5\}$, và $\sigma(60) = \sigma(12) \cup \sigma(10)$, còn $\sigma(2) = \sigma(12) \cap \sigma(10)$. @fig:mdi-representation vẽ ảnh của $\sigma$.
:::

::: figure fig:mdi-representation {fig=a14-mdi-representation width=0.83}
Trái: các ước của $60$. Phải: ảnh của mỗi ước qua $\sigma$, một tập gồm một số trong bốn lọc nguyên tố có tên $2$, $4$, $3$, $5$. Ảnh gồm mười hai tập con mà mỗi tập chứa $2$ khi nó chứa $4$.
:::

Gói tìm các lọc nguyên tố của một dàn hữu hạn bằng cách thử mọi tập con. Một tập con qua được phép thử khi nó là một tập trên, đóng đối với phép giao và nguyên tố; phép thử bỏ qua tập rỗng và toàn bộ dàn.

```go file=examples/A14/lattices/primes.go region=prime-filters
full := uint(1)<<t.N - 1
var out []uint
for f := uint(1); f < full; f++ {
    in := func(a int) bool { return f>>a&1 == 1 }
    ok := true
    for a := 0; a < t.N && ok; a++ {
        for b := 0; b < t.N && ok; b++ {
            switch {
            case in(a) && t.leq(a, b) && !in(b): // not closed upward
                ok = false
            case in(a) && in(b) && !in(t.Meet[a][b]): // not closed under meets
                ok = false
            case in(t.Join[a][b]) && !in(a) && !in(b): // not prime
                ok = false
            }
        }
    }
    if ok {
        out = append(out, f)
    }
}
return out
```

Với các ước của $60$, chương trình tìm được bốn lọc nguyên tố của @ex:mdi-sixty-represent, và phép thử kiểm tra rằng $\sigma$ là một đồng cấu đơn ánh.

## Dàn phân phối hữu hạn

Một phần tử $j$ của một dàn là *bất khả quy đối với hội* khi nó không là phần tử nhỏ nhất và $j = a \vee b$ kéo theo $j = a$ hoặc $j = b$. Cho $J(L)$ là tập các phần tử bất khả quy đối với hội của $L$, với thứ tự của $L$. Với một tập sắp thứ tự bộ phận $P$, cho $\mathcal{O}(P)$ là tập các tập dưới của nó, sắp thứ tự theo quan hệ bao hàm; đây là một dàn con của $\mathcal{P}(P)$. Kết quả sau đây là định lý biểu diễn Birkhoff cho các dàn phân phối hữu hạn. Stanley gọi nó là định lý cấu trúc của Birkhoff, và ông dẫn nó từ cuốn sách *Lattice Theory* của Birkhoff. Theo lời ông, mỗi dàn phân phối hữu hạn “đẳng cấu với tập các iđêan thứ tự của một tập sắp thứ tự bộ phận hữu hạn $P$ nào đó” [@stanley1972, p. 198].

::: proposition prop:mdi-finite-birkhoff (Dàn phân phối hữu hạn) {lean="none: Mathlib has OrderIso.lowerSetSupIrred at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Cho $L$ là một dàn phân phối hữu hạn. Khi đó $a \mapsto \{j \in J(L) : j \le a\}$ là một đẳng cấu từ $L$ lên $\mathcal{O}(J(L))$.
:::

::: proof
Trong một dàn hữu hạn, mỗi iđêan là iđêan chính (@sec:ltc-maps-ideals). Đối ngẫu, mỗi lọc của $L$ có dạng $\mathord{\uparrow} m$ với một phần tử $m$, và lọc này thực sự khi $m$ không là phần tử nhỏ nhất. Cho $j$ bất khả quy đối với hội, và cho $j \le a \vee b$. Khi đó $j = j \wedge (a \vee b) = (j \wedge a) \vee (j \wedge b)$. Vậy $j = j \wedge a$ hoặc $j = j \wedge b$, tức là $j \le a$ hoặc $j \le b$. Vậy $\mathord{\uparrow} j$ nguyên tố. Ngược lại, cho $\mathord{\uparrow} j$ là một lọc nguyên tố, và cho $j = a \vee b$. Khi đó $j$ không là phần tử nhỏ nhất, vì lọc là thực sự. Ngoài ra $j \le a$ hoặc $j \le b$, nên $j = a$ hoặc $j = b$. Vậy $j \mapsto \mathord{\uparrow} j$ là một song ánh từ $J(L)$ lên $\operatorname{PF}(L)$. Qua song ánh này, $\sigma(a)$ trở thành tập $\{j \in J(L) : j \le a\}$, một tập dưới của $J(L)$. Theo @thm:mdi-representation, ánh xạ của mệnh đề là một đồng cấu đơn ánh vào $\mathcal{O}(J(L))$.

Ánh xạ là toàn ánh. Cho $D$ là một tập dưới, và cho $a$ là hội của $D$, với $a$ là phần tử nhỏ nhất khi $D = \varnothing$. Mỗi phần tử của $D$ nằm dưới $a$. Cho $j \in J(L)$ với $j \le a$. Khi đó $D \ne \varnothing$, vì $j$ không là phần tử nhỏ nhất. Theo luật phân phối, $j = j \wedge a = \bigvee_{d \in D} (j \wedge d)$. Vì $j$ bất khả quy đối với hội, quy nạp theo số số hạng cho $j = j \wedge d$ với ít nhất một $d \in D$. Vậy $j \le d$, và $j \in D$.
:::

Trong @ex:mdi-sixty-represent, $J(L) = \{2, 4, 3, 5\}$ với $2 < 4$ là quan hệ duy nhất, và các tập dưới của nó là mười hai tập của @fig:mdi-representation.

::: example ex:mdi-seventy-two (Các ước của 72)
Cho $L$ là dàn các ước của $72 = 2^3 \cdot 3^2$. Một ước $n > 1$ là bất khả quy đối với hội khi và chỉ khi nó là một lũy thừa nguyên tố. Thật vậy, cho $n = p^k$ với $p$ nguyên tố. Lũy thừa của $p$ trong $\operatorname{lcm}(a, b)$ là lũy thừa lớn hơn trong hai lũy thừa tương ứng của $a$ và $b$, nên $n = \operatorname{lcm}(a, b)$ kéo theo $n = a$ hoặc $n = b$. Nếu $n$ có hai ước nguyên tố khác nhau, cho $p^k$ là lũy thừa đầy đủ của một trong hai ước đó trong $n$. Khi đó $n = \operatorname{lcm}(p^k, n/p^k)$, và cả hai số hạng đều nhỏ hơn $n$.

Vậy $J(L) = \{2, 4, 8, 3, 9\}$. Tập này gồm hai xích $2 < 4 < 8$ và $3 < 9$, không có quan hệ nào giữa hai xích. Một tập dưới của $J(L)$ lấy một đoạn đầu của mỗi xích. Từ xích thứ nhất nó lấy $\varnothing$, $\{2\}$, $\{2, 4\}$ hoặc $\{2, 4, 8\}$, và từ xích thứ hai nó lấy $\varnothing$, $\{3\}$ hoặc $\{3, 9\}$. Vậy có $4 \cdot 3 = 12$ tập dưới, mỗi tập ứng với một ước của $72$.

Ánh xạ của @prop:mdi-finite-birkhoff biến $n = 2^\alpha 3^\beta$ thành tập các lũy thừa nguyên tố chia hết $n$. Tập này chứa $\alpha$ phần tử đầu của $2 < 4 < 8$ và $\beta$ phần tử đầu của $3 < 9$. Ví dụ, $12 \mapsto \{2, 4, 3\}$ và $18 \mapsto \{2, 3, 9\}$. Bội chung nhỏ nhất $36$ có ảnh là hợp $\{2, 4, 3, 9\}$, và ước chung lớn nhất $6$ có ảnh là giao $\{2, 3\}$.
:::

::: check chk:mdi-representation

1. Liệt kê các phần tử bất khả quy đối với hội của dàn các ước của $100$, và đếm các tập dưới của $J(L)$.
2. Có những đồng cấu nào từ $N_5$ lên $\mathbf{2}$?
:::
