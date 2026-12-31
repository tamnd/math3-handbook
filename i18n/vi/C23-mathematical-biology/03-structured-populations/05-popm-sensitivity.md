---
title: Tốc độ nào quan trọng nhất?
source: content/C23-mathematical-biology/03-structured-populations/05-popm-sensitivity.md
source_hash: "0a6bed69"
translator: agent
reviewed_by: ""
---

Rùa biển đầu to đẻ trứng trên các bãi biển, và gần như mọi công sức bảo vệ chúng đều dồn vào các trứng này. Năm 1987, Crouse, Crowder và Caswell hỏi đây có phải là cách dùng công sức tốt nhất không [@crousecrowdercaswell1987, page 1412]. Một thay đổi của một phần tử của ma trận dự phóng làm thay đổi $\lambda$. Với cùng một thay đổi nhỏ, phần tử nào làm $\lambda$ thay đổi nhiều nhất?

## Đạo hàm của một trị riêng đơn

::: theorem thm:popm-sensitivity (Độ nhạy và độ co giãn) {lean="none: chứng minh dùng các phần bù đại số và định lý hàm ẩn; Mathlib có cả hai, nhưng không có mệnh đề này về trị riêng"}
Cho $A$ là một ma trận thực cỡ $m \times m$, và cho $\lambda$ là một trị riêng thực có bội đại số 1, với một vectơ bên phải $w$ và một vectơ bên trái $v$. Khi đó $v^{\mathsf T} w \ne 0$, và ta chuẩn hóa sao cho $v^{\mathsf T} w = 1$. Có một hàm $\lambda(\cdot)$ thuộc lớp $C^1$ trên một lân cận của $A$ trong $\mathbb{R}^{m \times m}$, với $\lambda(A) = \lambda$, sao cho $\lambda(B)$ là một trị riêng của $B$, và
$$ \frac{\partial \lambda}{\partial a_{ij}} = v_i w_j . $$ {#eq:popm-sensitivity}
Nếu thêm $\lambda \ne 0$, các số $e_{ij} = \frac{a_{ij}}{\lambda} \frac{\partial \lambda}{\partial a_{ij}}$ có tổng $\sum_{i,j} e_{ij} = 1$.
:::

Số $\partial \lambda / \partial a_{ij}$ là độ nhạy của $\lambda$ theo phần tử $a_{ij}$. Số $e_{ij} = \partial \ln \lambda / \partial \ln a_{ij}$ là **độ co giãn của tốc độ tăng trưởng** theo $a_{ij}$: thay đổi tương đối của $\lambda$ ứng với một thay đổi tương đối nhỏ của $a_{ij}$. Với nghiệm Perron của một ma trận bất khả quy, định lý áp dụng được với $v, w > 0$, nên mọi độ nhạy đều dương.

::: proof
Đặt $p(z, B) = \det(zI - B)$, một đa thức theo $z$ và theo các phần tử $b_{ij}$. Gọi $\operatorname{adj} M$ là ma trận phụ hợp của $M$, tức là ma trận chuyển vị của ma trận các phần bù đại số của nó, sao cho $M \operatorname{adj} M = (\operatorname{adj} M) M = (\det M) I$.

Khai triển $\det(zI - B)$ theo hàng $i$. Các phần bù đại số của hàng $i$ không phụ thuộc vào các phần tử của hàng $i$, và phần tử ở vị trí $(i, j)$ là $z \delta_{ij} - b_{ij}$. Vậy $\partial p / \partial b_{ij} = -(\operatorname{adj}(zI - B))_{ji}$. Đạo hàm theo $z$ là tổng theo $k$ của các đạo hàm theo các phần tử chéo $z$ của hàng $k$, nên $\partial p / \partial z = \operatorname{tr} \operatorname{adj}(zI - B)$.

Đặt $M = \lambda I - A$. Trị riêng là đơn, nên hạt nhân của $M$ được sinh bởi $w$, hạt nhân của $M^{\mathsf T}$ được sinh bởi $v$, và $M$ có hạng $m - 1$. Từ $M \operatorname{adj} M = 0$, mỗi cột của $\operatorname{adj} M$ là một bội của $w$. Từ $(\operatorname{adj} M) M = 0$, mỗi hàng là một bội của $v^{\mathsf T}$. Vậy $\operatorname{adj} M = c \, w v^{\mathsf T}$ với một số $c$. Vì $\lambda$ là một nghiệm đơn của $p(\cdot, A)$,
$$ 0 \ne \frac{\partial p}{\partial z}(\lambda, A) = \operatorname{tr} \operatorname{adj} M = c \, v^{\mathsf T} w . $$
Vậy $c \ne 0$ và $v^{\mathsf T} w \ne 0$. Chuẩn hóa sao cho $v^{\mathsf T} w = 1$; khi đó $c = \partial p / \partial z \ne 0$. Theo @thm:implicit-function, phương trình $p(z, B) = 0$ có một nghiệm $z = \lambda(B)$ thuộc lớp $C^1$ gần $(\lambda, A)$, và
$$ \frac{\partial \lambda}{\partial a_{ij}} = - \frac{\partial p / \partial a_{ij}}{\partial p / \partial z} = \frac{(\operatorname{adj} M)_{ji}}{c} = \frac{c \, w_j v_i}{c} = v_i w_j . $$
Cuối cùng, $\sum_{i,j} a_{ij} v_i w_j = v^{\mathsf T} A w = \lambda v^{\mathsf T} w = \lambda$, nên các độ co giãn có tổng bằng 1.
:::

::: example ex:popm-three-elasticities (Các độ co giãn của ba lớp)
Với @ex:popm-three-vectors, $\lambda = 3/2$, $w = (1, 1/3, 1/9)$, $v = (1, 3, 3)$ và $v^{\mathsf T} w = 7/3$. Chia $v$ cho $7/3$ để được $v^{\mathsf T} w = 1$. Bốn phần tử khác $0$ có các độ co giãn
$$ e(f_2) = \frac{3 \cdot 1 \cdot \frac13}{\frac32 \cdot \frac73} = \frac27 , \quad e(f_3) = \frac{4.5 \cdot \frac19}{\frac72} = \frac17 , \quad e(s_1) = \frac{\frac12 \cdot 3 \cdot 1}{\frac72} = \frac37 , \quad e(s_2) = \frac{\frac12 \cdot 3 \cdot \frac13}{\frac72} = \frac17 . $$
Tổng bằng 1. Sự sống sót trong năm thứ nhất có độ co giãn lớn nhất, và $e(s_1) = e(f_2) + e(f_3)$, $e(s_2) = e(f_3)$. Định lý tiếp theo giải thích hai đẳng thức này.
:::

::: pitfall pit:popm-impossible-entry (Độ nhạy của một bước chuyển không thể xảy ra)
@eq:popm-sensitivity cũng đúng với các phần tử bằng $0$. Trong @ex:popm-three-elasticities, $\partial \lambda / \partial a_{31} = v_3 w_1 / \bar T = 9/7$, lớn bằng $\partial \lambda / \partial s_1$. Nhưng $a_{31}$ là xác suất để một con mới sinh bỏ qua lớp thứ hai, điều mà không con vật nào làm được. Một độ nhạy là đạo hàm của một công thức, và nó không nói gì về những thay đổi nào có thể xảy ra. Độ co giãn của một phần tử bằng $0$ là $0$, nên các độ co giãn không có khuyết điểm này.
:::

## Sự sống sót theo tuổi

Trong một ma trận Leslie, các độ co giãn có một dạng đơn giản. Gọi $\omega$ là tuổi sinh đẻ cuối cùng, tức là $i$ lớn nhất với $f_i > 0$.

::: theorem thm:popm-hamilton (Độ co giãn theo tỉ lệ sống sót theo tuổi) {lean="none: chứng minh lấy đạo hàm của tổng Euler-Lotka; Mathlib có định lý hàm ẩn, nhưng không có ma trận Leslie"}
Cho $L$ là ma trận Leslie @eq:popm-leslie với mọi $s_a > 0$ và một $\ell_i f_i > 0$ nào đó, và cho $\lambda$ là nghiệm của @eq:popm-euler-lotka. Khi đó $\lambda$ là một hàm thuộc lớp $C^1$ của $f_1, \dots, f_m$ và $s_1, \dots, s_{m-1}$, với
$$ \frac{f_i}{\lambda} \frac{\partial \lambda}{\partial f_i} = \frac{\ell_i f_i \lambda^{-i}}{\bar T} , \qquad e_a = \frac{s_a}{\lambda} \frac{\partial \lambda}{\partial s_a} = \frac{1}{\bar T} \sum_{i > a} \ell_i f_i \lambda^{-i} , $$ {#eq:popm-hamilton}
trong đó $\bar T$ là thời gian thế hệ của @eq:popm-leslie-vectors. Vậy $e_a$ không tăng theo $a$, $e_a - e_{a+1}$ là độ co giãn theo $f_{a+1}$, và $e_a = 0$ với $a \ge \omega$.
:::

::: proof
Đặt $\varphi(x; f, s) = \sum_i \ell_i f_i x^{-i}$ với $x > 0$, $f \in \mathbb{R}^m$ và $s \in \mathbb{R}^{m-1}$, trong đó $\ell_i = s_1 \cdots s_{i-1}$. Đây là một tập mở, và $\varphi$ là một đa thức theo $x^{-1}$, $f$ và $s$, nên nó thuộc lớp $C^1$ ở đó. Tại một điểm với $s_a > 0$, $\partial \ell_i / \partial s_a = \ell_i / s_a$ với $i > a$ và bằng $0$ với $i \le a$. Nghiệm $\lambda$ thỏa mãn $\varphi(\lambda; f, s) = 1$, và
$$ \frac{\partial \varphi}{\partial x}(\lambda) = - \sum_i i \, \ell_i f_i \lambda^{-i-1} = - \frac{\bar T}{\lambda} < 0 . $$
Theo @thm:implicit-function cho phương trình $\varphi = 1$ với ẩn $x$, nghiệm gần $\lambda$ là một hàm thuộc lớp $C^1$ của $(f, s)$. Ở những nơi mọi $f_i \ge 0$, nghiệm này là nghiệm dương duy nhất, theo @prop:popm-euler-lotka. Các đạo hàm của nó là
$$ \frac{\partial \lambda}{\partial f_i} = \frac{\ell_i \lambda^{-i}}{\bar T / \lambda} , \qquad \frac{\partial \lambda}{\partial s_a} = \frac{\sum_{i > a} \ell_i f_i \lambda^{-i} / s_a}{\bar T / \lambda} . $$
Nhân với $f_i / \lambda$ và với $s_a / \lambda$. Tổng trong $e_a$ có ít số hạng hơn khi $a$ tăng, và mọi số hạng đều $\ge 0$. Với $a \ge \omega$, mọi số hạng của nó đều có $f_i = 0$.
:::

Chứng minh không dùng tính bất khả quy. Ma trận có thể có các lớp sau tuổi sinh đẻ cuối cùng, như phần lớn các bảng sống, và khi đó $L$ khả quy. Nghiệm của @eq:popm-euler-lotka vẫn là $\rho(L)$ và vẫn là nghiệm đơn, theo @prop:popm-euler-lotka, và chứng minh chỉ cần có vậy.

Tốc độ tăng trưởng là $r = \ln \lambda$, nên $e_a = \partial r / \partial \ln s_a$. Trong bài viết của Baudisch, đạo hàm này là chỉ số của Hamilton cho lực chọn lọc ở tuổi $a$. Baudisch viết: "because H† declines as age increases, Hamilton concluded that the force of selection must decline with age" (vì H† giảm khi tuổi tăng, Hamilton kết luận rằng lực chọn lọc phải giảm theo tuổi) [@baudisch2005; @hamilton1966]. Baudisch cũng viết rằng các chỉ số này "imply that the force of selection drops to zero when reproduction ceases" (kéo theo rằng lực chọn lọc giảm về không khi sự sinh sản dừng lại). @thm:popm-hamilton là dạng của cả hai phát biểu này trong một mô hình Leslie.

::: example ex:popm-force (Một bảng sống mười hai năm)
Lấy $m = 12$ tuổi, với các độ mắn đẻ $f = (0, 0, 0.5, 1, 1, 1, 0.8, 0.5, 0, 0, 0, 0)$ và các tỉ lệ sống sót $s = (0.5, 0.7, 0.8, \dots, 0.8)$. Các số này được đặt ra cho ví dụ này. Nghiệm của @eq:popm-euler-lotka là $\lambda = 1.00604$. Các độ co giãn theo tỉ lệ sống sót là

| Tuổi $a$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 đến 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $e_a$ | 0.2024 | 0.2024 | 0.1677 | 0.1123 | 0.0683 | 0.0333 | 0.0111 | 0 |

Hai số đầu bằng nhau, vì $f_2 = 0$. @fig:popm-force cho thấy chúng cùng với các độ co giãn theo độ mắn đẻ. Hàm `SurvivalElasticity` của phần ví dụ tính @eq:popm-hamilton, và phép thử `TestHamilton` so sánh nó với các độ co giãn của @thm:popm-sensitivity cho 300 ma trận Leslie ngẫu nhiên.
:::

::: figure fig:popm-force {fig=c23-popm-force width=0.75}
Các độ co giãn $e_a$ theo tỉ lệ sống sót $s_a$ (cột) và theo độ mắn đẻ $f_a$ (chấm) cho bảng sống của @ex:popm-force. Độ co giãn theo tỉ lệ sống sót không tăng theo tuổi, và nó bằng $0$ từ tuổi sinh đẻ cuối cùng 8 trở đi.
:::

```go file=examples/C23/structured/leslie.go region=hamilton
// SurvivalElasticity returns e[a-1] = (1/T) sum_{i > a} l_i f_i lambda^{-i}, the elasticity
// of lambda to s_a for a = 1, ..., m-1, from the Euler-Lotka equation.
func SurvivalElasticity(f, s []float64) []float64 {
    lambda, _, _, gen := LeslieVectors(f, s)
    l := Survivorship(s, len(f))
    e := make([]float64, len(s))
    for a := range s {
        for i := a + 1; i < len(f); i++ {
            e[a] += l[i] * f[i] * math.Pow(lambda, -float64(i+1))
        }
        e[a] /= gen
    }
    return e
}
```

## Rùa biển đầu to

Crouse, Crowder và Caswell dựng một mô hình có bảy giai đoạn từ một bảng sống của Frazer [@crousecrowdercaswell1987, Table 3, page 1415]. Các giai đoạn là trứng và rùa con mới nở, rùa non nhỏ từ 1 đến 7 tuổi, rùa non lớn từ 8 đến 15 tuổi, và rùa gần trưởng thành từ 16 đến 21 tuổi. Ba giai đoạn cuối là rùa sinh sản lần đầu 22 tuổi, rùa quay lại sinh sản năm đầu 23 tuổi, và rùa sinh sản trưởng thành từ 24 đến 54 tuổi. Các giá trị giả định một quần thể giảm 3% mỗi năm. Tỉ lệ sống sót hằng năm của các giai đoạn là $0.6747$, $0.7857$, $0.6758$, $0.7425$, và $0.8091$ cho ba giai đoạn cuối, còn các độ mắn đẻ là 127, 4 và 80 trứng mỗi năm cho ba giai đoạn sinh sản.

Một giai đoạn kéo dài $d$ năm với tỉ lệ sống sót hằng năm $p$ cho hai phần tử: xác suất $P$ để sống sót và ở lại, và xác suất $G$ để sống sót và lớn lên sang giai đoạn tiếp theo [@crousecrowdercaswell1987, equations (1) and (2), page 1415]:
$$ P = p \, \frac{1 - p^{d-1}}{1 - p^d} , \qquad G = \frac{p^d (1 - p)}{1 - p^d} . $$ {#eq:popm-stage}

```go file=examples/C23/structured/turtle.go region=stage
// Stage returns the probability P to stay in a stage and the probability G to grow out of
// it, for the yearly survival p and the stage duration d in years, by equations (1) and (2)
// of Crouse, Crowder and Caswell (1987, page 1415).
func Stage(p float64, d int) (stay, grow float64) {
    pd := math.Pow(p, float64(d))
    stay = (1 - math.Pow(p, float64(d-1))) / (1 - pd) * p
    grow = pd * (1 - p) / (1 - pd)
    return stay, grow
}
```

Ma trận của bài báo [@crousecrowdercaswell1987, Table 4, page 1416] là
$$ A = \begin{pmatrix} 0 & 0 & 0 & 0 & 127 & 4 & 80 \\ 0.6747 & 0.7370 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0.0486 & 0.6610 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0.0147 & 0.6907 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0.0518 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0.8091 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0.8091 & 0.8089 \end{pmatrix} . $$ {#eq:popm-turtle}
Đồ thị của nó có chu trình $1 \to 2 \to \dots \to 7 \to 1$ và một vòng tại giai đoạn 2, nên $A$ nguyên thủy. Bài báo cho $\lambda = 0.9450$ và $r = \ln \lambda = -0.0565$ [@crousecrowdercaswell1987, page 1416]. Chương trình tìm được $\lambda = 0.94503$ và $r = -0.05654$.

::: example ex:popm-turtle (Bảo vệ rùa ở đâu)
Phân bố ổn định có 21% trứng và rùa con mới nở, 67% rùa non nhỏ, 11% rùa non lớn, và ít hơn 1% trong mỗi giai đoạn trong bốn giai đoạn còn lại. Các giá trị sinh sản, với $v_1 = 1$, là $1$, $1.40$, $6.00$, $115.8$, $568.8$, $507.4$ và $587.7$. Các độ co giãn của các phần tử khác $0$ là

| Phần tử | $e_{ij}$ | Phần tử | $e_{ij}$ |
| --- | --- | --- | --- |
| $a_{21}$ | 0.0510 | $a_{54}$ | 0.0510 |
| $a_{22}$ | 0.1807 | $a_{65}$ | 0.0390 |
| $a_{32}$ | 0.0510 | $a_{76}$ | 0.0386 |
| $a_{33}$ | 0.1187 | $a_{77}$ | 0.2295 |
| $a_{43}$ | 0.0510 | $a_{15}$ | 0.0121 |
| $a_{44}$ | 0.1385 | $a_{16}$ | 0.0003 |
| | | $a_{17}$ | 0.0386 |

Tổng của chúng bằng 1, như trong bài báo [@crousecrowdercaswell1987, page 1417]. Bốn bước $a_{21}$, $a_{32}$, $a_{43}$ và $a_{54}$ có cùng độ co giãn, vì mỗi dòng dõi đi qua mỗi bước đó đúng một lần. Sự sống sót của trứng chỉ tham gia qua $a_{21}$, và độ co giãn $0.0510$ của nó nhỏ hơn một phần tư độ co giãn của $a_{77}$. Các xác suất ở lại của rùa non và của rùa sinh sản trưởng thành, $a_{22}$, $a_{33}$, $a_{44}$ và $a_{77}$, có các độ co giãn lớn nhất.

Tác động của các thay đổi lớn cũng phù hợp với điều này. Khi tỉ lệ sống sót của trứng và rùa con mới nở được nâng lên 1, chương trình cho $\lambda = 0.96496$ và $r = -0.03567$, còn bài báo báo cáo $r = -0.0357$ [@crousecrowdercaswell1987, page 1419]. Quần thể vẫn giảm. Thay vào đó, nâng tỉ lệ sống sót hằng năm của rùa non lớn từ $0.6758$ trong @eq:popm-stage, với $d = 8$:

| $p$ | $0.70$ | $0.75$ | $0.77$ | $0.80$ |
| --- | --- | --- | --- | --- |
| $\lambda$ | 0.9597 | 0.9902 | 1.0025 | 1.0208 |

Bài báo báo cáo rằng việc tăng tỉ lệ sống sót của giai đoạn 3 thêm 14%, từ 67.6% lên 77%, cho một quần thể ổn định [@crousecrowdercaswell1987, page 1419]. Tại $p = 0.80$, chương trình cho $P = 0.7597$ và $G = 0.0403$, là các giá trị trong Bảng 6 của bài báo.
:::

Số $R_0$ của @eq:popm-r0, với hàng thứ nhất là các lần sinh, bằng $0.3661$ đối với rùa. Vậy $R_0 < \lambda < 1$, như @thm:popm-r0 nói cho một ma trận với $S \ne 0$.

::: check chk:popm-sensitivity
1. Với một ma trận Leslie cỡ $2 \times 2$ có $f = (f_1, f_2)$ và $s_1 > 0$, tính bốn độ co giãn và kiểm tra rằng tổng của chúng bằng 1.
2. Tại sao $a_{54}$, $a_{65}$ và $a_{76}$ của rùa không có cùng độ co giãn, mặc dù các phần tử từ $a_{21}$ đến $a_{54}$ thì có?
3. Chỉ ra rằng $e_1 = (1 - f_1 / \lambda) / \bar T$ trong @thm:popm-hamilton.
:::
