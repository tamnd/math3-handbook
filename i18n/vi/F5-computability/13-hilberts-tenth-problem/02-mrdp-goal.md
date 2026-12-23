---
title: "Mục tiêu của chứng minh"
source: content/F5-computability/13-hilberts-tenth-problem/02-mrdp-goal.md
source_hash: "863d8b17"
translator: agent
reviewed_by: ""
---

Một chiều của định lý chính là dễ: ta có thể tìm kiếm nghiệm của một phương trình đa thức. Mục này chứng minh chiều đó, phát biểu chiều ngược lại, và rút ra các hệ quả khiến chiều ngược lại xứng đáng với công chứng minh nó.

## Các tập Diophantus là c.e.

::: theorem thm:mrdp-ce (Các tập Diophantus là c.e.) {lean="none: Mathlib không có chứng minh rằng các tập Diophantus là c.e."}
Mọi tập Diophantus $S \subseteq \mathbb{N}^n$ đều là c.e.
:::

::: proof
Cho $p(a, x) = 0$ định nghĩa $S$. Quan hệ $p(a, x) = 0$ là quyết định được: chỉ cần tính giá trị của $p$. Vậy $S$ là phép chiếu của một quan hệ quyết định được, và nó là c.e. theo @prop:cenum-projection, dùng qua hàm ghép cặp (@alg:rgm-pair).
:::

Một chương trình có thể liệt kê trực tiếp $S$, bằng cách tìm kiếm trong các hộp lớn dần.

::: algorithm alg:mrdp-search (Liệt kê một tập Diophantus)
Đầu vào: một đa thức $p(a, x_1, \dots, x_k)$ và một cận $H$.

1. Với $h = 0, 1, \dots, H$: với mỗi bộ $(a, x)$ có $\max(a, x_1, \dots, x_k) = h$, nếu $p(a, x) = 0$ và $a$ chưa được liệt kê thì liệt kê $a$.
:::

```go file=examples/F5/dioph/search.go region=search
for h := 0; h <= H; h++ {
    forTuples(v, h, 0, false, func() { // max(a, x) = h
        if !seen[v[0]] && e.Zero(v[0], v[1:]) {
            seen[v[0]] = true
            out = append(out, v[0])
        }
    })
}
```

Mỗi $a \in S$ được liệt kê ngay khi $H$ đạt tới $\max(a, x_1, \dots, x_k)$ với một nghiệm $x$ nào đó của $p(a, x) = 0$, nên khi không có cận, phép tìm kiếm liệt kê được $S$. Phép kiểm thử chạy `Search` với $H = 30$ trên các phương trình của tập các hợp số và tập các số không chính phương ở @sec:mrdp-problem, và tìm ra $19$ hợp số và $25$ số không chính phương không quá $30$.

## Định lý MRDP

::: theorem thm:mrdp-mrdp (Matiyasevich, Robinson, Davis, Putnam) {lean="none: chứng minh cần phép số học hóa các lần chạy và định lý lượng từ bị chặn, mà thư viện này chưa phát biểu"}
Một tập $S \subseteq \mathbb{N}^n$ là Diophantus khi và chỉ khi nó là c.e.
:::

Đây là **định lý MRDP**. Một chiều là @thm:mrdp-ce, và @sec:mrdp-theorem chứng minh chiều kia. Nó làm mạnh @thm:ginc-ce-sigma-one: một tập c.e. được định nghĩa bởi một phương trình đa thức, hoàn toàn không cần lượng từ bị chặn. Bây giờ ta rút ra bốn hệ quả.

::: theorem thm:mrdp-tenth (Bài toán thứ mười của Hilbert không giải được) {lean="none: chứng minh cần định lý Matiyasevich, Robinson, Davis và Putnam, mà thư viện này chưa phát biểu"}
Không có thuật toán nào quyết định, với một đa thức $p(x_1, \dots, x_k)$ có hệ số nguyên, xem $p = 0$ có nghiệm trong $\mathbb{N}^k$ hay không. Không có thuật toán nào quyết định xem nó có nghiệm trong $\mathbb{Z}^k$ hay không.
:::

::: proof
$K$ là c.e. (@prop:cenum-k-ce), nên theo @thm:mrdp-mrdp có $p(a, x)$ sao cho $e \in K$ đúng khi $p(e, x) = 0$ có nghiệm trong $\mathbb{N}$. Một phương pháp cho bài toán của Hilbert trên $\mathbb{N}$, áp dụng cho $p(e, x)$, sẽ quyết định được $K$, trái với @thm:halt-halting. Các phép quy dẫn ở @sec:mrdp-problem chuyển kết quả này sang $\mathbb{Z}$.
:::

Chứng minh cho ta nhiều hơn thế: một đa thức duy nhất $p(e, x)$ mà không có thuật toán nào, khi cho $e$, quyết định được xem $p(e, x) = 0$ có giải được hay không.

Một đa thức $U(e, a, x_1, \dots, x_\nu)$ là một **phương trình Diophantus phổ dụng** nếu các tập $\{ a : U(e, a, x) = 0 \text{ for some } x \}$, với $e = 0, 1, 2, \dots$, chính là các tập con Diophantus của $\mathbb{N}$. Một đa thức như vậy tồn tại. Quan hệ $\{ (e, a) : P_e \text{ halts on } a \}$ là c.e. theo @thm:halt-universal, nên theo @thm:mrdp-mrdp nó được định nghĩa bởi một $U(e, a, x) = 0$ nào đó, và lát cắt của nó tại $e$ là $W_e$. Vậy mỗi $W_e$ là Diophantus. Mỗi tập Diophantus là c.e. theo @thm:mrdp-ce, nên nó là $W_e$ với một $e$ nào đó. Năm 1975 Matiyasevich chỉ ra rằng $\nu = 9$ ẩn là đủ, với cái giá là một bậc khổng lồ [@matiyasevich1993]. Jones đã viết ra tường minh những phương trình như vậy, trong đó có một phương trình với $9$ ẩn và một phương trình bậc $4$ với $58$ ẩn [@jones1982].

::: proposition prop:mrdp-primes (Một đa thức cho các số nguyên tố) {lean="none: chứng minh cần dạng Diophantus của giai thừa, mà thư viện này chưa phát biểu"}
Có một đa thức $q(x_1, \dots, x_k)$ với hệ số nguyên mà các giá trị dương của nó trên $\mathbb{N}^k$ chính là các số nguyên tố.
:::

::: proof
Các số nguyên tố tạo thành một tập quyết định được, do đó là một tập c.e., và theo @thm:mrdp-mrdp có $p$ sao cho $a$ nguyên tố đúng khi $p(a, x) = 0$ với $x$ nào đó. Đặt $q(a, x) = a \, (1 - p(a, x)^2)$. Tại những chỗ $p(a, x) = 0$, ta có $q = a$, một số nguyên tố. Ở những chỗ khác $p^2 \ge 1$ và $q \le 0$.
:::

Mẹo này là của Putnam [@putnam1960]. Jones, Sato, Wada và Wiens đã viết ra một đa thức như vậy [@jones1976]. Nó có $26$ ẩn $a, \dots, z$, bậc $25$, và có dạng $(k + 2)(1 - \alpha_1^2 - \cdots - \alpha_{14}^2)$, trong đó $\alpha_1 = 0, \dots, \alpha_{14} = 0$ là $14$ phương trình của @fig:mrdp-primes. Chúng cùng đúng với các giá trị nào đó của $25$ ẩn còn lại đúng khi $k + 2$ là số nguyên tố.

::: figure fig:mrdp-primes {fig=f5-mrdp-primes width=1.0}
$14$ phương trình của Jones, Sato, Wada và Wiens. Ẩn $k$ được cố định, và $k + 2$ là số nguyên tố đúng khi cả $14$ phương trình có một nghiệm chung theo các ẩn còn lại. Các phương trình $4$ đến $8$ và $10$, tô màu, có dạng Pell $D y^2 + 1 - x^2 = 0$ của @sec:mrdp-pell, và các phương trình $12$ đến $14$ là các đồng dư thức có dạng như ở phần 3 của @prop:mrdp-congruences.
:::

Hệ quả cuối cùng liên quan đến chứng minh. Có một đa thức $p(x_1, \dots, x_k)$ sao cho $p = 0$ không có nghiệm trong $\mathbb{N}$, trong khi $\mathsf{PA}$ không chứng minh được câu $\forall x \, \neg (p^+(x) = p^-(x))$ nói lên điều đó, ở đây $p = p^+ - p^-$ với hệ số tự nhiên. Hãy lấy $p(e, x)$ cho $K$ như trong chứng minh của @thm:mrdp-tenth. Tập $T$ gồm các $e$ mà $\mathsf{PA}$ chứng minh được $\forall x \, \neg (p^+(\bar{e}, x) = p^-(\bar{e}, x))$ là c.e. theo @thm:cenum-theories. $\mathsf{PA}$ đúng trong $\mathfrak{N}$, nên $T \subseteq \overline{K}$. Vì $\overline{K}$ không là c.e. (@prop:cenum-k-ce), có một $e \in \overline{K}$ nào đó không thuộc $T$.

Chứng minh của chiều khó gồm bốn bước (@fig:mrdp-opening). @sec:mrdp-pell nghiên cứu các nghiệm của $x^2 - (a^2 - 1) y^2 = 1$. @sec:mrdp-exponential dùng chúng để chứng tỏ rằng $m = n^k$ là Diophantus. @sec:mrdp-bounded loại bỏ các lượng từ với mọi bị chặn, và @sec:mrdp-theorem ghép các bước lại với nhau.

::: check chk:mrdp-goal
1. Phần bù của một tập Diophantus có luôn là Diophantus không?
2. Trong mẹo của Putnam, vì sao $q$ có thừa số $a$?
3. Trong chứng minh của @thm:mrdp-tenth, vì sao chỉ cần xét các nghiệm trong $\mathbb{N}$ là đủ?
:::
