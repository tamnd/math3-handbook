---
title: "Chỉ số của một đường cong đóng"
source: content/N4-ordinary-differential-equations/11-phase-plane/05-phpl-index.md
source_hash: "5febabd7"
translator: agent
reviewed_by: ""
---

Hãy đi một vòng quanh một đường cong đóng và quan sát mũi tên của trường. Khi bạn trở lại điểm xuất phát, mũi tên chỉ cùng một hướng như trước, nên nó đã quay một số nguyên vòng trọn. Poincaré gọi số này là chỉ số của đường cong. Nó không thay đổi khi đường cong di chuyển, miễn là đường cong không đi qua một điểm cân bằng. Vì vậy nó phát hiện các điểm cân bằng bên trong một đường cong, và @sec:phpl-equilibrium-index cho thấy nó phát hiện các điểm cân bằng bên trong một quỹ đạo đóng.

Trong mục này và mục sau, ta đồng nhất $\mathbb{R}^2$ với $\mathbb{C}$ khi điều đó có ích, và ta viết $S^1$ cho đường tròn đơn vị. Một đường cong đóng là một ánh xạ liên tục $\gamma \colon [0, 1] \to \mathbb{R}^2$ có $\gamma(0) = \gamma(1)$.

## Một góc liên tục

Góc của một điểm của $S^1$ chỉ được xác định sai khác một bội của $2\pi$. Dọc theo một đường đi, ta có thể chọn góc một cách liên tục, và khi đó nó duy nhất khi đã cố định giá trị ban đầu. Với các đường cong trơn từng khúc, chứng minh @thm:winding-integer trong N2 dựng góc này dưới dạng một tích phân đường của trường góc. Ta cần nó cho các đường cong liên tục, và chứng minh ngắn hơn.

::: lemma lem:phpl-lift (Một góc liên tục)
Cho $u \colon [0, 1] \to S^1$ liên tục và cho $\theta_0$ là một số có $u(0) = (\cos\theta_0, \sin\theta_0)$. Có đúng một hàm liên tục $\theta \colon [0, 1] \to \mathbb{R}$ với $\theta(0) = \theta_0$ và $u(s) = (\cos\theta(s), \sin\theta(s))$ với mọi $s$.
:::

::: proof
Với hai điểm $v, w$ của $S^1$ có $w \ne -v$, gọi $\angle(v, w) \in (-\pi, \pi)$ là góc từ $v$ tới $w$. Nó là $\operatorname{atan2}$ của tích có hướng $v_1 w_2 - v_2 w_1$ và tích vô hướng $v \cdot w$, và nó liên tục nơi $w \ne -v$. Ánh xạ $u$ liên tục đều, nên có một $n$ sao cho $|u(s) - u(s')| < 2$ khi $|s - s'| \le 1/n$. Khi đó $u(s') \ne -u(s)$ với các $s$, $s'$ như vậy. Đặt $s_k = k/n$. Định nghĩa $\theta(s) = \theta(s_k) + \angle(u(s_k), u(s))$ với $s_k \le s \le s_{k+1}$, lần lượt từng bước với $k = 0, 1, \dots, n - 1$. Hàm $\theta$ này liên tục, và nó là một góc của $u(s)$ vì quay $u(s_k)$ một góc $\angle(u(s_k), u(s))$ cho $u(s)$.

Nếu $\theta$ và $\tilde\theta$ là hai hàm như vậy, thì $(\theta - \tilde\theta)/(2\pi)$ liên tục và nhận giá trị nguyên, nên nó là hằng, và nó bằng $0$ tại $s = 0$.
:::

::: definition def:phpl-index-curve (Chỉ số của một đường cong)
Cho $\gamma$ là một đường cong đóng trong $W$ mà trên đó trường $\mathbf{f}$ không có không điểm. Cho $\theta$ là một góc liên tục của $u = \mathbf{f} \circ \gamma / \lVert \mathbf{f} \circ \gamma \rVert$. **Chỉ số của đường cong đối với trường** $\mathbf{f}$, với đường cong $\gamma$, là
$$ I_{\mathbf{f}}(\gamma) = \frac{\theta(1) - \theta(0)}{2\pi} . $$ {#eq:phpl-index}
:::

::: lean def:phpl-index-curve
:::

Vì $u(1) = u(0)$, chỉ số là một số nguyên. Theo tính duy nhất trong @lem:phpl-lift, việc đổi $\theta_0$ thêm $2\pi k$ cộng $2\pi k$ vào toàn bộ $\theta$, nên chỉ số không phụ thuộc vào nó. Cùng định nghĩa đó cho số vòng quấn của một đường cong đóng bất kỳ $\alpha$ trong $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$ quanh gốc tọa độ, với $u = \alpha / \lVert \alpha \rVert$. Vậy $I_{\mathbf{f}}(\gamma)$ là số vòng quấn của đường cong $\mathbf{f} \circ \gamma$ quanh $\mathbf{0}$, và khi đường cong này trơn từng khúc, nó là [[winding-number]] $w(\mathbf{f} \circ \gamma, \mathbf{0})$ của @def:winding-number, theo chứng minh @thm:winding-integer. @fig:phpl-index-curve cho thấy cả hai bức tranh với trường $\mathbf{f}(z) = z^2$ và đường tròn đơn vị: khi $\gamma$ đi một vòng, $\mathbf{f} \circ \gamma$ đi hai vòng, và chỉ số là $2$.

::: figure fig:phpl-index-curve {fig=n4-phpl-index-curve panels=2 width=1.0}
(a) Trường $\mathbf{f}(x, y) = (x^2 - y^2, \, 2xy)$, tức là $z \mapsto z^2$, tại $16$ điểm của đường tròn đơn vị, được đánh số từ $(1, 0)$ ngược chiều kim đồng hồ. (b) Các mũi tên đó được vẽ từ gốc tọa độ, với cùng các số. Các đầu mũi tên chạy hai vòng quanh gốc tọa độ trong khi các điểm chạy một vòng quanh đường tròn, nên chỉ số của đường tròn là $2$.
:::

Khi $\gamma$ thuộc lớp $C^1$ từng khúc và $\mathbf{f}$ thuộc lớp $C^1$, tích phân @eq:li-winding của N2 cho đường cong $\mathbf{f} \circ \gamma$ cho một công thức. Viết $F = f \circ \gamma$ và $G = g \circ \gamma$. Khi đó
$$ I_{\mathbf{f}}(\gamma) = \frac{1}{2\pi} \int_0^1 \frac{F G' - G F'}{F^2 + G^2} \, ds = \frac{1}{2\pi} \oint_\gamma \frac{f \, dg - g \, df}{f^2 + g^2} . $$ {#eq:phpl-index-integral}
Trong dạng cuối, $df$ và $dg$ là các vi phân của $f$ và $g$ trên $W$, và tích phân là tích phân đường của N2 dọc theo $\gamma$.

## Tính bất biến

Hai đường cong đóng trong $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$ luôn ở gần nhau, so với khoảng cách của chúng tới gốc tọa độ, thì quấn quanh gốc cùng một số lần. Hãy nghĩ tới một người đi quanh một cái cây với một con chó buộc dây: nếu sợi dây ngắn hơn khoảng cách từ người đó tới cái cây, con chó đi quanh cái cây cùng số lần với người.

::: lemma lem:phpl-dog (Con chó buộc dây)
Cho $\alpha$ và $\beta$ là các đường cong đóng trong $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$ với $\lVert \beta(s) - \alpha(s) \rVert < \lVert \alpha(s) \rVert$ với mọi $s$. Khi đó $\alpha$ và $\beta$ có cùng số vòng quấn quanh $\mathbf{0}$.
:::

::: proof
Trong ký hiệu phức, đặt $w = \beta / \alpha = 1 + (\beta - \alpha)/\alpha$. Khi đó $|w(s) - 1| < 1$, nên $w(s)$ nằm trong nửa mặt phẳng phải. Acgumen chính $\arg w(s) \in (-\pi/2, \pi/2)$ của nó liên tục theo $s$, và $\arg w(1) = \arg w(0)$ vì $w(1) = w(0)$. Nếu $\theta$ là một góc liên tục của $\alpha$, thì $\theta + \arg w$ là một góc liên tục của $\beta = \alpha w$. Hai góc này thay đổi cùng một lượng từ $s = 0$ tới $s = 1$.
:::

::: theorem thm:phpl-index-homotopy (Chỉ số là bất biến)
Cho $F \colon [0, 1] \times [0, 1] \to \mathbb{R}^2 \setminus \{ \mathbf{0} \}$ liên tục với $F(0, \lambda) = F(1, \lambda)$ với mọi $\lambda$. Khi đó số vòng quấn của đường cong đóng $F(\cdot, \lambda)$ quanh $\mathbf{0}$ không phụ thuộc vào $\lambda$. Đặc biệt:

1. nếu $H \colon [0, 1] \times [0, 1] \to W$ liên tục, mỗi $H(\cdot, \lambda)$ là một đường cong đóng và $\mathbf{f}$ không có không điểm trên ảnh của $H$, thì $I_{\mathbf{f}}(H(\cdot, 0)) = I_{\mathbf{f}}(H(\cdot, 1))$;
2. nếu $\mathbf{f}$ và $\mathbf{g}$ là các trường liên tục không có không điểm trên một đường cong đóng $\gamma$ và không bao giờ chỉ theo hai hướng ngược nhau tại một điểm của $\gamma$, thì $I_{\mathbf{f}}(\gamma) = I_{\mathbf{g}}(\gamma)$.
:::

::: proof
Hình vuông là compact, nên $\lVert F \rVert$ có một giá trị nhỏ nhất $m > 0$ và $F$ liên tục đều. Chọn $N$ sao cho $\lVert F(s, \lambda) - F(s, \mu) \rVert < m$ khi $|\lambda - \mu| \le 1/N$. Theo @lem:phpl-dog, các đường cong $F(\cdot, k/N)$ và $F(\cdot, (k + 1)/N)$ có cùng số vòng quấn với mỗi $k$, và do đó tất cả chúng có cùng số vòng quấn.

Với 1, lấy $F(s, \lambda) = \mathbf{f}(H(s, \lambda))$. Với 2, lấy $F(s, \lambda) = (1 - \lambda) \mathbf{f}(\gamma(s)) + \lambda \mathbf{g}(\gamma(s))$. Nó không bao giờ bằng $\mathbf{0}$: một không điểm với $0 < \lambda < 1$ sẽ làm $\mathbf{g}(\gamma(s))$ là một bội âm của $\mathbf{f}(\gamma(s))$.
:::

::: corollary cor:phpl-index-disc (Một chỉ số khác không cần một điểm cân bằng)
Cho hình tròn đóng $D$ bán kính $r$ tâm $\mathbf{c}$ nằm trong $W$, và cho $\gamma(s) = \mathbf{c} + r(\cos 2\pi s, \sin 2\pi s)$ là biên của nó. Nếu $I_{\mathbf{f}}(\gamma) \ne 0$, thì $\mathbf{f}$ có một không điểm trong $D$.
:::

::: proof
Nếu $\mathbf{f}$ không có không điểm trong $D$, thì $H(s, \lambda) = \mathbf{c} + (1 - \lambda) r (\cos 2\pi s, \sin 2\pi s)$ sẽ thỏa phần 1 của @thm:phpl-index-homotopy. Đường cong $H(\cdot, 1)$ là hằng, và góc của nó cũng vậy. Vậy $I_{\mathbf{f}}(\gamma) = 0$.
:::

## Chỉ số của một đường mức đóng

Góc liên tục cũng hoàn tất khẳng định của Chương 3 mà @prop:phpl-period đã chứng minh cho các hệ bảo toàn.

::: proposition prop:phpl-closed-level (Một đường mức đóng là một quỹ đạo)
Cho $C \subset W$ compact và bất biến, và cho $h \colon C \to S^1$ là một phép đồng phôi. Nếu $C$ không chứa điểm cân bằng nào, thì $C$ là một quỹ đạo tuần hoàn.
:::

::: proof
Cho $\mathbf{x}$ là một nghiệm trong $C$. Nó tồn tại với mọi thời gian theo @thm:exu-blowup. Theo @lem:phpl-lift, áp dụng trên mỗi khoảng $[-n, n]$, ánh xạ $h \circ \mathbf{x}$ có một góc liên tục $\theta$ trên $\mathbb{R}$. Nếu $\mathbf{x}$ không tuần hoàn, nó là đơn ánh, và $\theta$ cũng vậy, vì các góc bằng nhau cho các điểm bằng nhau. Một hàm liên tục đơn ánh trên $\mathbb{R}$ thì đơn điệu ngặt, chẳng hạn tăng. Nếu $\theta$ bị chặn trên, thì $\theta(t)$ hội tụ khi $t \to \infty$, nên $\mathbf{x}(t)$ hội tụ tới một điểm của $C$, điểm này là một điểm cân bằng (@sec:phpl-nullclines), mâu thuẫn. Nếu $\theta$ không bị chặn, nó nhận các giá trị $\theta(0)$ và $\theta(0) + 2\pi$, và $\mathbf{x}$ không là đơn ánh, lại mâu thuẫn. Vậy $\mathbf{x}$ tuần hoàn. Gọi $T$ là chu kỳ nhỏ nhất của nó. Khi đó $\theta$ là đơn ánh và do đó đơn điệu ngặt trên $[0, T)$, vì vậy $\theta(T) \ne \theta(0)$, và $\theta(T) - \theta(0)$ là một bội khác không của $2\pi$. Theo định lý giá trị trung gian, $\theta$ nhận mọi giá trị nằm giữa hai số đó, nên quỹ đạo là toàn bộ $C$.
:::

Một thành phần của một tập mức của một tích phân đầu mà là một đường cong đóng thì thỏa giả thiết, nếu nó tách biệt khỏi phần còn lại của tập mức như trong chứng minh @prop:phpl-period.

## Tính chỉ số

Một chương trình không thể đi theo một góc liên tục, nhưng nó có thể cộng các góc quay nhỏ. Lấy các điểm $\mathbf{p}_0, \dots, \mathbf{p}_{n-1}$ theo thứ tự trên đường cong, với $\mathbf{p}_n = \mathbf{p}_0$, và cộng các góc từ $\mathbf{f}(\mathbf{p}_k)$ tới $\mathbf{f}(\mathbf{p}_{k+1})$. Nếu giữa hai điểm kề nhau trường quay ít hơn $\pi$, mỗi số hạng là độ thay đổi thật của góc liên tục, và tổng bằng $2\pi$ nhân chỉ số.

::: algorithm alg:phpl-index (Chỉ số của một đa giác)
1. đầu vào: trường $\mathbf{f}$ và các điểm $\mathbf{p}_0, \dots, \mathbf{p}_{n-1}$ trên một đường cong đóng, theo thứ tự
2. $S \leftarrow 0$
3. với $k = 0, 1, \dots, n - 1$, với $\mathbf{p}_n = \mathbf{p}_0$:
4. $\quad$ $\mathbf{a} \leftarrow \mathbf{f}(\mathbf{p}_k)$, $\mathbf{b} \leftarrow \mathbf{f}(\mathbf{p}_{k+1})$; nếu $\mathbf{a} = \mathbf{0}$, dừng với một lỗi
5. $\quad$ $\delta \leftarrow \operatorname{atan2}(a_1 b_2 - a_2 b_1, \, \mathbf{a} \cdot \mathbf{b})$; nếu $|\delta| > \pi/2$, dừng và yêu cầu thêm điểm
6. $\quad$ $S \leftarrow S + \delta$
7. trả về $S / (2\pi)$
:::

Hàm `Index` của gói `phase` làm theo thuật toán này.

```go file=examples/N4/phase/phase.go region=index
n := len(pts)
total := 0.0
for k := 0; k < n; k++ {
    a := f(0, pts[k][:])
    b := f(0, pts[(k+1)%n][:])
    if a[0] == 0 && a[1] == 0 {
        return 0, ErrZero
    }
    cross := a[0]*b[1] - a[1]*b[0]
    dot := a[0]*b[0] + a[1]*b[1]
    turn := math.Atan2(cross, dot)
    if math.Abs(turn) > MaxTurn {
        return 0, ErrCoarse
    }
    total += turn
}
return total / (2 * math.Pi), nil
```

Phép thử ở bước 5 là một biện pháp an toàn chứ không phải một chứng minh. Trường có thể quay trọn một vòng giữa hai điểm và trở về gần như cùng một hướng, và tổng sẽ bỏ sót vòng quay đó. Với $64$ điểm trên đường tròn đơn vị, chương trình trả về $2$ với $z^2$, $-1$ với điểm yên ngựa $(x, -y)$ và $1$ với mỗi trường $z$, $iz$ và $-z$.

::: pitfall pit:phpl-index-coarse (Quá ít điểm)
Với trường $z^5$ trên đường tròn đơn vị, trường quay một góc $5 \cdot 2\pi/n$ giữa hai điểm kề nhau. Với $n = 8$ điểm, mỗi góc quay là $5\pi/4$, lớn hơn $\pi$, và tổng các góc chính cho $-3$ thay vì $5$. Phép thử ở bước 5 dừng chương trình ở đây. Hãy dùng đủ điểm để giữa chúng trường quay một góc nhỏ, và kiểm tra rằng kết quả không đổi khi $n$ tăng gấp đôi.
:::

::: check chk:phpl-index
1. Chỉ số của đường tròn đơn vị đối với trường $\mathbf{f}(z) = \bar z$, tức là $(x, -y)$, là bao nhiêu?
2. Trường $\mathbf{f}$ không có không điểm trên hình tròn đóng $D$. Chỉ số của đường tròn biên của nó là bao nhiêu?
3. Hai trường $\mathbf{f}$ và $\mathbf{g}$ thỏa $\mathbf{f} \cdot \mathbf{g} > 0$ trên một đường cong đóng $\gamma$. Vì sao $I_{\mathbf{f}}(\gamma) = I_{\mathbf{g}}(\gamma)$?
:::
