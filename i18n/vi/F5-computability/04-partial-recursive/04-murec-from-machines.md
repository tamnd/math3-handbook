---
title: "Các máy đều đệ quy"
source: content/F5-computability/04-partial-recursive/04-murec-from-machines.md
source_hash: "ceee207f"
translator: agent
reviewed_by: ""
---

Chiều ngược lại của @thm:murec-recursive-computable cần một cách để nói về một lần chạy của một chương trình thanh ghi bằng các hàm đệ quy. Cách đó là cách của F2, nơi Gödel đánh số các công thức và các chứng minh: gán cho mỗi cấu hình một số, và cho mỗi lần chạy một số. Khi đó “$s$ là số của một lần chạy dừng của $P_e$ trên $x$” là một vị từ đệ quy nguyên thủy của $e$, $x$ và $s$. Giá trị của lần chạy là một hàm đệ quy nguyên thủy của $s$. Một phép tìm kiếm duy nhất theo $s$ tìm ra lần chạy.

## Cấu hình dưới dạng số

Cho $e$ là số của một chương trình $P_e$ (@prop:rgm-numbering) và $k \ge 1$ là số đầu vào. Cho $m(e, k)$ là số lớn hơn trong hai số $k$ và thanh ghi lớn nhất mà $P_e$ nêu tên. Một cấu hình $(\ell; r_0, \dots, r_m)$ của @def:rgm-configuration, với $m = m(e, k)$, nhận mã
$$ \ulcorner (\ell; r_0, \dots, r_m) \urcorner = \operatorname{code}(\ell, r_0, r_1, \dots, r_m) $$ {#eq:murec-config-code}
của các dãy ở Chương 1. Vậy $\ell$ là phần tử thứ $1$ của mã, và $r_j$ là phần tử thứ $j + 2$. @fig:murec-coding tính một mã.

::: figure fig:murec-coding {fig=f5-murec-coding width=1.0}
Cấu hình đầu tiên $(1; 0, 1, 0, 0)$ của chương trình Add của Chương 1 trên đầu vào $1, 0$, và mã của nó. Mã được xây dựng từ bên phải: $\operatorname{code}(0) = 1$, $\operatorname{code}(0, 0) = 1 + \pi(0, 1) = 3$, $\operatorname{code}(1, 0, 0) = 1 + \pi(1, 3) = 14$, $\operatorname{code}(0, 1, 0, 0) = 1 + \pi(0, 14) = 120$, và $\operatorname{code}(1, 0, 1, 0, 0) = 1 + \pi(1, 120) = 7\,502$.
:::

Một bước thay đổi một hoặc hai phần tử: số $\ell$ của lệnh tiếp theo, và có thể một thanh ghi. Việc thay đổi một phần tử của một dãy đã mã hóa là đệ quy nguyên thủy. Cho $\operatorname{set}(z, i, a)$ là mã của dãy $z$ với phần tử thứ $i$ được thay bởi $a$, với $1 \le i \le \operatorname{lh}(z)$.

::: lemma lem:murec-set (Thay đổi một phần tử) {lean="none: chứng minh cần phép mã hóa cấu hình bằng lũy thừa của số nguyên tố, mà thư viện này chưa phát biểu"}
Hàm $\operatorname{set}$ là đệ quy nguyên thủy.
:::

::: proof
Mã $\operatorname{code}(a_1, \dots, a_n) = 1 + \pi(a_1, \operatorname{code}(a_2, \dots, a_n))$ tăng theo từng phần tử, bằng quy nạp theo $n$, vì $\pi$ tăng theo từng đối số. Mỗi phần tử của $z$ nhiều nhất bằng $z$, vì $\pi(a, w) \ge a$. Vậy mọi phần tử của $\operatorname{set}(z, i, a)$ nhiều nhất bằng $v = \max(z, a)$, và $\operatorname{set}(z, i, a)$ nhiều nhất bằng mã $\operatorname{rep}(v, n)$ của $n = \operatorname{lh}(z)$ bản sao của $v$. Hàm $\operatorname{rep}$ là phép đệ quy nguyên thủy $\operatorname{rep}(v, 0) = 0$, $\operatorname{rep}(v, n + 1) = \operatorname{cons}(v, \operatorname{rep}(v, n))$. Khi đó
$$ \begin{aligned} \operatorname{set}(z, i, a) &= \mu w \le \operatorname{rep}(v, n) \, [\, \operatorname{lh}(w) = n \wedge \operatorname{entry}(w, i) = a \\ &\wedge \forall j \le n \, (j \ne i \rightarrow \operatorname{entry}(w, j) = \operatorname{entry}(z, j)) \,], \end{aligned} $$
một phép cực tiểu hóa bị chặn của một vị từ đệ quy nguyên thủy (@thm:prec-closure, @prop:prec-coding). Phép tìm kiếm tìm ra mã, vì đúng một dãy có các phần tử này và mã của nó nằm dưới cận.
:::

::: theorem thm:murec-step-primitive (Một bước là đệ quy nguyên thủy) {lean="none: chứng minh cần phép mã hóa cấu hình bằng lũy thừa của số nguyên tố, mà thư viện này chưa phát biểu"}
Với mỗi $k \ge 1$ có các hàm đệ quy nguyên thủy $\operatorname{init}_k(e, x)$ và $\operatorname{step}(e, c)$ và một vị từ đệ quy nguyên thủy $\operatorname{Halt}(e, c)$ sao cho, với mọi chương trình $P_e$ và mọi đầu vào $x \in \mathbb{N}^k$:

1. $\operatorname{init}_k(e, x)$ là mã của cấu hình đầu tiên $(1; 0, x_1, \dots, x_k, 0, \dots, 0)$ của lần chạy của $P_e$ trên $x$;
2. nếu $c$ là mã của một cấu hình thì $\operatorname{Halt}(e, c)$ đúng khi và chỉ khi cấu hình đó là cấu hình dừng, và trong trường hợp ngược lại $\operatorname{step}(e, c)$ là mã của cấu hình tiếp theo.
:::

::: proof
Các lệnh được đánh số như trong @prop:rgm-numbering: $\mathrm{halt}$ là $0$, $\mathrm{inc}(r)$ là $2r + 1$ và $\mathrm{dec}(r, j)$ là $2\pi(r, j) + 2$, và $e$ là mã của danh sách các số của các lệnh. Vậy số của lệnh thứ $\ell$ là $a = \operatorname{entry}(e, \ell)$, thanh ghi của nó là $\operatorname{reg}(a) = \operatorname{quot}(a \mathbin{\dot -} 1, 2)$ với $a$ lẻ và $\pi_1(\operatorname{quot}(a \mathbin{\dot -} 2, 2))$ với $a \ge 2$ chẵn, với $\operatorname{reg}(0) = 0$, và đích của một $\mathrm{dec}$ là $\pi_2(\operatorname{quot}(a \mathbin{\dot -} 2, 2))$. Đây là các định nghĩa theo trường hợp từ các hàm đệ quy nguyên thủy.

1. Thanh ghi lớn nhất mà $P_e$ nêu tên là giá trị lớn nhất bị chặn của $\operatorname{reg}(\operatorname{entry}(e, i))$ theo $1 \le i \le \operatorname{lh}(e)$, một phép đệ quy nguyên thủy theo cận. Vậy $m(e, k)$ là đệ quy nguyên thủy, và
$$ \operatorname{init}_k(e, x) = \operatorname{cons}(1, \operatorname{cons}(0, \operatorname{cons}(x_1, \dots \operatorname{cons}(x_k, \operatorname{rep}(0, m(e, k) \mathbin{\dot -} k)) \dots))) $$
với $\operatorname{rep}$ lấy từ chứng minh của @lem:murec-set.
2. Cho $\ell = \operatorname{entry}(c, 1)$ và $a = \operatorname{entry}(e, \ell)$. Cấu hình là cấu hình dừng khi $\ell = 0$, hoặc $\ell > \operatorname{lh}(e)$, hoặc $a = 0$; đó là $\operatorname{Halt}(e, c)$. Cho $r = \operatorname{reg}(a)$ và $v = \operatorname{entry}(c, r + 2)$, nội dung của $R_r$. Định nghĩa $\operatorname{step}(e, c)$ theo trường hợp:
   - nếu $\operatorname{Halt}(e, c)$: $c$;
   - nếu $a$ lẻ: $\operatorname{set}(\operatorname{set}(c, r + 2, v + 1), 1, \ell + 1)$;
   - nếu $a$ chẵn và $v > 0$: $\operatorname{set}(\operatorname{set}(c, r + 2, v \mathbin{\dot -} 1), 1, \ell + 1)$;
   - nếu $a$ chẵn và $v = 0$: $\operatorname{set}(c, 1, \pi_2(\operatorname{quot}(a \mathbin{\dot -} 2, 2)))$.

   Đây là ba trường hợp của @def:rgm-program. Thanh ghi $r$ được $P_e$ nêu tên, nên $r \le m(e, k)$ và $r + 2 \le \operatorname{lh}(c)$. Các hàm này là hợp của các hàm đệ quy nguyên thủy và các định nghĩa theo trường hợp, nên chúng đệ quy nguyên thủy theo @thm:prec-closure và @lem:murec-set.
:::

## Vị từ của Kleene

Một lần chạy dừng $c_0, c_1, \dots, c_t$ là một dãy hữu hạn các cấu hình, nên nó cũng có một mã: mã của dãy các mã của các cấu hình của nó.

::: definition def:murec-t-predicate (Vị từ T của Kleene) {lean="none: định nghĩa dùng phép mã hóa các lần chạy của máy thanh ghi, mà thư viện này chưa phát biểu"}
Với $k \ge 1$, **vị từ T của Kleene** $T_k(e, x, s)$, với $e, s \in \mathbb{N}$ và $x \in \mathbb{N}^k$, đúng khi
$$ s = \operatorname{code}(\ulcorner c_0 \urcorner, \ulcorner c_1 \urcorner, \dots, \ulcorner c_t \urcorner), $$
trong đó $c_0, c_1, \dots, c_t$ là lần chạy của $P_e$ trên $x$ và $c_t$ là cấu hình dừng đầu tiên của nó. *Hàm đầu ra* là $U(s) = \operatorname{entry}(\operatorname{entry}(s, \operatorname{lh}(s)), 2)$, nội dung của $R_0$ trong cấu hình cuối cùng được mã hóa trong $s$.
:::

Vậy $T_k(e, x, s)$ nói “$s$ là phép tính của $P_e$ trên $x$, và nó dừng”. Với mỗi $e$ và $x$ có nhiều nhất một $s$ như vậy, vì một lần chạy được xác định bởi chương trình và đầu vào. Có đúng một số như vậy khi và chỉ khi lần chạy dừng. Ta viết $T$ cho $T_1$.

::: algorithm alg:murec-t-predicate (Kiểm tra một phép tính)
Đầu vào: $e$, $x \in \mathbb{N}^k$ và $s$. Đầu ra: $T_k(e, x, s)$ có đúng hay không.

1. giải mã $s$ thành $z_1, \dots, z_n$; nếu $n = 0$, trả về sai
2. nếu $z_1 \ne \operatorname{init}_k(e, x)$, trả về sai
3. với $i = 1, \dots, n$: nếu $\operatorname{Halt}(e, z_i)$, trả về $i = n$ có đúng hay không; nếu $i < n$ và $z_{i + 1} \ne \operatorname{step}(e, z_i)$, trả về sai
4. trả về sai
:::

Hàm `T` của gói làm điều này trên các số nguyên lớn, với các cấu hình được giải mã để tính một bước:

```go file=examples/F5/mu/kleene.go region=kleene
// History returns the code s of the computation of the program P_e on x:
// the code of the sequence of the codes of c_0, c_1, ..., c_t, where c_t is
// the first halting configuration. It returns false when the run does not
// halt within limit steps.
func History(e *big.Int, limit int, x ...int) (*big.Int, bool) {
    p := ProgramOf(e)
    tr := regm.Trace(p, limit, x...)
    if !p.Halted(tr[len(tr)-1]) {
        return nil, false
    }
    codes := make([]*big.Int, len(tr))
    for i, c := range tr {
        codes[i] = ConfigCode(c)
    }
    return SeqCode(codes...), true
}

// T is Kleene's predicate: s is the code of a halting computation of P_e
// on the input x. It checks the first configuration, each step, and that
// the last configuration halts and is the only one that does.
func T(e *big.Int, x []int, s *big.Int) bool {
    p := ProgramOf(e)
    cs := SeqDecode(s)
    if len(cs) == 0 {
        return false
    }
    want := ConfigCode(regm.Start(p, x...))
    for i, z := range cs {
        if z.Cmp(want) != 0 {
            return false
        }
        c, _ := ConfigOf(z)
        if p.Halted(c) {
            return i == len(cs)-1
        }
        p.Step(&c)
        want = ConfigCode(c)
    }
    return false
}

// U is the output of a computation: R0 in its last configuration.
func U(s *big.Int) int {
    cs := SeqDecode(s)
    c, _ := ConfigOf(cs[len(cs)-1])
    return c.Reg(0)
}
```

@fig:murec-t-predicate cho thấy lần chạy của Add trên $1, 0$ và mã của nó. Các mã của các cấu hình có bốn chữ số, và mã $s$ của lần chạy có $210$ chữ số. Mỗi phép ghép cặp gần như bình phương độ lớn của một số, nên mã của một lần chạy $t$ bước có số chữ số gấp khoảng $2^t$ lần mã của một cấu hình. Phép thử `TestKleene` kiểm tra $T$ trên các lần chạy của Add với $x + y \le 2$, các lần chạy có nhiều nhất chín cấu hình, và kiểm tra rằng $T$ sai tại $s \pm 1$, $s \pm 2$ và $s \pm 3$.

::: figure fig:murec-t-predicate {fig=f5-murec-t-predicate width=1.0}
Lần chạy của Add trên đầu vào $1, 0$: sáu cấu hình, từ $(1; 0, 1, 0, 0)$ tới cấu hình dừng $(7; 1, 0, 0, 0)$, với các mã $7\,502$, $2\,413$, $3\,318$, $3\,159$, $3\,399$ và $3\,648$. Mã $s$ của lần chạy là mã của sáu số này, một số có $210$ chữ số. $T_2(e, (1, 0), s)$ kiểm tra mã đầu tiên với $\operatorname{init}_2$, mỗi mũi tên với $\operatorname{step}$, và rằng chỉ cấu hình cuối cùng dừng. $U(s) = 1$ đọc $R_0$ trong mã cuối cùng.
:::

::: theorem thm:murec-normal-form (Dạng chuẩn Kleene) {lean="none: chứng minh cần vị từ T của Kleene, mà thư viện này chưa phát biểu"}
Với mỗi $k \ge 1$, vị từ $T_k$ và hàm $U$ là đệ quy nguyên thủy, và với mọi $e$ và mọi $x \in \mathbb{N}^k$
$$ \varphi^{(k)}_e(x) \simeq U(\mu s \, [\, T_k(e, x, s) \,]). $$ {#eq:murec-normal-form}
Đặc biệt, mọi hàm tính được đều là đệ quy bộ phận.
:::

::: proof
$T_k(e, x, s)$ tương đương với
$$ \begin{aligned} &\operatorname{lh}(s) \ge 1 \wedge \operatorname{entry}(s, 1) = \operatorname{init}_k(e, x) \wedge \operatorname{Halt}(e, \operatorname{entry}(s, \operatorname{lh}(s))) \\ &\wedge \forall i < \operatorname{lh}(s) \, \bigl( i \ge 1 \rightarrow \neg \operatorname{Halt}(e, \operatorname{entry}(s, i)) \wedge \operatorname{entry}(s, i + 1) = \operatorname{step}(e, \operatorname{entry}(s, i)) \bigr). \end{aligned} $$
Thật vậy, các điều kiện nói rằng các phần tử của $s$ là các mã của $c_0, c_1, \dots$ cho tới cấu hình dừng đầu tiên, bằng quy nạp theo $i$ với @thm:murec-step-primitive. Lượng từ bị chặn bởi $\operatorname{lh}(s)$, nên $T_k$ là đệ quy nguyên thủy theo @thm:prec-closure và @prop:prec-coding, và $U$ là một hợp của $\operatorname{entry}$ và $\operatorname{lh}$.

Hàm bên trong phép tìm kiếm, $\overline{\operatorname{sg}}(\chi_{T_k}(e, x, s))$, là toàn phần. Nếu lần chạy của $P_e$ trên $x$ dừng, đúng một $s$ thỏa mãn $T_k(e, x, s)$, phép tìm kiếm tìm ra nó, và $U(s)$ là nội dung của $R_0$ ở cuối lần chạy, tức là $\varphi^{(k)}_e(x)$. Nếu lần chạy không dừng, không $s$ nào thỏa mãn $T_k$, phép tìm kiếm không bao giờ dừng, và cả hai vế của @eq:murec-normal-form đều không xác định.

Một hàm tính được $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ là $\varphi^{(k)}_e$ với một $e$ nào đó. Cố định $e$ đó. Khi đó vế phải của @eq:murec-normal-form là một hợp của các hàm đệ quy nguyên thủy với một phép cực tiểu hóa, nên $f$ là đệ quy bộ phận.
:::

Vế phải của @eq:murec-normal-form là **dạng chuẩn Kleene** của $\varphi^{(k)}_e$. Phép tìm kiếm là toàn bộ sự khác biệt giữa các hàm đệ quy nguyên thủy và các hàm đệ quy bộ phận. @fig:murec-normal-form vẽ hình dạng này. Phép tìm kiếm là vô vọng nếu dùng làm cách tính: để tìm lần chạy của Add trên $1, 0$, nó sẽ thử mọi số nhỏ hơn một số có $210$ chữ số. Định lý nói về những gì định nghĩa được, không nói về tốc độ.

::: figure fig:murec-normal-form {fig=f5-murec-normal-form width=1.0}
Dạng chuẩn $U(\mu s \, [\, T_k(e, x, s) \,])$ như một dây chuyền. Phép tìm kiếm đưa $s = 0, 1, 2, \dots$ cùng với $e$ và $x$ cố định vào phép thử đệ quy nguyên thủy $T_k$. Nó dừng ở số $s$ đầu tiên vượt qua phép thử, và chuyển nó cho hàm đệ quy nguyên thủy $U$, hàm đọc ra giá trị. Mọi thứ trừ vòng lặp quanh $T_k$ đều đệ quy nguyên thủy.
:::

::: proposition prop:murec-one-mu (Một phép tìm kiếm là đủ)
Mọi hàm đệ quy bộ phận $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ được biểu thị bởi một hạng thức có đúng một $\operatorname{Mu}$: có các hàm đệ quy nguyên thủy $g$ và $u$ với $f(x) \simeq u(\mu s \, [\, g(x, s) = 0 \,])$. Nếu $f$ toàn phần thì phép tìm kiếm dừng với mọi $x$.
:::

::: proof
Theo @thm:murec-recursive-computable, $f = \varphi^{(k)}_e$ với một $e$ nào đó. Theo @thm:murec-normal-form, $f(x) \simeq U(\mu s \, [\, T_k(e, x, s) \,])$. Lấy $g(x, s) = \overline{\operatorname{sg}}(\chi_{T_k}(e, x, s))$ và $u = U$; cả hai đều đệ quy nguyên thủy, và các hạng thức của chúng không có $\operatorname{Mu}$. Nếu $f$ toàn phần thì lần chạy dừng trên mọi $x$ và phép tìm kiếm dừng.
:::

::: lean prop:murec-one-mu
:::

Một hạng thức có thể dùng nhiều phép tìm kiếm, lồng vào nhau và lồng trong các phép đệ quy. @prop:murec-one-mu nói rằng tất cả chúng có thể được đổi thành một phép tìm kiếm ở ngoài cùng, với cái giá là dịch hạng thức thành một chương trình và tìm kiếm lần chạy.

Hàm phổ dụng là một hệ quả nữa. Hàm $(e, x) \mapsto \varphi^{(k)}_e(x)$ là $U(\mu s \, [\, T_k(e, x, s) \,])$ với $e$ giờ là một biến, và đó là một hàm đệ quy bộ phận của $k + 1$ đối số. Vậy nó được tính bởi một chương trình. Chương 6 viết chương trình này ra, dưới dạng chương trình phổ dụng.

::: check chk:murec-from-machines
1. Tính mã của cấu hình $(2; 0, 0, 0, 0)$, và đối chiếu nó với @fig:murec-t-predicate.
2. Bước từ cấu hình thứ ba tới cấu hình thứ tư của @fig:murec-t-predicate thực hiện lệnh nào của Add, và nó là trường hợp nào của chứng minh của @thm:murec-step-primitive?
3. Vì sao phép tìm kiếm của @eq:murec-normal-form không bao giờ gặp một giá trị không xác định?
:::
