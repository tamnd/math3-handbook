---
title: Bất đẳng thức Harris
source: content/D4-probabilistic-method/08-correlation-inequalities/02-corr-harris.md
source_hash: "373b7914"
translator: agent
reviewed_by: ""
---

Theo một độ đo tích, mỗi điểm của $[n]$ là một đồng xu độc lập. Hai hàm tăng cùng lớn lên khi một đồng xu ra mặt ngửa, và chứng minh xử lý từng đồng xu một.

## Bất đẳng thức

Định lý sau đây là **bất đẳng thức Harris**. Dạng của nó cho các họ tập hợp, tức là phát biểu cuối cùng, là của Kleitman, và cả định lý còn được gọi là bất đẳng thức Harris-Kleitman.

::: theorem thm:corr-harris (Bất đẳng thức Harris)
Cho $n \ge 0$, cho $p = (p_1, \dots, p_n)$ với mỗi $p_i$ thuộc $[0, 1]$, và gọi $\mathbb{E}$ là trung bình theo độ đo tích $\mu_p$ của @eq:corr-product. Cho $f, g \colon \mathcal{P}([n]) \to \mathbb{R}$ cùng tăng hoặc cùng giảm. Khi đó
$$ \mathbb{E}[fg] \ge \mathbb{E}[f] \, \mathbb{E}[g] . $$ {#eq:corr-harris}
Nói riêng, $\mu_p(\mathcal{A} \cap \mathcal{B}) \ge \mu_p(\mathcal{A}) \, \mu_p(\mathcal{B})$ với hai tập trên hoặc hai tập dưới $\mathcal{A}, \mathcal{B}$ gồm các tập con của $[n]$, và khi đó
$$ 2^n \, |\mathcal{A} \cap \mathcal{B}| \ge |\mathcal{A}| \, |\mathcal{B}| . $$ {#eq:corr-kleitman}
:::

::: proof
Trước hết cho $f$ và $g$ tăng. Ta quy nạp theo $n$. Với $n = 0$, tập duy nhất là $\emptyset$, các hàm là hằng số, và @eq:corr-harris là một đẳng thức.

Cho $n \ge 1$, và giả sử định lý đúng với $n - 1$. Viết $q = p_n$, và gọi $\mathbb{E}'$ là trung bình theo $\mu_{p'}$ trên $\mathcal{P}([n - 1])$, với $p' = (p_1, \dots, p_{n-1})$. Với $S \subseteq [n - 1]$, đặt
$$ f_0(S) = f(S) , \quad f_1(S) = f(S \cup \{n\}) , \quad g_0(S) = g(S) , \quad g_1(S) = g(S \cup \{n\}) . $$
Bốn hàm này tăng trên $\mathcal{P}([n - 1])$, và $f_0 \le f_1$, $g_0 \le g_1$ vì $f$ và $g$ tăng. Theo @eq:corr-product, ta có $\mu_p(S) = (1 - q) \, \mu_{p'}(S)$ và $\mu_p(S \cup \{n\}) = q \, \mu_{p'}(S)$ với $S \subseteq [n - 1]$. Do đó
$$ \mathbb{E}[fg] = (1 - q) \, \mathbb{E}'[f_0 g_0] + q \, \mathbb{E}'[f_1 g_1] \ge (1 - q) \, a_0 b_0 + q \, a_1 b_1 , $$
theo giả thiết quy nạp, trong đó $a_j = \mathbb{E}'[f_j]$ và $b_j = \mathbb{E}'[g_j]$. Ngoài ra $a_0 \le a_1$ và $b_0 \le b_1$, và $\mathbb{E}[f] = (1 - q) a_0 + q a_1$, $\mathbb{E}[g] = (1 - q) b_0 + q b_1$. Khai triển tích:
$$ (1 - q) a_0 b_0 + q a_1 b_1 - \big( (1 - q) a_0 + q a_1 \big) \big( (1 - q) b_0 + q b_1 \big) = q (1 - q) (a_1 - a_0)(b_1 - b_0) \ge 0 . $$
Hai biểu thức trên cho @eq:corr-harris.

Nếu $f$ và $g$ giảm thì $-f$ và $-g$ tăng, và $\mathbb{E}[(-f)(-g)] \ge \mathbb{E}[-f] \, \mathbb{E}[-g]$ chính là @eq:corr-harris cho $f$ và $g$. Với hai tập trên hoặc hai tập dưới, lấy $f = \mathbf{1}_{\mathcal{A}}$ và $g = \mathbf{1}_{\mathcal{B}}$, khi đó $fg = \mathbf{1}_{\mathcal{A} \cap \mathcal{B}}$. Để có @eq:corr-kleitman, lấy mỗi $p_i = 1/2$, khi đó $\mu_p(\mathcal{A}) = |\mathcal{A}|/2^n$, rồi nhân với $4^n$.
:::

::: lean thm:corr-harris
:::

@fig:corr-harris minh họa hai bước. Bước thứ nhất dùng định lý trên mỗi nửa. Bước thứ hai so sánh trung bình của hai nửa, và các trung bình này có cùng thứ tự đối với $f$ và đối với $g$. Với $n = 1$, bước thứ nhất là một đẳng thức, và bước thứ hai là toàn bộ chứng minh: $\mathbb{E}[fg] - \mathbb{E}[f] \, \mathbb{E}[g] = p_1 (1 - p_1) \big(f(\{1\}) - f(\emptyset)\big)\big(g(\{1\}) - g(\emptyset)\big)$.

::: figure fig:corr-harris {fig=d4-corr-harris width=1}
Bước quy nạp với $n = 3$ theo độ đo đều. Hình thoi bên trái chứa các tập không chứa $3$, hình thoi bên phải chứa chính các tập đó thêm $3$, và một đoạn nét đứt nối $S$ với $S \cup \{3\}$. Mỗi chấm cho cặp $(f, g)$, với $f$ là hàm chỉ thị của tập trên sinh bởi $\{1\}$ và $\{2, 3\}$, còn $g$ là hàm chỉ thị của họ các tập có ít nhất hai phần tử. Ở đây $\mathbb{E}'[f_0] = 1/2$, $\mathbb{E}'[g_0] = 1/4$ và $\mathbb{E}'[f_1] = \mathbb{E}'[g_1] = 3/4$, và hai bước cho $\mathbb{E}[fg] = 1/2 \ge 11/32 \ge 5/16 = \mathbb{E}[f] \, \mathbb{E}[g]$.
:::

Một hàm tăng và một hàm giảm thì đi theo chiều ngược lại.

::: proposition prop:corr-decreasing (Một hàm tăng và một hàm giảm)
Cho $\mu_p$ như trong @thm:corr-harris, cho $f$ tăng và $g$ giảm. Khi đó $\mathbb{E}[fg] \le \mathbb{E}[f] \, \mathbb{E}[g]$. Nói riêng, một tập trên $\mathcal{A}$ và một tập dưới $\mathcal{D}$ thỏa mãn $\mu_p(\mathcal{A} \cap \mathcal{D}) \le \mu_p(\mathcal{A}) \, \mu_p(\mathcal{D})$.
:::

::: proof
Hàm $-g$ tăng, nên @thm:corr-harris cho $\mathbb{E}[f \cdot (-g)] \ge \mathbb{E}[f] \, \mathbb{E}[-g]$. Nhân với $-1$. Với các họ, lấy $f = \mathbf{1}_{\mathcal{A}}$ và $g = \mathbf{1}_{\mathcal{D}}$.
:::

::: lean prop:corr-decreasing
:::

Điều này giải thích @fig:corr-opening.

::: pitfall pit:corr-not-increasing (Một họ không đơn điệu)
Bất đẳng thức Harris cần cả hai họ đơn điệu theo cùng một chiều. Theo độ đo đều trên $\mathcal{P}([2])$, họ $\mathcal{A}$ gồm các tập chứa đúng một trong hai điểm $1, 2$ có $\mu(\mathcal{A}) = 1/2$. Tập trên $\mathcal{B} = \{[2]\}$ có $\mu(\mathcal{B}) = 1/4$, nhưng $\mathcal{A} \cap \mathcal{B} = \emptyset$.
:::

## Nhiều biến cố tăng

Giao của các tập trên là tập trên, nên định lý mở rộng được cho nhiều biến cố.

::: corollary cor:corr-harris-product (Nhiều biến cố tăng)
Cho $\mu_p$ như trong @thm:corr-harris, cho $k \ge 1$, và cho $\mathcal{A}_1, \dots, \mathcal{A}_k$ là các tập trên gồm các tập con của $[n]$. Khi đó
$$ \mu_p\Big( \bigcap_{i=1}^{k} \mathcal{A}_i \Big) \ge \prod_{i=1}^{k} \mu_p(\mathcal{A}_i) \quad \text{và} \quad \mu_p\Big( \bigcap_{i=1}^{k} \mathcal{A}_i^c \Big) \ge \prod_{i=1}^{k} \big( 1 - \mu_p(\mathcal{A}_i) \big) , $$ {#eq:corr-harris-product}
trong đó $\mathcal{A}_i^c = \mathcal{P}([n]) \setminus \mathcal{A}_i$. Bất đẳng thức thứ nhất cũng đúng cho các tập dưới.
:::

::: proof
Ta quy nạp theo $k$; với $k = 1$, cả hai là đẳng thức. Cho $k \ge 2$. Họ $\mathcal{B} = \mathcal{A}_1 \cap \dots \cap \mathcal{A}_{k-1}$ là một tập trên, nên @thm:corr-harris cho $\mu_p(\mathcal{B} \cap \mathcal{A}_k) \ge \mu_p(\mathcal{B}) \, \mu_p(\mathcal{A}_k)$. Giả thiết quy nạp chặn dưới $\mu_p(\mathcal{B})$. Các bước tương tự áp dụng được cho tập dưới, vì giao của các tập dưới là tập dưới. Các phần bù $\mathcal{A}_i^c$ là tập dưới với $\mu_p(\mathcal{A}_i^c) = 1 - \mu_p(\mathcal{A}_i)$, và điều này cho bất đẳng thức thứ hai.
:::

::: lean cor:corr-harris-product
:::

Bất đẳng thức thứ hai chặn dưới xác suất để không có $\mathcal{A}_i$ nào xảy ra. Khác với bổ đề địa phương (@thm:lll-general), nó không cần điều kiện nào về sự phụ thuộc. Chương 9 dùng nó cùng với bất đẳng thức Janson.

::: example ex:corr-no-triangle (Không có tam giác trong G(6, 1/2))
Với mỗi bộ trong $\binom{6}{3} = 20$ bộ ba đỉnh, gọi $\mathcal{A}_i$ là biến cố bộ ba đó tạo thành một tam giác của $G(6, 1/2)$. Mỗi $\mathcal{A}_i$ là một biến cố tăng, với xác suất $1/8$. Theo @cor:corr-harris-product, đồ thị không có tam giác với xác suất ít nhất $(7/8)^{20} \approx 0.069$. Giá trị chính xác từ @ex:corr-g6 là $1 - 26979/32768 = 5789/32768 \approx 0.177$. Các biến cố không độc lập: hai tam giác có chung một cạnh dễ cùng xuất hiện hơn.
:::

## Tính chính xác các trung bình bằng chương trình

Với $n$ nhỏ, một chương trình có thể kiểm tra chính xác @eq:corr-harris bằng một tổng trên cả $2^n$ tập. Chương trình lưu một tập dưới dạng mặt nạ bit, với bit $i$ ứng với điểm $i + 1$. Một hàm là một danh sách $2^n$ số, và một họ là một danh sách $2^n$ giá trị chân lý.

::: algorithm alg:corr-exact-mean (Trung bình chính xác trên mọi tập con)
1. bắt đầu với trọng số $1$ trên tập rỗng
2. với lần lượt từng điểm $i$, thay mỗi tập $S$ gồm các điểm đứng trước $i$ bằng hai tập: $S$ với trọng số nhân thêm $1 - p_i$, và $S \cup \{i\}$ với trọng số nhân thêm $p_i$
3. cộng các tích của trọng số với $f$, với $g$ và với $fg$ trên cả $2^n$ tập
4. trả về $\mathbb{E}[fg] - \mathbb{E}[f] \, \mathbb{E}[g]$
:::

Sau bước ứng với điểm $i$, các trọng số là độ đo tích trên các tập con của những điểm đầu tiên, theo @eq:corr-product. Khối lượng tính toán có cấp $2^n$.

```go file=examples/D4/correlation/correlation.go region=product-weights
w := make([]float64, 1<<len(p))
w[0] = 1
for i, q := range p {
    for s := 0; s < 1<<i; s++ { // the sets inside {0, ..., i-1}
        w[s|1<<i] = w[s] * q // the same set with i added
        w[s] *= 1 - q        // the same set without i
    }
}
```

Để kiểm tra định lý, ta cần các tập trên ngẫu nhiên. Một cách đơn giản là lấy vài tập ngẫu nhiên cùng mọi tập chứa chúng.

::: algorithm alg:corr-random-upset (Một tập trên ngẫu nhiên từ các phần tử tối tiểu ngẫu nhiên)
1. rút $k$ tập ngẫu nhiên, mỗi điểm thuộc mỗi tập với xác suất $q$, một cách độc lập, và đánh dấu chúng
2. với mỗi điểm $i$, và với mỗi tập $S$ chứa $i$ theo thứ tự tăng của mặt nạ bit, đánh dấu $S$ khi $S \setminus \{i\}$ đã được đánh dấu
3. trả về họ các tập đã được đánh dấu
:::

Quy nạp theo $|I|$: sau khi bước 2 đã xử lý các điểm của $I$, một tập được đánh dấu khi và chỉ khi nó chứa một tập đã rút và chỉ khác tập đó ở các điểm của $I$. Vậy kết quả là tập trên sinh bởi các tập đã rút. Khi $k \le 0$, họ này rỗng.

```go file=examples/D4/correlation/correlation.go region=random-upset
up := make([]bool, 1<<n)
for j := 0; j < k; j++ {
    s := 0 // a random set, as a bitmask
    for i := 0; i < n; i++ {
        if rng.Float64() < q {
            s |= 1 << i
        }
    }
    up[s] = true
}
for i := 0; i < n; i++ {
    for s := range up {
        if s&(1<<i) != 0 && up[s&^(1<<i)] {
            up[s] = true // s holds a smaller set of the family
        }
    }
}
```

Trong @fig:corr-exact, một khoảng chênh bằng $0$ khi, chẳng hạn, một tập đã rút là rỗng, vì khi đó một tập trên là toàn bộ $\mathcal{P}([10])$. Bài kiểm thử của gói rút $1000$ cặp tập trên ngẫu nhiên, mỗi cặp theo một độ đo tích ngẫu nhiên, và kiểm tra rằng mỗi khoảng chênh ít nhất là $-10^{-12}$, để chừa chỗ cho sai số làm tròn.

::: figure fig:corr-exact {fig=d4-corr-exact width=1}
Hai trăm cặp tập trên ngẫu nhiên $\mathcal{A}, \mathcal{B}$ gồm các tập con của $[10]$ từ @alg:corr-random-upset, với $k$ phân phối đều trên $\{1, \dots, 8\}$ và $q = 0.3$ (hạt giống 8). Một chấm có hoành độ $\mu(\mathcal{A}) \, \mu(\mathcal{B})$ và tung độ $\mu(\mathcal{A} \cap \mathcal{B})$ theo độ đo đều, được tính chính xác. Không chấm nào nằm dưới đường chéo; $49$ khoảng chênh bằng $0$, và khoảng chênh lớn nhất là $3/16$.
:::

::: check chk:corr-harris
1. Chứng minh của @thm:corr-harris dùng giả thiết độ đo là độ đo tích ở chỗ nào?
2. Kiểm tra @eq:corr-kleitman với $n = 2$, $\mathcal{A} = \{S : 1 \in S\}$ và $\mathcal{B} = \{S : 2 \in S\}$. Khi nào nó là đẳng thức?
3. Trong $G(n, p)$, các biến cố “đồ thị liên thông” và “đồ thị không có tam giác” tương quan dương hay tương quan âm?
:::
