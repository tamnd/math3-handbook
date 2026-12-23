---
title: "Một đạo hàm không cần giới hạn"
source: content/G13-schemes/10-smooth-morphisms/01-smo-opening.md
source_hash: "1c6214f4"
translator: agent
reviewed_by: ""
---

## Một số có bình phương bằng không

Cho $A$ là một vành. Trong các số đối ngẫu $A[\varepsilon]$, ta có $\varepsilon^2 = 0$ (@def:aff-thickening). Vậy $(a + \varepsilon)^m = a^m + ma^{m - 1}\varepsilon$, vì mọi số hạng khác của định lý nhị thức đều chứa $\varepsilon^2$. Với một đa thức $f \in A[x]$, gọi $f'$ là đa thức có $mx^{m - 1}$ ở chỗ của mỗi $x^m$. Lấy tổng, ta được
$$ f(a + b\varepsilon) = f(a) + f'(a)\,b\,\varepsilon \qquad (a, b \in A) . $$ {#eq:smo-dual}
Đây là công thức Taylor, và ở đây nó là một đẳng thức chính xác. Nó đúng trên mọi vành, kể cả khi $m = 0$ trong $A$.

::: algorithm alg:smo-dual (Tính đạo hàm bằng các số đối ngẫu)
*Đầu vào:* một đa thức $f = c_0 + c_1x + \dots + c_dx^d$ trên $\mathbb{Z}/m$, và $a \in \mathbb{Z}/m$. *Đầu ra:* $f(a)$ và $f'(a)$.

1. Đặt $r = 0$ trong $(\mathbb{Z}/m)[\varepsilon]$.
2. Với $i = d, d - 1, \dots, 0$, thay $r$ bằng $r \cdot (a + \varepsilon) + c_i$.
3. Trả về hai phần của $r = f(a) + f'(a)\varepsilon$.
:::

*Vì sao thuật toán đúng.* Các bước 1 và 2 là quy tắc Horner cho $f(a + \varepsilon)$, và @eq:smo-dual cho kết quả. Không có công thức nào của đạo hàm xuất hiện trong chương trình.

```go file=examples/G13/smooth/smooth.go region=dual
// Dual is the number A + B e over Z/m, where e^2 = 0.
type Dual struct{ A, B int }

// Taylor returns f(a + e) for f = c[0] + c[1] x + c[2] x^2 + ... over Z/m. The numbers a and c[i] lie between 0 and m-1.
func Taylor(c []int, a, m int) Dual {
    var r Dual
    for i := len(c) - 1; i >= 0; i-- {
        r = Dual{(r.A*a + c[i]) % m, (r.A + r.B*a) % m} // r (a + e) + c[i]
    }
    return r
}
```

Với đồ thị trong @fig:smo-opening, chương trình trả về $f(2 + \varepsilon) = 3 + 4\varepsilon$ trên $\mathbb{F}_5$.

## Các vectơ tiếp xúc của một đường cong

Cho $k$ là một trường, $g \in k[x, y]$, và $(a, b)$ là một điểm có tọa độ trong $k$ trên đường cong $g = 0$. Một cấu xạ từ $\operatorname{Spec} k[\varepsilon]$ đến đường cong, xuất phát tại $(a, b)$, là một nghiệm $(a + u\varepsilon, b + v\varepsilon)$ của $g = 0$. Theo @eq:smo-dual cho từng biến, điều này có nghĩa là
$$ \frac{\partial g}{\partial x}(a, b)\,u + \frac{\partial g}{\partial y}(a, b)\,v = 0 . $$ {#eq:smo-tangent}
Vậy các vectơ tiếp xúc tại một điểm tạo thành một không gian vectơ, có số chiều $1$ hoặc $2$. Số chiều là $2$ khi và chỉ khi cả hai đạo hàm triệt tiêu tại điểm đó.

::: example ex:smo-tangent-line (Một đường cong có tiếp tuyến tại mỗi điểm)
Cho $g = y^2 - x^3 + x$. Các đạo hàm là $1 - 3x^2$ và $2y$. Cho đặc số của $k$ khác $2$, và giả sử cả hai đạo hàm triệt tiêu tại $(a, b)$. Khi đó $b = 0$, nên $a \in \{0, 1, -1\}$. Nhưng ở đó $1 - 3a^2$ là $1$ hoặc $-2$, và nó khác $0$. Vậy đường cong $y^2 = x^3 - x$ có một tiếp tuyến tại mỗi điểm có tọa độ trong $k$.

Trong đặc số $2$, các đạo hàm là $1 + x^2 = (1 + x)^2$ và $0$. Chúng triệt tiêu tại $(1, 0)$, và điểm này nằm trên đường cong. Tại đó, mỗi vectơ $(u, v)$ là một vectơ tiếp xúc.
:::

Các tọa độ là các số nguyên, nên đường cong sống trên $\mathbb{Z}$, và ta có một đường cong trên mỗi số nguyên tố. Số nguyên tố $2$ khác với các số còn lại. Mục đích của ta là một ngôn ngữ trong đó điều này là một khẳng định về một cấu xạ $X \to \operatorname{Spec}\mathbb{Z}$. Muốn vậy, ta cần các đạo hàm của một hàm trước khi chọn một điểm.

::: check chk:smo-opening
1. Tính $f(1 + \varepsilon)$ với $f = x^4 + x$ trên $\mathbb{Z}/6$. Đạo hàm $f'(1)$ là gì?
2. Cho $k$ có đặc số $p$. Với những $u$ nào thì $(a + u\varepsilon)^p = a^p$?
3. Tìm các vectơ tiếp xúc của $xy = 0$ tại $(0, 0)$ và tại $(1, 0)$.
4. Các đa thức $x^5 - x$ và $0$ có cùng các giá trị trên $\mathbb{F}_5$. Chúng có cùng đạo hàm không?
:::
