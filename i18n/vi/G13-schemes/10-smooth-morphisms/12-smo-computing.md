---
title: "Tìm các số nguyên tố xấu bằng máy"
source: content/G13-schemes/10-smooth-morphisms/12-smo-computing.md
source_hash: "2d90e92b"
translator: agent
reviewed_by: ""
---

## Một đường cong trên các số nguyên

Cho $g \in \mathbb{Z}[x, y]$ và $X = \operatorname{Spec}\mathbb{Z}[x, y]/(g)$. Thớ trên một số nguyên tố $p$ là đường cong $g = 0$ trên $\mathbb{F}_p$, nếu $g$ không phải là hằng số modulo $p$. Ta gọi một số nguyên tố $p$ là *xấu* đối với $g$ nếu thớ $X_p$ không trơn với số chiều tương đối $1$ trên $\mathbb{F}_p$. Theo @thm:smo-regular và @lem:smo-minor, $p$ là xấu khi và chỉ khi $g$, $\partial g/\partial x$ và $\partial g/\partial y$ có một không điểm chung trong $\overline{\mathbb{F}}_p$. Điều này gồm cả trường hợp $p$ chia hết $g$. Tại mỗi điểm trên một số nguyên tố tốt, $X$ trơn trên $\mathbb{Z}$. Nếu đường cong trên $\mathbb{Q}$ cũng trơn thì iđêan sinh bởi $g$, $\partial g/\partial x$ và $\partial g/\partial y$ chứa một số nguyên khác $0$. Vậy chỉ có hữu hạn số nguyên tố xấu, và $X$ trơn với số chiều tương đối $1$ trên tập mở gồm các điểm còn lại của $\operatorname{Spec}\mathbb{Z}$.

Không điểm ấy có thể có tọa độ trong một trường lớn hơn $\mathbb{F}_p$. Vậy thử tất cả các điểm có tọa độ trong $\mathbb{F}_p$ là không đủ. Ta dùng đại số tuyến tính. Cho $g$ là monic theo $y$ với bậc $e \ge 1$. Với một vành $K$, vành $K[x, y]/(g)$ là tự do trên $K[x]$ với cơ sở $1, y, \dots, y^{e - 1}$. Với $h \in K[x, y]$, gọi $M(h)$ là ma trận cỡ $e \times e$ của phép nhân với $h$. Định thức của nó là kết thức $\operatorname{Res}_y(g, h)$. Theo @eq:talg-adjugate, định thức này là một bội của $h$ trong $K[x, y]/(g)$, nên nó nằm trong iđêan $(g, h)$.

::: algorithm alg:smo-bad-primes (Các số nguyên tố xấu của một đường cong phẳng afin)
*Đầu vào:* $g \in \mathbb{Z}[x, y]$, monic theo $y$. *Đầu ra:* các số nguyên tố xấu của $g$, hoặc “không có câu trả lời”. Đi cùng mỗi số nguyên tố xấu là các hoành độ $x$ của các điểm kỳ dị trên $\overline{\mathbb{F}}_p$, được cho dưới dạng các nghiệm của một đa thức.

1. Tính $R_1 = \det M(\partial g/\partial y)$ và $R_2 = \det M(\partial g/\partial x)$ trong $\mathbb{Z}[x]$.
2. Tính $N = \operatorname{Res}_x(R_1, R_2) \in \mathbb{Z}$. Nếu một trong các $R_i$ là một hằng số $c \neq 0$, lấy $N = c$. Nếu không, và nếu một trong chúng là $0$, lấy $N = 0$. Nếu $N = 0$, dừng với “không có câu trả lời”.
3. Với mỗi số nguyên tố $p$ chia hết $N$: đưa ma trận cỡ $e \times 2e$ là $(M(\partial g/\partial y) \mid M(\partial g/\partial x))$ trên $\mathbb{F}_p[x]$ về một ma trận tam giác bằng các phép biến đổi cột. Gọi $D_p$ là tích các phần tử trên đường chéo của nó. Nếu $D_p$ không phải là một phần tử khả nghịch của $\mathbb{F}_p[x]$ thì $p$ là xấu, và các nghiệm của $D_p$ là các hoành độ $x$. Với $D_p = 0$, mỗi $x$ đều là một nghiệm.
:::

*Vì sao thuật toán đúng.* Số $N$ nằm trong iđêan $(R_1, R_2)$ của $\mathbb{Z}[x]$, nên nó nằm trong $(g, \partial g/\partial y, \partial g/\partial x)$. Nếu $p$ là xấu thì $N$ bằng $0$ tại không điểm chung, và $p$ chia hết $N$. Bây giờ cố định $p$. Các cột của ma trận sinh ra iđêan của $\partial g/\partial x$ và $\partial g/\partial y$ trong $\mathbb{F}_p[x, y]/(g)$. Vậy đối hạt nhân là $Q = \mathbb{F}_p[x, y]/(g, \partial g/\partial x, \partial g/\partial y)$. Các phép biến đổi cột không làm nó thay đổi. Các điểm của $\operatorname{Spec} Q$ là các điểm kỳ dị. Thớ của $Q$ trên một giá trị của $x$ khác $0$ khi và chỉ khi ma trận tam giác không khả nghịch ở đó, tức là khi $D_p = 0$ ở đó.

Trong `examples/G13/smooth/`, bước 3 là hàm `Singular`, và các bước 1 đến 3 là hàm này:

```go file=examples/G13/smooth/smooth.go region=bad
// Bad returns D_p for each bad prime p of the curve g = 0, where g is monic in y. The answer false means "no answer".
func Bad(g Curve) (map[int][]int, bool) {
    N := resultant(det(g.matrix(g.dy())), det(g.matrix(g.dx())))
    if N.Sign() == 0 {
        return nil, false
    }
    bad := map[int][]int{}
    for _, p := range primes(N) {
        if D := Singular(g, p); len(D) != 1 { // D is not a constant, or it is 0 and has length 0
            bad[p] = D
        }
    }
    return bad, true
}
```

Câu trả lời “không có câu trả lời” có thể xuất hiện dù thớ tổng quát là trơn, nếu $R_1$ và $R_2$ có một nghiệm chung thuộc về hai giá trị khác nhau của $y$. Một phép đổi tọa độ thường giúp được.

## Hai đường cong bậc ba

::: example ex:smo-bad-primes (Các số nguyên tố $2$ và $37$)
1. Cho $g = y^2 - x^3 + x$. Khi đó $M(2y) = \begin{pmatrix} 0 & 2(x^3 - x) \\ 2 & 0 \end{pmatrix}$ và $M(1 - 3x^2)$ là một bội của ma trận đơn vị. Vậy $R_1 = -4(x^3 - x)$ và $R_2 = (3x^2 - 1)^2$. Chương trình tìm được $\lvert N \rvert = 4096 = 2^{12}$. Tại $p = 2$, ma trận có các cột $0$, $0$ và các cột của $(x + 1)^2$ nhân với ma trận đơn vị. Vậy $D_2 = (x + 1)^4$, và $2$ là xấu với điểm $(1, 0)$, như trong @ex:smo-good-reduction.
2. Cho $g = y^2 + y - x^3 + x$. Bây giờ $\partial g/\partial y = 2y + 1$ và $R_1 = -(4x^3 - 4x + 1)$. Giá trị của $4x^3 - 4x + 1$ tại các không điểm của $3x^2 - 1$ là $1 \pm 8/(3\sqrt{3})$, với tích $1 - 64/27 = -37/27$. Điều này giải thích kết quả $\lvert N \rvert = 37^2$ của chương trình. Vậy $37$ là ứng viên duy nhất, và $D_{37}$ có nghiệm duy nhất là $5$. Với $x = 5$, ta cần $2y + 1 = 0$, nên $y = 18$. Thật vậy, $3 \cdot 5^2 - 1 = 74$, $2 \cdot 18 + 1 = 37$ và $18^2 + 18 - 5^3 + 5 = 222 = 6 \cdot 37$ đều bằng $0$ modulo $37$. Số nguyên tố $2$ là tốt, vì $2y + 1 = 1$ modulo $2$ (@fig:smo-bad-primes).
:::

::: figure fig:smo-bad-primes {fig=g13-smo-bad-primes width=0.95}
Các điểm của $y^2 + y = x^3 - x$ có tọa độ trong $\mathbb{F}_p$ với năm số nguyên tố. Đường cong trơn với $p = 2, 3, 5, 7$. Với $p = 37$, chương trình tìm được điểm kỳ dị $(5, 18)$.
:::

Thuật toán xét đường cong afin. Còn các điểm ở vô cực thì sao? Bao đóng xạ ảnh của đường cong thứ hai là $y^2z + yz^2 = x^3 - xz^2$. Với $z = 0$, ta được $x = 0$, nên có một điểm $(0 : 1 : 0)$ trên mỗi số nguyên tố. Trong mảnh $y = 1$, phương trình là $z + z^2 - x^3 + xz^2 = 0$, và đạo hàm theo $z$ là $1$ tại $(0, 0)$. Vậy điểm này trơn trên mỗi số nguyên tố. Lập luận này cũng dùng được cho mỗi phương trình $y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6$, vì các số hạng với $a_1, \dots, a_6$ không làm thay đổi phần tuyến tính $z$. Với các đường cong như vậy, các số nguyên tố xấu của đường cong xạ ảnh là các số nguyên tố xấu của đường cong afin. Với các đường cong khác, bạn phải kiểm tra các mảnh chứa các điểm ở vô cực.

::: check chk:smo-computing
1. Tìm các số nguyên tố xấu của $y^2 = x^3 + 1$ bằng tay.
2. Thuật toán cho kết quả gì với $g = y - x^5$?
3. Tìm các số nguyên tố xấu của $x^2 + y^2 = 1$ trong mặt phẳng afin, và của bao đóng xạ ảnh của nó.
4. Trên $\mathbb{Q}$, đặt $x = 4X$ và $y = 8Y$ trong $y^2 = x^3 - x$. Tìm một phương trình trên $\mathbb{Z}$ cho các tọa độ mới sao cho nó trơn trên $\mathbb{F}_2$. Điều gì xảy ra với bao đóng xạ ảnh của nó trên $\mathbb{F}_2$? Một dạng bậc ba khác trên $\mathbb{Z}$ có thể cho cùng đường cong xạ ảnh trên $\mathbb{Q}$ và một đường cong trơn trên $\mathbb{F}_2$ không? Bạn sẽ cần gì để chứng minh câu trả lời “không”?
:::
