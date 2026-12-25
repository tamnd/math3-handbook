---
title: Bậc của một ánh xạ
source: content/G4-manifolds/10-de-rham/06-drc-degree.md
source_hash: "d79c89ad"
translator: agent
reviewed_by: ""
---

Ánh xạ $z \mapsto z^2$ của đường tròn đơn vị quấn nó hai lần quanh chính nó. Nó kéo lùi dạng góc thành hai lần chính dạng đó: $F^*d\theta = 2 \, d\theta$. Vậy $\int_{S^1} F^*d\theta = 2 \int_{S^1} d\theta$. Một giá trị chính quy có hai nghịch ảnh, và tại cả hai, ánh xạ bảo toàn chiều quay. @fig:drc-degree minh họa cả hai phép đếm. Mục này định nghĩa bậc của một ánh xạ qua tích phân, và chứng minh rằng nó là số đếm có dấu các nghịch ảnh.

::: figure fig:drc-degree {fig=g4-drc-degree width=1.0}
Một ánh xạ của đường tròn có bậc $2$. (a) Đồ thị của một phép nâng $\theta \mapsto f(\theta)$ của một ánh xạ $F \colon S^1 \to S^1$ với $f(2\pi) = f(0) + 4\pi$. Các đường nằm ngang ở các mức $q$ và $q + 2\pi$ của một giá trị chính quy cắt đồ thị bốn lần, ba lần đi lên ($+1$) và một lần đi xuống ($-1$). (b) Cùng ánh xạ đó vẽ trên đường tròn, với bốn nghịch ảnh của $q$ và dấu của chúng, có tổng bằng $2$.
:::

## Bậc qua tích phân

Cho $M$ và $N$ là các đa tạp compact liên thông được định hướng có số chiều $n \ge 1$ và không có biên, và cho $F \colon M \to N$ trơn. Theo @thm:drc-top-cohomology, các tích phân đồng nhất $H^n(M)$ và $H^n(N)$ với $\mathbb{R}$. Khi đó $F^* \colon H^n(N) \to H^n(M)$ là một ánh xạ tuyến tính $\mathbb{R} \to \mathbb{R}$, tức là phép nhân với một số.

::: definition def:drc-degree (Bậc) {lean="none: định nghĩa dùng tích phân của một dạng trên một đa tạp, mà thư viện này chưa định nghĩa"}
**Bậc của ánh xạ trơn** $F \colon M \to N$ như trên là số thực $\deg F$ thỏa
$$ \int_M F^*\omega = \deg F \int_N \omega \quad \text{với mỗi } n\text{-dạng } \omega \text{ trên } N . $$ {#eq:drc-degree}
:::

Định nghĩa dùng phần 1 của @thm:drc-top-cohomology, kể cả bước mà ta không chứng minh. Với $M = N = S^n$, bước này đúng theo @thm:drc-spheres, nên ánh xạ xuyên tâm đối, định lý quả cầu lông và định lý cơ bản của đại số không phụ thuộc vào nó. Ba tính chất suy ra từ định nghĩa. Thứ nhất, $\deg(G \circ F) = \deg G \cdot \deg F$. Thứ hai, một vi phôi có bậc $1$ nếu nó bảo toàn định hướng và $-1$ nếu nó đảo ngược định hướng, theo @thm:stk-integral-well-defined. Thứ ba, các ánh xạ đồng luân trơn có cùng bậc, theo @thm:drc-homotopy-invariance.

## Phép đếm có dấu

::: proposition prop:drc-degree-count (Bậc như một phép đếm) {lean="none: phát biểu dùng bậc của một ánh xạ trơn, mà thư viện này chưa định nghĩa"}
Cho $q \in N$ là một giá trị chính quy của $F$. Khi đó $F^{-1}(q)$ hữu hạn, và
$$ \deg F = \sum_{p \in F^{-1}(q)} \operatorname{sign} \det dF_p , $$ {#eq:drc-degree-count}
trong đó dấu là $+1$ nếu $dF_p$ biến các cơ sở dương thành các cơ sở dương và là $-1$ trong trường hợp ngược lại. Đặc biệt, $\deg F$ là một số nguyên, và $\deg F = 0$ nếu $F$ không toàn ánh.
:::

::: proof
Tại mỗi $p \in F^{-1}(q)$, ánh xạ $dF_p$ là một đẳng cấu, nên $F$ là một vi phôi gần $p$ theo định lý hàm ngược. Vậy nghịch ảnh là rời rạc, và nó hữu hạn vì nó đóng trong $M$ compact. Cho $F^{-1}(q) = \{p_1, \dots, p_m\}$. Như trong @lem:pou-stack, có một tập mở liên thông $V \ni q$ với $F^{-1}(V) = U_1 \sqcup \dots \sqcup U_m$, trong đó $F$ ánh xạ mỗi $U_i$ một cách vi phôi lên $V$. Thu nhỏ $V$ sao cho mỗi $F|_{U_i}$ bảo toàn hoặc đảo ngược định hướng, với dấu $\epsilon_i$ của $\det dF_{p_i}$. Lấy một $n$-dạng $\omega$ có giá trong $V$ và $\int_N \omega = 1$, chẳng hạn một hàm bướu nhân với một dạng dương của một bản đồ. Khi đó $F^*\omega$ có giá trong $F^{-1}(V)$, và theo @thm:stk-integral-well-defined
$$ \int_M F^*\omega = \sum_{i=1}^m \int_{U_i} (F|_{U_i})^*\omega = \sum_{i=1}^m \epsilon_i \int_V \omega = \sum_{i=1}^m \epsilon_i . $$
Nếu $F$ không toàn ánh, một điểm nằm ngoài ảnh là một giá trị chính quy không có nghịch ảnh nào.
:::

Theo định lý Sard (@thm:pou-sard), giá trị chính quy tồn tại. Vậy mỗi ánh xạ trơn có bậc nguyên, và tổng @eq:drc-degree-count không phụ thuộc vào giá trị chính quy. Phép đếm modulo $2$ là bậc modulo $2$ của Chương 4 (@def:pou-mod2-degree): $\deg_2 F \equiv \deg F \pmod 2$. Bậc giữ lại các dấu mà phép đếm modulo $2$ bỏ qua.

Với một ánh xạ $F$ từ $S^1$ vào chính nó có một phép nâng $f \colon \mathbb{R} \to \mathbb{R}$, ta có $F^*d\theta = f'(\theta) \, d\theta$, và $\deg F = \frac{1}{2\pi}(f(2\pi) - f(0))$. Đây là bậc của ánh xạ đường tròn trong N10. Trên $S^2$, ta dùng bản đồ chiếu nổi từ cực bắc để viết một ánh xạ như một hàm của một biến phức. Ánh xạ $z \mapsto z^n$, với $\infty \mapsto \infty$, có $n$ nghịch ảnh của mỗi giá trị $w \ne 0$. Đạo hàm thực của nó là phép nhân với $n z^{n-1}$, có định thức $|n z^{n-1}|^2 > 0$. Vậy bậc của nó là $n$. Ánh xạ $z \mapsto \bar{z}^n$ có bậc $-n$.

::: algorithm alg:drc-degree (Bậc của một ánh xạ của $S^2$ bằng cách đếm nghịch ảnh)
Đầu vào: một ánh xạ trơn $F$ từ $S^2$ vào chính nó, cho như một hàm của $z$ trong bản đồ chiếu nổi; một giá trị chính quy $w$ không có nghịch ảnh tại cực bắc.

1. Chạy phương pháp Newton cho $F(z) = w$ trong $\mathbb{R}^2$ từ một lưới các điểm xuất phát trên các đường tròn có bán kính từ $0.03$ đến $40$.
2. Giữ các nghiệm hội tụ, và coi hai nghiệm là một khi chúng trùng nhau đến $10^{-7}$.
3. Tại mỗi nghiệm, tính $\det dF$ bằng sai phân trung tâm, và cộng dấu của nó.

Đầu ra: tổng các dấu, bằng $\deg F$ theo @eq:drc-degree-count, và danh sách các nghịch ảnh.
:::

```go file=examples/G4/cohomology/cohomology.go region=degree
// Degree is the degree of a smooth map of S^2 to itself, given in the stereographic chart from the north pole as a
// map F of the complex plane. The value w must be regular, with no preimage at the pole. Newton's method runs from
// a polar grid of starting points; solutions closer than 1e-7 count once. Each solution adds the sign of det dF.
func Degree(F func(complex128) complex128, w complex128) (int, []complex128) {
    var roots []complex128
    for r := 0.03; r < 40; r *= 1.25 {
        for k := 0; k < 36; k++ {
            start := cmplx.Rect(r, 2*math.Pi*(float64(k)+0.5)/36)
            z, ok := newton(F, w, start)
            if ok && !near(roots, z) {
                roots = append(roots, z)
            }
        }
    }
    deg := 0
    for _, z := range roots {
        if JacobianDet(F, z) > 0 {
            deg++
        } else {
            deg--
        }
    }
    return deg, roots
}
```

Cùng một bản đồ được dùng ở cả hai phía của $F$, nên dấu riêng của nó triệt tiêu, và dấu của $\det dF$ trong bản đồ là dấu trong @eq:drc-degree-count. Các phép thử kiểm tra $z^n$ và $\bar{z}^n$ với $n \le 6$, một đa thức bậc ba, ánh xạ $z^2 + 1/z$ có bậc $3$, và ánh xạ xuyên tâm đối, tức là $z \mapsto -1/\bar{z}$ trong bản đồ. Về nguyên tắc, phương pháp Newton có thể bỏ sót một nghiệm, nên phương pháp này là một phép kiểm tra, không phải một chứng minh.

## Ánh xạ xuyên tâm đối và quả cầu lông

::: proposition prop:drc-antipodal (Ánh xạ xuyên tâm đối) {lean="none: phát biểu dùng bậc của một ánh xạ trơn, mà thư viện này chưa định nghĩa"}
Ánh xạ xuyên tâm đối $a(x) = -x$ của $S^n$ có bậc $(-1)^{n+1}$.
:::

::: proof
Phép phản xạ $r_i$ đổi dấu tọa độ $x^i$ là một vi phôi của $S^n$ đảo ngược định hướng. Lấy giá trị chính quy $q$ với $q^i > 0$ và nghịch ảnh duy nhất của nó là $r_i(q)$. Vậy $\deg r_i = -1$. Vì $a = r_1 \circ \dots \circ r_{n+1}$, quy tắc tích cho $\deg a = (-1)^{n+1}$.
:::

::: proposition prop:drc-hairy-ball (Định lý quả cầu lông) {lean="none: Mathlib không có định lý quả cầu lông"}
Mặt cầu $S^n$ có một trường vectơ không có không điểm khi và chỉ khi $n$ lẻ.
:::

::: proof
Với $n = 2m - 1$ lẻ, $X(x) = (-x^2, x^1, -x^4, x^3, \dots, -x^{2m}, x^{2m-1})$ tiếp xúc với $S^n$, vì $x \cdot X(x) = 0$, và $|X(x)| = 1$. Ngược lại, cho $X$ là một trường vectơ trên $S^n$ không có không điểm, và cho $v(x) = X(x)/|X(x)|$, một vectơ đơn vị trực giao với $x$. Khi đó
$$ H(x, t) = \cos(\pi t) \, x + \sin(\pi t) \, v(x) $$
có $|H(x, t)| = 1$, nên nó là một đồng luân trơn trong $S^n$ từ ánh xạ đồng nhất đến ánh xạ xuyên tâm đối. Vậy $\deg a = \deg \mathrm{id} = 1$, và $(-1)^{n+1} = 1$ theo @prop:drc-antipodal. Vậy $n$ lẻ.
:::

Với $n = 2$, đây là **định lý quả cầu lông cho mặt cầu chẵn chiều** trong trường hợp đầu tiên của nó: mỗi trường vectơ trên $S^2$ đều có một không điểm. @fig:drc-hairy-ball minh họa một trường có một không điểm và đồng luân mà một trường không có không điểm sẽ cho. Chứng minh này không dùng lý thuyết chỉ số, khác với chứng minh trong G3 (@thm:ggb-hairy-ball).

::: figure fig:drc-hairy-ball {fig=g4-drc-hairy-ball width=1.0}
Quả cầu lông. (a) Ảnh trên $S^2$ của một trường hằng của mặt phẳng qua nghịch đảo của phép chiếu nổi từ cực bắc. Các đường dòng của nó là các đường tròn đi qua cực bắc, và nó chỉ triệt tiêu ở đó, với chỉ số $2$. (b) Trên $S^1$, trường đơn vị $v(x)$ không có không điểm, và các cung $t \mapsto \cos(\pi t) \, x + \sin(\pi t) \, v(x)$ đưa mỗi điểm đến điểm xuyên tâm đối của nó. Trên $S^2$, một đồng luân như vậy sẽ làm cho ánh xạ xuyên tâm đối, có bậc $-1$, đồng luân với ánh xạ đồng nhất.
:::

## Hai ứng dụng

::: proposition prop:drc-fundamental-algebra (Định lý cơ bản của đại số)
Mỗi đa thức phức $p(z) = z^n + c_{n-1} z^{n-1} + \dots + c_0$ với $n \ge 1$ đều có một nghiệm.
:::

::: proof
Với $t \in \mathbb{R}$, đặt $p_t(z) = z^n + t(c_{n-1} z^{n-1} + \dots + c_0)$, với $p_t(\infty) = \infty$. Trong bản đồ $u = 1/z$ gần $\infty$ ở cả hai phía, $p_t$ là $u \mapsto u^n / (1 + t c_{n-1} u + \dots + t c_0 u^n)$, trơn theo $(u, t)$ gần $u = 0$. Vậy $(z, t) \mapsto p_t(z)$ là một đồng luân trơn giữa các ánh xạ của $S^2$ từ $z^n$ đến $p$, và $\deg p = n \ge 1$. Nếu $p$ không có nghiệm thì nó bỏ qua giá trị $0$, và bậc của nó sẽ bằng $0$ theo @prop:drc-degree-count.
:::

::: lean prop:drc-fundamental-algebra
:::

Ứng dụng thứ hai là ánh xạ Gauss. Cho $M \subset \mathbb{R}^{n+1}$ là một siêu mặt compact liên thông với vectơ pháp tuyến hướng ra ngoài $N \colon M \to S^n$ (@thm:stk-jordan-brouwer). Kéo lùi của dạng thể tích của $S^n$ qua $N$ bằng độ cong Gauss-Kronecker $K$ nhân với dạng thể tích của $M$. Vậy @eq:drc-degree cho
$$ \int_M K \, dV = \deg N \cdot \operatorname{Vol}(S^n) . $$ {#eq:drc-gauss-map}
Độ cong toàn phần là một bội nguyên của thể tích mặt cầu. Với một mặt trong $\mathbb{R}^3$, @sec:drc-link-g3 xác định số nguyên này.

::: check chk:drc-degree
1. Tìm bậc của $z \mapsto z^2 \bar{z}^3$ trên $S^1$ từ một phép nâng.
2. Chứng minh rằng một ánh xạ $S^n \to S^n$ có bậc $2$ là toàn ánh, và cho một ánh xạ có bậc $0$ là toàn ánh.
3. Dùng @eq:drc-gauss-map để tìm $\deg N$ cho mặt cầu đơn vị $S^2 \subset \mathbb{R}^3$.
:::
