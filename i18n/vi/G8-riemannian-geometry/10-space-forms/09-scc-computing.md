---
title: "Tính toán với các nhóm"
source: content/G8-riemannian-geometry/10-space-forms/09-scc-computing.md
source_hash: "a432778a"
translator: agent
reviewed_by: ""
---

## Nhóm của hình bát giác

Cho $P$ là hình bát giác có tâm $o = (0, 0, 1)$ trong mô hình hyperboloid, và cho trung điểm của cạnh $s_k$ nằm theo hướng $\frac{k\pi}{4}$. Phép ghép cạnh $a_k$ là phép tịnh tiến theo hướng này một đoạn $2r$, với $\cosh r = 1 + \sqrt{2}$. Nó biến $s_{k+4}$ thành $s_k$, và $a_{k+4} = a_k^{-1}$.

```go file=examples/G8/spaceforms/spaceforms.go region=octagon
// Translation returns the translation by the length d along the line through (0, 0, 1) with the angle t.
func Translation(t, d float64) Mat {
    x, y := math.Cos(t), math.Sin(t)
    c, s := math.Cosh(d), math.Sinh(d)
    return Mat{
        {1 + (c-1)*x*x, (c - 1) * x * y, s * x},
        {(c - 1) * x * y, 1 + (c-1)*y*y, s * y},
        {s * x, s * y, c},
    }
}

// Pairing returns the side pairing a_k of the octagon. The inverse of a_k is a_{k+4}.
func Pairing(k int) Mat {
    return Translation(float64(k)*math.Pi/4, 2*math.Acosh(1+math.Sqrt2))
}
```

Cho $F \colon \mathbb{H}^2 \to X$ là phủ của mặt $X$ trong @ex:scc-octagon, trùng với ánh xạ dán trên $P$, và gọi $\Gamma$ là nhóm biến đổi phủ của nó. Gần cạnh $s_{k+4}$, các ánh xạ $F \circ a_k$ và $F$ trùng nhau. Vậy $F \circ a_k = F$ theo @thm:rgeo-isometry-rigidity, và $a_k \in \Gamma$. Các ảnh $\gamma P$ lấp đầy $\mathbb{H}^2$, và các ảnh kề với $\gamma P$ là các $\gamma a_kP$. Một đường đi từ $o$ đến $\gamma o$ tránh các đỉnh thì đi qua hữu hạn cạnh, nên $\gamma$ là một tích của các phép ghép cạnh. Quanh một đỉnh có tám ảnh gặp nhau. Điều này cho một hệ thức có dạng của từ trong @ex:scc-octagon:
$$ a_0\,a_1^{-1}\,a_2\,a_3^{-1}\,a_0^{-1}\,a_1\,a_2^{-1}\,a_3 = 1 . $$ {#eq:scc-relation}

Theo @prop:chad-axis, mỗi $\gamma \ne 1$ trong $\Gamma$ có một trục. Các $a_k$ bảo toàn định hướng, nên $\gamma$ là một phép tịnh tiến dọc theo trục một độ dài $\ell$. Trục cho một đường trắc địa đóng có độ dài $\ell$ trong $X$, và mọi đường trắc địa đóng đều xuất hiện theo cách này. Trong một cơ sở có trục nằm trong một mặt phẳng tọa độ, ma trận của $\gamma$ là một phép tịnh tiến như ở trên, nên vết của nó là $1 + 2\cosh\ell$.

::: algorithm alg:scc-octagon (Các đường trắc địa đóng ngắn của mặt bát giác)
1. đầu vào: số chữ cái $w$
2. tính các ma trận $a_0, \dots, a_7$ và kiểm tra @eq:scc-relation
3. với mỗi từ theo các $a_k$ có không quá $w$ chữ cái và không có hai chữ cái kề nhau $a_k$, $a_{k+4}$, tính tích $\gamma$
4. nếu $\gamma \ne 1$, tính $\ell$ từ $\operatorname{tr}\gamma = 1 + 2\cosh\ell$
5. trả về các giá trị khác nhau $\ell$ theo thứ tự tăng dần
:::

Các ma trận thỏa mãn @eq:scc-relation với sai số không quá $10^{-10}$ trong mỗi phần tử. Nhưng một từ có ít chữ cái có thể cho một đường trắc địa dài. Vậy một danh sách chỉ dựa trên hữu hạn từ không chứng minh được rằng một độ dài nào đó vắng mặt. Với nhóm này, số học giúp ta.

::: proposition prop:scc-octagon-lengths (Các độ dài có thể có)
Với mỗi $\gamma \ne 1$ trong $\Gamma$, có các số nguyên $m, n \ge 1$ với
$$ \cosh\frac{\ell}{2} = m + n\sqrt{2} , \qquad m \text{ lẻ} , \qquad |m - n\sqrt{2}| \le 1 . $$ {#eq:scc-lengths}
Vậy độ dài nhỏ nhất của một đường trắc địa đóng của $X$ là $2\,\mathrm{arcosh}(1 + \sqrt{2}) = 3.05714$.
:::

::: proof
Trong mô hình đĩa, các phép đẳng cự bảo toàn định hướng là $z \mapsto \frac{\alpha z + \beta}{\bar{\beta}z + \bar{\alpha}}$ với $|\alpha|^2 - |\beta|^2 = 1$. Tích của hai phép như vậy có $\alpha'' = \alpha\alpha' + \beta\bar{\beta}'$ và $\beta'' = \alpha\beta' + \beta\bar{\alpha}'$. Phép tịnh tiến một đoạn $d$ theo hướng $\phi$ từ tâm có $\alpha = \cosh\frac{d}{2}$ và $\beta = \sinh\frac{d}{2}\,e^{i\phi}$. Phép liên hợp không làm thay đổi $\operatorname{Re}\alpha$, nên một phép tịnh tiến một đoạn $\ell$ có $|\operatorname{Re}\alpha| = \cosh\frac{\ell}{2}$.

Đặt $\varepsilon = e^{i\pi/4}$ và $u = \sinh^2 r = 2 + 2\sqrt{2}$. Với $a_k$, ta có $\alpha = 1 + \sqrt{2}$ và $\beta = \sqrt{u}\,\varepsilon^k$. Ta chứng minh rằng với mỗi $\gamma \in \Gamma$
$$ \alpha \in 1 + \sqrt{2}\,\mathbb{Z}[\sqrt{2}, i] , \qquad \beta \in \sqrt{u}\,\mathbb{Z}[\varepsilon] . $$
Điều này đúng với các $a_k$, và các tích bảo toàn nó: $u = \sqrt{2} \cdot \sqrt{2}(1 + \sqrt{2})$ và $u\varepsilon = \sqrt{2}(1 + \sqrt{2})(1 + i)$. Vậy $u\,\mathbb{Z}[\varepsilon] \subseteq \sqrt{2}\,\mathbb{Z}[\sqrt{2}, i]$, và $\beta\bar{\beta}'$ nằm trong đó. Do đó $\operatorname{Re}\alpha = m + n\sqrt{2}$ với $m$ lẻ. Ta chọn dấu của $(\alpha, \beta)$ sao cho nó dương.

Trường $\mathbb{Q}(\sqrt{2}, i)$ có tự đẳng cấu $\sigma$ với $\sigma(\sqrt{2}) = -\sqrt{2}$ và $\sigma(i) = i$. Nó giao hoán với phép liên hợp phức. Viết $\beta = \sqrt{u}\,\beta_0$ và áp dụng $\sigma$ cho $|\alpha|^2 - u|\beta_0|^2 = 1$. Kết quả là
$$ |\sigma(\alpha)|^2 + (2\sqrt{2} - 2)\,|\sigma(\beta_0)|^2 = 1 . $$
Vậy $|m - n\sqrt{2}| = |\operatorname{Re}\sigma(\alpha)| \le 1$. Vì $m + n\sqrt{2} = \cosh\frac{\ell}{2} > 1$, tổng và hiệu của hai số là dương, nên $m, n \ge 1$. Giá trị nhỏ nhất là $1 + \sqrt{2}$, và các $a_k$ có giá trị này.
:::

Theo thứ tự của độ dài, các cặp đầu tiên thỏa mãn @eq:scc-lengths là các cặp sau đây. Chương trình tìm được mỗi cặp bằng một từ có số chữ cái đã ghi. Nó tính với $\alpha$ và $\beta/\sqrt{u}$ bằng số nguyên, không tính với các ma trận. Vậy bảng là đầy đủ.

| $(m, n)$ | $(1, 1)$ | $(3, 2)$ | $(5, 3)$ | $(5, 4)$ | $(7, 5)$ | $(9, 6)$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\ell$ | $3.05714$ | $4.89690$ | $5.82807$ | $6.11428$ | $6.67201$ | $7.10738$ |
| số chữ cái | $1$ | $2$ | $2$ | $2$ | $3$ | $4$ |

## Điểm của một xuyến phẳng

::: algorithm alg:scc-lattice-moduli (Điểm của một xuyến phẳng trong $D$)
1. đầu vào: một cơ sở $a, b$ của một dàn phẳng, với $b$ ở bên trái $a$
2. tính một cơ sở rút gọn $c, d$ bằng @alg:rmet-lattice
3. đặt $x = \frac{\langle c, d \rangle}{|c|^2}$ và $y = \frac{|\det(c, d)|}{|c|^2}$
4. nếu $d$ ở bên phải $c$ và $x + iy$ là một điểm trong của $D$, thay $x$ bởi $-x$
5. trả về $x + iy$
:::

::: example ex:scc-moduli-point (Một dàn có cơ sở dài)
Cho $a = (4, 1)$ và $b = (7, 4)$. Thuật toán trừ $2a$ khỏi $b$ và được $(-1, 2)$, là vectơ ngắn hơn $a$. Cơ sở rút gọn là $c = (-1, 2)$, $d = (-4, -1)$, với $|c|^2 = 5$, $\langle c, d \rangle = 2$ và $\det(c, d) = 9$. Vậy điểm là $0.4 + 1.8i$. Với $300$ dàn ngẫu nhiên, phép thử đổi cơ sở bằng các ma trận ngẫu nhiên của $SL(2, \mathbb{Z})$, và điểm không đổi với sai số không quá $10^{-6}$.
:::

::: check chk:scc-computing
1. Ma trận của một phép tịnh tiến trong $O^+(2, 1)$ có vết $15$. Tìm $\ell$.
2. Có đường trắc địa đóng nào với $\cosh\frac{\ell}{2} = 2 + \sqrt{2}$ trên mặt bát giác không?
3. Điểm nào của $D$ ứng với dàn có cơ sở $(1, 0)$, $(5, 1)$?
:::
