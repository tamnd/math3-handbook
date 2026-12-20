---
title: Lời giải
source: content/F5-computability/08-computably-enumerable/solutions.md
source_hash: "8900c964"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cenum-sets
1. Có. Nó quyết định được: giải mã $e$ và tìm một mục bằng $0$.
2. $f(z) = \pi_1(z)$ nếu $P_{\pi_1(z)}$ dừng trên $\pi_1(z)$ trong vòng $\pi_2(z)$ bước, và $f(z) = 0$ trong trường hợp ngược lại. Chương trình rỗng $P_0$ dừng ngay lập tức, nên $0 \in K$.
3. $f$ phải là toàn phần, nên trên một $z$ không phải là một cặp có nhân chứng, nó vẫn cần một giá trị thuộc $A$.
:::

::: answer chk:cenum-complement
1. Có. Nó quyết định được, và các tập quyết định được là tập c.e.
2. Nếu lần chạy dừng trên $x$ mất $t$ bước, thuật toán trả về ở giai đoạn $t$, sau $t + 1$ giai đoạn.
3. Không. Đó là $\overline{K}$ (@prop:cenum-k-ce).
:::

::: answer chk:cenum-theories
1. Không, với ngôn ngữ của @thm:rice-church. Các câu tạo thành một tập quyết định được, nên @thm:cenum-complement sẽ làm cho tính hằng đúng logic quyết định được.
2. Danh sách chỉ thêm từ vào. Các quy tắc 3 và 4 làm từ ngắn đi, nên một phép suy dẫn dài hơn vẫn có thể đạt tới $\mathrm{MU}$, và không giai đoạn hữu hạn nào loại trừ được điều đó.
3. Với $\sigma$ và với $\neg \sigma$.
:::

::: answer chk:cenum-rice-shapiro
1. Các hàm hữu hạn có miền xác định chứa $5$, chẳng hạn $\{ (5, 0) \}$.
2. Hằng $0$ là toàn phần, và không hàm hữu hạn nào nằm dưới nó là hằng $0$.
3. Không. Phần bù $\{ e : W_e \text{ is infinite} \}$ của nó chứa hàm đồng nhất, mà các phần hữu hạn của hàm này có miền xác định hữu hạn.
:::

::: answer chk:cenum-recursion
1. Mọi $e$, vì $\varphi_{\operatorname{pad}(e)} = \varphi_e$.
2. Nó cho kết quả là chính số $e$ của nó trên mọi đầu vào.
3. Định lý so sánh các hàm, không so sánh các số; $f(e) = e + 1$ không có số bất động nào.
:::

::: answer chk:cenum-quines
1. Lệnh chứa văn bản, nên văn bản sẽ dài hơn chính nó.
2. Nó bỏ qua đầu vào và cho kết quả $z$.
3. Khuôn mẫu $s$ đóng vai $P_v$, và `Sprintf(s, s)`, lệnh đưa cho $s$ chính trích dẫn của nó, đóng vai $d$.
:::

::: answer chk:cenum-inseparable
1. Cả hai đều có: $\varphi_e(e)$ có một giá trị, và tập này là tập c.e. giống như $A$.
2. Các số chẵn.
3. Với $g$ của @sec:rice-programs, $\varphi_{g(e)}$ là hằng $0$ nếu $e \in K$ và là hàm rỗng trong trường hợp ngược lại. Vậy $g(e) \in A \cup B \iff e \in K$.
:::

## Bài tập

::: solution exr:cenum-evens
1. Miền xác định của HaltsIfEven. 2 và 3. Tập giá trị của $x \mapsto 2x$, là hàm toàn phần. 4. $\{ x : \exists y \, x = 2y \}$.
:::

::: solution exr:cenum-squares
$x \mapsto x^2$ là toàn phần và tính được, nên dạng 3 áp dụng được. Nếu $f$ tăng ngặt, thì $f(n) \ge n$ theo quy nạp. Vậy $x$ thuộc tập giá trị khi và chỉ khi $x$ là một trong các số $f(0), \dots, f(x)$, điều mà một chương trình tính được. Một danh sách của $K$ theo thứ tự tăng sẽ là một $f$ như vậy, vì $K$ vô hạn, và khi đó $K$ sẽ quyết định được.
:::

::: solution exr:cenum-injective
Cho $A$ là tập giá trị của một hàm toàn phần tính được $f$. Cho $h(n) = f(m)$ với $m$ nhỏ nhất sao cho $f(m)$ không nằm trong các số $h(0), \dots, h(n - 1)$. Một $m$ như vậy tồn tại vì $A$ vô hạn, nên $h$ là toàn phần, đơn ánh và toàn ánh lên $A$. Các tập c.e. hữu hạn không có dạng này, vì một hàm đơn ánh trên $\mathbb{N}$ có tập giá trị vô hạn.
:::

::: solution exr:cenum-dlo
$\mathrm{DLO}$ có sáu tiên đề trong ngôn ngữ hữu hạn $\{ < \}$, và nó đầy đủ theo @prop:dfn-dlo-complete. @prop:cenum-complete-decidable áp dụng được.
:::

::: solution exr:cenum-uniform
Cho $P_c$ trên $(a, b, x)$ chạy $P_a$ và $P_b$ trên $x$ luân phiên, mỗi lần một bước, và dừng khi một trong hai dừng. Cho $u(a, b) = s^2_1(c, a, b)$. Với $i$, cho chương trình chạy $P_a$ trên $x$ rồi chạy $P_b$ trên $x$.
:::

::: solution exr:cenum-decidable-subset
Cho $A$ là tập giá trị của một hàm toàn phần tính được $f$. Cho $g(0) = f(0)$, và $g(n + 1) = f(m)$ với $m$ nhỏ nhất có $f(m) > g(n)$. Vì $A$ vô hạn nên $m$ tồn tại, và $g$ là toàn phần, tính được và tăng ngặt. Tập giá trị của nó là một tập con vô hạn của $A$, quyết định được theo @exr:cenum-squares.
:::

::: solution exr:cenum-tot-diagonal
$\mathrm{Tot} \ne \emptyset$, nên nếu nó là tập c.e. thì nó là tập giá trị của một hàm toàn phần tính được $h$. Mỗi $\varphi_{h(x)}$ là toàn phần, nên $g(x) = \Phi(h(x), x) + 1$ là toàn phần và tính được. Một chỉ số của $g$ thuộc $\mathrm{Tot}$, nên nó bằng $h(x_0)$ với một $x_0$ nào đó. Khi đó $g(x_0) = \varphi_{h(x_0)}(x_0) + 1 = g(x_0) + 1$.
:::

::: solution exr:cenum-graph
Nếu $f = \varphi_e$, đồ thị của nó là $\{ (x, y) : \exists s \, [T(e, x, s) \wedge U(s) = y] \}$ theo @exr:murec-graph, tức là dạng 4. Ngược lại, cho đồ thị là $\{ (x, y) : \exists s \, Q(x, y, s) \}$ với $Q$ quyết định được. Trên $x$, tìm $z = 0, 1, \dots$ thỏa $Q(x, \pi_1(z), \pi_2(z))$, và cho kết quả $\pi_1(z)$. Phép tìm kết thúc đúng khi $f(x)$ xác định, và khi đó cho $f(x)$, vì đồ thị có một $y$ cho mỗi $x$.
:::

::: solution exr:cenum-cofinite
Hàm đồng nhất thuộc lớp, còn không hàm hữu hạn nào thuộc lớp, vì một miền xác định hữu hạn có phần bù vô hạn. Theo @thm:cenum-rice-shapiro, tập chỉ số không là tập c.e. Lớp của phần bù chứa hàm rỗng nhưng không chứa hàm đồng nhất, nên nó cũng không là tập c.e.
:::

::: solution exr:cenum-self-domain
Cho $P_b$ trên $(z, x)$ dừng nếu $x = z$ và lặp mãi trong trường hợp ngược lại, và cho $f(z) = s^1_1(b, z)$. Khi đó $W_{f(z)} = \{ z \}$, và một điểm bất động $e$ của $f$ có $W_e = \{ e \}$. Một điểm bất động của $f(x) = x + 1$ cho $e$ thứ hai.
:::

::: solution exr:cenum-finite-codes
Cho $P_b$ trên $(u, x)$ giải mã $u$, cho kết quả $\theta_u(x)$ nếu $x$ thuộc miền xác định của nó, và lặp mãi trong trường hợp ngược lại, và cho $t(u) = s^1_1(b, u)$. Tập cần tìm là $\{ u : u \text{ codes a finite function} \} \cap t^{-1}(A)$, với $A$ là tập chỉ số của $\mathcal{C}$. Tập thứ nhất quyết định được, và tập thứ hai là tập c.e. theo @prop:cenum-union.
:::

::: solution exr:cenum-converse
Nếu $\psi(x)$ xác định với một $x \in \overline{K}$ nào đó, thu hẹp của $\psi$ lên $\{ x \}$ là một phần hữu hạn thuộc $\mathcal{C}$. Ngược lại, một hàm nằm trên một phần tử của $\mathcal{C}$ thì thuộc $\mathcal{C}$. Bây giờ cho $t(x)$ là một chỉ số của hàm chỉ xác định tại $x$, theo định lý s-m-n. Khi đó $x \in \overline{K} \iff t(x) \in \{ e : \varphi_e \in \mathcal{C} \}$, nên tập này không là tập c.e.
:::

::: solution exr:cenum-index-inseparable
Cho $C$ quyết định được và tách hai tập đó, và cho $z_0$ và $z_1$ là chỉ số của các hằng $0$ và $1$. Cho $f(x) = z_1$ với $x \in C$ và $f(x) = z_0$ trong trường hợp ngược lại, với một điểm bất động $e$. Nếu $e \in C$, thì $\varphi_e(0) = 1$, nên $e$ thuộc tập thứ hai, tập này không giao $C$. Nếu $e \notin C$, thì $\varphi_e(0) = 0$, nên $e$ thuộc tập thứ nhất, tập này nằm trong $C$.
:::

::: solution exr:cenum-simple
$S$ là tập c.e., vì chương trình liệt kê nó. Mỗi $e$ thêm nhiều nhất một số, lớn hơn $2e$. Vậy có nhiều nhất $n$ phần tử của $S$ nhỏ hơn $2n + 1$, và $\overline{S}$ chứa ít nhất $n + 1$ số trong các số này. Nếu $W_e$ vô hạn, nó có một phần tử lớn hơn $2e$, nên $S$ giao $W_e$ và $W_e \not\subseteq \overline{S}$. Nếu $S$ quyết định được, $\overline{S}$ sẽ là một tập c.e. vô hạn nằm trong $\overline{S}$.
:::

::: solution exr:cenum-kleene1938
Cho trước $\psi$, cho $P_b$ trên $(z, x)$ tính $\psi(z, x)$ và cho $f(z) = s^1_1(b, z)$. Một điểm bất động $e$ của $f$ có $\varphi_e(x) \simeq \varphi_{f(e)}(x) \simeq \psi(e, x)$. Ngược lại, cho trước $f$, áp dụng dạng của Kleene cho $\psi(z, x) \simeq \Phi(f(z), x)$.
:::

::: solution exr:cenum-thompson1984
Cho $\psi(z, x)$ bằng $L'$ nếu $x = L$, bằng $z$ nếu $x = s$, và bằng $h(x)$ trong các trường hợp khác. Nó tính được, nên @exr:cenum-kleene1938 cho $e$ với $\varphi_e(x) = \psi(e, x)$. Khi được biên dịch bởi $e$, mã nguồn sạch $s$ trở thành chính $e$, trình biên dịch này lại biến $L$ thành $L'$. Không bao giờ cần đến mã nguồn của cửa hậu nữa.
:::

::: solution exr:cenum-compute
1. $56$ phần tử. Các số còn thiếu là $22$, $30$, $39$, $49$ và $60$, mà chương trình của chúng bắt đầu bằng vòng lặp $\mathrm{dec}(0, 1)$.
2. Nó trả về $6765$, như phép kiểm thử `TestComputeExercise` kiểm tra. Với $1000$ đơn vị nhiên liệu nó thất bại, vì điểm bất động tính lại các giá trị nhỏ hơn nhiều lần.
3. Một lời giải giữ khuôn mẫu ở cấp cao nhất, để không dòng nào cần ký tự tab:

```text
package main

import "fmt"

var s = "package main\n\nimport \"fmt\"\n\nvar s = %q\n\nfunc main() { fmt.Printf(s, s) }\n"

func main() { fmt.Printf(s, s) }
```

Kết quả của `go run main.go` là chính tệp đó, từng byte một, và `gofmt` giữ nguyên nó. Một phép kiểm thử có thể chạy chương trình và so sánh kết quả của nó với `os.ReadFile("main.go")`.
:::

::: solution exr:cenum-lean
```lean
theorem ce_and_co_ce {p : ℕ → Prop} [DecidablePred p] (h1 : REPred p)
    (h2 : REPred fun n => ¬p n) : ComputablePred p :=
  ComputablePred.computable_iff_re_compl_re.2 ⟨h1, h2⟩
```

Đây là một chiều của @thm:cenum-complement.
:::
