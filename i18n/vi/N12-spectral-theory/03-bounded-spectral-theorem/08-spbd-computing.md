---
title: "Tính các độ đo phổ"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/08-spbd-computing.md
source_hash: "3e3056e9"
translator: agent
reviewed_by: ""
---

Độ đo phổ của một vectơ được xác định bởi các mômen $m_k = \langle x, A^k x \rangle = \int \lambda^k \, d\mu_x$ của nó, vì các đa thức trù mật trong $C(\sigma(A))$. Các mômen chỉ cần các tích $A v$. Với $-\Delta$ và $\delta_0$, chúng là các số nguyên.

::: algorithm alg:spbd-moments (Các mômen của một độ đo phổ)
1. đầu vào: một cách tính $A v$, một vectơ $x$ và số $k$
2. đặt $v = x$
3. với $j = 0, \dots, k$: đặt $m_j = \langle x, v \rangle$ và $v = A v$
4. trả về $m_0, \dots, m_k$
:::

```go file=examples/N12/spectralmeasure/spectralmeasure.go region=moments
for j := 0; j <= k; j++ {
    m[j] = u[l] // <delta_0, A^j delta_0>
    for i := 1; i < 2*l; i++ {
        v[i] = 2*u[i] - u[i-1] - u[i+1] // (A u)(n) = 2u(n) - u(n-1) - u(n+1)
    }
    u, v = v, u
}
```

Vectơ $A^j \delta_0$ có giá trong $[-j, j]$, nên một cửa sổ gồm $2k + 3$ phần tử là chính xác, và các phần tử của nó nhiều nhất là $4^j$, nên số nguyên 64 bit là chính xác với $k \le 30$. Đầu ra là $1, 2, 6, 20, 70, 252, \dots$, các hệ số nhị thức trung tâm $\binom{2k}{k}$. Để thấy vì sao, viết $A = 2 - S - S^{-1} = -S^{-1} (1 - S)^2$ với phép dịch $S$. Khi đó $A^k = (-1)^k S^{-k} (1 - S)^{2k}$, và hệ số của $S^0$ là $(-1)^k$ nhân với hệ số $(-1)^k \binom{2k}{k}$ của $S^k$ trong $(1 - S)^{2k}$. Vậy
$$ \int_0^4 \lambda^k \, \frac{d\lambda}{\pi \sqrt{\lambda (4 - \lambda)}} = \binom{2k}{k} . $$ {#eq:spbd-central-binomial}
Các kiểm thử kiểm tra điều này với $k \le 30$. Tuy vậy, các mômen là một cách kém để khôi phục một độ đo: ánh xạ từ một độ đo tới các mômen của nó có điều kiện xấu, và các ma trận Hankel $(m_{i+j})$ có số điều kiện tăng theo hàm mũ. Quá trình Lanczos thay vào đó làm việc với các vectơ trực chuẩn.

## Quá trình Lanczos

Phép Gram-Schmidt áp dụng cho $x, A x, A^2 x, \dots$ cho các vectơ trực chuẩn $q_1, q_2, \dots$ mà $j$ vectơ đầu sinh ra không gian con Krylov $\operatorname{span} \{x, \dots, A^{j-1} x\}$. Vì $A$ tự liên hợp, $\langle q_i, A q_j \rangle = \langle A q_i, q_j \rangle = 0$ với $i + 1 < j$, vì $A q_i$ nằm trong bao tuyến tính của $q_1, \dots, q_{i+1}$. Vậy $A q_j$ là một tổ hợp chỉ của $q_{j-1}, q_j, q_{j+1}$:
$$ A q_j = \beta_{j-1} q_{j-1} + \alpha_j q_j + \beta_j q_{j+1} , $$ {#eq:spbd-three-term}
với $\alpha_j = \langle q_j, A q_j \rangle$ thực và $\beta_j > 0$. Với $Q_N = (q_1, \dots, q_N)$ và ma trận Jacobi $J_N$, ba đường chéo với $\alpha_1, \dots, \alpha_N$ trên đường chéo và $\beta_1, \dots, \beta_{N-1}$ ở bên cạnh nó, hệ thức này trở thành
$$ A Q_N = Q_N J_N + \beta_N q_{N+1} e_N^T . $$ {#eq:spbd-lanczos-matrix}
Các $q_j$ là một cơ sở trực chuẩn của không gian con cyclic $\mathcal{H}_x$ của @sec:spbd-multiplication, và trong cơ sở này $A$ thu hẹp lên $\mathcal{H}_x$ là ma trận Jacobi vô hạn.

::: algorithm alg:spbd-lanczos (Quá trình Lanczos với trực giao hóa lại đầy đủ)
1. đầu vào: một cách tính $A v$, một vectơ $x \ne 0$ và số bước $N$
2. đặt $q_1 = x / \lVert x \rVert$
3. với $j = 1, \dots, N$: đặt $w = A q_j$ và $\alpha_j = \langle q_j, w \rangle$; trừ khỏi $w$ các thành phần của nó dọc theo $q_1, \dots, q_j$, hai lần; nếu $j < N$, đặt $\beta_j = \lVert w \rVert$, dừng và báo quá trình bị ngắt nếu $\beta_j = 0$, và đặt $q_{j+1} = w / \beta_j$
4. trả về $\alpha_1, \dots, \alpha_N$ và $\beta_1, \dots, \beta_{N-1}$
:::

```go file=examples/N12/spectralmeasure/spectralmeasure.go region=lanczos
for j := 0; j < n; j++ {
    q = append(q, append([]float64(nil), v...))
    a(v, w) // w = A q_j
    alpha = append(alpha, dot(v, w))
    // subtract from w its components along q_1, ..., q_j, twice (full Gram-Schmidt);
    // in exact arithmetic this leaves A q_j - alpha_j q_j - beta_{j-1} q_{j-1}
    for pass := 0; pass < 2; pass++ {
        for _, p := range q {
            c := dot(p, w)
            for i := range w {
                w[i] -= c * p[i]
            }
        }
    }
    if j == n-1 {
        break
    }
    b := norm(w)
    if b < 1e-13*math.Max(1, math.Abs(alpha[j])) {
        return alpha, beta, ErrBreakdown
    }
    beta = append(beta, b)
    for i := range v {
        v[i] = w[i] / b
    }
}
```

Trong số học chính xác, chỉ cần trừ đi $q_{j-1}$ và $q_j$. Trong dấu phẩy động, các $q_j$ khi đó mất tính trực giao, và các bản sao của những trị riêng đã hội tụ xuất hiện trong $J_N$. Việc trừ đi mọi vectơ trước đó hai lần tốn $O(N^2)$ tích trong và giữ chúng trực chuẩn tới mức sai số làm tròn. Quá trình bị ngắt có nghĩa là $\mathcal{H}_x$ có số chiều $j$, nên $\mu_x$ có $j$ nguyên tử.

::: proposition prop:spbd-gauss-quadrature (Quá trình Lanczos cho công thức Gauss)
Cho $\lVert x \rVert = 1$, và cho $N$ bước chạy mà không bị ngắt. Khi đó
$$ \langle x, p(A) x \rangle = \langle e_1, p(J_N) e_1 \rangle = \sum_{k=1}^{N} w_k \, p(\theta_k) $$ {#eq:spbd-gauss}
với mọi đa thức $p$ bậc nhiều nhất $2N - 1$. Ở đây $\theta_k$ là các trị riêng của $J_N$ và $w_k = |v_k(1)|^2$ là bình phương thành phần thứ nhất của các vectơ riêng đơn vị $v_k$ của nó.
:::

::: proof
Cho $r_N = A q_N - \alpha_N q_N - \beta_{N-1} q_{N-1}$. Khi đó $A Q_N = Q_N J_N + r_N e_N^T$, và $r_N$ trực giao với $q_1, \dots, q_N$. Nếu $r_N \ne 0$, nó là $\beta_N q_{N+1}$. Nếu $r_N = 0$, không gian con Krylov bất biến đối với $A$, và lập luận dưới đây vẫn đúng nguyên văn. Trước hết, $A^j x = Q_N J_N^j e_1$ với $j \le N - 1$. Điều này đúng với $j = 0$, vì $x = q_1$. Nếu nó đúng với $j \le N - 2$, thì $A^{j+1} x = Q_N J_N^{j+1} e_1 + r_N e_N^T J_N^j e_1$, và $e_N^T J_N^j e_1 = 0$, vì $J_N^j$ không có phần tử khác không nào cách đường chéo quá $j$ vị trí. Cùng phép tính đó với $j = N - 1$ cho $A^N x = Q_N J_N^N e_1 + c \, r_N$ với một số $c$. Bây giờ cho $a \le N - 1$ và $b \le N$. Vì $Q_N^* Q_N = I$ và $r_N$ trực giao với ảnh của $Q_N$,
$$ \langle x, A^{a+b} x \rangle = \langle A^a x, A^b x \rangle = \langle Q_N J_N^a e_1, Q_N J_N^b e_1 \rangle = \langle e_1, J_N^{a+b} e_1 \rangle . $$
Mọi bậc tới $2N - 1$ đều là một tổng $a + b$ như vậy. Đẳng thức thứ hai của @eq:spbd-gauss là $J_N = \sum_k \theta_k v_k v_k^T$.
:::

Vậy các nút $\theta_k$ và các trọng số $w_k$ là công thức Gauss của $\mu_x$, tính từ $J_N$ như Golub và Welsch đã đề xuất [@golub1969]. Công thức này là một độ đo rời rạc gồm $N$ nguyên tử có cùng $2N$ mômen đầu tiên với $\mu_x$, một phiên bản hữu hạn của độ đo phổ.

::: example ex:spbd-lanczos-laplacian
Với $-\Delta$ và $\delta_0$, $q_1 = \delta_0$ và $A q_1 = 2 \delta_0 - (\delta_1 + \delta_{-1})$, nên $\alpha_1 = 2$, $\beta_1 = \sqrt 2$ và $q_2 = -(\delta_1 + \delta_{-1}) / \sqrt 2$. Tiếp tục, $q_j = (-1)^{j-1} (\delta_{j-1} + \delta_{1-j}) / \sqrt 2$, $\alpha_j = 2$ và $\beta_j = 1$ với $j \ge 2$. Các trị riêng của $J_N$ là các nút $2 - 2 \cos \frac{(2k - 1)\pi}{2N}$ với các trọng số $\frac1N$, công thức Gauss-Chebyshev cho luật arcsin (@fig:spbd-quadrature). Các kiểm thử kiểm tra các nút và trọng số này tới $10^{-12}$ với $N = 5, 10, 20$, và kiểm tra rằng công thức cho $\binom{2k}{k}$ với sai số tương đối $10^{-12}$ khi $k < 2N$.
:::

::: figure fig:spbd-quadrature {fig=n12-spbd-quadrature width=0.95}
Các nút Gauss của quá trình Lanczos cho $-\Delta$ và $\delta_0$ sau $N = 5$, $10$ và $20$ bước, trên ba hàng bên dưới mật độ arcsin. Mỗi nút mang trọng số $\frac1N$, và các nút dồn về $0$ và $4$ giống như mật độ.
:::

::: pitfall
Các trọng số $w_k$ không phải là khối lượng mà $\mu_x$ gán cho các tập nào đó. Công thức khớp các mômen của $\mu_x$ tới bậc $2N - 1$, không khớp các giá trị của hàm phân phối của nó. Với luật arcsin, hàm $\lambda \mapsto \mu_x((-\infty, \lambda])$ của công thức là một hàm bậc thang có các bậc cao $\frac1N$, và chỉ gần hàm đúng với sai số $O(\frac1N)$.
:::

::: check chk:spbd-computing
1. Tìm $\alpha_1$ và $\beta_1$ với $A = \operatorname{diag}(1, 2, 3)$ và $x = (1, 1, 1) / \sqrt 3$.
2. Quá trình Lanczos bị ngắt sau bao nhiêu bước với $A = \operatorname{diag}(1, 1, 2)$ và $x = (1, 1, 1)$?
:::
