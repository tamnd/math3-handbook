---
title: Bài tập
source: content/A4-rings/05-polynomial-rings/exercises.md
source_hash: "5fbeff70"
translator: agent
reviewed_by: ""
---

::: exercise exr:pring-degree-z6 {level=1}
Làm việc trong $(\mathbb{Z}/6)[x]$.

1. Tính $(2x + 1)(3x + 2)$ và $(3x^2 + 1)(2x + 3)$, và so sánh bậc của mỗi tích với tổng các bậc của các nhân tử.
2. Tìm hai đa thức $f$ và $g$ bậc $1$ với $fg = 0$.
3. Phần nào của @prop:pring-degree không đúng ở đây, và vì sao?
:::

::: exercise exr:pring-divide-monic {level=1}
1. Chia $x^5 - 3x^3 + 2x + 7$ cho $x^2 + 2x - 1$ trong $\mathbb{Z}[x]$, và kiểm tra đáp số bằng cách nhân ra.
2. Chia $x^4 + 1$ cho $x^2 + 2$ trong $(\mathbb{Z}/5)[x]$. Số dư cho bạn biết gì về $x^4 + 1$ trên $\mathbb{F}_5$?
:::

::: exercise exr:pring-content-compute {level=1}
1. Tìm nội dung và phần nguyên bản của $18x^4 - 12x^2 + 30$, của $-14x^3 + 21x - 35$ và của $20x^3 - 30x^2 + 45x$ trong $\mathbb{Z}[x]$, với quy ước về dấu của @sec:pring-content.
2. Viết $\tfrac34 x^2 - \tfrac12 x + \tfrac56$ dưới dạng $c f_1$ với $c \in \mathbb{Q}$ và $f_1$ nguyên bản trong $\mathbb{Z}[x]$.
:::

::: exercise exr:pring-rational-roots-find {level=1}
Dùng @alg:pring-rational-roots để tìm mọi nghiệm hữu tỉ của $2x^4 - x^3 - 8x^2 + x + 6$ và của $3x^3 - x^2 + 3x - 1$. Sau đó phân tích cả hai đa thức thành các phần tử bất khả quy của $\mathbb{Z}[x]$.
:::

::: exercise exr:pring-units-z4 {level=2}
Làm việc trong $(\mathbb{Z}/4)[x]$.

1. Chỉ ra rằng $1 + 2x$ là một phần tử khả nghịch, và tìm nghịch đảo của nó.
2. Chỉ ra rằng mọi đa thức $a_0 + a_1 x + a_2 x^2$ với $a_0 \in \{1, 3\}$ và $a_1, a_2 \in \{0, 2\}$ đều khả nghịch. Điều này cho bao nhiêu phần tử khả nghịch có bậc không quá $2$?
3. Giải thích vì sao điều này không mâu thuẫn với @prop:pring-units.
:::

::: exercise exr:pring-roots-z15 {level=2}
1. Tìm mọi nghiệm của $x^2 - 1$ trong $\mathbb{Z}/15$, và viết $x^2 - 1$ thành tích của hai nhân tử monic bậc $1$ theo hai cách khác nhau.
2. Giải thích bốn nghiệm qua các nghiệm của $x^2 - 1$ modulo $3$ và modulo $5$.
3. Giả thiết nào của @thm:pring-roots không đúng với $\mathbb{Z}/15$?
:::

::: exercise exr:pring-content-product {level=2}
1. Cho $f = 4x^2 + 6x + 2$ và $g = 9x + 6$. Tính $fg$, và kiểm tra rằng $\operatorname{cont}(fg) = \operatorname{cont}(f) \operatorname{cont}(g)$.
2. Cho $R$ là một UFD. Chỉ ra rằng nếu $fg$ nguyên bản, thì $f$ và $g$ nguyên bản.
3. Chỉ ra rằng nếu $f$ nguyên bản và $g$ là monic, thì $fg$ nguyên bản, mà không dùng bổ đề Gauss. Gợi ý: xét hệ số cao nhất và hệ số đầu tiên của $f$ mà một số nguyên tố cho trước không chia hết.
:::

::: exercise exr:pring-x4-plus-1 {level=2}
Chỉ ra rằng $x^4 + 1$ bất khả quy trong $\mathbb{Z}[x]$ và trong $\mathbb{Q}[x]$.

1. Chỉ ra rằng nó không có nghiệm hữu tỉ.
2. Dùng @prop:pring-irreducible-over-fraction-field để đưa một phân tích thành hai đa thức bậc hai trên $\mathbb{Q}$ về một phân tích có dạng $(x^2 + ax + b)(x^2 + cx + d)$ với các số nguyên $a, b, c, d$.
3. So sánh các hệ số, và chỉ ra rằng không có số nguyên nào thỏa mãn các phương trình.
:::

::: exercise exr:pring-two-x {level=2}
1. Chỉ ra rằng iđêan $(2, x)$ của $\mathbb{Z}[x]$ là tập các đa thức có hệ số tự do chẵn.
2. Chỉ ra rằng $(2, x)$ không phải iđêan chính. Gợi ý: một phần tử sinh sẽ chia hết $2$, nên nó sẽ là một hằng số.
3. Chỉ ra rằng $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$, nên $(2, x)$ là tối đại.
:::

::: exercise exr:pring-evaluation-kernel {level=2}
Tìm hạt nhân của mỗi đồng cấu, và chứng minh đáp số của bạn bằng phép chia cho một đa thức monic.

1. $\mathbb{Z}[x] \to \mathbb{Z}$, $f \mapsto f(3)$.
2. $\mathbb{Z}[x] \to \mathbb{Z}[i]$, $f \mapsto f(i)$.
3. $\mathbb{Q}[x] \to \mathbb{R}$, $f \mapsto f(\sqrt 2)$.

Ảnh nào trong ba ảnh là một trường?
:::

::: exercise exr:pring-gauss-proof {level=3}
Chứng minh @thm:pring-gauss-lemma với $R = \mathbb{Z}$ mà không dùng vành thương. Cho $f = \sum a_i x^i$ và $g = \sum b_j x^j$ nguyên bản, và cho $p$ là một số nguyên tố. Cho $i$ là chỉ số nhỏ nhất với $p \nmid a_i$, và cho $j$ là chỉ số nhỏ nhất với $p \nmid b_j$. Chỉ ra rằng $p$ không chia hết hệ số của $x^{i + j}$ trong $fg$. Chứng minh dùng tính chất nào của $p$, và chứng minh của @sec:pring-gauss-lemma dùng cùng tính chất đó ở đâu?
:::

::: exercise exr:pring-ufd-proof {level=3}
1. Viết ra chứng minh của @thm:pring-ufd với $R = \mathbb{Z}$, và chỉ ra mỗi chỗ nó dùng bổ đề Gauss.
2. Trong $F[x, y] = F[x][y]$, chỉ ra rằng $y^2 - x^3$ bất khả quy. Gợi ý: một nghiệm $r$ trong $F(x)$ sẽ thuộc $F[x]$, và khi đó $2 \deg r = 3$.
3. Phân tích $x^3 y - x y^3$ thành các phần tử bất khả quy của $\mathbb{Q}[x, y]$.
:::

::: exercise exr:pring-pid-field {level=3}
Cho $R$ là một miền nguyên.

1. Chỉ ra rằng $R[x]/(x) \cong R$.
2. Chỉ ra rằng nếu $R[x]$ là một PID, thì $(x)$ là một iđêan tối đại, nên $R$ là một trường. Dùng @prop:ufd-pid-irreducible-maximal.
3. Kết luận rằng $R[x]$ là một PID khi và chỉ khi $R$ là một trường.
4. Cho $a \in R$ khác không và không khả nghịch. Tìm một iđêan của $R[x]$ không phải iđêan chính.
:::

::: exercise exr:pring-nilpotent-units {level=3}
Cho $R$ là một vành giao hoán, và cho $f = a_0 + a_1 x + \dots + a_n x^n$ trong $R[x]$.

1. Chỉ ra rằng nếu $a$ lũy linh, thì $1 + a$ là một phần tử khả nghịch của $R$. Gợi ý: $(1 + a)(1 - a + a^2 - \cdots)$.
2. Chỉ ra rằng nếu $a_0$ khả nghịch và $a_1, \dots, a_n$ lũy linh, thì $f$ là một phần tử khả nghịch của $R[x]$.
3. Ngược lại, cho $f$ khả nghịch, với $fg = 1$. Chỉ ra rằng $a_0$ khả nghịch. Sau đó chỉ ra bằng quy nạp theo $r$ rằng $a_n^{r + 1}$ nhân với hệ số của $x^{m - r}$ trong $g$ bằng $0$, trong đó $m = \deg g$. Suy ra $a_n$ lũy linh, và kết thúc bằng quy nạp theo $n$.
4. Đối chiếu kết quả với @exr:pring-units-z4.
:::

::: exercise exr:pring-gauss-art42 {level=4 source=gauss1801}
Trong điều 42 của *Disquisitiones Arithmeticae*, Gauss chứng minh khẳng định sau. Nếu hai đa thức monic với hệ số hữu tỉ có tích với hệ số nguyên, thì cả hai đều có hệ số nguyên. Hãy đọc điều này trong một bản dịch.

1. Suy ra khẳng định của Gauss từ @thm:pring-gauss-lemma.
2. Suy ra @thm:pring-gauss-lemma với $R = \mathbb{Z}$ từ khẳng định của Gauss.
3. Chứng minh của Gauss làm việc với các lũy thừa của một số nguyên tố trong các mẫu số. So sánh nó với chứng minh của @exr:pring-gauss-proof.
:::

::: exercise exr:pring-lagrange {level=4 source=gauss1801}
Trong điều 43 của *Disquisitiones Arithmeticae*, Gauss chứng minh rằng một đồng dư bậc $m$ modulo một số nguyên tố $p$ có nhiều nhất $m$ nghiệm, và ông ghi công định lý này cho Lagrange.

1. So sánh chứng minh của ông với chứng minh của @thm:pring-roots với $R = \mathbb{F}_p$.
2. Dùng @eq:pring-fermat-product để chứng minh định lý Wilson: $(p - 1)! \equiv -1 \pmod p$.
3. Chỉ ra rằng chặn này không đúng modulo $8$ và modulo $15$, và cho biết bước nào của chứng minh bị hỏng.
:::

::: exercise exr:pring-content-compute-go {level=2 compute=true}
Dùng gói `zpoly` của @alg:pring-content và @alg:pring-rational-roots.

1. Lấy 1000 cặp đa thức ngẫu nhiên có bậc không quá $6$ với các hệ số từ $-20$ đến $20$. Với mỗi cặp, kiểm tra rằng $\operatorname{cont}(fg) = \operatorname{cont}(f) \operatorname{cont}(g)$.
2. Đếm tần suất một đa thức ngẫu nhiên bậc $4$ với các hệ số từ $-N$ đến $N$ là nguyên bản, với $N = 10$, $100$ và $1000$. So sánh các số đếm với $0.964$, giá trị gần với xác suất để năm số nguyên ngẫu nhiên không có nhân tử nguyên tố chung.
3. Tìm mọi nghiệm hữu tỉ của $\prod_{k=1}^{8} (kx - (k + 1))$, và đo thời gian của phép tìm kiếm.
:::

## Cùng trao đổi

- Trên một trường, các hằng số trong một phân tích là phần tử khả nghịch, và không ai đếm chúng. Trên $\mathbb{Z}$ chúng là một phần của phân tích. Thảo luận với một người bạn vì sao nội dung là cần thiết trong $\mathbb{Z}[x]$ nhưng không cần trong $\mathbb{Q}[x]$.
- Chứng minh bổ đề Gauss đọc một tích modulo một số nguyên tố. Giải thích cho một người bạn vì sao chỉ cần $(R/(p))[x]$ là một miền nguyên, và vì sao chứng minh thất bại modulo một số không nguyên tố.
- Các vành $\mathbb{Z}[x]$ và $F[x, y]$ có phân tích duy nhất, nhưng đẳng thức Bézout không đúng trong chúng. Hãy bàn về những chứng minh nào của F1 vẫn dùng được trong các vành này, và những chứng minh nào cần đến Bézout.
- Một dự án nhỏ: liệt kê các đa thức monic bậc $2$ và $3$ trên $\mathbb{Z}$ với các hệ số từ $-3$ đến $3$, và sắp xếp chúng theo số nghiệm hữu tỉ.
