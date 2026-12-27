---
title: "Các phần tử 0 và 1"
source: content/D14-computational-complexity/07-counting-complexity/04-shrp-zero-one.md
source_hash: "d03b3723"
translator: agent
reviewed_by: ""
---

Với một ma trận có các phần tử là $0$ và $1$, trong vĩnh thức không có số hạng nào triệt tiêu lẫn nhau. Tính khó vẫn còn nguyên.

::: theorem thm:shrp-zero-one (Valiant) {lean="none: Mathlib có vĩnh thức, nhưng chưa có phép quy dẫn trong thời gian đa thức"}
Vĩnh thức của các ma trận có các phần tử là $0$ và $1$ là #P-đầy đủ. Vậy số cặp ghép hoàn hảo của một đồ thị hai phía là #P-đầy đủ.
:::

Đây là [[valiant-permanent-theorem|**định lý Valiant về vĩnh thức**]] [@valiant1979]. Chứng minh biến đổi ma trận $M_\varphi$ qua hai bước. Theo môđun là một lũy thừa lớn của $2$, phần tử $-1$ trở thành một số dương lớn. Sau đó ta dựng các trọng số lớn từ các cung có trọng số $1$.

## Trọng số từ các cung đơn

Cho $w \geq 2$ là một số có các chữ số nhị phân $w = \sum_{i=0}^{k} w_i 2^i$ với $w_k = 1$. Giả sử một cung từ $u$ tới $v$ có trọng số $w$; ở đây $u = v$ được phép. Ta thay cung đó như sau (@fig:shrp-weights). Lấy một chuỗi các đỉnh mới $a_k, \dots, a_0$. Từ $a_i$ tới $a_{i-1}$ có hai đường: một cung trực tiếp, và một đường qua thêm một đỉnh mới $b_i$. Thêm một cung $a_0 \to v$, và thêm một cung $u \to a_i$ cho mỗi chữ số $w_i = 1$. Mọi cung đều có trọng số $1$, và mỗi đỉnh trong $2k + 1$ đỉnh mới có một khuyên có trọng số $1$.

::: figure fig:shrp-weights {fig=d14-shrp-weights width=0.85}
Sáu đường từ $u$ tới $v$. Số ghi ở một đỉnh $a_i$ là số đường từ đỉnh đó tới $v$. Mọi đỉnh trừ $u$ và $v$ đều có khuyên, được vẽ nhỏ.
:::

::: lemma lem:shrp-weights (Một trọng số viết trong hệ nhị phân) {lean="none: một mệnh đề về các phủ chu trình của các đồ thị có trọng số"}
Phép thay này không làm thay đổi tổng trọng số của các phủ chu trình.
:::

::: proof
Xét các phủ của đồ thị mới. Ngoài các khuyên, không có chu trình nào chỉ đi qua các đỉnh mới, vì mọi cung khác giữa các đỉnh mới đều dẫn về phía $a_0$. Vậy nếu một phủ không dùng cung nào từ $u$ tới một đỉnh mới, thì mọi đỉnh mới đều dùng khuyên của mình. Các phủ này tương ứng với các phủ cũ không chứa cung từ $u$ tới $v$ có trọng số $w$. Trong trường hợp còn lại, phủ chứa một đường đi từ $u$ qua một số đỉnh mới tới $v$. Các đỉnh mới không ở trên đường đi này dùng khuyên của mình. Có $2^i$ đường từ $a_i$ tới $a_0$, nên có $\sum_i w_i 2^i = w$ đường đi như vậy. Tổng trọng số của các phủ này bằng tổng trọng số của các phủ cũ chứa cung đó.
:::

Chương trình dựng chuỗi từ đầu mút $a_0$ ngược lên. Một giá trị kiểu `graph` là một ma trận trọng số vuông có thể lớn thêm. Phương thức `add` thêm các đỉnh mới vào đồ thị và trả về đỉnh đầu tiên trong các đỉnh đó, còn `arc` cộng một trọng số vào một phần tử.

```go file=examples/D14/counting/valiant.go region=weight
// weight joins u to v with the weight w by arcs of the weight 1. The vertices a_k, ..., a_0 form a
// chain with two ways from a_i to a_(i-1), so there are 2^i ways from a_i to a_0.
func (g *graph) weight(u, v int, w uint64) {
    if w <= 1 {
        g.arc(u, v, int64(w))
        return
    }
    a := g.add(1) // a_0
    g.arc(a, a, 1)
    g.arc(a, v, 1)
    for ; w > 0; w >>= 1 {
        if w&1 == 1 {
            g.arc(u, a, 1)
        }
        if w > 1 {
            b := g.add(2) // the next vertex of the chain, and one for the second way
            g.arc(b, b, 1)
            g.arc(b+1, b+1, 1)
            g.arc(b, a, 1)
            g.arc(b, b+1, 1)
            g.arc(b+1, a, 1)
            a = b
        }
    }
}
```

::: proof {of=thm:shrp-zero-one}
Theo @ex:shrp-members, hàm này thuộc $\mathrm{\#P}$. Theo @thm:shrp-sharp-sat, chỉ cần tìm số $s$ các phép gán thỏa mãn của một công thức $\varphi$ có $m \geq 1$ mệnh đề tuyển, mỗi mệnh đề tuyển có ba literal. Nếu có $d$ biến không có mặt trong mệnh đề tuyển nào, hãy bỏ các biến này và cuối cùng nhân kết quả với $2^d$. Vậy ta có thể giả sử mỗi biến trong $n$ biến đều có mặt trong một mệnh đề tuyển, và khi đó $n \leq 3m$.

*Môđun.* Ta có $s \leq 2^n \leq 2^{3m}$, nên $0 \leq 4^{3m} s \leq 2^{9m}$. Đặt $N = 9m + 1$. Khi đó $4^{3m} s$ nhỏ hơn $2^N$. Gọi $M'$ là ma trận $M_\varphi$ với $2^N - 1$ thay cho mỗi phần tử $-1$. Một vĩnh thức là một tổng các tích của các phần tử, nên $\operatorname{perm} M' \equiv \operatorname{perm} M_\varphi = 4^{3m} s$ theo môđun $2^N$.

*Các trọng số.* Mọi phần tử của $M'$ đều lớn hơn hoặc bằng $0$. Thay mỗi phần tử $w \geq 2$ bằng chuỗi của @lem:shrp-weights. Kết quả là một ma trận $M''$ có các phần tử là $0$ và $1$, và $\operatorname{perm} M'' = \operatorname{perm} M'$. Một phần tử $2^N - 1$ cần $2N - 1 = 18m + 1$ đỉnh mới, và một phần tử $2$ hoặc $3$ cần ba đỉnh mới. Mỗi chỗ nối trong $3m$ chỗ nối có ba phần tử $-1$, một phần tử $2$ và một phần tử $3$. Không phần tử nào khác lớn hơn $1$, vì mỗi biến đều có mặt. Vậy $M''$ có không quá $19m + n + 3m \, (3(18m + 1) + 6)$ hàng, một đa thức theo $m$.

*Câu trả lời.* Hỏi giá trị $\operatorname{perm} M''$, lấy số dư theo môđun $2^N$, rồi chia cho $4^{3m}$. Kết quả là $s$.
:::

::: example ex:shrp-zero-one (Các con số cho một mệnh đề tuyển)
Với $x_1 \vee x_2 \vee x_3$ ta có $m = 1$ và $N = 10$. Một phần tử $1023$ cần $19$ đỉnh mới, nên $M''$ có $19 + 3 \cdot (3 \cdot 19 + 6) = 208$ hàng. Vĩnh thức của ma trận này có $58$ chữ số nhị phân. Mười chữ số cuối là $0111000000$, tức là $448 = 64 \cdot 7$.
:::

Phép quy dẫn này không bảo toàn số nghiệm, vì có những chữ số khác đứng trước số đếm $s$. Giả sử có một phép quy dẫn bảo toàn số nghiệm từ $\mathrm{\#3SAT}$ về vĩnh thức của các ma trận có các phần tử là $0$ và $1$. Khi đó một công thức thỏa được khi và chỉ khi một đồ thị hai phía có một cặp ghép hoàn hảo. Điều kiện sau quyết định được trong thời gian đa thức, nên sẽ suy ra $\mathrm{P} = \mathrm{NP}$.

## Một đường thẳng ngẫu nhiên

Đối với vĩnh thức theo môđun là một số nguyên tố, một thuật toán đúng với phần lớn các ma trận dẫn đến một thuật toán đúng với tất cả các ma trận. Kết quả này là của R. J. Lipton [@lipton1991]. Gọi $\mathbb{F}_p$ là trường có $p$ phần tử với một số nguyên tố $p$.

::: theorem thm:shrp-lipton (Lipton) {lean="none: một mệnh đề về các ma trận ngẫu nhiên; bước cuối cùng là phép nội suy Lagrange, đã có trong Mathlib"}
Cho $n \geq 1$, cho $p > n + 1$ là một số nguyên tố, và cho $\beta$ là một hàm trùng với vĩnh thức trên tất cả các ma trận $n \times n$ trên $\mathbb{F}_p$, trừ một tỉ lệ $\delta$ các ma trận đó. Cho $A$ là một ma trận $n \times n$ bất kỳ trên $\mathbb{F}_p$. Chọn $R$ theo phân phối đều trong tất cả các ma trận này, và đặt $v_t = \beta(A + tR)$ với $t = 1, \dots, n + 1$. Khi đó
$$ \operatorname{perm} A = \sum_{t=1}^{n+1} (-1)^{t-1} \binom{n+1}{t} \, v_t \qquad \text{trong } \mathbb{F}_p $$ {#eq:shrp-lipton}
với xác suất ít nhất là $1 - (n+1)\delta$. Với $\delta \leq \frac{1}{3(n+1)}$, xác suất này ít nhất là $\frac23$.
:::

Các ma trận $A + tR$ ở trên một đường thẳng đi qua $A$ (@fig:shrp-line).

::: figure fig:shrp-line {fig=d14-shrp-line width=0.95}
Một đường thẳng gồm các ma trận trên $\mathbb{F}_5$ cùng với các vĩnh thức tại năm điểm của đường thẳng này. Điểm $t = 0$ là ma trận đã cho, còn bốn điểm kia là ngẫu nhiên.
:::

::: proof
Với $t \neq 0$ trong $\mathbb{F}_p$, ánh xạ $R \mapsto A + tR$ là một song ánh từ tập tất cả các ma trận $n \times n$ lên chính tập này. Vậy $A + tR$ có phân phối đều. Các số $1, \dots, n + 1$ khác $0$ trong $\mathbb{F}_p$, vì $p > n + 1$. Vậy với mỗi $t$, giá trị $v_t$ sai với xác suất $\delta$. Theo cận hợp, cả $n + 1$ giá trị đều đúng với xác suất ít nhất là $1 - (n+1)\delta$.

Giả sử mọi giá trị đều đúng. Hàm $h(t) = \operatorname{perm}(A + tR)$ là một tổng các tích gồm $n$ thừa số có dạng $a + tr$, nên $h$ là một đa thức có bậc không vượt quá $n$. Hiệu $h(t+1) - h(t)$ của một đa thức bậc $d \geq 1$ có bậc không vượt quá $d - 1$, và hiệu của một hằng số là $0$. Vậy sau $n + 1$ lần lấy hiệu ta được $0$:
$$ \sum_{t=0}^{n+1} (-1)^{n+1-t} \binom{n+1}{t} \, h(t) = 0 . $$
Nhân với $(-1)^{n+1}$ rồi giải ra $h(0) = \operatorname{perm} A$. Ta được @eq:shrp-lipton.
:::

::: example ex:shrp-lipton (Một đường thẳng theo môđun 5)
Cho $n = 3$ và $p = 5$, nên $p > n + 1$. Lấy
$$ A = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 0 \end{pmatrix} , \qquad R = \begin{pmatrix} 2 & 0 & 3 \\ 3 & 2 & 4 \\ 2 & 2 & 1 \end{pmatrix} . $$
Các vĩnh thức tại $t = 1, 2, 3, 4$ là $2, 1, 3, 3$. Công thức cho $4 \cdot 2 - 6 \cdot 1 + 4 \cdot 3 - 3 = 11 \equiv 1$. Đây chính là $\operatorname{perm} A = 1$.
:::

::: corollary cor:shrp-average (Khó trên phần lớn các ma trận) {lean="none: một mệnh đề về các máy có đồng xu"}
Cho $M$ là một máy xác suất chạy trong thời gian đa thức, nhận đầu vào là một số nguyên tố $p$ và một ma trận $n \times n$ trên $\mathbb{F}_p$. Giả sử với mọi $n \geq 1$ và mọi số nguyên tố $p$ có $n + 1 < p \leq 32n^2$, máy tìm được vĩnh thức của một ma trận ngẫu nhiên có phân phối đều với xác suất ít nhất là $1 - \frac{1}{4(n+1)}$. Khi đó có một máy xác suất chạy trong thời gian đa thức tính được vĩnh thức của mỗi ma trận có các phần tử là $0$ và $1$ với xác suất ít nhất là $\frac23$.
:::

::: proof
Dùng @eq:shrp-lipton theo môđun là từng số trong một số số nguyên tố có tích lớn hơn $n! \geq \operatorname{perm} A$, rồi ghép các số dư lại. Đây mới chỉ là ý tưởng. Chứng minh đầy đủ là @exr:shrp-average. Chứng minh đó có thêm ba điểm: các đồng xu cân đối chỉ cho những ma trận có phân phối gần đều, phải có đủ số nguyên tố giữa $n + 1$ và $32 n^2$, và mọi số dư phải đúng cùng một lúc.
:::

Cùng với @thm:shrp-zero-one, hệ quả này nói rằng: nếu vĩnh thức là dễ đối với phần lớn các ma trận, thì mỗi hàm trong $\mathrm{\#P}$ là dễ đối với mọi đầu vào, khi được dùng đồng xu. @exr:shrp-lipton-half chỉ ra rằng ít hơn “phần lớn” rất nhiều cũng đã đủ.

Vĩnh thức có một tính chất thứ hai thuộc loại này. Một hàm là [[downward-self-reducible|**tự quy dẫn xuống dưới**]] nếu có một máy Turing tính được hàm đó trong thời gian đa thức từ các giá trị của chính hàm đó tại những từ ngắn hơn. Với vĩnh thức, ta khai triển theo hàng thứ nhất:
$$ \operatorname{perm} M = \sum_{j=1}^{n} m_{1j} \operatorname{perm} M_{1j} , $$ {#eq:shrp-expand}
trong đó $M_{1j}$ là $M$ sau khi bỏ hàng $1$ và cột $j$. Đẳng thức này suy ra từ @eq:shrp-permanent nếu ta phân loại các hoán vị theo $j = \sigma(1)$. Vậy $n$ câu hỏi về các ma trận có $n - 1$ hàng là đủ. Chương 10 dùng các đa thức trên một đường thẳng theo cách tương tự.

## Viết vĩnh thức thành định thức

Với hai hàng, một vĩnh thức trở thành một định thức nếu ta đổi một dấu, còn @ex:shrp-no-signs chỉ ra rằng với ba hàng, chỉ đổi dấu thì không đủ. Ta có thể lấy một ma trận lớn hơn, có các phần tử là những đa thức có bậc không vượt quá $1$ theo các $x_{ij}$ với hệ số hữu tỉ, và hỏi số hàng nhỏ nhất để định thức của ma trận đó là $\operatorname{perm}(x_{ij})$. Nếu số này không vượt quá một đa thức theo $n$, và nếu các ma trận đó tính được trong thời gian đa thức, thì sẽ suy ra $\mathrm{P} = \mathrm{NP}$.

Ba bản thảo năm 2026 tuyên bố những cận như vậy. Chưa bản thảo nào trong số đó qua phản biện, và không có gì trong cuốn sách này dựa vào các bản thảo đó. Bản thảo thứ nhất, đề ngày 24 tháng 9, nói về các định thức trên trường số phức có giá trị bằng vĩnh thức của một ma trận $n \times n$ hoặc chỉ xấp xỉ vĩnh thức đó. Bản thảo này tuyên bố rằng các định thức ấy cần ít nhất một hằng số nhân với $n^3$ hàng [@openai2026aq]. Hai bản thảo còn lại đề ngày 24 tháng 11 và nói về các mạch có các cổng $+$ và $\times$. Một bản tuyên bố rằng hai lớp $\mathrm{VP}$ và $\mathrm{VNP}$ của Valiant, vốn là các mô hình của $\mathrm{P}$ và $\mathrm{\#P}$ cho các đa thức [@valiant1979b], là khác nhau trên mỗi trường [@openai2026as]. Bản kia tuyên bố một cận dưới lớn hơn mỗi đa thức cho các mạch tính vĩnh thức, trên các trường có đặc số khác $2$ [@openai2026ap].

::: check chk:shrp-zero-one
1. Vẽ chuỗi cho trọng số $w = 5$. Chuỗi này có bao nhiêu đỉnh mới? Đếm số đường từ $u$ tới $v$.
2. Vì sao môđun trong chứng minh của @thm:shrp-zero-one phải lớn hơn $4^{3m} s$? Ta biết được gì nếu môđun là $2^{6m}$?
3. Có gì sai trong @thm:shrp-lipton nếu $p = n + 1$?
:::
