---
title: "Bộ nhớ hạn chế"
source: content/C4-optimization/08-newton-quasi-newton/05-qnwt-lbfgs.md
source_hash: "96af52f6"
translator: agent
reviewed_by: ""
---

Với $n$ từ $10^4$ đến $10^8$, ma trận đặc $H_k$ của BFGS không vừa bộ nhớ, hoặc khối lượng tính $O(n^2)$ mỗi bước của nó quá lớn. Phương pháp bộ nhớ hạn chế thay vào đó giữ một vài vectơ.

::: definition def:qnwt-lbfgs (L-BFGS)
Cho $m \ge 1$ là bộ nhớ. **L-BFGS** giữ $m$ cặp cuối cùng $(s_i, y_i)$, $i = k-m, \dots, k-1$, và đi bước $p_k = -H_k \nabla f(x_k)$, trong đó $H_k$ là kết quả của các cập nhật BFGS @eq:qnwt-bfgs-h của $H_k^0 = \gamma_k I$ bằng các cặp này, cặp cũ nhất trước, với
$$ \gamma_k = \frac{s_{k-1}^{\mathsf T} y_{k-1}}{y_{k-1}^{\mathsf T} y_{k-1}} . $$ {#eq:qnwt-gamma}
Ma trận $H_k$ không bao giờ được lập ra.
:::

::: lean def:qnwt-lbfgs
:::

Phương pháp này là của Nocedal [@nocedal1980]. Số $\gamma_k$ ước lượng nghịch đảo của độ cong dọc theo bước cuối [@nocedal2006, eq. (7.20)]. Mỗi $H_k$ lại bắt đầu từ $\gamma_k I$, nên thông tin của các cặp cũ hơn $m$ bước bị mất.

## Phép đệ quy hai vòng

::: proposition prop:qnwt-two-loop (Phép đệ quy hai vòng) {lean="none: chứng minh rằng hai vòng lặp cho tích cần một phép quy nạp dài trên các cặp được lưu"}
Cho $(s_i, y_i)$, $i = 1, \dots, m$, là các cặp với $s_i^{\mathsf T} y_i > 0$, cặp cũ nhất trước, cho $\sigma_i = 1/(y_i^{\mathsf T} s_i)$, và cho $H$ là kết quả của các cập nhật @eq:qnwt-bfgs-h của $\gamma I$ bằng các cặp theo thứ tự này. Với $g \in \mathbb{R}^n$ đặt $q_m = g$ và, với $i = m, \dots, 1$,
$$ a_i = \sigma_i s_i^{\mathsf T} q_i , \qquad q_{i-1} = q_i - a_i y_i . $$
Sau đó đặt $r_0 = \gamma q_0$ và, với $i = 1, \dots, m$, $r_i = r_{i-1} + (a_i - \sigma_i y_i^{\mathsf T} r_{i-1}) s_i$. Khi đó $r_m = H g$. Khi các số $\sigma_i$ được lưu, phép đệ quy cần $4mn + n + 2m$ phép nhân.
:::

Sau đây là kế hoạch chứng minh. Viết $V_i = I - \sigma_i y_i s_i^{\mathsf T}$, để cập nhật bằng cặp $i$ là $H \mapsto V_i^{\mathsf T} H V_i + \sigma_i s_i s_i^{\mathsf T}$. Khai triển $m$ cập nhật:
$$ H = V_m^{\mathsf T} \cdots V_1^{\mathsf T} (\gamma I) V_1 \cdots V_m + \sum_{i=1}^m \sigma_i V_m^{\mathsf T} \cdots V_{i+1}^{\mathsf T} s_i s_i^{\mathsf T} V_{i+1} \cdots V_m . $$
Vì $V_i q = q - (\sigma_i s_i^{\mathsf T} q) y_i$, vòng thứ nhất tính $q_{i-1} = V_i \cdots V_m g$, và $a_i$ là thừa số $\sigma_i s_i^{\mathsf T} V_{i+1} \cdots V_m g$ của số hạng $i$. Vì $V_i^{\mathsf T} r = r - (\sigma_i y_i^{\mathsf T} r) s_i$, vòng thứ hai lập $r_i = V_i^{\mathsf T} r_{i-1} + a_i s_i$. Nó áp dụng các thừa số từ trong ra ngoài và cộng mỗi số hạng khi tới nó. Mỗi bước vòng lặp cần $2n + 1$ phép nhân và phép co giãn cần $n$. @exr:qnwt-two-loop-proof yêu cầu viết chi tiết. `TestTwoLoop` so sánh phép đệ quy với ba cập nhật tường minh của $\gamma I$ trong $\mathbb{R}^3$ và thấy chúng khớp tới $10^{-12}$.

::: algorithm alg:qnwt-lbfgs (L-BFGS) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và gradient của nó, một điểm xuất phát $x_0$, bộ nhớ $m$ và một dung sai $\varepsilon$.
1. đặt $x = x_0$ và $g = \nabla f(x)$, chưa lưu cặp nào
2. trong khi $\lVert g \rVert \ge \varepsilon$:
3. | tính $r = H g$ bằng @prop:qnwt-two-loop với $\gamma$ của @eq:qnwt-gamma ($\gamma = 1$ khi chưa có cặp nào), và đặt $p = -r$
4. | tìm $t$ bằng @alg:qnwt-wolfe-search với $c_1 = 10^{-4}$ và $c_2 = 0.9$
5. | đặt $s = tp$, $x = x + s$, $y = \nabla f(x) - g$ và $g = \nabla f(x)$
6. | lưu $(s, y)$; nếu có hơn $m$ cặp được lưu, bỏ cặp cũ nhất
7. trả về $x$
:::

Hàm `TwoLoop` làm dòng 3. Nó tính lại $y_i^{\mathsf T} s_i$ trong mỗi vòng thay vì lưu $\sigma_i$:

```go file=examples/C4/newton/newton.go region=two-loop
q := append([]float64(nil), g...)
m := len(S)
a := make([]float64, m)
for i := m - 1; i >= 0; i-- { // newest pair first
    a[i] = convex.Dot(S[i], q) / convex.Dot(Y[i], S[i])
    q = axpy(q, -a[i], Y[i])
}
gamma := 1.0
if m > 0 {
    gamma = convex.Dot(S[m-1], Y[m-1]) / convex.Dot(Y[m-1], Y[m-1])
}
r := axpy(make([]float64, len(q)), gamma, q) // r = H_0 q
// oldest pair first
for i := 0; i < m; i++ {
    b := convex.Dot(Y[i], r) / convex.Dot(Y[i], S[i])
    r = axpy(r, a[i]-b, S[i])
}
return r
```

Theo điều kiện Wolfe mỗi cặp mới có $s^{\mathsf T} y > 0$, nên theo @prop:qnwt-bfgs-positive mọi $H_k$ đều xác định dương và mọi $p_k$ đều là một [[descent-direction|hướng giảm]].

## Một bài toán lớn

Lấy hồi quy logistic chính quy hóa ridge
$$ f(w) = \frac{1}{N} \sum_{i=1}^N \log \big( 1 + e^{-b_i a_i^{\mathsf T} w} \big) + \frac{\lambda}{2} \lVert w \rVert^2 $$
với $N = 2000$ mẫu $a_i \in \mathbb{R}^n$, $n = 10\,000$ đặc trưng, $20$ phần tử khác không mỗi mẫu, nhãn $b_i = \pm 1$ và $\lambda = 10^{-3}$. Từ $w = 0$ tới $\lVert \nabla f \rVert < 10^{-6}$, L-BFGS với bộ nhớ $m = 3$, $10$ và $30$ cần $74$, $59$ và $49$ bước, với $151$, $124$ và $103$ giá trị của $f$ và $\nabla f$. Cả ba đều đạt $f = 0.3039082522$. Phương pháp hạ gradient với tìm kiếm quay lui cần $6988$ bước (`TestLBFGSLogistic`).

L-BFGS với $m = 30$ lưu $2mn = 600\,000$ số, so với $10^8$ cho ma trận đặc $H$ của BFGS. Bộ nhớ lớn hơn tiết kiệm số bước, nhưng mỗi bước tốn hơn. Lựa chọn thường dùng là $m$ từ $3$ đến $20$ [@nocedal2006, Section 7.2].

L-BFGS là phương pháp mặc định cho các bài toán trơn cỡ vừa và lớn. Nó chỉ cần $f$ và $\nabla f$, tốn $O(mn)$ mỗi bước, và điều chỉnh bước của nó bằng tìm kiếm theo đường. Phương pháp Nesterov (@alg:nest-agd) cần hằng số $L$ và không có tìm kiếm theo đường. Với L-BFGS chỉ có hội tụ tuyến tính được chứng minh [@liu1989], nhưng trong thực hành nó thường nhanh hơn nhiều (@fig:qnwt-rates). Nó có thể thất bại với $f$ không trơn và với các bài toán có điều kiện xấu.

::: figure fig:qnwt-rates {fig=c4-qnwt-rates width=0.8}
Chuẩn $\lVert \nabla f(x_k) \rVert$ theo $k$ trên hàm Rosenbrock từ $(-1.2, 1)$, trên thang lôgarit. Phương pháp Newton tắt dần đạt $10^{-8}$ sau $21$ bước, BFGS sau $33$ và L-BFGS với $m = 5$ sau $36$. Phương pháp hạ gradient vẫn ở trên $10^{-2}$ cho đến bước $2435$.
:::

::: check chk:qnwt-lbfgs
Chạy @prop:qnwt-two-loop với $m = 1$, $s_1 = (1, 0)$, $y_1 = (2, 1)$ và $g = (1, 1)$. Kiểm tra rằng $r_1 = H g$, trong đó $H$ là @eq:qnwt-bfgs-h áp dụng cho $\gamma I$ với $\gamma$ của @eq:qnwt-gamma.
:::
