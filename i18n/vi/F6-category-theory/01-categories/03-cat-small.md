---
title: Những phạm trù nhỏ mà bạn viết ra được
source: content/F6-category-theory/01-categories/03-cat-small.md
source_hash: "c85ee9e3"
translator: agent
reviewed_by: ""
---

Các phạm trù của @sec:cat-definition có một cấu xạ cho mỗi ánh xạ thuộc một loại nào đó, nên các vật của chúng là các tập có cấu trúc. Mục này đảo ngược cách nhìn. Một nhóm, một tập sắp thứ tự bộ phận hay một trường, mỗi thứ riêng lẻ cho một phạm trù, và trong các phạm trù này các vật không nhất thiết có phần tử, các cấu xạ không nhất thiết là ánh xạ. Chúng đủ nhỏ để viết ra đầy đủ, và chúng là các trường hợp thử của cả cuốn sách.

## Vị nhóm và nhóm

Một vị nhóm là một nhóm không có nghịch đảo. Ta cố định định nghĩa ở đây.

::: definition def:cat-monoid (Vị nhóm)
Một **vị nhóm** là một tập $M$ với một phép nhân có tính kết hợp $M \times M \to M$ và một phần tử $1 \in M$ sao cho $1 m = m = m 1$ với mọi $m \in M$. Một đồng cấu vị nhóm $\varphi \colon M \to N$ thỏa mãn $\varphi(mn) = \varphi(m) \varphi(n)$ và $\varphi(1) = 1$.
:::

::: lean def:cat-monoid
:::

Các ví dụ về vị nhóm là $(\mathbb{N}, +, 0)$ và $(\mathbb{Z}, \cdot, 1)$. Các ví dụ khác là các từ trên một bảng chữ cái với phép ghép nối và từ rỗng làm $1$, các ánh xạ $X \to X$ của một tập với phép hợp thành, và các ma trận $n \times n$ trên một trường với phép nhân ma trận. Mọi nhóm đều là một vị nhóm.

Một vị nhóm là một phạm trù có một vật. Hãy so sánh hai định nghĩa. Một phạm trù có một vật $*$ có đúng một tập hom $\mathcal{C}(*, *)$, hai cấu xạ bất kỳ của nó hợp thành được, phép hợp thành có tính kết hợp, và $1_*$ là một phần tử đơn vị. Đó là một vị nhóm. Ngược lại, một vị nhóm cho một phạm trù theo cách này.

::: example ex:cat-monoid-category (Phạm trù của một vị nhóm)
Cho $M$ là một vị nhóm. Phạm trù $\mathsf{B}M$ có một vật $*$, tập hom $\mathsf{B}M(*, *) = M$, cấu xạ hợp thành $g \circ f = gf$ và cấu xạ đồng nhất $1_* = 1$. Các tiên đề của một phạm trù chính là các tiên đề của một vị nhóm. Chẳng hạn:

1. $\mathsf{B}(\mathbb{N}, +)$ có một cấu xạ $n$ cho mỗi $n \in \mathbb{N}$, và $m \circ n = m + n$.
2. $\mathsf{B}(\mathbb{Z}/3)$ có ba cấu xạ, và nó được vẽ trong @fig:cat-monoid.
3. Với một tập $X$, các ánh xạ $X \to X$ tạo thành vị nhóm $\mathsf{Set}(X, X)$. Phạm trù $\mathsf{B}\,\mathsf{Set}(X, X)$ của vị nhóm này giữ lại vật $X$ của $\mathsf{Set}$ cùng các cấu xạ từ nó đến chính nó, và quên mọi thứ khác.
:::

::: figure fig:cat-monoid {fig=f6-cat-monoid width=0.8}
Nhóm $\mathbb{Z}/3$ như một phạm trù có một vật. Trái: vật $*$ và một vòng cho mỗi phần tử; vòng $0$ là cấu xạ đồng nhất. Phải: bảng hợp thành, trong đó ô ở hàng $g$ và cột $f$ là $g \circ f = g + f$. Chương trình kiểm tra tính kết hợp và các luật đơn vị trên bảng, và kiểm tra rằng mỗi vòng có một nghịch đảo.
:::

Trong $\mathsf{B}M$, vật không mang thông tin gì, và các mũi tên là các phần tử. Một đồng cấu vị nhóm $M \to N$ là một ánh xạ giữa các phạm trù của chúng, bảo toàn phép hợp thành và các cấu xạ đồng nhất. Chương 2 gọi một ánh xạ như vậy là một hàm tử.

Gói `fincat` dựng $\mathsf{B}M$ từ bảng của một vị nhóm có các phần tử $0, \dots, n - 1$. Phần việc chính nằm ở @alg:cat-check: bảng là một phạm trù khi và chỉ khi nó là một vị nhóm.

::: algorithm alg:cat-monoid (Phạm trù của một vị nhóm hữu hạn)
1. tạo một vật, và với mỗi phần tử $a$ của $M$, tạo một cấu xạ $a$ từ vật đó đến chính nó
2. lấy cấu xạ đồng nhất là phần tử đơn vị $e$ của $M$
3. lấy $g \circ f$ là tích $g f$, theo bảng
4. kiểm tra các tiên đề bằng @alg:cat-check, thuật toán này kiểm tra rằng bảng là một vị nhóm
:::

::: lean alg:cat-monoid
:::

```go file=examples/F6/fincat/fincat.go region=monoid
n := len(table)
c := &Cat{Objects: 1, Id: []int{e}, Src: make([]int, n), Tgt: make([]int, n), Comp: make([][]int, n)}
for g := 0; g < n; g++ {
    c.Comp[g] = append([]int{}, table[g]...)
}
```

Nhờ phép kiểm tra này, gói cũng đếm được các vị nhóm. Hàm `Monoids` thử mọi bảng trên $\{0, \dots, n - 1\}$ với $0$ là phần tử đơn vị, giữ lại các bảng có tính kết hợp, và giữ một bảng cho mỗi lớp sai khác một phép đặt lại tên các phần tử còn lại. Hàm tìm được $1$, $2$ và $7$ vị nhóm cấp $1$, $2$ và $3$. Hai vị nhóm cấp $2$ là nhóm $\mathbb{Z}/2$ và vị nhóm $\{1, 0\}$ với phép nhân.

## Tiền thứ tự

Loại phạm trù nhỏ thứ hai có nhiều nhất một mũi tên giữa hai vật.

::: definition def:cat-preorder (Tiền thứ tự)
Một **tiền thứ tự** trên một tập $P$ là một quan hệ $\le$ có tính phản xạ và bắc cầu. Một thứ tự bộ phận là một tiền thứ tự có thêm tính phản đối xứng (F1).
:::

::: lean def:cat-preorder
:::

Quan hệ chia hết trên $\mathbb{Z}$ là một tiền thứ tự nhưng không phải một thứ tự bộ phận, vì $2$ là ước của $-2$ và $-2$ là ước của $2$. Quan hệ $|x| \le |y|$ trên $\mathbb{C}$ là một ví dụ khác.

::: example ex:cat-preorder-category (Phạm trù của một tiền thứ tự)
Cho $(P, \le)$ là một tiền thứ tự. Phạm trù của nó có các phần tử của $P$ làm vật, và có một cấu xạ $x \to y$ khi và chỉ khi $x \le y$. Hợp thành của $x \le y$ và $y \le z$ là $x \le z$, tồn tại nhờ tính bắc cầu. Cấu xạ đồng nhất của $x$ là $x \le x$, tồn tại nhờ tính phản xạ. Các tiên đề đúng, vì giữa hai vật có nhiều nhất một cấu xạ, nên hai cấu xạ bất kỳ có cùng các đầu mút thì bằng nhau.
:::

Câu cuối của ví dụ đáng được đặt tên. Một phạm trù là *mỏng* khi giữa hai vật bất kỳ nó có nhiều nhất một cấu xạ.

::: proposition prop:cat-thin (Phạm trù mỏng là tiền thứ tự)
Cho $\mathcal{C}$ là một phạm trù mỏng có các vật tạo thành một tập $P$. Viết $X \le Y$ khi $\mathcal{C}(X, Y)$ khác rỗng. Khi đó $\le$ là một tiền thứ tự trên $P$, và $\mathcal{C}$ là phạm trù của tiền thứ tự này.
:::

::: proof
Cấu xạ đồng nhất $1_X$ cho $X \le X$. Nếu $X \le Y$ và $Y \le Z$ thì một cấu xạ $X \to Y$ và một cấu xạ $Y \to Z$ hợp thành một cấu xạ $X \to Z$, nên $X \le Z$. Vì $\mathcal{C}$ mỏng, nó có một cấu xạ $X \to Y$ cho mỗi cặp có $X \le Y$ và không có cấu xạ nào cho các cặp khác. Đó là phạm trù của tiền thứ tự.
:::

::: lean prop:cat-thin
:::

Trong một phạm trù mỏng, mọi biểu đồ đều giao hoán, vì hai đường đi có cùng các đầu mút cho các cấu xạ hợp thành có cùng các đầu mút. Vì vậy các biểu đồ trong một tập sắp thứ tự bộ phận chỉ cho biết những mũi tên nào tồn tại. Đó là lý do chỉ sự tồn tại mới có ý nghĩa trong phần (d) của @fig:cat-opening.

::: example ex:cat-divisors (Các ước của 12)
Các ước $1, 2, 3, 4, 6, 12$ của $12$, sắp thứ tự theo quan hệ chia hết, tạo thành một phạm trù có $6$ vật. Có một cấu xạ $d \to e$ cho mỗi cặp mà $d$ là ước của $e$. Ta đếm chúng theo đích: số cấu xạ đi vào $e$ bằng số ước của nó, nên có $1 + 2 + 2 + 3 + 4 + 6 = 18$ cấu xạ. Trong số đó, $6$ là cấu xạ đồng nhất, $7$ là các cạnh của biểu đồ Hasse, và $5$ là hợp thành của hai cạnh trở lên (@fig:cat-divisors).
:::

::: figure fig:cat-divisors {fig=f6-cat-divisors width=0.5}
Các ước của $12$ với quan hệ chia hết như một phạm trù. Các mũi tên nét liền là $7$ cạnh của biểu đồ Hasse, và các mũi tên nét đứt mờ là $5$ cấu xạ hợp thành vượt qua một tầng. Hình không vẽ $6$ cấu xạ đồng nhất. Chương trình tìm các mũi tên từ quan hệ chia hết và kiểm tra các số đếm $6$, $18$, $7$ và $5$.
:::

Hai tiền thứ tự nữa từ các cuốn sách trước cũng là phạm trù theo cùng cách đó.

1. Các tập mở của một không gian tôpô $X$, sắp thứ tự theo quan hệ bao hàm, tạo thành một phạm trù $\mathcal{O}(X)$. Có một cấu xạ $U \to V$ khi và chỉ khi $U \subseteq V$.
2. Các nhóm con của $S_3$, sắp thứ tự theo quan hệ bao hàm, tạo thành một phạm trù có $6$ vật: nhóm tầm thường, ba nhóm con cấp $2$, nhóm $A_3$ và $S_3$. Phạm trù này có $6 + 6 + 2 + 1 = 15$ cấu xạ, đếm theo nguồn.

Gói dựng phạm trù của một tiền thứ tự hữu hạn từ quan hệ, và báo lỗi khi quan hệ không phản xạ hoặc không bắc cầu.

::: algorithm alg:cat-poset (Phạm trù của một tiền thứ tự hữu hạn)
1. với mỗi cặp $(x, y)$ có $x \le y$, tạo một cấu xạ từ $x$ đến $y$
2. với mỗi $x$, lấy cấu xạ đồng nhất là cấu xạ của $x \le x$, hoặc báo rằng $\le$ không phản xạ
3. với mỗi cặp cấu xạ $x \le y$ và $y \le z$
4. | lấy cấu xạ hợp thành là cấu xạ của $x \le z$, hoặc báo rằng $\le$ không bắc cầu
:::

::: lean alg:cat-poset
:::

```go file=examples/F6/fincat/fincat.go region=poset
c := &Cat{Objects: n, Id: make([]int, n)}
index := map[[2]int]int{}
for x := 0; x < n; x++ {
    for y := 0; y < n; y++ {
        if leq(x, y) {
            index[[2]int{x, y}] = len(c.Src)
            c.Src = append(c.Src, x)
            c.Tgt = append(c.Tgt, y)
            c.Names = append(c.Names, fmt.Sprintf("%d≤%d", x, y))
        }
    }
}
for x := 0; x < n; x++ {
    i, ok := index[[2]int{x, x}]
    if !ok {
        return nil, fmt.Errorf("fincat: the relation is not reflexive at %d", x)
    }
    c.Id[x] = i
}
m := len(c.Src)
c.Comp = make([][]int, m)
for g := 0; g < m; g++ {
    c.Comp[g] = make([]int, m)
    for f := 0; f < m; f++ {
        c.Comp[g][f] = None
        if c.Tgt[f] == c.Src[g] {
            h, ok := index[[2]int{c.Src[f], c.Tgt[g]}]
            if !ok {
                return nil, fmt.Errorf("fincat: the relation is not transitive at %d, %d, %d", c.Src[f], c.Tgt[f], c.Tgt[g])
            }
            c.Comp[g][f] = h
        }
    }
}
```

Phép thử `TestDivisorsOf12` chạy thuật toán trên các ước của $12$ và tìm được $6$ vật và $18$ cấu xạ.

## Ma trận

Ví dụ thứ ba là đại số tuyến tính khi đã bỏ đi các không gian vectơ.

::: definition def:cat-matrices (Phạm trù ma trận)
Cho $K$ là một trường. **Phạm trù ma trận** $\mathrm{Mat}_K$ có các số tự nhiên $0, 1, 2, \dots$ làm vật. Một cấu xạ $A \colon m \to n$ là một ma trận cỡ $n \times m$ trên $K$. Hợp thành của $A \colon m \to n$ và $B \colon n \to p$ là tích $BA$, và cấu xạ đồng nhất của $n$ là ma trận đơn vị $I_n$.
:::

::: lean def:cat-matrices
:::

Các tiên đề là tính kết hợp của phép nhân ma trận và $I_n A = A = A I_m$ (A1). Thứ tự của các cỡ được chọn sao cho một ma trận $A \colon m \to n$ tác động lên các cột $K^m \to K^n$, và cấu xạ hợp thành $B \circ A$ là tích $BA$ theo đúng thứ tự đó. Với mỗi cỡ có đúng một ma trận có $0$ hàng hoặc $0$ cột, đó là ma trận rỗng, nên vật $0$ có đúng một cấu xạ đến mỗi vật và đúng một cấu xạ từ mỗi vật. Trong $\mathrm{Mat}_K$, các vật là các số chứ không phải các không gian, và các cấu xạ là các bảng số chứ không phải các ánh xạ. Chương 3 chỉ ra rằng $\mathrm{Mat}_K$ và phạm trù các không gian hữu hạn chiều trên $K$ giống nhau ở mọi tính chất mà phạm trù nhìn thấy được.

## Phạm trù rời rạc và phạm trù hữu hạn

Ở thái cực ngược với một vị nhóm là một phạm trù có ít cấu xạ nhất có thể.

::: definition def:cat-discrete (Phạm trù rời rạc)
Một **phạm trù rời rạc** là một phạm trù mà các cấu xạ duy nhất của nó là các cấu xạ đồng nhất. Mỗi tập $S$ cho một phạm trù rời rạc có tập vật $S$, có tập hom $\{1_x\}$ từ $x$ đến $x$ và tập hom $\varnothing$ từ $x$ đến $y \neq x$.
:::

::: lean def:cat-discrete
:::

Một phạm trù rời rạc là phạm trù của tiền thứ tự cho bởi quan hệ bằng nhau. Các ví dụ nhỏ nhất có tên riêng, và @fig:cat-finite vẽ chúng.

::: example ex:cat-finite (Bốn phạm trù hữu hạn)
1. $\mathsf{1}$: một vật và cấu xạ đồng nhất của nó. Đây là phạm trù rời rạc trên một vật, và cũng là $\mathsf{B}$ của vị nhóm có một phần tử.
2. $\mathsf{2}$: các vật $0$ và $1$, và một cấu xạ $0 \to 1$ ngoài các cấu xạ đồng nhất. Đây là phạm trù của thứ tự $0 < 1$, và nó có $3$ cấu xạ.
3. $\mathsf{3}$: phạm trù của thứ tự $0 < 1 < 2$. Nó có $3$ cấu xạ đồng nhất, các cấu xạ $a \colon 0 \to 1$ và $b \colon 1 \to 2$, và hợp thành $b \circ a \colon 0 \to 2$ của chúng, nên có $6$ cấu xạ.
4. Cặp song song: các vật $0$ và $1$, hai cấu xạ đồng nhất, và hai cấu xạ $u, v \colon 0 \to 1$. Nó có $4$ cấu xạ, và nó không mỏng.
:::

::: figure fig:cat-finite {fig=f6-cat-finite width=0.95}
Các phạm trù $\mathsf{1}$, $\mathsf{2}$, $\mathsf{3}$ và cặp song song. Các cấu xạ đồng nhất không được vẽ. Trong $\mathsf{3}$, mũi tên cong là cấu xạ hợp thành $b \circ a$. Chương trình đóng các mũi tên dưới phép hợp thành, thêm các cấu xạ đồng nhất, và đếm được $1$, $3$, $6$ và $4$ cấu xạ.
:::

Các phạm trù này trông quá nhỏ để có ý nghĩa, nhưng chúng trở thành các hình dạng. Một cấu xạ của một phạm trù $\mathcal{C}$ cũng chính là một hình ảnh của $\mathsf{2}$ trong $\mathcal{C}$, và một cặp cấu xạ có cùng các đầu mút là một hình ảnh của cặp song song. Chương 5 định nghĩa giới hạn là giới hạn trên những hình dạng như vậy.

::: pitfall pit:cat-draw-the-composites (Hình vẽ không phải là toàn bộ phạm trù)
Hình vẽ một phạm trù cho thấy một số mũi tên và để phần còn lại cho phép hợp thành. Hình vẽ của $\mathsf{3}$ chỉ với $a$ và $b$ vẫn nói rằng $b \circ a$ tồn tại, và đó là một cấu xạ của $\mathsf{3}$. Khi đếm cấu xạ, hãy thêm các cấu xạ đồng nhất và mọi cấu xạ hợp thành. Một vòng vẽ tại vật của một vị nhóm sinh ra mọi lũy thừa của nó. Trong $\mathsf{B}(\mathbb{N}, +)$, chỉ một vòng $1$ đã cho mọi cấu xạ $n$.
:::

::: check chk:cat-small
1. Phạm trù các ước của $8$ có bao nhiêu cấu xạ?
2. Trong $\mathrm{Mat}_{\mathbb{R}}$, có bao nhiêu cấu xạ từ $2$ đến $0$, và nguồn và đích của một ma trận $3 \times 2$ là gì?
3. Phạm trù của tiền thứ tự có hai phần tử với $x \le y$ và $y \le x$ có giống $\mathsf{2}$ không?
4. Viết bảng hợp thành của $\mathsf{B}(\{1, 0\}, \cdot)$.
:::
