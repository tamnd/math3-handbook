---
title: Entropy của các ánh xạ trên khoảng
source: content/N10-dynamical-systems/10-chaos/03-chao-interval-entropy.md
source_hash: "d0c93991"
translator: agent
reviewed_by: ""
---

Với một ánh xạ của một khoảng, entropy có thể đọc ra từ đồ thị của các bước lặp. Cho $f$ liên tục trên $[0, 1]$. Nó đơn điệu từng khúc nếu có các điểm $0 = c_0 < c_1 < \cdots < c_\ell = 1$ sao cho $f$ đơn điệu chặt trên mỗi $[c_{i-1}, c_i]$. Số $\ell$ nhỏ nhất như vậy là **số khúc** $\ell(f)$, và các khoảng đó là các khúc của $f$. @fig:chao-laps chỉ ra các bước lặp của ánh xạ logistic tại $\mu = 3.83$, với các số khúc $2, 4, 8, 14$.

::: figure fig:chao-laps {fig=n10-chao-laps panels=4 width=1.0}
Đồ thị của $f, f^2, f^3, f^4$ với $f(x) = 3.83\, x(1 - x)$ trên $[0, 1]$, cùng đường chéo nét đứt, và các số khúc của chúng. Các bướu của $f^4$ có độ cao không đều. Một số khúc của $f^3$ có ảnh không chứa điểm ngoặt $\frac12$, nên $f^4$ không gấp chúng, và nó có $14$ khúc thay vì $16$.
:::

Một ánh xạ đơn đỉnh như $f_\mu$ có hai khúc. Nếu $f^n$ biến một khúc $J$ lên một khoảng $I$, thì $f^{n+1} = f \circ f^n$ đơn điệu trên $J$ trừ khi điểm ngoặt $c$ của $f$ nằm bên trong $I$. Trong trường hợp đó $J$ tách thành hai khúc của $f^{n+1}$. Vậy các số khúc chỉ nhân đôi chừng nào ảnh của mọi khúc còn chứa $c$. Cùng lập luận đó áp dụng cho $f \circ g$ cho
$$ \ell(f \circ g) \le \ell(f) \, \ell(g) , \qquad \ell(f^{m + n}) \le \ell(f^m) \, \ell(f^n) . $$ {#eq:chao-laps-sub}
Vậy $a_n = \log \ell(f^n)$ thỏa mãn $a_{m+n} \le a_m + a_n$, và $a_n / n$ tiến tới $\inf_n a_n/n$, theo bổ đề về các dãy dưới cộng tính của @exr:chao-entropy-power.

::: theorem thm:chao-misiurewicz-szlenk (Misiurewicz và Szlenk)
Cho $f$ là một ánh xạ liên tục, đơn điệu từng khúc của $[0, 1]$. Khi đó
$$ h(f) = \lim_{n \to \infty} \frac1n \log \ell(f^n) . $$ {#eq:chao-misiurewicz-szlenk}
:::

::: proof
Ta chứng minh rằng $h(f)$ không vượt quá giới hạn; bất đẳng thức kia có trong [@misiurewicz1980]. Cho $E$ là một tập $(n, \varepsilon)$-tách, và cho $J$ là một khúc của $f^n$. Mọi $f^i$ với $i \le n$ đều đơn điệu trên $J$: nếu $f^i$ đổi chiều tại một điểm bên trong $J$, thì $f^n = f^{n-i} \circ f^i$ sẽ nhận cùng một giá trị ở cả hai phía của điểm đó. Liệt kê các điểm của $E \cap J$ là $x_1 < \cdots < x_m$. Với mỗi $i < n$ các khoảng $f^i([x_k, x_{k+1}])$ không chồng lên nhau, nên
$$ \sum_{k=1}^{m-1} \bigl| f^i(x_{k+1}) - f^i(x_k) \bigr| \le 1 . $$
Lấy tổng theo $i < n$ ta được nhiều nhất là $n$. Với mỗi $k$ có một số hạng với $i < n$ ít nhất bằng $\varepsilon$, vì $E$ là tập tách. Vậy $(m - 1) \varepsilon \le n$, và
$$ s(n, \varepsilon) \le \ell(f^n) \Bigl( \frac{n}{\varepsilon} + 1 \Bigr) . $$
Lấy logarit, chia cho $n$ và cho $n \to \infty$: thừa số $n/\varepsilon + 1$ không đóng góp gì.
:::

Ánh xạ lều có $\ell(T^n) = 2^n$, nên $h(T) = \log 2$, và do đó $h(L) = \log 2$ theo @thm:chao-entropy-conjugacy. Với họ logistic, các số khúc được tính bằng cách theo dõi ảnh của mỗi khúc, như ở trên. Các ảnh là những khoảng có hai đầu nằm trên quỹ đạo của $c$ và trên quỹ đạo của các đầu mút của $[0, 1]$. Vậy chỉ có ít khoảng khác nhau xuất hiện, và mỗi khoảng được lưu một lần cùng với số khúc mà nó mang.

::: algorithm alg:chao-laps (Các số khúc của một ánh xạ đơn đỉnh)
1. đầu vào: một ánh xạ đơn đỉnh $f$ của $[0, 1]$ với điểm ngoặt $c$, và một số bước $n$
2. $C \leftarrow \{ [0, 1] \mapsto 1 \}$, một bảng từ các khoảng tới các số đếm
3. với $k = 1, \ldots, n$: cho $C'$ là một bảng rỗng. Với mỗi mục $[a, b] \mapsto m$ của $C$: nếu $a < c < b$, cộng $m$ vào các mục của $f([a, c])$ và $f([c, b])$ trong $C'$, ngược lại cộng vào mục của $f([a, b])$. Cho $\ell_k$ là tổng các số đếm của $C'$, và $C \leftarrow C'$
4. trả về $\ell_1, \ldots, \ell_n$
:::

Hàm `Laps` của gói Go `chaos` làm theo thuật toán, và `Entropy` trả về ước lượng $\log(\ell_n/\ell_{n-1})$. Các số đếm nhiều nhất là $2^n$, và `Laps` từ chối $n > 62$, để chúng vừa trong $64$ bit.

```go file=examples/N10/chaos/chaos.go region=laps
type iv struct{ lo, hi float64 }
mk := func(a, b float64) iv { return iv{math.Min(a, b), math.Max(a, b)} }
count := map[iv]int64{{0, 1}: 1}
out := make([]int64, n)
for k := 0; k < n; k++ {
    next := map[iv]int64{}
    var total int64
    for j, m := range count {
        if j.lo < c && c < j.hi {
            next[mk(f(j.lo), f(c))] += m
            next[mk(f(j.hi), f(c))] += m
            total += 2 * m
        } else {
            next[mk(f(j.lo), f(j.hi))] += m
            total += m
        }
    }
    count, out[k] = next, total
}
return out, nil
```

Tại $\mu = 3.83$ nó cho $2, 4, 8, 14, 24, 40, 66, 108$, và tại $\mu = 3.9$ nó cho $2, 4, 8, 16, 30, 54, 96, 168$. Các tỉ số tiến tới $1.618$ và $1.716$. Tại $\mu = 3.2$, nơi tập hút là một chu trình $2$ điểm, nó cho $\ell(f^n) = 2n$, tăng quá chậm để có entropy dương.

Một phương pháp nhanh hơn cho họ logistic dùng dãy nhào trộn của @def:logi-kneading. Đặt $\theta_0 = 1$ và $\theta_i = \epsilon_1 \cdots \epsilon_i$, trong đó $\epsilon_i = 1$ nếu $f^i(c) < c$ và $\epsilon_i = -1$ nếu $f^i(c) > c$. Milnor và Thurston đã chứng minh rằng $h(f) = -\log t_*$, trong đó $t_*$ là không điểm nhỏ nhất trong $(0, 1)$ của $\sum_{i \ge 0} \theta_i t^i$, và $h(f) = 0$ nếu không có không điểm nào [@milnor1988]. @fig:chao-entropy-logistic dùng phương pháp này.

::: figure fig:chao-entropy-logistic {fig=n10-chao-entropy-logistic panels=1 width=0.8}
Entropy tô pô $h(f_\mu)$ với $3.4 \le \mu \le 4$, từ $400$ số hạng của chuỗi nhào trộn tại $301$ tham số. Nó bằng $0$ cho tới $\mu_\infty = 3.5699$, giới hạn của thác, rồi tăng tới $\log 2$ tại $\mu = 4$. Nó phẳng ở mức $\log \frac{1 + \sqrt5}{2}$ trên cửa sổ chu kỳ ba, cửa sổ này mở ra tại $1 + \sqrt8$. Tại $\mu = 3.7, 3.83, 3.9$ và $4$ các số khúc khớp với nó tới $10^{-3}$.
:::

Entropy không bao giờ giảm khi $\mu$ tăng. Dãy nhào trộn không giảm (@thm:logi-monotone-kneading), và entropy là một hàm đơn điệu của nó [@milnor1988]. Entropy bằng $0$ đúng cho tới $\mu_\infty$, nơi các chu kỳ là lũy thừa của $2$. Đây là một trường hợp của một định lý tổng quát, được phát biểu ở đây mà không chứng minh. Một ánh xạ liên tục của một khoảng có entropy dương khi và chỉ khi nó có một điểm tuần hoàn mà chu kỳ nguyên tố không phải là lũy thừa của $2$ [@demelo1993]. Theo @thm:logi-sharkovskii, một ánh xạ như vậy có các điểm có chu kỳ $2^k \cdot 3$ với mọi $k$ lớn.

::: check chk:chao-interval-entropy
1. Tìm $\ell(f^n)$ với $f(x) = x^2$ và với $f(x) = 1 - x$ trên $[0, 1]$, và entropy của mỗi ánh xạ.
2. Cho $f$ có $\ell(f) = 3$. Entropy lớn nhất mà @eq:chao-laps-sub cho phép là bao nhiêu?
3. Tại $\mu = 3.83$ tập hút là một chu trình $3$ điểm. Tại sao entropy vẫn dương?
:::
