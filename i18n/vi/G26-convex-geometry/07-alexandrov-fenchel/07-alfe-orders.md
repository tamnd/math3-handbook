---
title: "Các mở rộng tuyến tính"
source: content/G26-convex-geometry/07-alexandrov-fenchel/07-alfe-orders.md
source_hash: "a659387b"
translator: agent
reviewed_by: ""
---

## Thứ hạng trong một thứ tự bộ phận

Cho $P$ là một tập hữu hạn có $n \ge 2$ phần tử, với một thứ tự bộ phận $<$. Một mở rộng tuyến tính của $P$ là một song ánh $\sigma : P \to \{1, \dots, n\}$ sao cho từ $a < b$ suy ra $\sigma(a) < \sigma(b)$. Nó liệt kê các phần tử theo một thứ tự tôn trọng $<$. Cố định một phần tử $z \in P$, và gọi $N_i$ là số các mở rộng tuyến tính có $\sigma(z) = i$.

Ví dụ, cho $P = \{0, 1, \dots, 5\}$ với các quan hệ $0 < 1 < 2$, $3 < 4 < 5$ và $0 < 4$. @fig:alfe-poset vẽ biểu đồ của nó và hai trong số $16$ mở rộng tuyến tính của nó. Với $z = 4$, các số $N_1, \dots, N_6$ là $0, 0, 6, 6, 4, 0$, và với $z = 1$, chúng là $0, 4, 6, 4, 2, 0$. Trong cả hai trường hợp, $N_i^2 \ge N_{i-1} N_{i+1}$. Chương trình dưới đây đếm các mở rộng bằng một phép đệ quy trên các tập phần tử đứng trước.

::: figure fig:alfe-poset {fig=g26-alfe-poset width=0.9}
(a) Biểu đồ của thứ tự trên $\{0, \dots, 5\}$ với $0 < 1 < 2$, $3 < 4 < 5$ và $0 < 4$. Một đoạn thẳng đi lên từ $a$ tới $b$ khi $a < b$ và không có phần tử nào nằm giữa chúng. (b) Hai mở rộng tuyến tính, $0, 3, 4, 1, 5, 2$ và $0, 1, 3, 2, 4, 5$, trong đó phần tử $4$ ở vị trí $3$ và vị trí $5$.
:::

```go file=examples/G26/alexandrov/alexandrov.go region=extensions
// ExtensionRows counts the linear extensions of the poset on 0, ..., n-1
// with the relations less[k][0] < less[k][1]. It returns the total and the
// row N with N[i-1] the number of extensions that put z in place i.
func ExtensionRows(n int, less [][2]int, z int) (int64, []int64) {
    pred := make([]int, n) // pred[v]: the set of elements directly below v
    for _, r := range less {
        pred[r[1]] |= 1 << r[0]
    }
    full := 1<<n - 1
    // f[S]: the number of ways to list S first; g[S]: to list the rest last.
    f := make([]int64, 1<<n)
    g := make([]int64, 1<<n)
    f[0] = 1
    for S := 0; S <= full; S++ {
        if f[S] == 0 {
            continue
        }
        for v := 0; v < n; v++ {
            if S>>v&1 == 0 && pred[v]&^S == 0 {
                f[S|1<<v] += f[S]
            }
        }
    }
    g[full] = 1
    for S := full; S >= 0; S-- {
        for v := 0; v < n; v++ {
            if S>>v&1 == 0 && pred[v]&^S == 0 {
                g[S] += g[S|1<<v]
            }
        }
    }
    N := make([]int64, n)
    for S := 0; S <= full; S++ {
        if S>>z&1 == 0 && pred[z]&^S == 0 && f[S] > 0 {
            k := 0
            for v := 0; v < n; v++ {
                k += S >> v & 1
            }
            N[k] += f[S] * g[S|1<<z]
        }
    }
    return f[full], N
}
```

::: theorem thm:alfe-stanley (Bất đẳng thức Stanley) {lean="none: Mathlib không có thể tích hỗn hợp"}
Với $1 < i < n$, ta có $N_i^2 \ge N_{i-1} N_{i+1}$. Dãy $N_1, \dots, N_n$ không có số không ở giữa.
:::

Stanley chứng minh định lý này năm 1981 [@stanley1981] bằng phương pháp dưới đây. Bất đẳng thức là [@shenfeldvanhandel2023, Theorem 15.1], và các số không được mô tả trong [@shenfeldvanhandel2023, Lemma 15.2]. Ta đưa ra chứng minh của riêng ta.

## Các thiết diện của đa diện thứ tự

Ta làm việc trong không gian $\mathbb{R}^{P \setminus \{z\}}$ có số chiều $n - 1$. Với $0 \le s \le 1$, gọi $K_s$ là tập các điểm $t$ thỏa mãn
$$ 0 \le t_a \le 1 , \quad t_a \le t_b \text{ với } a < b , \quad t_a \le s \text{ với } a < z , \quad t_b \ge s \text{ với } z < b , $$
với mọi $a, b \ne z$. Đây là thiết diện tại $t_z = s$ của đa diện thứ tự, tức là tập các $t \in [0, 1]^P$ có $t_a \le t_b$ với $a < b$. Tập $K_s$ là một tập đa diện bị chặn, nên theo @thm:pltp-main, nó là một đa diện lồi. Nó chứa điểm có mọi tọa độ bằng $s$.

::: lemma lem:alfe-sections (Các thiết diện lập thành một đoạn Minkowski) {lean="none: Mathlib không có tổng Minkowski của các đa diện lồi ở dạng này"}
Với $0 \le s \le 1$,

1. $K_s = (1 - s) K_0 + s K_1$;
2. $\displaystyle \operatorname{vol}(K_s) = \sum_{i=1}^n N_i \, \frac{s^{i-1} (1 - s)^{n-i}}{(i - 1)! \, (n - i)!}$.
:::

::: proof

1. Cho $w \in K_0$ và $y \in K_1$, và đặt $t = (1 - s) w + s y$. Các quan hệ $0 \le t_a \le 1$ và $t_a \le t_b$ là tuyến tính, nên chúng đúng. Với $a < z$ ta có $w_a = 0$ và $y_a \le 1$, nên $t_a \le s$. Với $z < b$ ta có $w_b \ge 0$ và $y_b = 1$, nên $t_b \ge s$. Ngược lại, cho $t \in K_s$ với $0 < s < 1$, và đặt $w_a = \max\{(t_a - s)/(1 - s), 0\}$ và $y_a = \min\{t_a / s, 1\}$. Nếu $t_a \ge s$, thì $(1 - s) w_a + s y_a = (t_a - s) + s = t_a$. Nếu $t_a < s$, tổng này bằng $0 + t_a$. Cả hai ánh xạ đều tăng từ $[0, 1]$ vào $[0, 1]$. Ánh xạ thứ nhất biến mọi $t_a \le s$ thành $0$, nên $w \in K_0$. Ánh xạ thứ hai biến mọi $t_b \ge s$ thành $1$, nên $y \in K_1$.
2. Bỏ khỏi $K_s$ các điểm có hai tọa độ bằng nhau hoặc có một tọa độ bằng $s$. Các điểm này nằm trên hữu hạn siêu phẳng, nên chúng có thể tích $0$. Với mỗi điểm $t$ còn lại, đặt $s$ vào vị trí của $z$. Thứ tự của $n$ số là một mở rộng tuyến tính $\sigma$, vì từ $a < b$ suy ra $t_a < t_b$. Các điểm có mở rộng $\sigma$ và $\sigma(z) = i$ lập thành tập mà trên đó các tọa độ nhỏ hơn $s$ tăng theo thứ tự của $\sigma$ từ $0$ tới $s$, và các tọa độ còn lại tăng từ $s$ tới $1$. Tập này là tích của hai đơn hình. Đơn hình thứ nhất có số chiều $i - 1$ và thể tích $s^{i-1}/(i - 1)!$, vì $k!$ thứ tự của các tọa độ chia $[0, s]^k$ thành $k!$ phần bằng nhau. Đơn hình thứ hai có thể tích $(1 - s)^{n-i}/(n - i)!$. Các mở rộng khác nhau cho các tập rời nhau.
:::

Theo @thm:brmk-sections, $\operatorname{vol}(K_s)^{1/(n-1)}$ là một hàm lõm của $s$. Đây là một phát biểu yếu hơn @thm:alfe-stanley.

::: proof (Chứng minh @thm:alfe-stanley)
Với $n = 2$ không có gì phải chứng minh, nên cho $n \ge 3$. Theo @eq:mixv-binomial trong $\mathbb{R}^{n-1}$ và phần 1 của @lem:alfe-sections,
$$ \operatorname{vol}(K_s) = \sum_{i=1}^n \binom{n-1}{i-1} s^{i-1} (1 - s)^{n-i} \, V(K_0[n - i], K_1[i - 1]) . $$
Các đa thức $s^{i-1} (1 - s)^{n-i}$, $i = 1, \dots, n$, độc lập tuyến tính. Thật vậy, cho $\sum_i c_i s^{i-1} (1 - s)^{n-i} = 0$, và gọi $i$ là chỉ số nhỏ nhất có $c_i \ne 0$. Chia cho $s^{i-1}$ rồi để $s \to 0$. Điều này cho $c_i = 0$, mâu thuẫn. Vậy ta có thể so sánh các hệ số với phần 2 của @lem:alfe-sections:
$$ N_i = (n - 1)! \, V(K_0[n - i], K_1[i - 1]) . $$ {#eq:alfe-stanley}
Theo @cor:alfe-log-concave với $m = n - 1$ trong $\mathbb{R}^{n-1}$, các số $V(K_0[n - 1 - j], K_1[j])$, $j = 0, \dots, n - 1$, lập thành một dãy lõm loga không có số không ở giữa. Với $j = i - 1$, đây là điều cần chứng minh.
:::

Với ví dụ có $z = 4$, phần 2 của @lem:alfe-sections cho
$$ \operatorname{vol}(K_s) = \tfrac12 s^2 (1 - s)^3 + \tfrac12 s^3 (1 - s)^2 + \tfrac16 s^4 (1 - s) . $$
Phần tử $4$ có hai phần tử ở dưới nó và một phần tử ở trên nó, nên nó chỉ có thể nhận các vị trí $3$, $4$ và $5$, và các vị trí có $N_i > 0$ là đúng ba vị trí này. @exr:alfe-zeros cho thấy điều này đúng với mọi tập sắp thứ tự.

::: check chk:alfe-orders

1. Với xích $0 < 1 < 2$ và $z = 1$, mô tả $K_s$ và kiểm tra phần 2 của @lem:alfe-sections.
2. Giả thiết không có hai phần tử nào của $P$ so sánh được với nhau. Tìm $N_i$.
3. Trong chứng minh phần 1 của @lem:alfe-sections, vì sao ta cần $0 < s < 1$?
:::
