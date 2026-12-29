---
title: Độc lập từng đôi không phải là độc lập toàn phần
source: content/P3-probability-theory/03-independence-zero-one/03-indep-pairwise.md
source_hash: "2aadc89d"
translator: agent
reviewed_by: ""
---

Định nghĩa các σ-đại số độc lập đòi hỏi quy tắc tích cho mỗi họ con hữu hạn, chứ không chỉ cho các cặp. P1 đã dùng hai đồng xu để chứng tỏ rằng điều kiện cho các cặp yếu hơn (@prop:pairwise-not-mutual). Mục này biến ví dụ đó thành một công cụ. Từ $k$ bit cân đối, nó dựng $2^k - 1$ bit độc lập từng đôi, và tính độc lập từng đôi đủ cho một số phép tính.

::: example ex:indep-xor (XOR của hai bit)
Cho $B_1$ và $B_2$ là các bit cân đối độc lập, và cho $B_3 = B_1 \oplus B_2$ là tổng của chúng theo môđun $2$, tức XOR. Bốn kết cục $(B_1, B_2) = (0, 0), (0, 1), (1, 0), (1, 1)$ mỗi kết cục có xác suất $\frac14$, và trên chúng $B_3$ nhận các giá trị $0, 1, 1, 0$.

Lấy các biến cố $E_1 = \{B_1 = 1\}$, $E_2 = \{B_2 = 1\}$ và $E_3 = \{B_3 = 1\}$. Mỗi biến cố gồm hai trong bốn kết cục, nên xác suất của nó là $\frac12$. Hai biến cố bất kỳ trong số đó có chung đúng một kết cục, nên xác suất của mỗi giao của hai biến cố là $\frac14 = \frac12 \cdot \frac12$. Nhưng $E_1 \cap E_2 \cap E_3$ là rỗng, vì $B_1 = B_2 = 1$ cho $B_3 = 0$. Vậy $\mathbb{P}(E_1 \cap E_2 \cap E_3) = 0 \ne \frac18$. Biến cố “hai đồng xu ra cùng một mặt” của P1 là phần bù $E_3^c$.
:::

@fig:indep-xor vẽ ba biến cố trên bốn kết cục.

::: figure fig:indep-xor {fig=p3-indep-xor width=1.0 panels=3}
Bốn kết cục của hai bit cân đối. (a) Biến cố $E_1 = \{B_1 = 1\}$. (b) Biến cố $E_2 = \{B_2 = 1\}$. (c) Biến cố $E_3 = \{B_1 \oplus B_2 = 1\}$. Hai biến cố bất kỳ có chung đúng một kết cục, và cả ba không có kết cục chung nào.
:::

Vậy $B_1$, $B_2$ và $B_3$ độc lập từng đôi, và mỗi bit là một hàm của hai bit còn lại. Cách dựng này cũng làm được với nhiều bit hơn.

::: definition def:indep-pairwise-family (Họ độc lập từng đôi của $k$ bit)
Cho $B_1, \ldots, B_k$ là các bit cân đối độc lập. Với mỗi tập khác rỗng $S \subseteq \{1, \ldots, k\}$, đặt
$$ Y_S = \sum_{i \in S} B_i \bmod 2 . $$
$2^k - 1$ bit $Y_S$ là họ độc lập từng đôi của $k$ bit. Với $k = 2$, đó là $B_1$, $B_2$ và $B_1 \oplus B_2$.
:::

::: lean def:indep-pairwise-family
:::

::: proposition prop:indep-xor (Họ này độc lập từng đôi)
1. Mỗi $Y_S$ là một bit cân đối.
2. Với các tập khác rỗng phân biệt $S$ và $T$, các bit $Y_S$ và $Y_T$ độc lập.
3. Với $k \ge 2$, họ này không độc lập toàn phần: với các tập khác rỗng phân biệt $S$ và $T$ và $U = S \mathbin{\triangle} T$, ta có $Y_U = Y_S \oplus Y_T$, và $\mathbb{P}(Y_S = Y_T = Y_U = 1) = 0$.
:::

::: proof
Viết hạt giống là $x = (B_1, \ldots, B_k)$, một điểm có phân phối đều trên $\{0, 1\}^k$. Mỗi hạt giống trong $2^k$ hạt giống có xác suất $2^{-k}$, nên mỗi khẳng định là một phép đếm hạt giống.

Với phần 1, lấy $i \in S$. Ánh xạ đổi bit $B_i$ là một song ánh của $\{0, 1\}^k$, và nó làm đổi $Y_S$. Vậy đúng một nửa số hạt giống có $Y_S = 1$.

Với phần 2, hai tập khác nhau, nên một trong hai tập có một phần tử mà tập kia không có. Giả sử $i \in S \setminus T$; trường hợp còn lại tương tự. Với mỗi giá trị $b$ của $Y_T$, tập các hạt giống có $Y_T = b$ đóng với phép đổi $B_i$, vì $i \notin T$. Trên các hạt giống này, phép đổi $B_i$ làm đổi $Y_S$, nên một nửa trong số chúng có $Y_S = 1$. Theo phần 1, có $2^{k-1}$ hạt giống với $Y_T = b$, nên mỗi giá trị trong bốn giá trị của $(Y_S, Y_T)$ có $2^{k-2}$ hạt giống. Đó là xác suất $\frac14 = \frac12 \cdot \frac12$.

Với phần 3, mỗi $B_i$ với $i \in S \cap T$ xuất hiện hai lần trong $Y_S + Y_T$, nên $Y_S \oplus Y_T = Y_U$. Nếu $Y_S = Y_T = 1$ thì $Y_U = 0$. Tập $U$ khác rỗng, vì $S \ne T$.
:::

::: lean prop:indep-xor
:::

Chương trình kiểm tra phần 2, và do đó cả phần 1, bằng cách đếm các hạt giống, với $k = 2, \ldots, 6$. Nó kiểm tra phần 3 cho một bộ ba mặt nạ với $k = 3$. Với $k$ bit, nó dùng mặt nạ của $S$, một số từ $1$ đến $2^k - 1$, và tính chẵn lẻ của các bit của $x$ trong $S$.

::: algorithm alg:indep-pairwise-bits (Các bit độc lập từng đôi) {lean="none: được các phép thử Go kiểm tra"}
Đầu vào: một hạt giống $x \in \{0, 1\}^k$, được mã hóa thành một số từ $0$ đến $2^k - 1$, và một mặt nạ $s$ từ $1$ đến $2^k - 1$.

1. Tính các bit của $x$ ở các vị trí của $s$: phép AND theo bit của $x$ và $s$.
2. Đếm các bit bằng $1$ trong kết quả đó.
3. Trả về số đếm này theo môđun $2$, tức bit $Y_S(x)$.

Để kiểm tra tính độc lập từng đôi cho hai mặt nạ $s \ne t$, ta đếm trên cả $2^k$ hạt giống bốn giá trị của $(Y_S, Y_T)$. Mỗi số đếm phải bằng $2^{k-2}$.
:::

```go file=examples/P3/zeroone/zeroone.go region=pairwise
return bits.OnesCount(s&x) & 1 // the parity of the bits of x in S
```

## Phương sai vẫn cộng được

Phương sai của một tổng chỉ cần các cặp biến.

::: proposition prop:indep-variance-pairwise (Phương sai cộng được khi độc lập từng đôi)
Cho $X_1, \ldots, X_n$ độc lập từng đôi với phương sai hữu hạn. Khi đó
$$ \operatorname{Var}(X_1 + \cdots + X_n) = \operatorname{Var}(X_1) + \cdots + \operatorname{Var}(X_n) . $$
:::

::: proof
Theo @thm:variance-of-sum, phương sai của tổng là $\sum_i \operatorname{Var}(X_i) + 2 \sum_{i < j} \operatorname{Cov}(X_i, X_j)$. Với $i \ne j$, các biến $X_i$ và $X_j$ độc lập, nên $\mathbb{E}[X_i X_j] = \mathbb{E}[X_i] \, \mathbb{E}[X_j]$ theo @prop:indep-mean-product, và mỗi hiệp phương sai bằng $0$.
:::

::: lean prop:indep-variance-pairwise
:::

Vậy bất đẳng thức Chebyshev, và cùng với nó luật yếu của P1 (@thm:weak-law), đúng cho các biến độc lập từng đôi. Năm 1981, Etemadi chứng minh rằng ngay cả luật mạnh cũng đúng cho các biến độc lập từng đôi có cùng một phân phối và kỳ vọng hữu hạn, và N6 trình bày chứng minh của ông (@thm:fub-strong-law).

::: example ex:indep-sum-pairwise (Một tổng độc lập từng đôi với một phân phối lạ)
Lấy $k = 3$ và tổng $Z = \sum_S Y_S$ của $7$ bit. Theo @prop:indep-variance-pairwise, $\mathbb{E}[Z] = \frac72$ và $\operatorname{Var}(Z) = 7 \cdot \frac14 = \frac74$. Với $7$ bit cân đối độc lập toàn phần, tổng có phân phối nhị thức, với cùng kỳ vọng và phương sai và các giá trị từ $0$ đến $7$.

Phân phối của $Z$ khác xa phân phối nhị thức. Với hạt giống $x = 0$, mọi bit đều bằng $0$. Với một hạt giống $x \ne 0$, đúng một nửa trong $8$ tập con $S$ của $\{1, 2, 3\}$ có một số lẻ vị trí mà tại đó $x$ bằng $1$, và tập rỗng không nằm trong số đó. Vậy $Z = 4$. Phân phối của $Z$ là $\mathbb{P}(Z = 0) = \frac18$ và $\mathbb{P}(Z = 4) = \frac78$. Phương sai của nó là $16 \cdot \frac78 - \frac{49}{4} = \frac74$, như mệnh đề đã nói. Chương trình tìm được phân phối $\mathbb{P}(Z = 0) = 2^{-k}$ và $\mathbb{P}(Z = 2^{k-1}) = 1 - 2^{-k}$ với $k = 2, \ldots, 5$. Tính độc lập từng đôi giữ được kỳ vọng và phương sai, nhưng làm mất hình dạng của phân phối.
:::

## Ít bit ngẫu nhiên hơn

Một thuật toán ngẫu nhiên hóa chỉ dùng các cặp bit ngẫu nhiên của nó có thể chạy với họ độc lập từng đôi. Khi đó nó chỉ cần $k$ bit ngẫu nhiên thật cho $2^k - 1$ bit, và có thể thử lần lượt từng hạt giống trong $2^k$ hạt giống. Hạt giống tốt nhất ít nhất cũng tốt bằng giá trị trung bình. Phương pháp này loại bỏ yếu tố may rủi khỏi thuật toán, và được gọi là khử ngẫu nhiên.

::: example ex:indep-max-cut (Một lát cắt lớn của đồ thị Petersen)
Một lát cắt của một đồ thị là một cách tô các đỉnh của nó bằng hai màu, và kích thước của nó là số cạnh có hai đầu mút khác màu. Tô mỗi đỉnh bằng một bit cân đối. Một cạnh bị cắt khi hai bit của nó khác nhau, điều này có xác suất $\frac12$ nếu hai bit độc lập. Vậy kích thước trung bình của lát cắt bằng một nửa số cạnh, và điều này chỉ cần tính độc lập từng đôi.

Đồ thị Petersen có $10$ đỉnh và $15$ cạnh. Với $k = 4$ có $15$ bit $Y_S$, và đỉnh $v$ nhận bit $Y_S$ với mặt nạ $s = v + 1$. Trên $16$ hạt giống, kích thước của các lát cắt là
$$ 0, 11, 9, 8, 10, 7, 7, 8, 7, 8, 6, 7, 5, 8, 8, 11 , $$
với giá trị trung bình $\frac{120}{16} = 7.5 = \frac{15}{2}$. Vậy có một hạt giống cho lát cắt kích thước ít nhất $8$. Các hạt giống tốt nhất cho $11$, và một phép tìm kiếm trên cả $2^{10}$ cách tô màu cho thấy lát cắt lớn nhất có kích thước $12$. Một cách tô màu ngẫu nhiên với $10$ bit độc lập cần $10$ bit ngẫu nhiên; họ độc lập từng đôi cần $4$, và việc tìm kiếm trên các hạt giống không cần bit nào.
:::

```go file=examples/P3/zeroone/zeroone.go region=cut
cuts := make([]int, 1<<k)
for x := uint(0); x < 1<<k; x++ {
    for _, e := range edges {
        a := PairwiseBit(uint(e[0]+1), x)
        b := PairwiseBit(uint(e[1]+1), x)
        cuts[x] += a ^ b // the edge is cut when the colours differ
    }
}
return cuts
```

::: check chk:indep-pairwise
1. Với $k = 3$, hãy liệt kê bảy bit $Y_S$ cho hạt giống $x = (1, 0, 1)$, và kiểm tra rằng bốn bit trong số đó bằng $1$.
2. Cho $X_1, \ldots, X_n$ độc lập từng đôi với kỳ vọng $\mu$ và phương sai $\sigma^2$. Hãy chặn $\mathbb{P}(|\bar X_n - \mu| \ge \varepsilon)$.
3. Trong @ex:indep-max-cut, vì sao mặt nạ của các đỉnh khác nhau phải khác nhau?
:::
