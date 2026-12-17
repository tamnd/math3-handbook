---
title: Tính trơn
source: content/N10-dynamical-systems/03-stable-manifolds/03-stm-smoothness.md
source_hash: "5a71849c"
translator: agent
reviewed_by: ""
---

Đồ thị của @thm:stm-unstable-manifold là Lipschitz, nhưng một ánh xạ $C^1$ phải có một đa tạp không ổn định $C^1$, tiếp xúc với $E^u$ tại $p$. Để chứng minh điều này, ta cho $f$ tác động lên các mặt phẳng tiếp xúc cũng như lên các điểm. Đạo hàm $Df(x)$ biến một mặt phẳng trong nón không ổn định thành một mặt phẳng khác như vậy, và tác động này cũng là một ánh xạ co. Lập luận cần một bổ đề về các ánh xạ co phụ thuộc vào một tham số.

::: theorem thm:stm-smooth (Đa tạp không ổn định trơn)
Trong @thm:stm-unstable-manifold, ánh xạ $\sigma$ thuộc lớp $C^1$, và $D\sigma(0) = 0$, nên tập không ổn định địa phương là một đĩa $C^1$ tiếp xúc với $E^u$ tại $p$. Nếu $f$ thuộc lớp $C^k$, $1 \le k \le \infty$, thì $\sigma$ thuộc lớp $C^k$. Điều tương tự đúng cho tập ổn định địa phương, đó là một đĩa $C^k$ tiếp xúc với $E^s$ tại $p$.
:::

Tập $W^u_{B_r}(p)$ là *đa tạp không ổn định địa phương* $W^u_{\mathrm{loc}}(p)$ của $p$, và $W^s_{\mathrm{loc}}(p) = W^s_{B_r}(p)$ là đa tạp ổn định địa phương của nó. Theo @thm:stm-unstable-manifold, các quỹ đạo lùi trong $W^u_{\mathrm{loc}}(p)$ dần tới $p$, nên @prop:stm-global áp dụng được và
$$ W^u(p) = \bigcup_{k \ge 0} f^k\big( W^u_{\mathrm{loc}}(p) \big) , \qquad W^s(p) = \bigcup_{k \ge 0} f^{-k}\big( W^s_{\mathrm{loc}}(p) \big) . $$ {#eq:stm-global-manifolds}
Mỗi $f^k(W^u_{\mathrm{loc}}(p))$ là một đĩa $C^k$ có số chiều bằng số chiều của $E^u$, và mỗi đĩa chứa đĩa đứng trước. Hợp này là *đa tạp không ổn định* của $p$, như trong N4. Nó là một ảnh một đối một của $E^u$ qua một ánh xạ trơn có đạo hàm đơn ánh, nhưng nó có thể quay lại gần chính nó tùy ý, nên nó không nhất thiết là một tập con đóng hay một đồ thị.

## Ánh xạ co theo thớ

::: lemma lem:stm-fiber-contraction (Ánh xạ co theo thớ)
Cho $X$ và $Y$ là các không gian mêtric đầy đủ, cho $T \colon X \to X$ là một ánh xạ co với điểm bất động $x^*$, và cho $S \colon X \times Y \to Y$ thỏa $d(S(x, y), S(x, y')) \le \kappa \, d(y, y')$ với mọi $x, y, y'$, với $\kappa < 1$. Cho $y^*$ là điểm bất động của $S(x^*, \cdot)$, và giả sử $x \mapsto S(x, y^*)$ liên tục tại $x^*$. Khi đó mọi quỹ đạo của $\Phi(x, y) = (T(x), S(x, y))$ hội tụ tới $(x^*, y^*)$.
:::

::: proof
Cho $(x_k, y_k) = \Phi^k(x_0, y_0)$, nên $x_k \to x^*$, và cho $e_k = d(y_k, y^*)$ và $\eta_k = d(S(x_k, y^*), S(x^*, y^*))$, đại lượng này dần tới $0$. Theo bất đẳng thức tam giác
$$ e_{k+1} \le d\big( S(x_k, y_k), S(x_k, y^*) \big) + d\big( S(x_k, y^*), y^* \big) \le \kappa e_k + \eta_k . $$
Vậy $e_k \le e_0 + \sup_j \eta_j / (1 - \kappa)$ bị chặn, và với $e = \limsup e_k$, bất đẳng thức cho $e \le \kappa e$, nên $e = 0$.
:::

Bổ đề không đòi hỏi $\Phi$ là một ánh xạ co của $X \times Y$, điều không nhất thiết đúng, vì $S$ có thể phụ thuộc vào $x$ theo một cách chỉ liên tục.

## Chứng minh tính trơn

::: proof (của @thm:stm-smooth với $k = 1$)
Lấy $\tilde f = A + \tilde F$ từ chứng minh của @thm:stm-unstable-manifold. Theo chứng minh của @prop:hgr-cutoff, $\tilde F$ là $C^1$ với $\lVert D\tilde F(x) \rVert \le \delta$, và $D\tilde F$ triệt tiêu ngoài một quả cầu, nên nó liên tục đều. Chỉ cần chứng minh rằng $\sigma^*$ là $C^1$.

*Các mặt phẳng.* Cho $L$ là tập các ánh xạ tuyến tính $P \colon E^u \to E^s$ với $\lVert P \rVert \le 1$, và cho $E$ tuyến tính với $\lVert E \rVert \le \delta$. Chứng minh của @lem:stm-graph-image chỉ dùng tính bị chặn của $F$ trong câu cuối của nó. Áp dụng cho ánh xạ tuyến tính $A + E$ thay cho $f$, nó cho thấy $A + E$ biến đồ thị của $P \in L$ lên đồ thị của một ánh xạ tuyến tính, mà ta viết là $(A + E)_* P \in L$. Ước lượng trong chứng minh của @prop:stm-global-graph, lấy trên quả cầu đơn vị của $E^u$, cho $\lVert (A + E)_* P - (A + E)_* Q \rVert \le (\lambda + 2\delta) \lVert P - Q \rVert$.

*Ánh xạ co theo thớ.* Cho $\Lambda$ là không gian các ánh xạ liên tục từ $E^u$ vào $L$ với khoảng cách đều, một không gian đầy đủ. Với $\sigma \in \Sigma$ và $P \in \Lambda$, cho
$$ S(\sigma, P)(c) = D\tilde f(x)_* \, P(a) , \qquad a = g^{-1}(c) , \quad x = a + \sigma(a) , $$ {#eq:stm-plane-transform}
trong đó $g$ là ánh xạ của @lem:stm-graph-image cho $\sigma$. Vậy $S$ chuyển mặt phẳng tại điểm $x$ của đồ thị của $\sigma$ thành một mặt phẳng tại $f(x)$. Nó là một ánh xạ co theo $P$ với hằng số $\lambda + 2\delta$. Nó liên tục theo $\sigma$: với $\sigma, \tau \in \Sigma$, hai ánh xạ $g$ sai khác nhau không quá $\delta d(\sigma, \tau)$, nên theo @lem:stm-graph-image, các nghịch đảo của chúng sai khác nhau không quá $\mu^{-1} \delta d(\sigma, \tau)$, và $D\tilde F$ liên tục đều. Theo @lem:stm-fiber-contraction, quỹ đạo của $(0, 0)$ dưới $\Phi(\sigma, P) = (\Gamma\sigma, S(\sigma, P))$ hội tụ tới $(\sigma^*, P^*)$.

*Các đạo hàm.* Cho $(\sigma_j, P_j) = \Phi^j(0, 0)$. Ta chứng minh bằng quy nạp rằng $\sigma_j$ là $C^1$ với $D\sigma_j = P_j$, điều này đúng với $j = 0$. Giả sử nó đúng với $j$. Ánh xạ $g(a) = \tilde f_u(a + \sigma_j(a))$ có đạo hàm $A_u + D\tilde F_u(x)(I + P_j(a))$, đạo hàm này khả nghịch vì $\lVert A_u^{-1} D\tilde F_u(x)(I + P_j(a)) \rVert \le \lambda \delta < 1$. Vậy $g^{-1}$ là $C^1$ theo @thm:bder-inverse-function, và $\sigma_{j+1} = \tilde f_s \circ (I + \sigma_j) \circ g^{-1}$ là $C^1$. Đồ thị của nó là $\tilde f(\text{đồ thị } \sigma_j)$. Mặt phẳng tiếp xúc của đồ thị đó tại $\tilde f(x)$ là ảnh dưới $D\tilde f(x)$ của mặt phẳng tiếp xúc tại $x$, đó là đồ thị của $P_j(a)$. Vậy $D\sigma_{j+1} = P_{j+1}$ theo @eq:stm-plane-transform.

Do đó $\sigma_j \to \sigma^*$ và $D\sigma_j \to P^*$ đều. Một giới hạn đều của các ánh xạ $C^1$ có đạo hàm hội tụ đều là $C^1$, với giới hạn của các đạo hàm làm đạo hàm của nó; đây là @prop:nsp-derivative-limit, chứng minh của nó bằng bất đẳng thức giá trị trung bình dùng được trong nhiều biến. Vậy $\sigma^*$ là $C^1$ với $D\sigma^* = P^*$. Tại $c = 0$ ta có $x = 0$ và $D\tilde f(0) = A$, nên $P^*(0) = A_* P^*(0) = A_s P^*(0) A_u^{-1}$. Ánh xạ $P \mapsto A_s P A_u^{-1}$ có hằng số $\lambda^2 < 1$, nên điểm bất động duy nhất của nó là $0$, và $D\sigma^*(0) = 0$.
:::

Với $k \ge 2$, người ta thêm các đạo hàm cấp tới $k$ làm các thớ tiếp theo, mỗi thớ chịu tác động của một ánh xạ co có hằng số liên quan đến $\lambda^{k}$ và các đạo hàm cấp thấp hơn. Chi tiết có trong [@hirsch1977] và [@palis1982]; ta dùng kết quả này mà không chứng minh. Với đa tạp ổn định, áp dụng tất cả điều này cho $f^{-1}$.

Một đa tạp không ổn định một chiều có thể được tính từ @thm:stm-smooth. Gần $p$, nó là một đường cong tiếp xúc với vectơ riêng không ổn định $v$, nên một đoạn ngắn từ $p + s_0 v$ tới $f(p + s_0 v)$ nằm cách nó trong phạm vi $O(s_0^2)$. Các lần lặp của *đoạn cơ bản* này phủ nhánh của $W^u(p)$ ở phía của $v$, theo @eq:stm-global-manifolds, và sai số co lại khi đoạn được đẩy ra xa, vì phần ổn định của một hiệu bị co.

::: algorithm alg:stm-unstable (Một nhánh của một đa tạp không ổn định)
1. đầu vào: một ánh xạ phẳng $f$, một điểm yên ngựa $p$ với trị riêng không ổn định $\mu$ và vectơ riêng đơn vị $v$, một điểm bắt đầu $s_0$, một khoảng cách $h$, một số $m$ mảnh; nếu $\mu < 0$ thì thay $f$ bằng $f \circ f$
2. $a \leftarrow p + s_0 v$, $b \leftarrow f(a)$, và cho $z(t) = a + t(b - a)$ với $t \in [0, 1]$
3. với $k = 0, \dots, m - 1$: tính $f^k(z(0))$ và $f^k(z(1))$; chia đôi mỗi khoảng tham số $[t_0, t_1]$ trong khi $|f^k(z(t_0)) - f^k(z(t_1))| > h$; nối thêm các điểm $f^k(z(t))$ theo thứ tự của $t$
4. trả về đường gấp khúc, chạy từ $a$ dọc theo nhánh của $W^u(p)$ đi qua $a$
:::

```go file=examples/N10/manifold/manifold.go region=unstable
a := Vec{p[0] + s0*v[0], p[1] + s0*v[1]}
b := g(a)
seg := func(t float64) Vec { return Vec{a[0] + t*(b[0]-a[0]), a[1] + t*(b[1]-a[1])} }
iter := func(z Vec, k int) Vec {
    for i := 0; i < k; i++ {
        z = g(z)
    }
    return z
}
curve := []Vec{a}
for k := 0; k < pieces; k++ {
    // stack of parameter intervals, processed left to right
    type item struct {
        t0, t1 float64
        z0, z1 Vec
        depth  int
    }
    z0, z1 := iter(seg(0), k), iter(seg(1), k)
    stack := []item{{0, 1, z0, z1, 0}}
    for len(stack) > 0 {
        it := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if Dist(it.z0, it.z1) > h && it.depth < maxDepth {
            tm := (it.t0 + it.t1) / 2
            zm := iter(seg(tm), k)
            stack = append(stack, item{tm, it.t1, zm, it.z1, it.depth + 1},
                item{it.t0, tm, it.z0, zm, it.depth + 1})
            continue
        }
        curve = append(curve, it.z1)
    }
}
return curve, nil
```

Các mảnh nối với nhau chính xác, vì điểm cuối $f^k(b)$ của một mảnh là điểm đầu $f^{k+1}(a)$ của mảnh tiếp theo. Mỗi điểm mới tốn $k$ lần tính $f$, nên chi phí của mảnh thứ $k$ tăng theo $k$ và theo độ dài của nó. Gói này kiểm tra phương pháp trên nghịch đảo của ánh xạ của @prop:stm-parabola, và tìm được đa tạp không ổn định $y = x^2$ của nó với sai số trong phạm vi $10^{-6}$. Nó cũng kiểm tra phương pháp trên ánh xạ Hénon, ở đó các ảnh của các điểm lấy mẫu nằm cách đường cong trong phạm vi $3 \cdot 10^{-3}$. @fig:stm-opening được vẽ theo cách này.

::: check chk:stm-smoothness
1. Với $E = 0$, chứng minh rằng $A_* P = A_s P A_u^{-1}$, và tìm các lần lặp $(A_*)^j P$.
2. Vì sao @alg:stm-unstable dùng $f \circ f$ khi $\mu < 0$?
3. Parabol $y = x^2$ là đa tạp ổn định của @eq:stm-parabola-map. Kiểm tra trực tiếp rằng nó tiếp xúc với $E^s$ tại $0$, và cho đa tạp không ổn định toàn cục.
:::
