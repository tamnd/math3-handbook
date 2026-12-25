---
title: "Biến đổi Legendre của một hàm lồi"
source: content/C8-classical-mechanics/07-hamiltonian-mechanics/02-hmec-legendre.md
source_hash: "7cfabbe1"
translator: agent
reviewed_by: ""
---

Ta cố định một điểm $q$ và xem $L$ như một hàm chỉ của $v$. Để quay lại từ $p$ về $v$, ta phải giải $\partial L/\partial v = p$. Nếu $L$ lồi theo $v$, phương trình này là điều kiện của một cực đại, và nó luôn có một nghiệm khi $L$ tăng đủ nhanh.

## Phép biến đổi

Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^1$. Trong mục này ta giả thiết thêm hai tính chất:

- $f$ là [[convex-function-rn|lồi]] ngặt: $f((1 - s)v + sw) < (1 - s)f(v) + sf(w)$ với $v \ne w$ và $0 < s < 1$;
- $f$ tăng nhanh hơn mọi hàm tuyến tính: $f(v)/\lvert v\rvert \to \infty$ khi $\lvert v\rvert \to \infty$.

::: definition def:hmec-legendre-transform (Biến đổi của một hàm lồi)
Biến đổi Legendre của $f$ là hàm
$$ g(p) = \sup_{v \in \mathbb{R}^n} \bigl( p \cdot v - f(v) \bigr) , \qquad p \in \mathbb{R}^n . $$ {#eq:hmec-transform}
:::

::: lean def:hmec-legendre-transform
:::

Với $n = 1$, @fig:hmec-legendre cho bức tranh. Số $p \cdot v - f(v)$ là độ cao của đường thẳng có hệ số góc $p$ qua $0$ so với đồ thị của $f$. Ta tìm nơi khoảng cách này lớn nhất. Ở đó tiếp tuyến của đồ thị có hệ số góc $p$.

::: figure fig:hmec-legendre {fig=c8-hmec-legendre width=0.72}
Biến đổi của $f(v) = \frac14v^4$ tại $p = 1.5$. Đường thẳng $pv$ nằm trên đồ thị giữa $0$ và $(4p)^{1/3}$. Khoảng cách lớn nhất đạt tại điểm $v_*$ mà ở đó tiếp tuyến của đồ thị song song với đường thẳng. Độ cao của nó là $g(p)$, và tiếp tuyến cắt trục đứng tại $-g(p)$.
:::

::: proposition prop:hmec-legendre-involution (Biến đổi của biến đổi)
Cho $f$ thuộc lớp $C^1$, lồi ngặt, và tăng nhanh hơn mọi hàm tuyến tính. Cho $g$ là biến đổi Legendre của nó.

1. Với mỗi $p$ cận trên đúng đạt được tại đúng một điểm $v$, và đó là nghiệm duy nhất của $\nabla f(v) = p$. Vậy $\nabla f \colon \mathbb{R}^n \to \mathbb{R}^n$ là một song ánh, và $g(p) = p \cdot v - f(v)$ với $p = \nabla f(v)$.
2. Hàm $g$ thuộc lớp $C^1$, và $\nabla g$ là ánh xạ ngược của $\nabla f$. Cả hai ánh xạ đều liên tục.
3. Hàm $g$ lồi ngặt và tăng nhanh hơn mọi hàm tuyến tính, và biến đổi Legendre của nó là $f$.
4. Nếu $f$ trơn và [[hessian-matrix|ma trận Hesse]] của nó xác định dương tại mọi điểm, thì $g$ trơn. Các ma trận Hesse của $f$ tại $v$ và của $g$ tại $p = \nabla f(v)$ là nghịch đảo của nhau.
:::

::: proof
1. Cố định $p$. Hàm $h(v) = f(v) - p \cdot v$ liên tục, và $h(v) \ge \lvert v\rvert\bigl( f(v)/\lvert v\rvert - \lvert p\rvert \bigr) \to \infty$. Theo @prop:ext-coercive-min nó có một cực tiểu toàn cục, tại một điểm có $\nabla f(v) = p$. Nếu $h$ đạt giá trị nhỏ nhất tại hai điểm, thì giá trị của nó ở chính giữa hai điểm này nhỏ hơn, vì $h$ lồi ngặt. Cuối cùng, $h$ lồi, nên mỗi $v$ có $\nabla h(v) = 0$ là một điểm đạt giá trị nhỏ nhất theo @thm:convex-critical-global. Vậy $v$ này là duy nhất.

2. Viết $v(p)$ cho nghiệm của $\nabla f(v) = p$. Trước hết ta chứng tỏ rằng $v(p)$ liên tục. Cho $p_j \to p$ và $v_j = v(p_j)$. Vì $v_j$ là một điểm đạt giá trị nhỏ nhất, $f(v_j) - p_j \cdot v_j \le f(0)$. Do đó $f(v_j)/\lvert v_j\rvert \le \lvert p_j\rvert + f(0)/\lvert v_j\rvert$ khi $v_j \ne 0$. Nếu các $v_j$ không bị chặn, thì vế trái dần tới $\infty$ dọc theo một dãy con còn vế phải vẫn bị chặn. Vậy chúng bị chặn. Theo @thm:bolzano-weierstrass-rn mỗi dãy con có một dãy con với một giới hạn $w$. Khi đó $\nabla f(w) = p$ vì $\nabla f$ liên tục, nên $w = v(p)$. Do đó $v_j \to v(p)$.

    Bây giờ lấy $v(p)$ làm một ứng viên cho động lượng $p'$, và $v(p')$ làm một ứng viên cho $p$. Điều này cho
    $$ (p' - p) \cdot v(p) \;\le\; g(p') - g(p) \;\le\; (p' - p) \cdot v(p') . $$ {#eq:hmec-squeeze}
    Vậy $g(p') - g(p) - (p' - p) \cdot v(p)$ nằm giữa $0$ và $\lvert p' - p\rvert\,\lvert v(p') - v(p)\rvert$. Vì $v(p') \to v(p)$, hàm $g$ khả vi với $\nabla g(p) = v(p)$, và đạo hàm này liên tục.

3. Cho $p = (1 - s)p_0 + sp_1$ với $p_0 \ne p_1$ và $0 < s < 1$, và cho $v = v(p)$. Khi đó
    $$ g(p) = (1 - s)\bigl( p_0 \cdot v - f(v) \bigr) + s\bigl( p_1 \cdot v - f(v) \bigr) < (1 - s)g(p_0) + sg(p_1) , $$
    vì $\nabla f(v)$ không thể vừa là $p_0$ vừa là $p_1$. Về độ tăng, cho $R > 0$ và lấy $v = Rp/\lvert p\rvert$. Khi đó $g(p) \ge R\lvert p\rvert - \max_{\lvert v\rvert \le R}f(v)$, nên $g(p)/\lvert p\rvert > R - 1$ với mọi $\lvert p\rvert$ đủ lớn. Vậy phần 1 và 2 đúng cho $g$. Cận trên đúng của $p \cdot v - g(p)$ theo $p$ đạt được khi $\nabla g(p) = v$, tức là tại $p = \nabla f(v)$. Giá trị của nó là $p \cdot v - \bigl( p \cdot v - f(v) \bigr) = f(v)$.

4. Đạo hàm của $\nabla f$ là ma trận Hesse, và nó khả nghịch. Theo @thm:inverse-function ánh xạ ngược $\nabla g$ là trơn, và đạo hàm của nó tại $p$ là ma trận nghịch đảo.
:::

::: lean prop:hmec-legendre-involution
:::

::: corollary cor:hmec-young (Bất đẳng thức Young)
Với mọi $v$ và $p$ trong $\mathbb{R}^n$,
$$ p \cdot v \le f(v) + g(p) , $$ {#eq:hmec-young}
và dấu bằng xảy ra khi và chỉ khi $p = \nabla f(v)$.
:::

::: proof
Đây là định nghĩa của $g(p)$ như một cận trên đúng, cùng với phần 1 của @prop:hmec-legendre-involution cho dấu bằng.
:::

::: lean cor:hmec-young
:::

::: example ex:hmec-quadratic (Một dạng toàn phương)
Với $f(v) = \frac12v \cdot Wv$ và một ma trận xác định dương $W$, $p = Wv$ và
$$ g(p) = p \cdot W^{-1}p - \tfrac12p \cdot W^{-1}p = \tfrac12p \cdot W^{-1}p . $$
Nói riêng, $\frac12\lvert v\rvert^2$ là biến đổi của chính nó, $\frac12m\lvert v\rvert^2$ có biến đổi $\lvert p\rvert^2/(2m)$, và @eq:hmec-young nói rằng $p \cdot v \le \frac12\lvert v\rvert^2 + \frac12\lvert p\rvert^2$.
:::

::: example ex:hmec-quartic (Biến đổi của $\frac14\lvert v\rvert^4$)
Ở đây $\nabla f(v) = \lvert v\rvert^2v$. Nếu nó bằng $p$, thì $\lvert p\rvert = \lvert v\rvert^3$ và $p \cdot v = \lvert v\rvert^4$. Vậy
$$ g(p) = \lvert v\rvert^4 - \tfrac14\lvert v\rvert^4 = \tfrac34\lvert p\rvert^{4/3} . $$ {#eq:hmec-quartic}
Với $n = 1$ và $p = 8$ ta được $v = 2$ và $g(8) = 16 - 4 = 12$. Ma trận Hesse của $f$ bằng $0$ tại $v = 0$, nên phần 4 không áp dụng được. Thật vậy, $g$ thuộc lớp $C^1$, nhưng $g''(p) = \frac13p^{-2/3}$ không bị chặn gần $0$ khi $n = 1$.
:::

Nếu $L$ trơn, và tại mỗi $q$ ma trận Hesse $W$ của nó xác định dương và $L$ tăng nhanh hơn mọi hàm tuyến tính của $v$, thì $L$ là siêu chính quy. Thật vậy, $\mathbb{F}L$ là một vi phôi địa phương theo @eq:hmec-fl-derivative, và nó là một song ánh theo phần 1. Thế năng chỉ dịch $L$ đi một hằng số với mỗi $q$.

## Phương pháp Newton cho phép biến đổi

Với $n = 1$ ta phải giải $f'(v) = p$ với một hàm tăng $f'$. Phương pháp Newton nhanh ở gần nghiệm. Nhưng với $f = \frac14v^4$ điểm xuất phát $v = 0$ có $f''(0) = 0$, và bước Newton không xác định. Vì vậy thuật toán giữ một khoảng chứa nghiệm, và nó chia đôi khoảng khi một bước Newton không tốt.

::: algorithm alg:hmec-legendre (Biến đổi Legendre)
1. đầu vào: $f$ có các tính chất của mục này, $f'$ và $f''$ với $n = 1$, và một số $p$
2. đặt $a = -1$ và $b = 1$; gấp đôi $a$ chừng nào $f'(a) > p$, và gấp đôi $b$ chừng nào $f'(b) < p$
3. đặt $v = 0$
4. lặp lại:
5. $\quad$ đặt $r = f'(v) - p$; nếu $r = 0$, sang bước 9
6. $\quad$ nếu $r < 0$, đặt $a = v$; nếu không, đặt $b = v$
7. $\quad$ đặt $w = \frac12(a + b)$; nếu $f''(v) > 0$ và $\lvert r\rvert$ không quá một nửa giá trị trước của nó, thì thay vào đó đặt $w$ là điểm của $[a, b]$ gần $v - r/f''(v)$ nhất
8. $\quad$ nếu $w = v$ trong số học của máy tính, sang bước 9; nếu không, đặt $v = w$
9. trả về $v$ và $g(p) = pv - f(v)$
:::

Trong vòng thứ nhất không có giá trị trước của $\lvert r\rvert$, và một bước Newton được phép. Bước 2 kết thúc vì $f'$ nhận mọi giá trị thực và là hàm tăng. Trong số học chính xác $v$ hội tụ về nghiệm. Giả sử bước 7 chia đôi khoảng vô hạn lần. Khi đó $b - a \to 0$, và nghiệm vẫn nằm giữa $a$ và $b$. Nếu không, thì từ một vòng nào đó trở đi $\lvert r\rvert$ giảm ít nhất một nửa trong mỗi vòng, nên $f'(v) \to p$, và $v \to (f')^{-1}(p)$ theo phần 2 của @prop:hmec-legendre-involution. Các bước 5 đến 8 là đoạn mã này:

```go file=examples/C8/phaseflow/phaseflow.go region=legendre
v, last := 0.0, math.Inf(1)
for i := 0; i < 300; i++ {
    r := df(v) - p
    if r == 0 {
        break
    } else if r < 0 {
        a = v
    } else {
        b = v
    }
    w := a + (b-a)/2
    if h := d2(v); h > 0 && math.Abs(r) <= last/2 {
        w = math.Min(math.Max(v-r/h, a), b)
    }
    if w == v {
        break
    }
    v, last = w, math.Abs(r)
}
return v, p*v - f(v)
```

Với $f = \frac14v^4$ và $p = 10$ khoảng ban đầu là $[-1, 4]$. Các giá trị của $v$ là $0$, $2$, $2.166667$, $2.154504$ và $2.154434692$, rồi $\sqrt[3]{10} = 2.154434690$ đúng đến mọi chữ số được in. Bước thứ nhất là một phép chia đôi, vì $f''(0) = 0$. Giá trị là $g(10) = 16.158260$. Một sai số $\delta$ của $v$ làm $pv - f(v)$ thay đổi rất ít, vì đạo hàm của hàm này bằng $0$ tại nghiệm.

Với hai biến, hàm `Legendre2` làm giảm $f(v) - p \cdot v$ bằng các bước Newton với ma trận Hesse. Nó rút ngắn một bước không làm hàm giảm đủ. Ở nơi ma trận Hesse không xác định dương, nó đi dọc theo $p - \nabla f(v)$.

::: check chk:hmec-legendre
1. Tìm biến đổi của $f(v) = \cosh v$ trên $\mathbb{R}$.
2. Dùng @cor:hmec-young với $f = \frac14v^4$ để chứng tỏ $pv \le \frac14v^4 + \frac34\lvert p\rvert^{4/3}$. Khi nào dấu bằng xảy ra với $v = 2$?
3. Hàm $f(v) = e^v$ lồi ngặt. $\sup_v(pv - f(v))$ bằng bao nhiêu khi $p > 0$, $p = 0$ và $p < 0$? Giả thiết nào không thỏa mãn?
:::
