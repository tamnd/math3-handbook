---
title: Tỉ lệ Feigenbaum
source: content/N10-dynamical-systems/07-logistic-family/06-logi-feigenbaum.md
source_hash: "cc196102"
translator: agent
reviewed_by: ""
---

Các khoảng cách giữa các tham số $\mu_n$ của thác co lại theo một hệ số gần $4.67$ ở mỗi bước. Năm 1975 Feigenbaum tìm thấy cùng hệ số đó trong các họ ánh xạ khác có một cực đại, chẳng hạn $\mu \sin(\pi x)$, và ông giải thích nó [@feigenbaum1978]. Mục này tính hệ số đó tới nhiều chữ số và phát biểu những gì đã biết về nó.

## Chu trình siêu ổn định

Các tham số $\mu_n$ khó tính, vì tại $\mu_n$ một chu trình có nhân tử $-1$ và các quỹ đạo tiến tới nó một cách chậm chạp (@pit:logi-near-flip). Có một dãy tốt hơn. Một chu trình $\{ q_0, \ldots, q_{m-1} \}$ của $f_\mu$ là một **chu trình siêu ổn định** nếu nhân tử $f_\mu'(q_0) \cdots f_\mu'(q_{m-1})$ của nó bằng $0$.

::: proposition prop:logi-superstable (Chu trình siêu ổn định)
Cho $1 < \mu \le 4$.

1. Một chu trình của $f_\mu$ siêu ổn định khi và chỉ khi nó chứa $\frac12$. Nó hút, và nó là chu trình hút duy nhất của $f_\mu$.
2. Với mỗi $m \ge 1$, số $f_\mu^m(\frac12) - \frac12$ là một đa thức theo $\mu$ bậc $2^m - 1$. Vậy có nhiều nhất $2^m - 1$ tham số $\mu$ mà tại đó $\frac12$ nằm trên một chu trình có chu kỳ chia hết $m$.
:::

::: proof
Tích $f_\mu'(q_0) \cdots f_\mu'(q_{m-1})$ triệt tiêu khi và chỉ khi một $f_\mu'(q_j) = \mu (1 - 2 q_j)$ nào đó triệt tiêu, tức là $q_j = \frac12$. Một nhân tử bằng $0$ nằm trong $(-1, 1)$, nên chu trình hút theo @prop:orb-cycle-derivative, và @cor:logi-one-cycle chứng tỏ rằng không chu trình nào khác hút.

Với phần 2, cho $x_0 = \frac12$ và $x_{k+1} = \mu x_k (1 - x_k)$. Khi đó $x_1 = \frac{\mu}{4}$ có bậc $1$ theo $\mu$. Nếu $x_k$ có bậc $d_k$ và hệ số cao nhất $c_k$, thì $\mu x_k - \mu x_k^2$ có bậc $2 d_k + 1$ và hệ số cao nhất $-c_k^2 \ne 0$. Vậy $d_{k+1} = 2 d_k + 1$ và $d_m = 2^m - 1$. Một đa thức khác không bậc $2^m - 1$ có nhiều nhất $2^m - 1$ nghiệm.
:::

Dọc theo thác, chu trình chu kỳ $2^n$ ra đời tại $\mu_n$ với nhân tử $1$, bình phương của nhân tử $-1$ của chu trình mà nó sinh ra từ đó. Nó mất đi tại $\mu_{n+1}$ với nhân tử $-1$. Ở giữa, nhân tử đi qua $0$, và tại đó chu trình chứa $\frac12$. Ta viết $s_n$ cho tham số này. Vậy $s_0 = 2$, nơi $p_2 = \frac12$, và @exr:logi-superstable-two chứng tỏ rằng $s_1 = 1 + \sqrt5$. Với $n \ge 1$ các tham số này xen kẽ với thác, $\mu_n < s_n < \mu_{n+1}$, và chúng có cùng giới hạn $\mu_\infty$.

## Tính các tham số siêu ổn định

Tham số $s_n$ là một nghiệm của $G(\mu) = f_\mu^m(\frac12) - \frac12$ với $m = 2^n$. Phương pháp Newton tìm nó nhanh, miễn là nó bắt đầu đủ gần. Đạo hàm của $G$ đến từ quy tắc dây chuyền dọc theo quỹ đạo: nếu $x_k = f_\mu^k(\frac12)$ và $x_k'$ là đạo hàm của nó theo $\mu$, thì
$$ x_{k+1} = \mu x_k (1 - x_k) , \qquad x_{k+1}' = x_k (1 - x_k) + \mu (1 - 2 x_k) \, x_k' , $$ {#eq:logi-parameter-derivative}
với $x_0 = \frac12$ và $x_0' = 0$. Để bắt đầu, ta dùng chính sự co lại của các khoảng cách. Nếu tỉ số tiếp theo của các khoảng cách gần với tỉ số trước, $\delta_{n-2}$, thì khoảng cách tiếp theo sẽ vào khoảng $(s_{n-1} - s_{n-2})/\delta_{n-2}$.

::: algorithm alg:logi-superstable (Các tham số siêu ổn định)
1. đầu vào: một số $k \ge 1$
2. $s_0 \leftarrow 2$; $s_1 \leftarrow 1 + \sqrt5$; $\delta \leftarrow 4$
3. với $n = 2, \ldots, k$:
4. $\quad m \leftarrow 2^n$; $\mu \leftarrow s_{n-1} + (s_{n-1} - s_{n-2})/\delta$
5. $\quad$ lặp lại: tính $x_m$ và $x_m'$ theo @eq:logi-parameter-derivative; $\mu \leftarrow \mu - (x_m - \frac12)/x_m'$; cho tới khi bước nhỏ hơn $10^{-15} \mu$
6. $\quad s_n \leftarrow \mu$; $\delta \leftarrow (s_{n-1} - s_{n-2})/(s_n - s_{n-1})$
7. trả về $s_0, \ldots, s_k$
:::

Điểm bắt đầu là quan trọng. Đa thức $G$ có bậc $2^m - 1$, và sau $\mu_\infty$ nó dao động nhanh, với các nghiệm tại các tham số siêu ổn định của các cửa sổ. Từ một điểm bắt đầu kém, phương pháp Newton có thể rơi vào một trong các nghiệm này. Hàm `Superstable` của gói `logistic` làm theo thuật toán.

```go file=examples/N10/logistic/logistic.go region=superstable
s := []float64{2, 1 + math.Sqrt(5)}
delta := 4.0
for n := 2; n <= k; n++ {
    gap := s[n-1] - s[n-2]
    mu, err := Newton(s[n-1]+gap/delta, 1<<n)
    if err != nil {
        return s, err
    }
    s = append(s, mu)
    delta = gap / (mu - s[n-1])
}
return s[:k+1], nil
```

Các phép thử so sánh $s_0, \ldots, s_7$ với các giá trị đã công bố tới $10^{-10}$ và kiểm tra rằng $\frac12$ có chu kỳ nguyên tố $2^n$ tại $s_n$. Chúng cho các giá trị sau.

| $n$ | $s_n$ | $\delta_n = \dfrac{s_n - s_{n-1}}{s_{n+1} - s_n}$ |
| --- | --- | --- |
| $0$ | $2$ | |
| $1$ | $3.2360679775$ | $4.708943$ |
| $2$ | $3.4985616993$ | $4.680771$ |
| $3$ | $3.5546408628$ | $4.662960$ |
| $4$ | $3.5666673799$ | $4.668404$ |
| $5$ | $3.5692435316$ | $4.668954$ |
| $6$ | $3.5697952937$ | $4.669157$ |
| $7$ | $3.5699134654$ | $4.669191$ |
| $8$ | $3.5699387742$ | $4.669199$ |
| $9$ | $3.5699441946$ | |

Các tỉ số ổn định tại $4.6692$, như @fig:logi-feigenbaum cho thấy. Nếu các khoảng cách co lại theo hệ số $\delta$ từ một điểm nào đó trở đi, thì tổng các khoảng cách còn lại sau $s_n$ là $(s_n - s_{n-1})/(\delta - 1)$. Với $n = 9$ điều này cho $\mu_\infty \approx 3.56994567$, phù hợp với @eq:logi-mu-infinity.

::: figure fig:logi-feigenbaum {fig=n10-logi-feigenbaum panels=2 width=1.0}
Các tham số siêu ổn định. (a) Các khoảng cách $s_n - s_{n-1}$ với $n = 1, \ldots, 9$ trên thang logarit. Chúng nằm trên một đường thẳng có độ dốc $-\log_{10} \delta$. (b) Các tỉ số $\delta_n$ của các khoảng cách liên tiếp, chúng chững lại tại $\delta = 4.6692$ (nét đứt).
:::

## Định lý Feigenbaum

Một số thứ hai xuất hiện trong hình. Tại $s_n$ điểm tới hạn $\frac12$ nằm trên chu trình chu kỳ $2^n$. Cho $d_n = f_{s_n}^{2^{n-1}}(\frac12) - \frac12$ là khoảng cách từ $\frac12$ tới điểm của chu trình ở nửa vòng. Các giá trị là $0.30902$, $-0.11640$, $0.045975$, $-0.018326$, $0.0073184$, và các tỉ số $d_n/d_{n+1}$ là $-2.6547$, $-2.5318$, $-2.5087$, $-2.5041$, $-2.5032$, $-2.5030$, rồi $-2.5029$ từ $n = 7$ trở đi. Ở mỗi bước hình ảnh gần $\frac12$ co lại theo một hệ số khoảng $2.5$ và lật ngược.

::: theorem thm:logi-feigenbaum (Tỉ lệ Feigenbaum)
Có các hằng số
$$ \delta = 4.6692016091\ldots , \qquad \alpha = 2.5029078750\ldots $$ {#eq:logi-feigenbaum}
sao cho, với họ logistic,
$$ \frac{s_n - s_{n-1}}{s_{n+1} - s_n} \to \delta , \qquad \frac{d_n}{d_{n+1}} \to -\alpha , $$
và điều tương tự đúng với $\mu_n$ thay cho $s_n$. Các giới hạn là như nhau với mọi họ một tham số các ánh xạ trơn có một cực đại bậc hai đi qua một thác nhân đôi chu kỳ theo cùng cách, chẳng hạn $\mu \sin(\pi x)$.
:::

Số $\delta$ là **hằng số Feigenbaum**. Ta không chứng minh định lý, nhưng ta có thể nói các hằng số đến từ đâu. @fig:logi-self-similar cho thấy lý do: gần $\mu_\infty$, biểu đồ rẽ nhánh tự lặp lại ở quy mô nhỏ hơn. Hạn chế trên một khoảng thích hợp quanh $\frac12$, ánh xạ $f_\mu^2$ có một điểm ngoặt, một cực tiểu tại $\frac12$. Lật ngược và co giãn lại về kích thước đầy đủ, nó là một ánh xạ có một cực đại, giống $f_\mu$. Khi $\mu$ chạy từ $s_n$ tới $s_{n+1}$, nó trải qua gần đúng những gì $f_\mu$ đã trải qua từ $s_{n-1}$ tới $s_n$. Bước này định nghĩa một toán tử trên các ánh xạ, *phép tái chuẩn hóa*
$$ (\mathcal{R} g)(x) = -\alpha \, g\bigl( g(-x/\alpha) \bigr) , $$ {#eq:logi-renormalization}
được viết cho các ánh xạ chẵn $g$ của $[-1, 1]$ với cực đại $g(0) = 1$, trong đó $\alpha = -1/g(1)$. Feigenbaum quan sát rằng $\mathcal{R}$ có một điểm bất động
$$ g^*(x) = 1 - 1.5276330 \, x^2 + 0.1048152 \, x^4 + \cdots , $$
và rằng đạo hàm của $\mathcal{R}$ tại $g^*$ có đúng một trị riêng nằm ngoài đường tròn đơn vị. Trị riêng đó là $\delta$, và $\alpha = -1/g^*(1)$. Không số nào trong hai số này phụ thuộc vào họ. Một họ đi qua một thác cắt đa tạp ổn định của $g^*$, và các tham số $s_n$ tiến tới điểm cắt với tốc độ do $\delta$ quy định.

Lanford chứng minh với sự trợ giúp của máy tính rằng $g^*$ tồn tại và đạo hàm có các trị riêng như đã nêu [@lanford1982]. Một chứng minh không cần máy tính, và cho mọi họ của định lý, đến từ công trình của Sullivan, McMullen và Lyubich trong những năm 1990, dùng giải tích phức. Các phép đo thác trong đối lưu chất lưu và trong mạch điện cho các tỉ số gần $\delta$.

::: figure fig:logi-self-similar {fig=n10-logi-self-similar panels=2 width=1.0}
Tỉ lệ gần $\mu_\infty$. (a) Biểu đồ rẽ nhánh với $3 \le \mu \le \mu_\infty$ và $0.2 \le x \le 0.95$. (b) Biểu đồ với $\mu_\infty - (\mu_\infty - 3)/\delta \le \mu \le \mu_\infty$ quanh $x = \frac12$, được kéo giãn $\delta$ lần theo chiều ngang và $\alpha$ lần theo chiều dọc, và lật ngược. Hai hình gần như trùng nhau.
:::

::: check chk:logi-feigenbaum
1. Dùng $\mu_3 = 3.544090$, $\mu_4 = 3.564407$ và $\delta \approx 4.669$ để dự đoán $\mu_5$.
2. Ước lượng $\mu_\infty$ từ $s_2$, $s_3$ và $\delta$.
3. Tại $\mu = s_2$, nhân tử của chu trình $4$ điểm là bao nhiêu, và $f_{s_2}$ có thể có một chu trình hút thứ hai không?
:::
