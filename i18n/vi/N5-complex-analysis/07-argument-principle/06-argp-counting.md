---
title: Đếm và tìm các không điểm
source: content/N5-complex-analysis/07-argument-principle/06-argp-counting.md
source_hash: "789bb7de"
translator: agent
reviewed_by: ""
---

Nguyên lý acgumen biến việc đếm các không điểm thành một tích phân, hoặc thành độ biến thiên của acgumen dọc một đường cong. Cả hai đều có thể tính được từ các giá trị của $f$ trên đường cong. Với $z^p$ trong hàm dưới dấu tích phân, cùng tích phân đó cho các tổng lũy thừa của các không điểm, và từ các tổng này cho chính các không điểm.

## Tổng lũy thừa của các không điểm

::: theorem thm:argp-power-sums (Tổng trên các không điểm) {lean="none: rests on thm:argp-argument-principle"}
Cho $f$ và $g$ chỉnh hình trên một tập mở $U$, và cho $\gamma$ là một đường cong đóng chạy một lần quanh một miền bị chặn $D$ với $\bar D \subseteq U$. Giả sử $f$ không có không điểm trên $\gamma^*$, và cho $z_1, \dots, z_N$ là các không điểm của nó trong $D$, lặp lại theo cấp của chúng. Khi đó
$$ \frac{1}{2\pi i} \oint_\gamma g(z) \, \frac{f'(z)}{f(z)} \, dz = \sum_{j = 1}^{N} g(z_j) . $$ {#eq:argp-sums}
Đặc biệt, các tổng lũy thừa $s_p = z_1^p + \dots + z_N^p$ là $s_p = \frac{1}{2\pi i} \oint_\gamma z^p f'(z)/f(z) \, dz$, và $s_0 = N$.
:::

::: proof
Gần một không điểm $a$ cấp $m$, $f'/f = m/(z - a) + h(z)$ với $h$ chỉnh hình, theo chứng minh của @prop:argp-log-derivative-residues. Vậy $g f'/f = m g(a)/(z - a) + (\text{chỉnh hình})$, và $\operatorname{Res}(g f'/f, a) = m \, g(a)$. Hàm $g f'/f$ chỉnh hình tại các điểm khác của $D$, và định lý thặng dư (@thm:res-residue-theorem) cho @eq:argp-sums.
:::

Các tổng lũy thừa xác định các không điểm. Cho $P(z) = \prod_j (z - z_j) = z^N - e_1 z^{N - 1} + e_2 z^{N - 2} - \dots + (-1)^N e_N$, trong đó $e_k$ là tổng các tích của $k$ không điểm phân biệt. Theo @eq:argp-power-series, $P'(z) = P(z) \sum_{p \ge 0} s_p z^{-p - 1}$ với $|z|$ lớn. So sánh các hệ số của $z^{N - k - 1}$ ở hai vế. Ta được các đẳng thức Newton
$$ k \, e_k = \sum_{i = 1}^{k} (-1)^{i - 1} e_{k - i} \, s_i , \qquad e_0 = 1 , \quad k = 1, \dots, N . $$ {#eq:argp-newton}
Chúng cho $e_1 = s_1$, rồi $e_2 = (s_1^2 - s_2)/2$, và cứ thế. Vậy đa thức $P$ có cùng các không điểm với $f$ trong $D$ có thể tính được từ $s_1, \dots, s_N$.

## Phương pháp tổng lũy thừa

Trên một đường tròn $C(c, r)$ các tích phân của @eq:argp-sums là tích phân tuần hoàn, và công thức hình thang của Chương 4 tính chúng với ít điểm. Với $z_k = c + r \omega^k$ và $\omega = e^{2\pi i/N_q}$, ta có $dz = i (z - c) \, dt$, và
$$ s_p \approx \frac{1}{N_q} \sum_{k = 0}^{N_q - 1} z_k^p \, \frac{f'(z_k)}{f(z_k)} \, (z_k - c) . $$ {#eq:argp-trapezoid}

::: algorithm alg:argp-power-sums (Các không điểm trong một đĩa bằng tổng lũy thừa)
1. cho $f$, $f'$, một đường tròn $C(c, r)$ không chứa không điểm nào của $f$, và một số điểm $N_q$
2. với $k = 0, \dots, N_q - 1$, đặt $z_k = c + r e^{2\pi i k/N_q}$ và $q_k = f'(z_k) (z_k - c)/(N_q f(z_k))$
3. với $p = 0, 1, \dots, p_{\max}$, đặt $s_p = \sum_k z_k^p q_k$
4. làm tròn $s_0$ tới số nguyên gần nhất $N$, số không điểm trong đĩa
5. tính $e_1, \dots, e_N$ từ @eq:argp-newton
6. trả về các không điểm của $z^N - e_1 z^{N - 1} + \dots + (-1)^N e_N$
:::

Hàm Go tính tất cả các tổng trong một lượt duyệt qua các điểm. Gói này cũng biến các tổng thành các hệ số của $P$ theo @eq:argp-newton.

```go file=examples/N5/zeros/zeros.go region=sums
s := make([]complex128, pmax+1)
for k := 0; k < n; k++ {
    w := cmplx.Rect(r, 2*math.Pi*float64(k)/float64(n))
    z := c + w
    fz := f(z)
    if fz == 0 {
        return nil, ErrZeroOnPath
    }
    q := df(z) / fz * w / complex(float64(n), 0)
    zp := complex(1, 0)
    for p := 0; p <= pmax; p++ {
        s[p] += zp * q
        zp *= z
    }
}
```

::: example ex:argp-power-sums (Hai không điểm của $e^z - 5z^2$)
Cho $f(z) = e^{z} - 5z^2$. Trên đường tròn đơn vị $|5z^2| = 5 > e \ge |e^{z}|$, nên $f$ có hai không điểm trong đĩa đơn vị theo @thm:argp-rouche. Chúng là số thực: $-0.371418$ và $0.605267$. Không điểm thực thứ ba, $4.7079$, nằm bên ngoài. @alg:argp-power-sums trên $C(0, 1)$ cho các sai số sau.

| $N_q$ | sai số của $s_0$ | sai số của không điểm $0.605267$ |
|---|---|---|
| $8$ | $1.9 \cdot 10^{-2}$ | $7.5 \cdot 10^{-3}$ |
| $16$ | $3.2 \cdot 10^{-4}$ | $1.4 \cdot 10^{-4}$ |
| $32$ | $1.1 \cdot 10^{-7}$ | $4.4 \cdot 10^{-8}$ |
| $64$ | $1.1 \cdot 10^{-14}$ | $4.7 \cdot 10^{-15}$ |

Sai số giảm như $0.605^{N_q}$. Với $N_q = 64$ đa thức là $z^2 - 0.233849 z - 0.224807$, đúng tới mọi chữ số được hiển thị.
:::

Tốc độ này đến từ sai số chồng phổ của @prop:cif-trapezoid-error, như @exr:argp-delves-lyness cho thấy. Một không điểm $a$ bên trong đường tròn thêm vào các sai số cỡ $(|a|/r)^{N_q}$, và một không điểm bên ngoài thêm vào sai số cỡ $(r/|a|)^{N_q}$. Vậy đường tròn nên giữ một khoảng cách với mọi không điểm.

Các đẳng thức Newton mất độ chính xác khi $N$ lớn, vì đa thức với các không điểm cho trước có điều kiện xấu. Delves và Lyness đề xuất phương pháp này cho một vài không điểm mỗi lần. Nếu $s_0$ lớn, hãy cắt đĩa thành các đĩa nhỏ hơn và xử lý từng đĩa riêng.

## Đếm bằng độ biến thiên của acgumen

Số đếm $s_0$ cần $f'$. Độ biến thiên của acgumen dọc đường cong thì không. Theo @eq:argp-winding, số không điểm của một hàm chỉnh hình $f$ bên trong một đa giác đóng bằng $\frac{1}{2\pi}$ nhân với độ biến thiên của một acgumen liên tục của $f$ dọc theo nó. Như trong @alg:cint-index, độ biến thiên dọc một bước ngắn từ $z$ đến $z'$ là acgumen chính $\operatorname{Arg}(f(z')/f(z))$, miễn là độ biến thiên thật có giá trị tuyệt đối nhỏ hơn $\pi$.

::: algorithm alg:argp-count (Các không điểm trong một đa giác bằng độ biến thiên của acgumen)
1. cho $f$, các đỉnh $v_0, \dots, v_{m-1}$ của một đa giác đóng, và một số bước $n$ trên mỗi cạnh
2. đặt $s = 0$
3. với mỗi cạnh, và mỗi bước $[z, z']$ trong $n$ bước của nó
4. | nếu $f(z) = 0$ hoặc $f(z') = 0$, dừng và báo lỗi
5. | nếu $|\operatorname{Arg}(f(z')/f(z))| > \pi/4$, chia đôi bước và xử lý hai nửa
6. | ngược lại cộng $\operatorname{Arg}(f(z')/f(z))$ vào $s$
7. trả về số nguyên gần $s/2\pi$ nhất
:::

```go file=examples/N5/zeros/zeros.go region=count
total := 0.0
for i, a := range vertices {
    b := vertices[(i+1)%len(vertices)]
    z0, f0 := a, f(a)
    for k := 1; k <= n; k++ {
        z1 := a + (b-a)*complex(float64(k)/float64(n), 0)
        f1 := f(z1)
        d, err := step(f, z0, z1, f0, f1, 0)
        if err != nil {
            return 0, err
        }
        total += d
        z0, f0 = z1, f1
    }
}
return int(math.Round(total / (2 * math.Pi))), nil
```

Quy tắc chia đôi là một quy tắc kinh nghiệm. Các giá trị tại hai đầu của một bước không thể cho biết $f$ đã quay bao nhiêu lần ở giữa. Một cận làm cho quy tắc an toàn. Nếu $|f(\zeta) - f(z)| < |f(z)|$ với mọi $\zeta$ trên bước, thì $f(\zeta)/f(z)$ nằm trong $D(1, 1)$, và acgumen chính là độ biến thiên thật. Với $|f'| \le M$ gần đa giác, điều này đúng với các bước ngắn hơn $\min |f|/M$ dọc đa giác.

Với $p(z) = z^5 + 3z + 1$ và các hình vuông $|\operatorname{Re} z|, |\operatorname{Im} z| < h$, hàm Go trả về $1$, $3$ và $5$ không điểm với $h = 0.5$, $1$ và $1.5$, với nhiều nhất $74$ giá trị của $p$. Điều này khớp với các không điểm trong @fig:argp-annulus.

::: check chk:argp-counting
1. Tính $\frac{1}{2\pi i} \oint_{C(0, 2)} z^2 \, \frac{f'(z)}{f(z)} \, dz$ với $f(z) = z^3 - z$.
2. Ba không điểm có các tổng lũy thừa $s_1 = 0$, $s_2 = 2$ và $s_3 = 0$. Tìm đa thức có các không điểm này.
3. Tại sao $\frac{1}{2\pi i} \oint_{C(0, 3)} \frac{z f'(z)}{f(z)} \, dz = 0$ với $f(z) = \sin z$?
:::
