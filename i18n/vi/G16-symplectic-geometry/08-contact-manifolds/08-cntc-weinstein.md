---
title: "Giả thuyết Weinstein"
source: content/G16-symplectic-geometry/08-contact-manifolds/08-cntc-weinstein.md
source_hash: "92f9297c"
translator: agent
reviewed_by: ""
---

Mọi ví dụ của ta về các dòng Reeb trên các đa tạp đóng đều có quỹ đạo đóng. Ellipsoid có ít nhất hai. Trên xuyến $T^3$ có vô số quỹ đạo đóng. Có phải luôn có một quỹ đạo đóng không?

Đây không phải là một tính chất của các dòng nói chung. Trong @ex:hflw-linear-flow, một dòng Hamilton trên một mức đóng của $T^4$ hoàn toàn không có quỹ đạo đóng. Nhưng trên mức đó dạng symplectic không khớp, nên mức không có kiểu tiếp xúc. Trước đó Rabinowitz đã tìm ra các quỹ đạo tuần hoàn trên các siêu mặt đặc biệt của $\mathbb{R}^{2n}$. Weinstein tìm nội dung hình học của các giả thiết, và năm 1979 ông nêu ra một giả thuyết với điều kiện tiếp xúc [@weinstein1979]. Ngày nay giả thuyết được phát biểu cho mọi dạng tiếp xúc.

**Giả thuyết Weinstein** nói rằng: *với mỗi dạng tiếp xúc trên một đa tạp đóng, trường Reeb có một quỹ đạo đóng.* Nó nói về mọi dạng, chứ không phải về một dạng cho mỗi cấu trúc. Đây là một khẳng định mạnh, vì theo @ex:cntc-forms-differ, các quỹ đạo đóng thay đổi theo dạng.

## Những gì đã biết

Các trường hợp sau đây là các định lý, mà ta phát biểu không chứng minh.

- *Các siêu mặt trong một không gian pha.* Năm 1987 Viterbo chứng minh giả thuyết cho các siêu mặt đóng kiểu tiếp xúc trong $\mathbb{R}^{2n}$ [@viterbo1987]. Chương 11 chứng minh trường hợp này bằng các dung lượng symplectic.
- *Các cấu trúc xoắn quá mức và mặt cầu.* Năm 1993 Hofer chứng minh giả thuyết trong số chiều $3$ cho các cấu trúc xoắn quá mức và cho mọi dạng tiếp xúc trên $S^3$ [@hofer1993]. Ông dùng các đường cong chỉnh hình trong phép symplectic hóa.
- *Số chiều ba.* Năm 2007 Taubes chứng minh giả thuyết cho mọi đa tạp đóng có số chiều $3$, với các phương trình của Seiberg và Witten [@taubes2007].

Trong các số chiều cao hơn, có các kết quả cho nhiều lớp đa tạp. Một bản thảo của Oh, đăng vào tháng 12 năm 2024, thông báo một chứng minh cho trường hợp tổng quát [@oh2024]. Tác giả rút lại bản thảo vào tháng 9 năm 2025, vì ông không loại trừ được một khả năng trong lập luận. Tính đến tháng 12 năm 2026, ta không biết chứng minh nào, nên ta gọi trường hợp tổng quát là còn mở.

## Một phép thử bằng chương trình

Với hình cầu đơn vị $\{\pi(|z_1|^2 + |z_2|^2) \le 1\}$, mọi quỹ đạo Reeb trên biên là đóng với chu kỳ $1$. Những gì còn lại của chúng sau một thay đổi nhỏ? Lấy siêu mặt hình sao
$$ S_\varepsilon = \{H = 1\} , \qquad H = \pi(|z_1|^2 + |z_2|^2) + \varepsilon\pi^2q_1^2q_2^2 . $$ {#eq:cntc-quartic}
Theo hướng $u$, các điểm của nó gần $0$ hơn bởi một thừa số phụ thuộc vào $q_1$ và $q_2$. Theo @eq:cntc-period và @eq:cntc-sphere-forms, ta chờ đợi rằng chu kỳ của một quỹ đạo còn tồn tại là chu kỳ cũ của nó, trừ đi $\varepsilon$ lần giá trị trung bình của $\pi^2q_1^2q_2^2$ trên quỹ đạo cũ. Các quỹ đạo còn tồn tại có lẽ là những quỹ đạo mà tại đó giá trị trung bình này là tới hạn trong số mọi quỹ đạo. Giá trị trung bình là
$$ m = \frac{\pi^2}{4}|z_1|^2|z_2|^2\Big(1 + \frac12\cos 2\phi\Big) , $$ {#eq:cntc-mean}
trong đó $\phi$ là góc giữa $z_1$ và $z_2$. Các quỹ đạo của hình cầu tạo thành mặt cầu $\mathbb{C}P^1$. Trên đó $m$ có sáu điểm tới hạn: $z_2 = 0$ và $z_1 = 0$ với $m = 0$, và bốn điểm với $\pi|z_1|^2 = \pi|z_2|^2 = \frac12$. Ở đó $\phi = 0, \pi$ cho $m = \frac{3}{32}$, và $\phi = \pm\frac\pi2$ cho $m = \frac{1}{32}$.

Đây là một lập luận kinh nghiệm. Chương trình kiểm tra nó. Chương trình bắt đầu tại mỗi đường tròn trong sáu đường tròn và tìm một điểm $z$ và một thời gian $T$ sao cho dòng của $H$ đưa $z$ trở lại.

```go file=examples/G16/contact/contact.go region=closed
// Closed looks for a closed characteristic of {H = 1} in R^4 near z, with the period near T for the field of H.
// It runs Gauss-Newton steps for the equations flow_T(z) = z, H(z) = 1 and (z - z0).X(z0) = 0.
func Closed(h func(Vec) float64, x func(Vec) Vec, z Vec, T float64) (Vec, float64, float64) {
    z0 := z
    res := func(u [5]float64) (r [6]float64) {
        p := Vec{u[0], u[1], u[2], u[3]}
        e, x0 := Flow(x, p, u[4]), x(z0)
        for i := range p {
            r[i] = e[i] - p[i]
            r[5] += (p[i] - z0[i]) * x0[i]
        }
        r[4] = h(p) - 1
        return r
    }
    u := [5]float64{z[0], z[1], z[2], z[3], T}
    for k := 0; k < 12; k++ {
        u = gaussNewton(res, u)
    }
    worst := 0.0
    for _, r := range res(u) {
        worst = math.Max(worst, math.Abs(r))
    }
    return Vec{u[0], u[1], u[2], u[3]}, u[4], worst
}
```

Với $\varepsilon = 0.1$, chương trình tìm được sáu đường đặc trưng đóng, với các sai số trong các phương trình dưới $10^{-10}$. Bảng so sánh các diện tích, tức là các chu kỳ của trường Reeb.

| Quỹ đạo | $1 - \varepsilon m$ | Chu kỳ tính được |
|---|---|---|
| $z_2 = 0$, và $z_1 = 0$ | $1$ | $1$ |
| gần $z_1 = \pm z_2$ | $0.990625$ | $0.99095$ |
| gần $z_1 = \pm iz_2$ | $0.996875$ | $0.99690$ |

Trong hàng thứ nhất các số là chính xác, vì trên mặt phẳng $z_2 = 0$ trường $X_H$ là trường của hình cầu. Các chênh lệch khác có cỡ $\varepsilon^2$. Một phép tính loại này tìm các quỹ đạo ở gần một quỹ đạo đã biết. Nó không cho thấy rằng không có các quỹ đạo khác, và nó không chứng minh trường hợp nào của giả thuyết.

## Chu kỳ ngắn nhất

Với ellipsoid $\partial E(a, b)$ có $a \le b$, chu kỳ ngắn nhất là $a$. Đây là diện tích của đĩa nhỏ nhất mà một mặt phẳng tọa độ cắt ra từ $E(a, b)$. Ta có thể thấy số này từ bên ngoài, không cần dòng, hay không? Hãy tưởng tượng rằng ta đẩy $E(a, b)$ qua một cái lỗ, hoặc vào trong một hình trụ, bằng các ánh xạ symplectic. Chương 10 và 11 định nghĩa các dung lượng symplectic, và với ellipsoid, chu kỳ ngắn nhất hóa ra là một số như vậy. Ở đó các quỹ đạo đóng trở thành một công cụ để chứng tỏ rằng một miền không vừa trong một miền khác.

::: check chk:cntc-weinstein
1. Vì sao @ex:hflw-linear-flow không mâu thuẫn với giả thuyết?
2. Chứng tỏ rằng $S_\varepsilon$ có hình sao với mỗi $\varepsilon \ge 0$.
3. Nêu hai đa tạp đóng có số chiều $3$ mà chương này chứng minh giả thuyết cho một dạng tiếp xúc, và tìm một quỹ đạo đóng trên mỗi đa tạp.
:::
