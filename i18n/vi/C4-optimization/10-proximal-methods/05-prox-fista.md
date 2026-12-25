---
title: "FISTA"
source: content/C4-optimization/10-proximal-methods/05-prox-fista.md
source_hash: "0e952c54"
translator: agent
reviewed_by: ""
---

A. Beck và M. Teboulle đặt động lượng của phương pháp Nesterov (@def:nest-accelerated) quanh bước gradient gần kề [@beck2009], và tốc độ $O(1/k^2)$ được giữ nguyên.

## Phương pháp

::: definition def:prox-fista (FISTA)
Cho $F = f + g$ như trong @eq:prox-composite, và cho $x_0 \in \operatorname{dom} g$. **FISTA** bắt đầu từ $y_0 = x_0$ và $t_0 = 1$, và với $k = 0, 1, 2, \dots$ đặt
$$ x_{k+1} = \operatorname{prox}_{g/L} \Big( y_k - \frac1L \nabla f(y_k) \Big) , \qquad t_{k+1} = \frac{1 + \sqrt{1 + 4 t_k^2}}{2} , \qquad y_{k+1} = x_{k+1} + \frac{t_k - 1}{t_{k+1}} \big( x_{k+1} - x_k \big) . $$ {#eq:prox-fista}
:::

::: lean def:prox-fista
:::

Tên này viết tắt của thuật toán co rút và lấy ngưỡng lặp nhanh (fast iterative shrinkage-thresholding algorithm). Với $g = 0$ nó là @eq:nest-agd. Với lasso, dòng đầu là bước @eq:prox-ista lấy tại $y_k$. Vậy một bước của FISTA tốn cùng các tích với $A$ và $A^{\mathsf T}$ như một bước của ISTA, cộng thêm $O(n)$ cho động lượng.

::: theorem thm:prox-fista-rate (Tốc độ của FISTA) {lean="none: Mathlib không có tốc độ hội tụ cho các phương pháp tăng tốc"}
Cho $f$ lồi và L-trơn, cho $g$ chính thường, lồi và đóng, và cho $x^*$ cực tiểu hóa $F = f + g$. Khi đó các điểm lặp của @eq:prox-fista thỏa mãn, với $k \ge 1$,
$$ F(x_k) - F^* \le \frac{2L \lVert x_0 - x^* \rVert^2}{(k + 1)^2} . $$ {#eq:prox-fista-rate}
:::

::: proof
Chứng minh của @prop:nest-lyapunov chỉ dùng $f$ qua bất đẳng thức @eq:nest-basic, cho bước $y^+ = y - \nabla f(y)/L$ và mọi $x$. Với bước $y^+ = \operatorname{prox}_{g/L}(y - \nabla f(y)/L)$, bất đẳng thức @eq:prox-basic giống hệt, với $F$ thay cho $f$. Phần còn lại của chứng minh đó chỉ dùng các cập nhật của $t_k$ và $y_k$, mà @eq:prox-fista có chung với @eq:nest-agd. Vậy năng lượng $E_k$ của @eq:nest-energy, với $v_k = F(x_k) - F^*$, không tăng, và $E_1 \le \lVert x_0 - x^* \rVert^2$. Chứng minh của @thm:nest-convex-rate khi đó cho @eq:prox-fista-rate.
:::

Theo cận dưới của @thm:nest-lower-convex, vì $g = 0$ thuộc lớp này, không phương pháp nào trong mô hình của Chương 7 có thể làm tốt hơn bậc $1/k^2$ trên lớp này.

Giống phương pháp Nesterov, FISTA không phải là một phương pháp giảm: các giá trị $F(x_k)$ có thể tăng lên. Khởi động lại thích nghi (@alg:nest-restart) bỏ động lượng ở mỗi bước mà giá trị tăng.

::: algorithm alg:prox-fista (FISTA với khởi động lại thích nghi) {lean="none: thủ tục làm việc với các số dấu phẩy động, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: $f$ và gradient của nó, toán tử $\operatorname{prox}_{\lambda g}$, hằng số $L$, một điểm xuất phát $x_0$ và một số bước $n$.
1. đặt $x = y = x_0$ và $t = 1$
2. với $k = 0, 1, \dots, n - 1$:
3. | đặt $x^+ = \operatorname{prox}_{g/L}(y - \nabla f(y)/L)$
4. | nếu $F(x^+) > F(x)$: đặt $t = 1$ và $y = x^+$
5. | ngược lại: đặt $t^+ = (1 + \sqrt{1 + 4t^2})/2$, $y = x^+ + \frac{t - 1}{t^+} (x^+ - x)$ và $t = t^+$
6. | đặt $x = x^+$
7. trả về $x$
:::

Không có dòng 4 thì đây là FISTA. Trong hàm `FISTA` nhánh này là

```go file=examples/C4/proximal/proximal.go region=fista
if restart && fn > tr.F[len(tr.F)-1] { // F went up: forget the momentum
    tr.Restarts = append(tr.Restarts, k)
    t = 1
    copy(y, next)
} else {
    tn := (1 + math.Sqrt(1+4*t*t)) / 2
    m := (t - 1) / tn // the momentum of Nesterov's method
    for i := range y {
        y[i] = next[i] + m*(next[i]-x[i])
    }
    t = tn
}
```

Tốc độ @eq:prox-fista-rate chưa được chứng minh cho phương pháp có khởi động lại, nhưng việc khởi động lại giúp phương pháp thích nghi với tính lồi mạnh gần nghiệm.

## Một bài toán lasso với 200 biến

Cho $A$ là một ma trận cỡ $50 \times 200$ với các phần tử ngẫu nhiên, $x^\circ$ là một vectơ có $10$ phần tử bằng $\pm 1$ và các phần tử còn lại bằng $0$, và $b = A x^\circ + 0.01 e$ với một $e$ ngẫu nhiên nhỏ. Lasso @eq:prox-lasso với $\lambda = 0.1 \lambda_{\max} = 0.0600695$ có $L = \lVert A \rVert^2 = 2.84047$ và giá trị cực tiểu $F^* = 0.5290037$. Nghiệm $x^*$ của nó có $25$ phần tử khác không và $\lVert x^* \rVert = 2.24875$. Các phương trình $Ax = b$ có một tập nghiệm số chiều $150$, và số hạng chuẩn 1 chọn ra một điểm thưa gần tập này.

@fig:prox-ista-fista so sánh ba phương pháp từ $x_0 = 0$. Cả ba đều nằm xa bên dưới các cận của chúng. Cuối cùng ISTA hội tụ tuyến tính. Gần nghiệm, các điểm lặp của nó giữ cùng $25$ phần tử khác không, $25$ cột của $A$ ứng với chúng độc lập tuyến tính, và do đó $f$ lồi mạnh trên các tọa độ này. FISTA nhanh hơn nhưng không dùng tính lồi mạnh đó, và sai số của nó dao động. Khởi động lại xóa các con sóng và giữ được tốc độ (`TestLassoCounts`).

::: figure fig:prox-ista-fista {fig=c4-prox-ista-fista width=1}
Sai số $F(x_k) - F^*$ trên lasso với $200$ biến và $50$ phương trình, từ $x_0 = 0$ với bước $1/L$, trên thang lôgarit theo $k$. Các đường gạch là các cận $L \lVert x^* \rVert^2/(2k)$ của @thm:prox-gradient-rate và $2L \lVert x^* \rVert^2/(k + 1)^2$ của @thm:prox-fista-rate. Các dấu chấm đánh dấu $k$ đầu tiên có sai số dưới $10^{-6}$ (đường chấm): $k = 602$ cho ISTA, $139$ cho FISTA và $80$ cho FISTA với khởi động lại. FISTA lên xuống thành từng đợt sóng. Lần khởi động lại đầu tiên xảy ra ở bước từ $x_{51}$ đến $x_{52}$, và phương pháp có khởi động lại đạt $10^{-12}$ tại $k = 151$.
:::

Trọng số có ảnh hưởng. Với $\lambda = 0.05 \lambda_{\max}$ ba phương pháp cần $880$, $155$ và $97$ bước, và với $\lambda = 0.2 \lambda_{\max}$ chúng cần $193$, $80$ và $58$. Ở đây một trọng số nhỏ hơn làm cả ba phương pháp chậm hơn, và @exr:prox-lasso-counts tìm lý do.

Khi chưa biết $L$, FISTA dùng tìm kiếm quay lui của @alg:prox-ista tại điểm $y_k$. Hằng số không được giảm từ bước này sang bước sau, vì chứng minh của @prop:nest-lyapunov dùng một $L$ cho mọi bước. Khi đó @eq:prox-fista-rate đúng với $\max(L_0, \eta L)$ thay cho $L$ [@beck2009, Section 4].

::: check chk:prox-fista
Tính $t_1$ và $t_2$ của @eq:prox-fista và các hệ số động lượng $(t_0 - 1)/t_1$ và $(t_1 - 1)/t_2$. Với lasso có $A = I$, chứng tỏ rằng FISTA từ bất kỳ $x_0$ nào đạt tới nghiệm tại $k = 1$ và sau đó ở yên tại đó.
:::
