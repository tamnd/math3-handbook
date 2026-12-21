---
title: Tính đường trắc địa bằng máy
source: content/G3-curves-and-surfaces/08-geodesics/08-geo-numeric.md
source_hash: "3cf8e163"
translator: agent
reviewed_by: ""
---

Trừ trên những mặt đơn giản nhất, phương trình đường trắc địa không có nghiệm dạng đóng. Máy tính giải chúng từng bước, và cùng phương pháp đó mang các vectơ đi bằng phép vận chuyển song song. Bài toán khó hơn là tìm một đường trắc địa giữa hai điểm cho trước. Ta giải nó bằng phương pháp bắn: ta thay đổi vận tốc ban đầu cho đến khi đường trắc địa trúng đích.

## Tích phân các phương trình

Với trạng thái $\mathbf{y} = (u, v, u', v') \in \mathbb{R}^4$, hệ @eq:geo-equations là $\mathbf{y}' = \mathbf{f}(\mathbf{y})$, trong đó
$$ \mathbf{f}(u, v, u', v') = \Big( u', \ v', \ -\sum_{i, j} \Gamma^1_{ij}\,(x^i)'(x^j)', \ -\sum_{i, j} \Gamma^2_{ij}\,(x^i)'(x^j)' \Big) . $$ {#eq:geo-first-order}
Các tổng chạy theo $i, j = 1, 2$, nên ký hiệu hỗn hợp xuất hiện hai lần, như $2\Gamma^k_{12}$ trong @eq:geo-equations. Chương trình cần các ký hiệu Christoffel như một hàm của $(u, v)$. Với một mặt tròn xoay chúng đến từ @eq:geo-revolution-symbols. Với một bản đồ tổng quát chúng đến từ mêtric qua các sai phân của @alg:egr-christoffel ở Chương 7.

```go file=examples/G3/geodesic/geodesic.go region=equations
// Rate is the right side of the geodesic equations written as a system of order one: the second derivative of
// the k-th coordinate is -Gamma^k_ij d^i d^j, summed over i and j, where d = (u', v') is the velocity.
func Rate(g Symbols, y State) State {
    gam := g(y[0], y[1])
    d := [2]float64{y[2], y[3]}
    var acc [2]float64
    for k := 0; k < 2; k++ {
        for i := 0; i < 2; i++ {
            for j := 0; j < 2; j++ {
                acc[k] -= gam[k][i][j] * d[i] * d[j]
            }
        }
    }
    return State{y[2], y[3], acc[0], acc[1]}
}
```

Ta giải $\mathbf{y}' = \mathbf{f}(\mathbf{y})$ bằng phương pháp Runge-Kutta cổ điển, như trong @sec:scv-numeric. Nó có sai số cấp $h^4$ với bước $h$. Trong chương trình, `Integrate` thực hiện các bước của @alg:geo-integrate với $\mathbf{f}$ bất kỳ, và `Geodesic` áp dụng nó cho `Rate`.

::: algorithm alg:geo-integrate (Một đường trắc địa bằng phương pháp Runge-Kutta)
Đầu vào: các ký hiệu, một trạng thái ban đầu $\mathbf{y}_0 = (u_0, v_0, u_0', v_0')$, một thời gian $T$ và một số bước $n$.

1. Đặt $h = T/n$.
2. Với $i = 0, 1, \dots, n - 1$, tính $\mathbf{k}_1 = \mathbf{f}(\mathbf{y}_i)$, $\mathbf{k}_2 = \mathbf{f}(\mathbf{y}_i + h\mathbf{k}_1/2)$, $\mathbf{k}_3 = \mathbf{f}(\mathbf{y}_i + h\mathbf{k}_2/2)$ và $\mathbf{k}_4 = \mathbf{f}(\mathbf{y}_i + h\mathbf{k}_3)$, rồi đặt $\mathbf{y}_{i+1} = \mathbf{y}_i + h(\mathbf{k}_1 + 2\mathbf{k}_2 + 2\mathbf{k}_3 + \mathbf{k}_4)/6$.
3. Trả về $\mathbf{y}_0, \dots, \mathbf{y}_n$.
:::

::: lean alg:geo-integrate
:::

Các phép kiểm thử so chương trình với những đáp án ta đã biết. Trên mặt cầu đơn vị, đường trắc địa từ $(u, v) = (0, 0)$ với vận tốc đơn vị $(\cos 0.7, \sin 0.7)$ là một đường tròn lớn theo @prop:geo-sphere. Trên $0 \le t \le 2.5$ với $2500$ bước, sai số lớn nhất trong không gian là $2.9 \times 10^{-14}$. Trên mặt xuyến với $A = 2$ và $R = 0.8$, các hằng số Clairaut của ba đường trắc địa không đổi với sai số khoảng $10^{-14}$ trong thời gian $40$, như @thm:geo-clairaut khẳng định. Với các ký hiệu lấy từ sai phân của mêtric, sau thời gian $5$ một đường trắc địa kết thúc cách đường dùng các ký hiệu chính xác $9.3 \times 10^{-7}$.

## Phương pháp bắn

Để tìm một đường trắc địa từ $\mathbf{p} = \mathbf{x}(p_1, p_2)$ đến $\mathbf{q} = \mathbf{x}(q_1, q_2)$, cho $\mathbf{e}(\mathbf{w})$ là điểm, trong bản đồ, tại thời điểm $1$ của đường trắc địa từ $\mathbf{p}$ với vận tốc ban đầu $\mathbf{w} = (u_0', v_0')$. Ta giải hai phương trình $\mathbf{F}(\mathbf{w}) = \mathbf{e}(\mathbf{w}) - (q_1, q_2) = \mathbf{0}$ với hai ẩn bằng [[newton-method|phương pháp Newton]]. Khi $\mathbf{q}$ gần $\mathbf{p}$, giá trị đoán $\mathbf{w} = (q_1 - p_1, q_2 - p_2)$ là tốt, vì theo @thm:geo-exp-diffeo $\exp_{\mathbf{p}}$ gần với ánh xạ đồng nhất gần $\mathbf{0}$.

::: algorithm alg:geo-shooting (Một đường trắc địa giữa hai điểm bằng phương pháp bắn)
Đầu vào: các ký hiệu, các điểm $(p_1, p_2)$ và $(q_1, q_2)$ trong bản đồ, một giá trị đoán đầu tiên $\mathbf{w}$, số bước $n$, một bước $\delta$ cho các sai phân, một dung sai và một số lần lặp tối đa.

1. Tính $\mathbf{F}(\mathbf{w})$ bằng @alg:geo-integrate, từ trạng thái $(p_1, p_2, w_1, w_2)$ đến thời điểm $1$.
2. Nếu $\lVert \mathbf{F}(\mathbf{w}) \rVert$ nhỏ hơn dung sai, hoặc đã hết số lần lặp, trả về $\mathbf{w}$ và $\lVert \mathbf{F}(\mathbf{w}) \rVert$.
3. Với $j = 1, 2$, lập cột thứ $j$ của ma trận $J$ của $\mathbf{F}'(\mathbf{w})$ là $(\mathbf{F}(\mathbf{w} + \delta\mathbf{e}_j) - \mathbf{F}(\mathbf{w} - \delta\mathbf{e}_j))/(2\delta)$.
4. Thay $\mathbf{w}$ bằng $\mathbf{w} - J^{-1}\mathbf{F}(\mathbf{w})$, và quay lại bước 1.
:::

::: lean alg:geo-shooting
:::

Hàm `Shoot` của chương trình thực hiện các bước này. Phép kiểm thử bắn trên mặt xuyến với $A = 2$ và $R = 0.8$ từ $\mathbf{p} = \mathbf{x}(0, 0.3)$ đến $\mathbf{q} = \mathbf{x}(1.5, 2.0)$, với $400$ bước và $\delta = 10^{-6}$. Giá trị đoán $\mathbf{w} = (1.5, 1.7)$ là kém, và bước Newton đầu tiên vượt quá xa tới $(0.0147, 14.32)$, nhưng sau bảy bước nó dừng tại $\mathbf{w} = (0.687829470, 3.442596155)$, và đường trắc địa lệch khỏi $\mathbf{q}$ một khoảng $6.7 \times 10^{-15}$ trong bản đồ. Độ dài của nó là tốc độ $\sqrt{E u_0'^2 + G v_0'^2} = 3.346648$. @fig:geo-shooting cho thấy các lần thử và độ lệch. Trong các bước cuối, số chữ số đúng tăng khoảng gấp đôi sau mỗi bước, như phương pháp Newton hứa hẹn gần một nghiệm đơn.

::: figure fig:geo-shooting {fig=g3-geo-shooting width=1.0}
Phương pháp bắn trên mặt xuyến với $A = 2$ và $R = 0.8$ từ $\mathbf{p} = \mathbf{x}(0, 0.3)$ đến $\mathbf{q} = \mathbf{x}(1.5, 2.0)$. Trái: các đường trắc địa trên $[0, 1]$ với các vận tốc ban đầu mà phương pháp Newton thử, từ giá trị đoán $\mathbf{w} = \mathbf{q} - \mathbf{p}$ trong bản đồ. Đường cuối cùng trúng $\mathbf{q}$. Phải: độ lệch trong bản đồ trên thang lũy thừa của $10$, theo bước của phương pháp Newton. Máy tính đã kiểm tra rằng phương pháp kết thúc tại giá trị của chương trình Go với sai số $10^{-8}$, với độ lệch dưới $10^{-12}$.
:::

Phương pháp bắn tìm ra một đường trắc địa, không phải đường ngắn nhất. Các điểm của mặt xuyến được nối bởi vô số đường trắc địa, quấn quanh ống hoặc quanh trục theo những cách khác nhau, và giá trị đoán quyết định phương pháp Newton tìm ra đường nào. Nếu giá trị đoán kém, phương pháp có thể không hội tụ chút nào (@exr:geo-shooting-compute).

## Vận chuyển song song

Hệ @eq:geo-transport-system cho một trường song song dọc theo một đường cong cho trước $(u(t), v(t))$ là tuyến tính theo $(a, b)$, và cùng phương pháp Runge-Kutta giải được nó. Ta đưa thời gian vào trạng thái, để `Integrate` áp dụng được mà không cần sửa. Hàm `Transport` của chương trình làm việc này.

::: algorithm alg:geo-transport (Vận chuyển song song dọc theo một đường cong)
Đầu vào: các ký hiệu, một đường cong $c(t) = (u(t), v(t))$ cùng đạo hàm của nó, các thành phần $(a_0, b_0)$ của một vectơ tiếp xúc trong cơ sở $\mathbf{x}_u$, $\mathbf{x}_v$ tại $c(0)$, một thời gian $T$ và một số bước $n$.

1. Cho $\mathbf{f}(t, 0, a, b) = (1, 0, r_1, r_2)$, trong đó $r_k = -\sum_{i, j} \Gamma^k_{ij}(c(t))\,c_i'(t)\,w_j$ với $w = (a, b)$.
2. Giải $\mathbf{y}' = \mathbf{f}(\mathbf{y})$ từ $(0, 0, a_0, b_0)$ bằng @alg:geo-integrate với thời gian $T$ và $n$ bước.
3. Trả về hai thành phần cuối của $\mathbf{y}_n$.
:::

::: lean alg:geo-transport
:::

Phép kiểm thử mang vectơ đơn vị $\mathbf{x}_u/\lVert \mathbf{x}_u \rVert$ quanh các vòng vĩ độ của mặt cầu đơn vị, với $4000$ bước, và so kết quả với @eq:geo-latitude-rotation. Với $v_0 = 0.3$, $\pi/6$ và $1.2$ sai số nhiều nhất là $2.2 \times 10^{-13}$. Với $v_0 = \pi/6$ vectơ quay về thành vectơ đối của nó.

Chương trình của Chương 9 vận chuyển vectơ trong không gian, theo $\mathbf{w}' = -\langle \mathbf{w}, \mathbf{N}' \rangle\,\mathbf{N}$, không dùng ký hiệu Christoffel. Một phép kiểm thử so sánh hai chương trình. Cả hai mang $\mathbf{x}_u/\lVert \mathbf{x}_u \rVert$ đi một vòng quanh đường tròn bán kính $0.5$ tâm $(0.4, 0.7)$ trong bản đồ của mặt xuyến. Chúng quay nó cùng một góc $0.582128125$, với sai số $3.8 \times 10^{-12}$. Định lý Gauss-Bonnet địa phương của Chương 9 giải thích góc này: nó là tích phân của $K$ trên miền bên trong đường cong.

::: check chk:geo-numeric
1. Một bước của @alg:geo-integrate cần bao nhiêu lần tính các ký hiệu? Một lần lặp của @alg:geo-shooting cần bao nhiêu lần, với $n$ bước cho mỗi đường trắc địa?
2. Vì sao tốc độ $\sqrt{E u'^2 + 2F u'v' + G v'^2}$ của một đường trắc địa tính được là một phép kiểm tra tốt cho chương trình?
3. Bắn từ $\mathbf{p}$ đến $\mathbf{q} = \mathbf{p}$ với giá trị đoán $\mathbf{w} = \mathbf{0}$: phương pháp Newton trả về gì, và đó là đường trắc địa nào?
:::
