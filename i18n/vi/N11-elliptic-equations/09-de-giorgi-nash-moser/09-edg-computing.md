---
title: "Tính toán với hệ số thô"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/09-edg-computing.md
source_hash: "85608016"
translator: agent
reviewed_by: ""
---

## Nơi bốn hạt gặp nhau

Chứng minh của @thm:edg-holder cho một số mũ, nhưng không cho một con số hữu ích. Trong tấm của @fig:edg-opening, số mũ là bao nhiêu? Ở đó ma trận là $A = k(x) I$ với $k$ vô hướng, và như vậy ít tự do hơn so với @prop:edg-sharp-exponent. Các điểm xấu nhất là những điểm mà bốn hạt gặp nhau và hai vật liệu xen kẽ nhau.

::: example ex:edg-quadrants (Bốn góc phần tư)
Chia mặt phẳng bằng hai đường thẳng vuông góc qua $0$. Cho $k = a$ trong hai góc phần tư đối đỉnh và $k = b$ trong hai góc còn lại, với $a > b > 0$. Đo $\theta$ từ đường phân giác của một trong hai góc phần tư có $k = a$. Ta tìm một nghiệm $u = r^\alpha s(\theta)$ với $0 < \alpha < 1$, chẵn theo $\theta$ và lẻ đối với phép đối xứng qua đường thẳng $\theta = \frac\pi2$. Nó điều hòa trong mỗi góc phần tư nếu
$$ s = \cos \alpha\theta \ \text{ với } |\theta| \le \tfrac\pi4 , \qquad s = \cot \tfrac{\alpha\pi}{4} \, \sin \alpha \big( \tfrac\pi2 - \theta \big) \ \text{ với } \tfrac\pi4 \le \theta \le \tfrac{3\pi}{4} . $$
Thừa số trong công thức làm cho $s$ liên tục tại $\theta = \frac\pi4$. Thông lượng qua đường thẳng liên tục nếu $a \sin \frac{\alpha\pi}{4} = b \cot \frac{\alpha\pi}{4} \cos \frac{\alpha\pi}{4}$, tức là
$$ \tan^2 \frac{\alpha\pi}{4} = \frac ba , \qquad \alpha = \frac4\pi \arctan \sqrt{\frac ba} . $$ {#eq:edg-quadrant-exponent}
Như trong @prop:edg-sharp-exponent, $u$ cũng là một nghiệm yếu gần $0$. Độ tương phản $a / b = 4$ cho $\alpha = 0.5903$, và $a / b = 9$ cho $0.4097$. Khi $a = b$, ta được $\alpha = 1$, và $u$ là hàm tuyến tính.
:::

Các số này lớn hơn $\sqrt{b/a}$, tức là $\frac12$ và $\frac13$. Piccinini và Spagnolo chứng minh rằng @eq:edg-quadrant-exponent với $b = a_0$ và $a = a_1$ là số mũ xấu nhất trong số mọi độ dẫn nhiệt *vô hướng* trong mặt phẳng [@piccininispagnolo1972]. Vậy bốn hạt tại một điểm đã xấu tới mức xấu nhất mà một cấu trúc có thể đạt tới.

## Một chương trình giải cho các hạt

Một lược đồ sai phân hữu hạn mà phải lấy đạo hàm của $k$ thì vô dụng ở đây. Thay vào đó, ta dùng sự cân bằng nhiệt. Chia hình vuông đơn vị thành $N \times N$ ô cạnh $h = \frac1N$, và cho mỗi ô $i$ một độ dẫn nhiệt $k_i$ và một nhiệt độ chưa biết $u_i$ tại tâm của nó. Tổng lượng nhiệt đi vào một ô qua bốn mặt của nó bằng $0$. Đây là một phương pháp *thể tích hữu hạn*.

Thông lượng qua mặt giữa hai ô $i$ và $j$ là bao nhiêu? Giữa hai tâm, nhiệt đi qua một lớp bề dày $\frac h2$ của mỗi vật liệu. Theo @ex:ewk-wall, hai lớp này hoạt động như một lớp với trung bình điều hòa. Vậy thông lượng qua mặt có độ dài $h$ là
$$ h \, k_{ij} \, \frac{u_j - u_i}{h} = k_{ij} (u_j - u_i) , \qquad k_{ij} = \frac{2 k_i k_j}{k_i + k_j} . $$ {#eq:edg-face}
Tại một bức tường có nhiệt độ cho trước, chỉ có nửa ô nằm giữa, nên thừa số là $2 k_i$. Ma trận của hệ đối xứng và có các dấu của @prop:emx-discrete. Vậy nhiệt độ rời rạc đạt giá trị lớn nhất trên các bức tường, với mọi cấu trúc.

::: algorithm alg:edg-oscillation (Số mũ của một nghiệm với hệ số thô)
Đầu vào: các độ dẫn nhiệt của $N^2$ ô, nhiệt độ trên một phần của biên, một điểm $x_0$ và các bán kính $r, \frac r2, \dots, \frac{r}{2^m}$. Đầu ra: số mũ đo được tại $x_0$.
1. Giải các phương trình cân bằng với các thông lượng @eq:edg-face bằng phương pháp gradient liên hợp.
2. Với mỗi bán kính, tính hiệu $\omega$ của giá trị lớn nhất và giá trị nhỏ nhất trong các ô có tâm nằm trong hình cầu.
3. Tìm đường thẳng khớp nhất với các điểm $(\log r, \log \omega)$. Hệ số góc của nó là số mũ.
:::

```go file=examples/N11/rough/rough.go region=solve
// Edge gives the temperature at a boundary point, or false if no heat flows
// there.
type Edge func(x, y float64) (float64, bool)

// Solve computes the temperature in the cells. The flux through the face
// between two cells is the difference of their temperatures times the harmonic
// mean of their conductivities.
func (p Plate) Solve(g Edge) []float64 {
    n, s := p.N, newSystem(p.N)
    h := 1 / float64(n)
    wall := func(k int, x, y float64) { // half a cell lies before the wall
        if t, ok := g(x, y); ok {
            s.d[k] += 2 * p.A[k]
            s.b[k] += 2 * p.A[k] * t
        }
    }
    for k := range p.A {
        i, j := k%n, k/n
        x, y := (float64(i)+0.5)*h, (float64(j)+0.5)*h
        r, t := s.near(k)
        if i < n-1 {
            s.join(k, r, &s.e[k], harmonic(p.A[k], p.A[r]))
        } else {
            wall(k, 1, y)
        }
        if j < n-1 {
            s.join(k, t, &s.u[k], harmonic(p.A[k], p.A[t]))
        } else {
            wall(k, x, 1)
        }
        if i == 0 {
            wall(k, 0, y)
        }
        if j == 0 {
            wall(k, x, 0)
        }
    }
    return s.solve()
}
```

Việc khớp đường thẳng chỉ thêm vài dòng (`Exponent` trong cùng tệp). Hình cầu phải lớn so với $h$. Trong một hình cầu gồm vài ô, dao độ đo được phản ánh lưới nhiều hơn là phản ánh $u$.

::: example ex:edg-measured (Số mũ, đo được)
Lấy $N = 256$, bốn góc phần tư của @ex:edg-quadrants với tâm ở chính giữa hình vuông, các giá trị chính xác của $u$ trên biên, và $r = \frac14$ với $m = 3$. Hình cầu cuối cùng có bán kính bằng $8$ ô.

| Độ tương phản | Số mũ chính xác | Đo được | $\sqrt{a_0 / a_1}$ |
| --- | --- | --- | --- |
| $1$ | $1$ | $1.013$ | $1$ |
| $4$ | $0.5903$ | $0.591$ | $0.500$ |
| $9$ | $0.4097$ | $0.396$ | $0.333$ |

@fig:edg-measured cho thấy các dao độ. Trong một hình vuông gồm $8 \times 8$ hạt ngẫu nhiên với $N = 128$, chương trình đo số mũ tại tất cả $49$ góc trong của các hạt. Các giá trị nhỏ nhất là $0.70$ với độ tương phản $4$ và $0.44$ với độ tương phản $9$. Chúng ứng với một lưới không mịn và với các hình cầu không lớn hơn nửa hạt. Nhưng chúng phù hợp với lý thuyết, vốn không cho phép giá trị nào dưới $0.59$ và $0.41$.
:::

::: figure fig:edg-measured {fig=n11-edg-measured width=0.75}
Dao độ của nghiệm tính được trong các hình cầu quanh tâm của bốn góc phần tư, với ba độ tương phản. Cả hai trục theo thang lôgarit. Các điểm là số đo, và các đường thẳng có hệ số góc chính xác @eq:edg-quadrant-exponent.
:::

## Bài toán trong ô

Cùng sự cân bằng đó cho hệ số thuần nhất hóa. Với $e = e_1$, viết $u = x_1 + \chi$ với $\chi$ tuần hoàn. Cột đầu và cột cuối của các ô bây giờ kề nhau, và hàng đầu và hàng cuối cũng vậy.

::: algorithm alg:edg-cell (Hệ số thuần nhất hóa)
Đầu vào: các độ dẫn nhiệt của $N^2$ ô trong một chu kỳ. Đầu ra: phần tử $\bar A_{11}$ của ma trận @eq:edg-homogenized.
1. Bước nhảy của $x_1$ qua một mặt đứng là $h$. Thông lượng của nó đã biết, và nó được đưa vào vế phải của các phương trình cân bằng cho $\chi$.
2. Tìm $\chi$ bằng phương pháp gradient liên hợp. Ma trận có hạt nhân là các hằng số, và vế phải có tổng $0$, nên phương pháp hội tụ.
3. Cộng các thông lượng $k_{ij} ( h + \chi_j - \chi_i )$ trên mọi mặt đứng, và nhân với $h$.
:::

```go file=examples/N11/rough/rough.go region=cell
// Cell solves the periodic cell problem for the direction (1, 0). The result is
// the mean flux in this direction, which is the first entry of the homogenized
// matrix.
func (p Plate) Cell() float64 {
    s := newSystem(p.N)
    for k := range p.A {
        r, t := s.near(k)
        c := harmonic(p.A[k], p.A[r])
        s.join(k, r, &s.e[k], c)
        s.join(k, t, &s.u[k], harmonic(p.A[k], p.A[t]))
        s.b[k] += c // the flux of the function x through the face
        s.b[r] -= c
    }
    v, flux := s.solve(), 0.0
    for k := range p.A {
        r, _ := s.near(k)
        flux += s.e[k] * (1 + v[r] - v[k])
    }
    return flux / float64(len(p.A))
}
```

Chương trình đo $x_1$ theo đơn vị ô, nên bước nhảy của nó là $1$.

::: example ex:edg-cell (Bàn cờ, tính bằng máy)
Với dòng nhiệt nằm ngang qua các lớp thẳng đứng của $1$ và $4$, chương trình trả về $1.6$, sai khác sai số làm tròn. Với bàn cờ, nó cho

| $N$ | $16$ | $32$ | $64$ | $128$ | chính xác |
| --- | --- | --- | --- | --- | --- |
| $1$ và $4$ | $1.9450$ | $1.9754$ | $1.9891$ | $1.9952$ | $2$ |
| $1$ và $9$ | $2.6796$ | $2.8138$ | $2.8930$ | $2.9389$ | $3$ |

Nếu ta chia đôi $h$, thì sai số giảm đi $2.2$, $2.3$ và $2.3$ lần ở hàng thứ nhất và khoảng $1.7$ lần ở hàng thứ hai. Với các bài toán trơn, sai số giảm $4$ lần. Nguyên nhân là các góc. Gần một góc, $\nabla \chi$ có độ lớn $r^{\alpha - 1}$, sai số của năng lượng xấp xỉ $h^{2\alpha}$, và $2^{2\alpha}$ là $2.27$ khi $\alpha = 0.5903$ và $1.76$ khi $\alpha = 0.4097$. Vậy số mũ của chương này hiện ra trong một bảng sai số.
:::

::: check chk:edg-computing
1. @eq:edg-quadrant-exponent cho gì khi $\frac ab \to \infty$? Hãy so sánh nó với $\sqrt{b/a}$.
2. Vì sao chương trình dùng trung bình điều hòa trên một mặt, chứ không dùng trung bình cộng? Hãy thử cả hai với các lớp.
3. Trong @ex:edg-measured, độ tương phản $1$ cho $1.013$, chứ không phải $1$. Sự sai khác đến từ đâu?
4. Làm thế nào để tìm $\bar A_{12}$ với một thay đổi nhỏ của @alg:edg-cell?
:::
