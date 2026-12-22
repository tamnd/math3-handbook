---
title: "Không gian mẫu nhỏ"
source: content/D4-probabilistic-method/11-derandomization/05-drnd-kwise.md
source_hash: "0ab618e6"
translator: agent
reviewed_by: ""
---

Cách thứ hai để loại bỏ tính ngẫu nhiên là duyệt mọi kết quả. Một lựa chọn đều của $n$ bit có $2^n$ kết quả, quá nhiều. Nhưng nhiều chứng minh chỉ dùng một phần của tính độc lập, và một không gian mẫu bảo toàn phần này có thể nhỏ hơn nhiều.

## Tính độc lập hạn chế

::: definition def:drnd-k-wise (Tính độc lập k-bộ)
Cho $k \ge 1$ là một số nguyên. Các biến ngẫu nhiên $X_1, \dots, X_n$ trên cùng một không gian xác suất là **độc lập k-bộ** nếu mỗi họ con gồm nhiều nhất $k$ biến trong số đó là một họ các biến ngẫu nhiên độc lập, như trong @def:independent-random-variables.
:::

::: lean def:drnd-k-wise
:::

Với $k = 2$, đây là tính độc lập từng đôi, và với $k \ge n$, đây là tính độc lập của cả họ. Tính độc lập từng đôi không kéo theo tính độc lập (@prop:pairwise-not-mutual).

Một chứng minh chỉ cần tính độc lập $k$-bộ nếu mỗi trung bình mà nó dùng chỉ liên quan đến nhiều nhất $k$ biến. Ví dụ, với các phía đều độc lập từng đôi, mỗi cạnh vẫn bị cắt với xác suất $1/2$, và @eq:drnd-cut-mean-zero vẫn đúng.

Một **không gian mẫu nhỏ** là một không gian mẫu có ít điểm, thường là một số đa thức theo $n$, mang các biến ngẫu nhiên có tính độc lập cần thiết. Nó biến một chứng minh thành một thuật toán: liệt kê mọi điểm và giữ lại điểm tốt nhất. Một máy tính song song có thể kiểm tra mọi điểm cùng lúc. N. Alon, L. Babai và A. Itai, và M. Luby, đã dùng điều này cho các thuật toán song song nhanh tìm một tập độc lập tối đại [@alonbabaiitai1986; @luby1986].

## Các bit độc lập từng đôi

Cho $B_1, \dots, B_b$ là các bit đều độc lập. Với một tập khác rỗng $S \subseteq [b]$, đặt
$$ Y_S = \sum_{i \in S} B_i \bmod 2 , $$ {#eq:drnd-parity}
là tính chẵn lẻ của các bit trong $S$. @fig:drnd-pairwise liệt kê các bit này với $b = 3$.

::: proposition prop:drnd-pairwise-bits (Các bit độc lập từng đôi) {lean="none: a finite but long computation of the joint laws"}
Cho $b \ge 1$. Các $2^b - 1$ bit $Y_S$, với các tập khác rỗng $S \subseteq [b]$, độc lập từng đôi, và mỗi bit có phân phối đều trên $\{0, 1\}$. Không gian mẫu của chúng có $2^b$ điểm. Với $b \ge 2$, chúng không độc lập 3-bộ.
:::

::: proof
Cho $S \ne \emptyset$ và $i \in S$. Khi biết các bit khác $B_i$, $Y_S$ bằng $B_i$ cộng một số cố định theo môđun 2, nên $Y_S$ có phân phối đều. Cho $T \ne S$ khác rỗng; theo tính đối xứng, giả sử $i \in S \setminus T$. Khi biết các bit khác $B_i$, $Y_T$ cố định và $Y_S$ có phân phối đều, nên với mọi $u, v \in \{0, 1\}$,
$$ \mathbb{P}(Y_S = u, Y_T = v) = \frac12 \mathbb{P}(Y_T = v) = \frac14 = \mathbb{P}(Y_S = u) \, \mathbb{P}(Y_T = v) . $$
Không gian này là không gian của $B_1, \dots, B_b$, với $2^b$ điểm. Với $b \ge 2$, $Y_{\{1\}} = Y_{\{2\}} = 0$ buộc $Y_{\{1, 2\}} = 0$, nên ba bit này đều bằng 0 với xác suất $1/4$, chứ không phải $1/8$.
:::

::: figure fig:drnd-pairwise {fig=d4-drnd-pairwise width=1}
Không gian mẫu của @prop:drnd-pairwise-bits với $b = 3$. Tám hàng là các giá trị của $(B_1, B_2, B_3)$, và bảy cột là các bit $Y_S$ với các tập khác rỗng $S \subseteq \{1, 2, 3\}$; các ô sẫm màu bằng 1. Mỗi cột có bốn số 1. Mỗi hai cột cho mỗi cặp 00, 01, 10, 11 ở đúng 2 hàng. Cột của $\{1, 2\}$ là tổng theo môđun 2 của các cột của $\{1\}$ và $\{2\}$.
:::

Cho đỉnh $v$ phía $Y_S$, trong đó $S$ là tập các vị trí của các bit 1 của $v$ trong hệ cơ số 2. Với $b$ là số nguyên nhỏ nhất có $2^b > n$, các đỉnh $1, \dots, n$ nhận các tập khác rỗng phân biệt, và không gian có $2^b \le 2n$ điểm. Hàm `EnumerationCut` kiểm tra tất cả các điểm đó và tìm một lát cắt với ít nhất $m/2$ cạnh trong thời gian $O(n(n \log n + m))$, vì tính chẵn lẻ của một tập $S$ cần tới $\log_2 n + 1$ bước. Cách này chậm hơn @alg:drnd-max-cut, nhưng các phép kiểm tra độc lập với nhau. @ex:indep-max-cut cho thấy một phép tìm kiếm như vậy trên đồ thị Petersen.

## Đa thức trên một trường

Với $k$ lớn hơn, các đa thức cho một không gian mẫu. Cho $p$ là một số nguyên tố. Các số dư theo môđun $p$ tạo thành một trường $\mathbb{F}_p$ (@def:field). Cố định $k$ với $1 \le k \le p$. Chọn các hệ số $a_0, \dots, a_{k-1}$ độc lập và đều trong $\mathbb{F}_p$, và đặt
$$ f(x) = a_0 + a_1 x + \dots + a_{k-1} x^{k-1} , \qquad X_c = f(c) \quad \text{với } c \in \mathbb{F}_p . $$ {#eq:drnd-poly-space}
Không gian mẫu là tập $p^k$ vectơ hệ số, với phân phối đều.

::: theorem thm:drnd-polynomial-space (Không gian mẫu đa thức) {lean="none: needs interpolation over `𝔽_p` turned into independence; the proof is long"}
Cho $p$ là một số nguyên tố và $1 \le k \le p$. Khi đó $p$ biến ngẫu nhiên $X_0, \dots, X_{p-1}$ của @eq:drnd-poly-space độc lập $k$-bộ, và mỗi biến có phân phối đều trên $\mathbb{F}_p$. Không gian mẫu của chúng có $p^k$ điểm.
:::

::: proof
Trước hết, một đa thức khác không $g$ bậc $d$ trên $\mathbb{F}_p$ có nhiều nhất $d$ nghiệm, theo quy nạp theo $d$. Một nghiệm $c$ cho $g(x) = (x - c) h(x)$ bằng phép chia, với $h$ có bậc $d - 1$. Mỗi nghiệm khác là một nghiệm của $h$, vì một trường không có ước của không.

Cho $c_1, \dots, c_k$ là các phần tử phân biệt của $\mathbb{F}_p$, và xét ánh xạ đưa các hệ số $(a_0, \dots, a_{k-1})$ tới các giá trị $(f(c_1), \dots, f(c_k))$. Nếu hai vectơ hệ số cho cùng các giá trị, hiệu của chúng là một đa thức bậc nhỏ hơn $k$ có $k$ nghiệm $c_1, \dots, c_k$. Vậy hiệu bằng 0, và ánh xạ là đơn ánh. Nó ánh xạ một tập $p^k$ phần tử vào một tập $p^k$ phần tử, nên nó là một song ánh. Do đó mỗi vectơ giá trị $(v_1, \dots, v_k)$ đến từ đúng một vectơ hệ số, và
$$ \mathbb{P}(X_{c_1} = v_1, \dots, X_{c_k} = v_k) = p^{-k} . $$
Bây giờ cho $I$ là một tập $l \le k$ phần tử của $\mathbb{F}_p$. Vì $k \le p$, ta có thể thêm $k - l$ phần tử vào $I$. Lấy tổng công thức trên theo các giá trị của các biến được thêm vào, ta thấy các biến trong $I$ nhận mỗi vectơ giá trị với xác suất $p^{-l}$. Với $l = 1$, mỗi $X_c$ có phân phối đều, và do đó xác suất đồng thời là tích của $l$ xác suất $1/p$.
:::

::: algorithm alg:drnd-kwise-space (Không gian mẫu đa thức)
1. với mỗi hàng $r = 0, \dots, p^k - 1$, lấy các chữ số cơ số $p$ của $r$ làm các hệ số $a_0, \dots, a_{k-1}$
2. tính $f(c)$ với $c = 0, \dots, p - 1$ bằng quy tắc Horner, theo môđun $p$
3. lưu $p$ giá trị làm hàng $r$
:::

Hàm `PolySpace` dựng không gian này; bước chính của nó là:

```go file=examples/D4/derandom/derandom.go region=kwise-space
space := make([][]int, rows)
for r := range space {
    coef := make([]int, k)
    for j, q := 0, r; j < k; j++ {
        coef[j] = q % p
        q /= p
    }
    space[r] = make([]int, p)
    for x := 0; x < p; x++ {
        value := 0
        for j := k - 1; j >= 0; j-- {
            value = (value*x + coef[j]) % p
        }
        space[r][x] = value
    }
}
```

Phép kiểm thử kiểm tra rằng với $p = 7$ và $k = 3$, mỗi bộ ba biến nhận mỗi bộ ba giá trị ở đúng một hàng. Với $n$ biến, lấy một số nguyên tố $p \ge n$ và dùng $X_0, \dots, X_{n-1}$. A. Joffe đưa ra cách dựng này năm 1974 [@joffe1974]. @fig:drnd-polynomials cho thấy không gian với $p = 5$ và $k = 2$.

::: figure fig:drnd-polynomials {fig=d4-drnd-polynomials width=1}
Không gian của @thm:drnd-polynomial-space với $p = 5$ và $k = 2$: 25 đường thẳng $f(x) = a_0 + a_1 x$ trên $\mathbb{F}_5$. (a) 5 đường thẳng có $f(1) = 2$, vẽ bằng các giá trị của chúng tại $x = 0, \dots, 4$; tại mỗi điểm khác, chúng nhận mỗi giá trị một lần. (b) Số đường thẳng có $(f(1), f(3)) = (u, v)$, với mỗi $u, v \in \mathbb{F}_5$: mỗi ô trong 25 ô đều chứa 1.
:::

## Một phép tìm kiếm độc lập từng đôi

Chương 2 tìm một tập độc lập có ít nhất $n/(2d)$ đỉnh trong một đồ thị có bậc trung bình $d \ge 1$ (@thm:altr-independent). Chứng minh của nó chọn một tập đỉnh ngẫu nhiên và xóa một đầu mút của mỗi cạnh nằm trong tập đó. Chỉ các cặp đỉnh là quan trọng, nên tính độc lập từng đôi là đủ.

::: proposition prop:drnd-independent-set (Tập độc lập nhờ tính độc lập từng đôi) {lean="none: rests on thm:drnd-polynomial-space and a search algorithm"}
Cho $G$ là một đồ thị với $n \ge 1$ đỉnh, $m$ cạnh và bậc trung bình $d = 2m/n \ge 1$. Cho $p \ge n$ là một số nguyên tố. Một phép tìm kiếm trên $p^2$ điểm tìm được một tập độc lập của $G$ với hơn $n/(2d) - 1/8$ đỉnh, trong thời gian $O(p^2 (n + m))$.
:::

::: proof
Đặt tên các đỉnh là $0, \dots, n-1$; chúng là các phần tử phân biệt của $\mathbb{F}_p$. Chọn $a, b$ đều trong $\mathbb{F}_p$, và đặt $X_v = a + b v \bmod p$. Theo @thm:drnd-polynomial-space với $k = 2$, các $X_v$ độc lập từng đôi và có phân phối đều. Gọi $r$ là một số nguyên gần $p/d$ nhất, nên $0 \le r \le p$, và đặt $S = \{ v \colon X_v < r \}$. Mỗi đỉnh thuộc $S$ với xác suất $q = r/p$, và mỗi hai đỉnh cùng thuộc $S$ với xác suất $q^2$. Gọi $e(S)$ là số cạnh có cả hai đầu mút trong $S$. Khi đó
$$ \mathbb{E}\big[ \lvert S \rvert - e(S) \big] = nq - mq^2 = \frac{n}{2d} - \frac{nd}{2} \left( q - \frac1d \right)^2 . $$
Ở đây $\lvert q - 1/d \rvert = \lvert r - p/d \rvert / p \le 1/(2p)$, và $nd = 2m \le n(n-1) < p^2$. Vậy trung bình lớn hơn $n/(2d) - 1/8$, và có một điểm $(a, b)$ cho $\lvert S \rvert - e(S) > n/(2d) - 1/8$. Xóa một đầu mút của mỗi cạnh nằm trong $S$. Phần còn lại là một tập độc lập có ít nhất $\lvert S \rvert - e(S)$ đỉnh. Phép tìm kiếm kiểm tra $p^2$ điểm, mỗi điểm trong thời gian $O(n + m)$.
:::

Theo định đề Bertrand, có một số nguyên tố $p$ với $n \le p \le 2n$, nên thời gian là $O(n^2 (n + m))$.

::: check chk:drnd-kwise
1. Viết 4 hàng của không gian mẫu của @prop:drnd-pairwise-bits với $b = 2$.
2. Với $p = 3$ và $k = 2$, không gian của @thm:drnd-polynomial-space có bao nhiêu điểm, và có bao nhiêu điểm trong số đó có $X_0 = 1$ và $X_2 = 0$?
3. Tại sao chứng minh của @thm:drnd-polynomial-space cần $k \le p$?
:::
