---
title: Phổ của một toán tử compact
source: content/N7-functional-analysis/09-compact-fredholm/06-fred-spectrum.md
source_hash: "a211ad8c"
translator: agent
reviewed_by: ""
---

Trong mục này các vô hướng là số phức, và $X$ là một không gian Banach phức. Chương 8 đã định nghĩa phổ $\sigma(T)$ (@def:sptr-spectrum) và phổ điểm $\sigma_p(T)$ của nó, tập các trị riêng (@def:sptr-parts). Với một ma trận, $\sigma(T)$ là một tập hữu hạn các trị riêng. Với một toán tử compact, định lý luân phiên Fredholm cho một bức tranh gần như vậy.

::: theorem thm:fred-spectrum (Phổ của một toán tử compact)
Cho $X$ là một không gian Banach phức, và cho $T \in B(X)$ compact.

1. Mỗi $z \ne 0$ trong $\sigma(T)$ là một trị riêng của $T$, và không gian riêng $\ker(z - T)$ của nó hữu hạn chiều.
2. Với mỗi $\varepsilon > 0$, $T$ chỉ có hữu hạn trị riêng $z$ với $|z| \ge \varepsilon$. Vậy $\sigma(T)$ đếm được, và $0$ là điểm giới hạn duy nhất có thể có của nó.
3. Nếu $X$ vô hạn chiều, thì $0 \in \sigma(T)$.
:::

::: proof
1. Nếu $z - T$ là đơn ánh, thì nó là toàn ánh với nghịch đảo bị chặn theo @thm:fred-alternative, và $z \notin \sigma(T)$. Không gian riêng hữu hạn chiều theo @thm:fred-riesz.
2. Giả sử có các trị riêng phân biệt $z_1, z_2, \ldots$ với $|z_n| \ge \varepsilon$, và các vectơ riêng $x_n$ với $T x_n = z_n x_n$. Các $x_n$ độc lập tuyến tính. Nếu không, lấy $n$ nhỏ nhất với $x_n = \sum_{i<n} a_i x_i$. Áp dụng $T - z_n$: khi đó $0 = \sum_{i<n} a_i (z_i - z_n) x_i$, nên mọi $a_i = 0$, và $x_n = 0$, điều này sai. Đặt $E_n = \operatorname{span}(x_1, \dots, x_n)$. Mỗi $E_n$ đóng, vì nó hữu hạn chiều, và $E_{n-1} \ne E_n$. Ngoài ra $(z_n - T) E_n \subseteq E_{n-1}$, vì $(z_n - T) x_n = 0$. Theo @thm:nsp-riesz-lemma, có các $u_n \in E_n$ với $\lVert u_n \rVert = 1$ và $\operatorname{dist}(u_n, E_{n-1}) \ge \frac12$. Với $m < n$,
$$ T u_n - T u_m = z_n \Big( u_n - \frac{1}{z_n} \big( (z_n - T) u_n + T u_m \big) \Big) , $$
và vectơ trong ngoặc trong nằm trong $E_{n-1}$. Vậy $\lVert T u_n - T u_m \rVert \ge |z_n| / 2 \ge \varepsilon / 2$. Khi đó $(T u_n)$ không có dãy con hội tụ nào, trái với tính compact của $T$. Phần khác không của $\sigma(T)$ là hợp theo $k \ge 1$ của các tập hữu hạn các trị riêng với $|z| \ge 1/k$, nên nó đếm được.
3. Nếu $0 \notin \sigma(T)$, thì $I = T^{-1} T$ compact theo @prop:fred-ideal. Vậy hình cầu đơn vị đóng của $X$ compact, và $X$ hữu hạn chiều theo @cor:nsp-compact-ball.
:::

::: lean thm:fred-spectrum
:::

Vậy $\sigma(T)$ hoặc là một tập hữu hạn, hoặc là một dãy $z_n \to 0$ cùng với $0$. @fig:fred-spectrum cho thấy cả hai loại hình. Điểm $0$ có thể là một trị riêng với một không gian riêng vô hạn chiều, như với một toán tử hạng hữu hạn, hoặc hoàn toàn không là trị riêng.

::: figure fig:fred-spectrum {fig=n7-fred-spectrum width=0.95}
Phổ của hai toán tử compact trong mặt phẳng phức. Trái: các trị riêng $1/(n^2 \pi^2)$ của toán tử $K$ của sợi dây, trên nửa trục thực dương. Phải: các trị riêng $d_n = 0.85^n e^{i n \pi / 4}$ của toán tử đường chéo với các phần tử $d_n$ trên $\ell^2$, nằm trên một đường xoắn ốc. Trong cả hai trường hợp, các trị riêng chỉ tụ lại tại $0$.
:::

## Ba toán tử tích phân

::: proposition prop:fred-kernel-xy (Phổ của nhân $x y$)
Trên $L^2[0, 1]$, toán tử $A$ với nhân $x y$ có $\sigma(A) = \{ 0, \frac13 \}$. Không gian riêng của $\frac13$ được sinh bởi $x$, và không gian riêng của $0$ là tập các $f$ với $\int_0^1 y f(y) \, dy = 0$.
:::

::: proof
Với $f \in L^2[0, 1]$, $A f = c x$ với $c = \int_0^1 y f(y) \, dy$. Cho $A f = z f$ với $z \ne 0$ và $f \ne 0$. Khi đó $f = (c/z) x$ với $c \ne 0$, và $A x = \frac13 x$ cho $z = \frac13$. Theo @thm:fred-spectrum, $\sigma(A) \setminus \{0\} = \{\frac13\}$, và $0 \in \sigma(A)$. Không gian riêng của $0$ là tập các $f$ với $c = 0$.
:::

::: lean prop:fred-kernel-xy
:::

Giá trị ngoại lệ $\lambda = 3$ của Mục 9.1 là $1/z$ với trị riêng $z = \frac13$. Tổng quát, phương trình $f - \lambda T f = g$ là $(z - T) f = z g$ với $z = 1/\lambda$. Vậy nó có đúng một nghiệm với mỗi $g$, trừ khi $1/\lambda$ là một trị riêng của $T$. Theo @thm:fred-spectrum, các giá trị ngoại lệ này của $\lambda$ không có điểm giới hạn hữu hạn nào.

Với toán tử Volterra $V$ trên $L^2[0, 1]$, cho $V f = z f$ với $z \ne 0$. Khi đó $f = V f / z$ liên tục, nên $f$ khả vi liên tục, với $f' = f / z$ và $f(0) = 0$. Vậy $f = f(0) e^{x/z} = 0$, và $V$ không có trị riêng $z \ne 0$ nào. Theo @thm:fred-spectrum, $\sigma(V) = \{0\}$. Chương 8 đã tìm ra cùng phổ này từ công thức bán kính phổ (@prop:sptr-volterra).

Với toán tử $K$ của sợi dây, cho $K f = z f$ với $z \ne 0$ và $f \ne 0$. Nhân của $K$ liên tục, nên $K f$ liên tục với mỗi $f \in L^2[0, 1]$, và $f = K f / z$ cũng vậy. Theo Chương 3 (@sec:bop-examples), $u = K f$ là nghiệm của $-u'' = f$ với $u(0) = u(1) = 0$. Vậy $f = u / z$ khả vi hai lần, $-z f'' = f$, và $f(0) = f(1) = 0$. Cho $w$ là một số phức với $w^2 = -1/z$. Khi đó $f = a e^{w x} + b e^{-w x}$. Điều kiện $f(0) = 0$ cho $b = -a$, và $f(1) = 0$ cho $e^{2 w} = 1$, nên $w = i n \pi$ với một số nguyên $n \ne 0$. Do đó các trị riêng của $K$ là $1/(n^2 \pi^2)$ với $n \ge 1$, mỗi trị riêng có không gian riêng sinh bởi $\sin(n \pi x)$, và
$$ \sigma(K) = \Big\{ 0 \Big\} \cup \Big\{ \frac{1}{n^2 \pi^2} : n \ge 1 \Big\} . $$
Phương trình của sợi dây, $f - \lambda K f = g$, có đúng một nghiệm với mỗi $g$, trừ khi $\lambda = n^2 \pi^2$.

## Trị riêng tính bằng số

Các trị riêng của một toán tử tích phân với nhân đối xứng liên tục $k$ có thể tính được bằng các công thức cầu phương của Mục 9.5. Ma trận Nyström $k(x_i, x_j) w_j$ có cùng các trị riêng với ma trận đối xứng có các phần tử $\sqrt{w_i} \, k(x_i, x_j) \sqrt{w_j}$, vì hai ma trận này đồng dạng qua ma trận đường chéo của các $\sqrt{w_i}$. Phương pháp Jacobi tìm các trị riêng của một ma trận đối xứng bằng các phép quay trong các mặt phẳng tọa độ. Mỗi phép quay đặt một phần tử ngoài đường chéo bằng $0$.

::: algorithm alg:fred-eigen (Trị riêng của một toán tử tích phân đã rời rạc hóa)
1. cho một nhân đối xứng liên tục $k$ và một công thức cầu phương với các nút $x_i$ và các trọng số dương $w_i$
2. lập ma trận đối xứng $a_{ij} = \sqrt{w_i} \, k(x_i, x_j) \sqrt{w_j}$
3. lặp lại các phép quay Jacobi trên mọi cặp $p < q$ cho tới khi các phần tử ngoài đường chéo bằng $0$ trong phạm vi độ chính xác máy
4. trả về các phần tử đường chéo theo thứ tự giảm dần
:::

```go file=examples/N7/fredholm/fredholm.go region=eigen
n := len(r.X)
a := make([][]float64, n)
for i := range n {
    a[i] = make([]float64, n)
    for j := range n {
        a[i][j] = math.Sqrt(r.W[i]) * k(r.X[i], r.X[j]) * math.Sqrt(r.W[j])
    }
}
for sweep := 0; sweep < 100; sweep++ {
    off := 0.0
    for p := range n {
        for q := p + 1; q < n; q++ {
            off += a[p][q] * a[p][q]
        }
    }
    if off < 1e-30 {
        break
    }
    for p := range n {
        for q := p + 1; q < n; q++ {
            if a[p][q] == 0 {
                continue
            }
            theta := (a[q][q] - a[p][p]) / (2 * a[p][q])
            t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
            if theta < 0 {
                t = -t
            }
            c := 1 / math.Sqrt(t*t+1)
            s := t * c
            for i := range n {
                aip, aiq := a[i][p], a[i][q]
                a[i][p], a[i][q] = c*aip-s*aiq, s*aip+c*aiq
            }
            for j := range n {
                apj, aqj := a[p][j], a[q][j]
                a[p][j], a[q][j] = c*apj-s*aqj, s*apj+c*aqj
            }
        }
    }
}
ev := make([]float64, n)
for i := range n {
    ev[i] = a[i][i]
}
slices.Sort(ev)
slices.Reverse(ev)
```

Với công thức hình thang trên $n$ nút, ma trận cho nhân $x y$ có hạng $1$, và trị riêng khác không của nó là $\sum_j w_j x_j^2 = \frac13 + \frac{h^2}{6}$. Chương trình cho $0.33539095$, $0.33335034$ và $0.33333350$ với $n = 10$, $100$ và $1000$. Với nhân của $K$ trên $101$ nút, bốn trị riêng lớn nhất là $0.101330$, $0.025339$, $0.011266$ và $0.006341$. Các giá trị đúng $1/(n^2 \pi^2)$ là $0.101321$, $0.025330$, $0.011258$ và $0.006333$.

::: check chk:fred-spectrum
1. Phổ của một toán tử compact có thể là $\{0\} \cup \{1/n : n \ge 1\}$ không? Có thể là đoạn $[0, 1]$ không?
2. Cho $T$ compact với $T^2 = T$. Phổ $\sigma(T)$ có thể là gì, và số chiều của ảnh của $T$ là bao nhiêu?
3. Với những $\lambda$ nào thì phương trình $f - \lambda K f = \sin(\pi x)$ không có nghiệm?
:::
