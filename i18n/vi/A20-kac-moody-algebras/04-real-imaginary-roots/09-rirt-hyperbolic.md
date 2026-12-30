---
title: "Vượt ra ngoài trường hợp afin"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/09-rirt-hyperbolic.md
source_hash: "c91ac6e3"
translator: agent
reviewed_by: ""
---

Với ma trận hyperbolic $(2, -3; -3, 2)$, các nghiệm thực và các nghiệm ảo được mô tả chính xác bằng một dạng toàn phương. Với các bội của nghiệm ảo, chưa có công thức đóng nào được biết đến.

Cho $A = (2, -3; -3, 2)$, thuộc kiểu hyperbolic (@def:gcmx-hyperbolic). Nó đối xứng, nên dạng chuẩn với $\varepsilon_1 = \varepsilon_2 = 1$ có $(\alpha_i \mid \alpha_j) = a_{ij}$. Viết $(x, y) = x\alpha_1 + y\alpha_2$. Khi đó
$$ ((x, y) \mid (x, y)) = 2q(x, y), \qquad q(x, y) = x^2 - 3xy + y^2 , $$ {#eq:rirt-hyperbolic-form}
và $r_1(x, y) = (3y - x, y)$, $r_2(x, y) = (x, 3x - y)$. Nếu $x$ và $y$ khác không và trái dấu, thì $q(x, y) \ge 1 + 1 + 3 = 5$.

## Các nghiệm thực

Các nghiệm thực là các $(x, y) \in \mathbb{Z}^2$ có $q(x, y) = 1$. Thật vậy, tập $S$ này thỏa các điều kiện của @lem:rirt-real-test: nó chứa $\alpha_1$ và $\alpha_2$; $W$ giữ nguyên $q$; một điểm của $S$ không có hai tọa độ trái dấu; và $(x, 0) \in S$ buộc $x = \pm 1$.

Đặt $u_0 = 0$, $u_1 = 1$ và $u_{k+1} = 3u_k - u_{k-1}$, nên $u_k = 0, 1, 3, 8, 21, 55, \dots$. Đây là các số Fibonacci $F_{2k}$. Các nghiệm thực dương là các cặp $(u_k, u_{k+1})$ và $(u_{k+1}, u_k)$ với $k \ge 0$. Trước hết, $r_2(u_{k+1}, u_k) = (u_{k+1}, u_{k+2})$ và $r_1(u_k, u_{k+1}) = (u_{k+2}, u_{k+1})$, nên mọi cặp này nằm trong $W\Pi$. Ngược lại, cho $(x, y)$ là một nghiệm thực dương có chiều cao ít nhất $2$, với $x < y$; trường hợp $x > y$ là đối xứng, và $x = y$ cho $q = -x^2$. Hai giá trị $y$ thỏa $q(x, y) = 1$ có tổng $3x$, và giá trị nhỏ hơn là $(3x - \sqrt{5x^2 + 4})/2 < x$. Vậy $y$ là giá trị lớn hơn, và $r_2(x, y) = (x, 3x - y)$ có tọa độ thứ hai là $(3x - \sqrt{5x^2 + 4})/2$, nằm trong $[0, x)$. Bằng quy nạp theo chiều cao, $(x, 3x - y) = (u_{k+1}, u_k)$ với một $k$ nào đó, nên $(x, y) = (u_{k+1}, u_{k+2})$. Tám nghiệm thực dương đầu tiên là
$$ (1, 0),\ (0, 1),\ (1, 3),\ (3, 1),\ (3, 8),\ (8, 3),\ (8, 21),\ (21, 8) . $$
@fig:rirt-fibonacci cho thấy các nghiệm này trên hyperbol $q = 1$. Phép kiểm thử `TestFibonacci` so sánh các nghiệm thực tìm được bằng các phép phản xạ, cho tới chiều cao $3000$, với các cặp này.

```go file=examples/A20/roots/roots_test.go region=fibonacci
h := 3000
re := RealRoots(hyp3, h)
want := map[string]bool{}
for k := 0; 2*k+2 < len(fib); k++ {
    x, y := fib[2*k], fib[2*k+2]
    if x+y <= h {
        want[Root{x, y}.key()] = true
        want[Root{y, x}.key()] = true
    }
}
if len(re) != len(want) {
    t.Errorf("%d real roots, want %d", len(re), len(want))
}
for _, v := range re {
    if !want[v.key()] || v[0]*v[0]-3*v[0]*v[1]+v[1]*v[1] != 1 {
        t.Errorf("unexpected real root %v", v)
    }
}
```

::: figure fig:rirt-fibonacci {fig=a20-rirt-fibonacci width=0.8}
Các nghiệm của $(2, -3; -3, 2)$. Các nghiệm thực $(1, 0)$, $(0, 1)$, $(1, 3)$, $(3, 1)$, $(3, 8)$, $(8, 3)$ nằm trên hyperbol $q = 1$. Các nghiệm ảo dương cho tới chiều cao $12$ (các điểm nhỏ) nằm giữa hai đường thẳng $q = 0$ (nét đứt), có hệ số góc $(3 \pm \sqrt5)/2$.
:::

## Các nghiệm ảo

Ở đây $\mathcal{K}$ là tập các $(x, y)$ có $x, y \ge 1$, $2x \le 3y$ và $2y \le 3x$. Các nghiệm ảo dương là các $(x, y) \in Q_+$ có $q(x, y) < 0$. Thật vậy, theo @cor:rirt-imaginary-length, một nghiệm ảo có $q \le 0$, và phương trình $q(x, y) = 0$ không có nghiệm nguyên nào ngoài $0$, vì nếu có thì $x/y$ là một nghiệm hữu tỉ của đa thức $t^2 - 3t + 1$, trong khi cả hai nghiệm của đa thức này là số vô tỉ. Ngược lại, cho $\gamma \in Q_+$ có $q(\gamma) < 0$. Khi đó cả hai tọa độ ít nhất là $1$. Nếu $\gamma \notin \mathcal{K}$, thì có một $i$ với $\langle \gamma, \alpha_i^\vee \rangle > 0$, và $r_i\gamma$ có chiều cao nhỏ hơn, có cùng $q$, và có chung một tọa độ với $\gamma$. Vì $q(r_i\gamma) < 0$, hai tọa độ của nó không trái dấu, nên $r_i\gamma \in Q_+$. Sau hữu hạn bước ta đi tới $\mathcal{K}$, nên $\gamma \in W\mathcal{K}$ là một nghiệm theo @thm:rirt-imaginary.

Các bội đến từ chương trình của Chương 2. Bảng liệt kê mọi nghiệm có $x \ge y \ge 1$ và có chiều cao nhiều nhất $12$; các giá trị tại $(y, x)$ cũng như vậy, do tính đối xứng của $A$.

| Nghiệm | $q$ | bội | Nghiệm | $q$ | bội |
| --- | --- | --- | --- | --- | --- |
| $(1, 1)$ | $-1$ | $1$ | $(5, 4)$ | $-19$ | $9$ |
| $(2, 1)$ | $-1$ | $1$ | $(5, 5)$ | $-25$ | $16$ |
| $(2, 2)$ | $-4$ | $1$ | $(6, 3)$ | $-9$ | $3$ |
| $(3, 1)$ | $1$ | $1$ | $(6, 4)$ | $-20$ | $9$ |
| $(3, 2)$ | $-5$ | $2$ | $(6, 5)$ | $-29$ | $23$ |
| $(3, 3)$ | $-9$ | $3$ | $(6, 6)$ | $-36$ | $39$ |
| $(4, 2)$ | $-4$ | $1$ | $(7, 3)$ | $-5$ | $2$ |
| $(4, 3)$ | $-11$ | $4$ | $(7, 4)$ | $-19$ | $9$ |
| $(4, 4)$ | $-16$ | $6$ | $(7, 5)$ | $-31$ | $27$ |
| $(5, 2)$ | $-1$ | $1$ | $(8, 3)$ | $1$ | $1$ |
| $(5, 3)$ | $-11$ | $4$ | $(8, 4)$ | $-16$ | $6$ |

Bảng bỏ qua các điểm có $q > 0$ và $q \neq 1$, như $(4, 1)$, $(6, 2)$ và $(9, 3)$. Chương trình tìm thấy chiều $0$ tại mọi điểm ấy. Các nghiệm trong cùng một $W$-quỹ đạo có cùng bội theo @thm:rirt-weyl-roots, và bảng cho thấy một số cặp như vậy: $r_1(4, 2) = (2, 2)$, $r_1(6, 3) = (3, 3)$, $r_1(5, 3) = (4, 3)$, $r_1(8, 4) = (4, 4)$ và $r_1(7, 4) = (5, 4)$. Trong mỗi $W$-quỹ đạo gồm các nghiệm ảo, bội được xác định bởi phần tử của $\mathcal{K}$, nhưng $\mathcal{K}$ vô hạn.

Carbone, Freyn và Lee nêu một bài toán mở: tìm một công thức đóng hiệu quả cho chiều của các không gian nghiệm ảo của các đại số Kac-Moody hyperbolic và các đại số Kac-Moody kiểu bất định khác [@carbonefreynlee2014, p. 2]. Đến ngày 30 tháng 12 năm 2026, chúng tôi không biết lời giải nào. Một bản thảo năm 2025 của Kleinschmidt, Malcha và Nicolai nghiên cứu một đại số hyperbolic có hạng $3$ cho tới mức $5$, nhưng nó không cho công thức đóng nào [@kleinschmidtmalchanicolai2025].

::: check chk:rirt-hyperbolic
1. Tìm hai nghiệm thực dương tiếp theo sau $(21, 8)$ và $(8, 21)$.
2. $(9, 4)$ có phải là nghiệm không? Nếu có, nó là nghiệm thực hay nghiệm ảo?
:::
