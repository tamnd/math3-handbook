---
title: Dạng Jordan
source: content/A4-rings/10-canonical-forms/05-canf-jordan.md
source_hash: "00af12c8"
translator: agent
reviewed_by: ""
---

Khi đa thức đặc trưng tách thành các nhân tử bậc nhất, mỗi ước sơ cấp là một lũy thừa $(x - \lambda)^e$, và mỗi hạng tử $F[x]/((x - \lambda)^e)$ có một cơ sở trong đó $x$ tác động như một khối Jordan. Điều này cho dạng Jordan của A2, Chương 6, từ định lý cấu trúc.

::: theorem thm:canf-jordan (Dạng Jordan từ các ước sơ cấp)
Cho $A$ là một ma trận cỡ $n \times n$ trên một trường $F$, và cho $\chi_A$ tách trên $F$. Khi đó mỗi ước sơ cấp của $A$ là $(x - \lambda)^e$ với một giá trị riêng $\lambda$ và một $e \geq 1$, và $A$ đồng dạng với tổng trực tiếp của các [[jordan-block|khối Jordan]] $J_e(\lambda)$, mỗi ước sơ cấp $(x - \lambda)^e$ một khối. Hai tổng trực tiếp như vậy đồng dạng khi và chỉ khi chúng có cùng các khối, sai khác thứ tự.
:::

::: proof
Tích các nhân tử bất biến là $\chi_A$, sai khác một phần tử khả nghịch (@sec:canf-presentation), nên các nhân tử bất khả quy của chúng là nhân tử của $\chi_A$. Vì $\chi_A$ tách, đó là các $x - \lambda$ với $\chi_A(\lambda) = 0$. Vậy các ước sơ cấp là các lũy thừa $(x - \lambda)^e$.

Theo @thm:snf-elementary, $V_A$ là tổng trực tiếp của các môđun $F[x]/((x - \lambda)^e)$ lấy trên các ước sơ cấp của nó. Trong một hạng tử, đặt $b_j = (x - \lambda)^{e - j}$ với $j = 1, \dots, e$. Các lớp này tạo thành một cơ sở trên $F$, vì các đa thức $(x - \lambda)^{e-j}$ có các bậc $0, \dots, e - 1$, như trong @lem:canf-companion-basis. Khi đó
$$ x b_j = \lambda b_j + (x - \lambda)^{e - j + 1} = \lambda b_j + b_{j-1}, $$
với $b_0 = (x - \lambda)^e = 0$ trong thương. Vậy cột $j$ của ma trận của $x$ có $\lambda$ trên đường chéo và $1$ ngay phía trên. Đây là $J_e(\lambda)$. Các cơ sở của mọi hạng tử gộp lại cho một cơ sở của $V_A$ trong đó $x$, tức là $A$, có ma trận khối đường chéo của định lý.

Về khẳng định cuối, các ước sơ cấp của một khối $J_e(\lambda)$ là $(x - \lambda)^e$, theo cơ sở ở trên đọc theo chiều ngược lại. Vậy các khối của một tổng trực tiếp cho các ước sơ cấp của nó, và @thm:snf-uniqueness cùng với @thm:canf-similarity hoàn tất chứng minh.
:::

Trên một trường đóng đại số như $\mathbb{C}$, mọi $\chi_A$ đều tách, nên mọi ma trận đều có dạng Jordan. Định lý cho sự tồn tại của dạng Jordan (@thm:jor-existence) và tính duy nhất của nó (@thm:jor-uniqueness) như các hệ quả. A2 dựng các xích vectơ bên trong mỗi không gian riêng suy rộng. Ở đây các xích là các cơ sở $b_1, \dots, b_e$, và định lý cấu trúc tìm ra chúng.

Chứng minh tính duy nhất của Chương 9 cũng đếm các khối. Với $p = x - \lambda$, số $c_k(p) = \dim p^{k-1}T / p^k T$ của chứng minh đó là một hiệu các hạng.

::: proposition prop:canf-block-count (Các khối từ hạng)
Cho $A$ là một ma trận cỡ $n \times n$ trên một trường $F$, cho $\lambda \in F$, và cho $r_k = \operatorname{rank}\, (A - \lambda I)^k$, với $r_0 = n$. Khi đó số các ước sơ cấp $(x - \lambda)^e$ của $A$ với $e \geq k$ là $r_{k-1} - r_k$. Số các ước sơ cấp với $e = k$ là $r_{k-1} - 2r_k + r_{k+1}$. Nếu $\chi_A$ tách, đây là số các khối $J_e(\lambda)$ của dạng Jordan với $e \geq k$ và với $e = k$.
:::

::: proof
Đặt $p = x - \lambda$. Trong $V_A$, môđun con $p^k V_A$ là ảnh của $(A - \lambda I)^k$, có số chiều $r_k$ trên $F$. Vậy
$$ \dim_F\, p^{k-1}V_A / p^k V_A = r_{k-1} - r_k . $$
Ở đây $F[x]/(p) \cong F$ qua $f \mapsto f(\lambda)$, nên đây là số $c_k(p)$ trong chứng minh của @thm:snf-uniqueness. Chứng minh đó đã chỉ ra rằng $c_k(p)$ là số các ước sơ cấp $p^e$ với $e \geq k$. Số các ước sơ cấp với $e = k$ là $c_k(p) - c_{k+1}(p)$. Khẳng định cuối là @thm:canf-jordan.
:::

Mệnh đề đúng trên mọi trường, và nó không cần dạng Jordan. A2 đã chứng minh cùng cách đếm này (@thm:jor-uniqueness) bằng cách thu hẹp $A - \lambda I$ lên không gian riêng suy rộng. Các hạng giảm khi $k$ tăng, và chúng dừng giảm tại số mũ của $x - \lambda$ trong $m_A$.

::: example ex:canf-ranks (Đọc các khối từ hạng)
Cho
$$ A = \begin{pmatrix} 0 & 1 & -1 & 0 \\ -2 & 3 & -1 & 0 \\ 2 & -1 & 3 & 0 \\ 1 & 1 & -1 & -1 \end{pmatrix} . $$
Các nhân tử bất biến của nó là $x - 2$ và $(x - 2)^2(x + 1)$, nên $\chi_A = (x - 2)^3(x + 1)$. Với $\lambda = 2$,
$$ A - 2I = \begin{pmatrix} -2 & 1 & -1 & 0 \\ -2 & 1 & -1 & 0 \\ 2 & -1 & 1 & 0 \\ 1 & 1 & -1 & -3 \end{pmatrix}, \qquad (A - 2I)^2 = \begin{pmatrix} 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ -9 & 0 & 0 & 9 \end{pmatrix} , $$
và một phép tính ngắn cho $(A - 2I)^3 = -3(A - 2I)^2$. Vậy các hạng là $r_0, r_1, r_2, r_3 = 4, 2, 1, 1$. Các mức giảm $2, 1, 0$ cho biết: hai khối có cỡ ít nhất $1$, một khối có cỡ ít nhất $2$, và không khối nào có cỡ ít nhất $3$. Vậy các khối cho $2$ là $J_2(2)$ và $J_1(2)$. Với $\lambda = -1$, các hạng là $4, 3, 3$, nên có một khối $J_1(-1)$. Dạng Jordan là $J_2(2) \oplus J_1(2) \oplus J_1(-1)$, với các ước sơ cấp $(x - 2)^2$, $x - 2$ và $x + 1$. @fig:canf-ranks cho thấy các hạng với $\lambda = 2$.
:::

::: figure fig:canf-ranks {fig=a4-canf-ranks width=0.8}
Các hạng $r_k$ của $(A - 2I)^k$ với ma trận của @ex:canf-ranks, với $k = 0, 1, 2, 3$. Các mức giảm giữa hai hạng liền nhau, $2$, $1$ và $0$, là số các khối Jordan cho giá trị riêng $2$ có cỡ ít nhất $1$, $2$ và $3$.
:::

Với một ma trận lũy linh, mọi ước sơ cấp đều là lũy thừa của $x$. Một danh sách cỡ khối $e_1 \geq e_2 \geq \dots$ có tổng $n$ là một phân hoạch của $n$, và ta vẽ nó thành một biểu đồ với một hàng $e_i$ ô cho mỗi khối. Cột $k$ của biểu đồ có $r_{k-1} - r_k$ ô. Vậy các hàng là các khối, và các cột là các mức giảm hạng, như trong @fig:canf-jordan-blocks. Các lớp đồng dạng của các ma trận lũy linh cỡ $n \times n$ tương ứng với các phân hoạch của $n$ (@cor:jor-nilpotent-classes). Biểu đồ này là [[dot-diagram|biểu đồ điểm]] của A2, xoay nằm ngang.

::: figure fig:canf-jordan-blocks {fig=a4-canf-jordan-blocks width=0.9}
Bên trái: ma trận lũy linh $N = J_3(0) \oplus J_1(0) \oplus J_1(0) \oplus J_1(0)$ cỡ $6 \times 6$, với các khối được tô đậm. Bên phải: biểu đồ của các cỡ khối $3, 1, 1, 1$, mỗi khối một hàng. Hạng của $N^0, N^1, N^2, N^3$ là $6, 2, 1, 0$, và các mức giảm $4, 1, 1$ là độ dài các cột.
:::

Phương pháp hạng cần các giá trị riêng nằm trong $F$. Trên $\mathbb{Q}$, ta tìm các nghiệm hữu tỉ của $m_A = d_s$ bằng phép thử nghiệm hữu tỉ. Với mỗi nghiệm $\lambda$, ta tính hạng của $(A - \lambda I)^k$ cho đến khi chúng dừng giảm, và đọc ra các khối.

::: algorithm alg:canf-jordan (Dạng Jordan trên các số hữu tỉ)
Đầu vào: một ma trận $A$ cỡ $n \times n$ trên $\mathbb{Q}$. Đầu ra: các khối Jordan của $A$ tại các giá trị riêng hữu tỉ của nó, và chúng có lấp đầy $\mathbb{Q}^n$ hay không.

1. tìm các nhân tử bất biến của $A$ bằng @alg:canf-rational, và các nghiệm hữu tỉ của nhân tử cuối, $d_s = m_A$
2. với mỗi nghiệm $\lambda$
3. | $r_0 \gets n$, $k \gets 1$
4. | $r_k \gets \operatorname{rank}\, (A - \lambda I)^k$; nếu $r_k < r_{k-1}$, tăng $k$ và lặp lại bước 4
5. | với mỗi $k$, thêm $(r_{k-1} - r_k) - (r_k - r_{k+1})$ khối $J_k(\lambda)$
6. trả về các khối, và tổng các cỡ của chúng có bằng $n$ hay không
:::

Tổng các cỡ bằng $n$ khi và chỉ khi $\chi_A$ tách trên $\mathbb{Q}$. Các bài kiểm thử của gói dựng các tổng trực tiếp ngẫu nhiên của các khối Jordan với các giá trị riêng nhỏ, che chúng bằng một phép đồng dạng ngẫu nhiên, và kiểm tra rằng thuật toán tìm lại được các khối. Chúng cũng so sánh kết quả với các ước sơ cấp đọc từ các nhân tử bất biến.

```go file=examples/A4/canonical/jordan.go region=jordan
// Jordan returns the Jordan blocks of a, for each rational root lambda of
// the minimal polynomial in increasing order and with the larger blocks
// first. The number of blocks of size at least k is r_{k-1} - r_k, where r_k
// is the rank of (a - lambda I)^k. The second result is false when the
// sizes add up to less than n, that is when the characteristic polynomial
// of a does not split over Q; then the blocks cover only the part of Q^n
// that belongs to the rational eigenvalues.
func Jordan(a Matrix) ([]Block, bool) {
    n := len(a)
    ds := InvariantFactors(a)
    var blocks []Block
    total := 0
    for _, lam := range RationalRoots(ds[len(ds)-1]) {
        b := Zero(n) // b = a - lambda I
        for i := range n {
            for j := range n {
                b[i][j].Set(a[i][j])
            }
            b[i][i].Sub(b[i][i], lam)
        }
        ranks := []int{n}
        power := b
        for {
            r := Rank(power)
            if r == ranks[len(ranks)-1] {
                break
            }
            ranks = append(ranks, r)
            power = Mul(power, b)
        }
        // atLeast[k] = r_{k-1} - r_k blocks have size at least k.
        atLeast := make([]int, len(ranks)+1)
        for k := 1; k < len(ranks); k++ {
            atLeast[k] = ranks[k-1] - ranks[k]
        }
        for k := len(ranks) - 1; k >= 1; k-- {
            for range atLeast[k] - atLeast[k+1] {
                blocks = append(blocks, Block{Lambda: lam, Size: k})
                total += k
            }
        }
    }
    return blocks, total == n
}
```

Khi $\chi_A$ không tách, $A$ không có dạng Jordan trên $F$, nhưng nó có dạng Jordan trên một trường lớn hơn mà trong đó $\chi_A$ tách. Các khối trên trường lớn hơn là dạng Jordan của $A$ trên trường đó, và theo @prop:canf-field-extension, dạng hữu tỉ vẫn giữ nguyên.

::: example ex:canf-field-change (Một ma trận thực có dạng Jordan phức)
Ma trận $A = \begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$ của @ex:canf-field-extension có $\chi_A = x^2 - 2x + 2$, không có nghiệm thực. Nó không có vectơ riêng thực: nó quay mỗi vectơ của $\mathbb{R}^2$ một góc $45$ độ và kéo dãn nó theo hệ số $\sqrt{2}$. Trên $\mathbb{C}$, các ước sơ cấp là $x - (1 + i)$ và $x - (1 - i)$, nên dạng Jordan là $\operatorname{diag}(1 + i, 1 - i)$, với các vectơ riêng $(1, -i)$ và $(1, i)$. @fig:canf-field-change cho thấy cả hai cách nhìn. [[real-jordan-form|Dạng Jordan thực]] của A2 (@thm:jor-real) giữ ma trận là thực bằng cách dùng $C(x^2 - 2x + 2)$ hoặc một khối quay thay cho hai khối phức.
:::

::: figure fig:canf-field-change {fig=a4-canf-field-change width=0.9}
Ma trận thực $A$ của @ex:canf-field-change. Bên trái: $A$ tác động trên $\mathbb{R}^2$, nơi nó quay mỗi vectơ một góc $45$ độ và kéo dãn nó theo hệ số $\sqrt{2}$, nên không đường thẳng nào qua $0$ được biến thành chính nó. Bên phải: các giá trị riêng $1 + i$ và $1 - i$ của nó trong mặt phẳng phức, cho dạng Jordan $\operatorname{diag}(1 + i, 1 - i)$ trên $\mathbb{C}$.
:::

::: check chk:canf-jordan
1. Một ma trận trên $\mathbb{C}$ có các ước sơ cấp $(x - 3)^2$, $x - 3$ và $(x + 1)^3$. Viết ra dạng Jordan và các nhân tử bất biến của nó.
2. Với một ma trận lũy linh cỡ $5 \times 5$, hạng của các $N^k$ là $5, 2, 0$. Tìm các cỡ khối.
3. Giải thích vì sao $r_{k-1} - r_k$ không bao giờ tăng khi $k$ tăng.
:::
