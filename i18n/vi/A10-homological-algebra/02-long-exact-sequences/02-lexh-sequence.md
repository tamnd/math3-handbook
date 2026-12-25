---
title: "Dãy khớp dài"
source: content/A10-homological-algebra/02-long-exact-sequences/02-lexh-sequence.md
source_hash: "d3f64bda"
translator: agent
reviewed_by: ""
---

## Định lý

Trong mục này $\mathcal{A}$ là một phạm trù abel. Một dãy khớp ngắn các phức là khớp ở từng bậc, theo @prop:chcx-abelian.

::: theorem thm:lexh-long-exact (Dãy khớp dài)
Cho $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ là một dãy khớp ngắn các phức trong $\mathcal{A}$. Có các cấu xạ $\delta\colon H^i(C) \to H^{i+1}(A)$ sao cho dãy
$$ \cdots \to H^i(A) \xrightarrow{H^i(f)} H^i(B) \xrightarrow{H^i(g)} H^i(C) \xrightarrow{\ \delta\ } H^{i+1}(A) \xrightarrow{H^{i+1}(f)} H^{i+1}(B) \to \cdots $$ {#eq:lexh-long-exact}
là khớp. Nó là **dãy khớp dài đối đồng điều**, và $\delta$ là *cấu xạ nối* của nó.
:::

::: proof
Với một phức $X$, vi phân $d^i$ cảm sinh một cấu xạ $\bar d_X\colon X^i/B^i(X) \to Z^{i+1}(X)$. Theo @eq:chcx-four-term, hạt nhân của nó là $H^i(X)$ và đối hạt nhân của nó là $H^{i+1}(X)$. Xét biểu đồ
$$ \begin{array}{ccccccccc} & & A^i/B^i(A) & \to & B^i/B^i(B) & \to & C^i/B^i(C) & \to & 0 \\ & & \downarrow \bar d_A & & \downarrow \bar d_B & & \downarrow \bar d_C & & \\ 0 & \to & Z^{i+1}(A) & \to & Z^{i+1}(B) & \to & Z^{i+1}(C) & & \end{array} $$ {#eq:lexh-diagram}
Nó giao hoán, vì $f$ và $g$ là các cấu xạ phức. Hàng trên gồm các đối hạt nhân của ba cấu xạ $d^{i-1}$, và hàng dưới gồm các hạt nhân của ba cấu xạ $d^{i+1}$. Vậy các hàng là khớp, theo hai đầu của @eq:chcx-snake cho các vi phân $d^{i-1}$ và $d^{i+1}$ của dãy đã cho. Ở đây hàng trên kết thúc bằng $0$ vì $g$ là toàn cấu ở bậc $i$, và hàng dưới bắt đầu bằng $0$ vì $f$ là đơn cấu ở bậc $i + 1$. Bây giờ @thm:chcx-snake cho @eq:lexh-diagram cho phần của @eq:lexh-long-exact từ $H^i(A)$ đến $H^{i+1}(C)$ và tính khớp của phần đó. Các phần ứng với $i$ và với $i + 1$ chồng lên nhau ở ba số hạng, với cùng các cấu xạ giữa chúng. Mọi số hạng của @eq:lexh-long-exact là một số hạng bên trong của một trong các phần này.
:::

::: lean thm:lexh-long-exact
:::

## Công thức cho cấu xạ nối

Để tính toán, ta cần $\delta$ theo các đối chu trình. Một cấu xạ $c\colon X \to C^i$ với $dc = 0$ có một lớp $[c]\colon X \to H^i(C)$. Sau một phủ, mọi cấu xạ $X \to H^i(C)$ đều có dạng này, vì $Z^i(C) \to H^i(C)$ là toàn cấu.

::: proposition prop:lexh-delta-formula (Cấu xạ nối trên các đối chu trình) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $c\colon X \to C^i$ thỏa $dc = 0$. Cho $p\colon Y \to X$ là một phủ, và cho $b\colon Y \to B^i$ và $a\colon Y \to A^{i+1}$ thỏa
$$ gb = cp, \qquad fa = db . $$ {#eq:lexh-chase}
Khi đó $da = 0$ và $\delta[c]p = [a]$. Với mọi $c$ đều có $p$, $b$ và $a$ như vậy, và các phương trình này xác định $\delta$.
:::

::: proof
Trước hết, $fda = dfa = d^2b = 0$ và $f$ là đơn cấu, nên $da = 0$. Lớp của $b$ trong $B^i/B^i(B)$ đi đến lớp của $cp$ trong $C^i/B^i(C)$, và $\bar d_B$ gửi nó đến $db = fa$. Vậy lớp của $b$ và cấu xạ $a\colon Y \to Z^{i+1}(A)$ thỏa giả thiết của @eq:chcx-snake-rule cho @eq:lexh-diagram, và quy tắc nói rằng $\delta[c]p = [a]$.

Vì $g$ là toàn cấu, $p$ và $b$ tồn tại theo @prop:chcx-covers. Khi đó $gdb = dcp = 0$, nên $db = fa$ với một $a$ duy nhất. Cuối cùng, cho $\delta'$ thỏa cùng các phương trình đó. Khi đó $\delta'$ và $\delta$ trùng nhau trên $[c]$ sau một phủ, với mọi $c$. Lấy $c$ là phép nhúng của $Z^i(C)$. Lớp của nó là toàn cấu, nên $\delta' = \delta$.
:::

Trong một phạm trù môđun, $X$ là $R$ và không cần phủ nào. Một đối chu trình $c \in C^i$ nâng lên một $b \in B^i$ nào đó, vi phân $db$ của nó đến từ một $a \in A^{i+1}$ duy nhất, và $\delta[c] = [a]$. @fig:lexh-zigzag cho thấy đường đi này. Trong đó không có dấu nào.

::: figure fig:lexh-zigzag {fig=a10-lexh-zigzag width=0.95}
Đường đi của cấu xạ nối. Bắt đầu với một đối chu trình $c$ trong $C^i$, lùi về $b$, đi xuống $db$, và lùi về $a$ trong $A^{i+1}$. Lớp của $a$ là $\delta[c]$.
:::

::: example ex:lexh-chase (Một phép săn đầy đủ)
Lấy tích tensor của dãy khớp $0 \to \mathbb{Z}/2 \xrightarrow{2} \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ với phức $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ở các bậc $0$ và $1$. Ba phức là
$$ A\colon \mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2, \qquad B\colon \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4, \qquad C\colon \mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2 , $$
với $f(1) = 2$ và $g(1) = 1$ ở cả hai bậc. Ta có $H^0(B) = \{0, 2\}$ và $H^1(B) = (\mathbb{Z}/4)/\{0, 2\}$, và bốn nhóm còn lại là $\mathbb{Z}/2$. Vậy cả sáu nhóm đều có cấp $2$.

Với $\delta$, lấy $c = 1$ trong $C^0$. Nó nâng lên $b = 1$ trong $\mathbb{Z}/4$, rồi $db = 2$, và $2 = f(1)$. Vậy $a = 1$ và $\delta$ là một đẳng cấu. Với phần tử nâng $b = 3$, ta được $db = 6 = 2$, và cùng một lớp. $H^0(f)$ gửi $1$ đến $2$, nên nó là một đẳng cấu, và $H^0(g)$ gửi $2$ đến $0$. $H^1(f)$ gửi $1$ đến lớp của $2$, tức là $0$, và $H^1(g)$ là một đẳng cấu. Hạt nhân của mỗi ánh xạ là ảnh của ánh xạ ngay trước.
:::

## Tính tự nhiên

::: proposition prop:lexh-natural (Tính tự nhiên)
Cho $(\alpha, \beta, \gamma)$ là một cấu xạ từ một dãy khớp ngắn các phức $0 \to A \to B \to C \to 0$ đến một dãy thứ hai, $0 \to A' \to B' \to C' \to 0$. Khi đó
$$ \delta' H^i(\gamma) = H^{i+1}(\alpha)\, \delta , $$
nên hai dãy khớp dài và ba họ $H(\alpha)$, $H(\beta)$, $H(\gamma)$ lập thành một biểu đồ giao hoán.
:::

::: lean prop:lexh-natural
:::

@exr:lexh-natural yêu cầu chứng minh. Cùng với bổ đề năm (@thm:chcx-five), nó cho một quy tắc mà ta dùng thường xuyên: nếu hai trong số $\alpha$, $\beta$ và $\gamma$ là tựa đẳng cấu, thì cấu xạ thứ ba cũng vậy (@exr:lexh-two-of-three).

## Ma trận của cấu xạ nối

Với các phức các không gian vectơ hữu hạn chiều, phép săn là đại số tuyến tính.

::: algorithm alg:lexh-delta (Ma trận của cấu xạ nối)
Đầu vào: một dãy khớp ngắn các phức bị chặn các không gian vectơ hữu hạn chiều trên một trường, cho bởi các ma trận, và một bậc $i$. Đầu ra: ma trận của $\delta\colon H^i(C) \to H^{i+1}(A)$.

1. Tìm các đối chu trình $c_1, \dots, c_m$ của $C$ có các lớp lập thành một cơ sở của $H^i(C)$, và các đối chu trình $a_1, \dots, a_n$ của $A$ có các lớp lập thành một cơ sở của $H^{i+1}(A)$.
2. Với mỗi $j$, giải $gb = c_j$, rồi $fa = db$.
3. Viết $a$ thành một tổ hợp của $a_1, \dots, a_n$ và các cột của $d_A^i$. Các hệ số của $a_1, \dots, a_n$ là cột $j$ của kết quả.
:::

```go file=examples/A10/lexh/lexh.go region=delta
for j, c := range basisC {
    b, _ := Solve(s.G[i], c, p)
    a, _ := Solve(s.F[i+1], Apply(s.B.D(i), b, p), p)
    x, _ := Solve(columns(basisA, s.A.D(i), s.A.Dim(i+1)), a, p)
    for r := range basisA {
        delta[r][j] = x[r]
    }
}
```

Gói này tính trên $\mathbb{F}_p$. Các bài kiểm thử của nó kiểm tra @eq:lexh-long-exact với $500$ dãy khớp ngắn ngẫu nhiên.

::: check chk:lexh-sequence
1. Trong @prop:lexh-delta-formula, cho $c = gb$ với $db = 0$. $\delta[c]$ là gì?
2. Giả sử $H^i(B) = 0$ với mọi $i$. Dãy khớp dài nói gì về $H^i(C)$ và $H^{i+1}(A)$?
3. Trong @ex:lexh-chase, thay phức $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ bằng $\mathbb{Z} \xrightarrow{1} \mathbb{Z}$. $\delta$ là gì?
:::
