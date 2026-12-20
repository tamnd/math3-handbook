---
title: Các hàm không đâu khả vi
source: content/N3-real-analysis/09-baire/04-baire-nowhere.md
source_hash: "0a6c212c"
translator: agent
reviewed_by: ""
---

N1 đã dựng hàm Takagi $T$ từ các sóng răng cưa và chứng minh rằng nó không có đạo hàm tại điểm nào (@def:fs-takagi, @thm:fs-takagi-nowhere). Mục này trở lại với hàm của Weierstrass, mà N1 đã vẽ nhưng chưa xét (@fig:fs-weierstrass-function). Rồi mục này dùng định lý Baire để chỉ ra rằng những hàm như vậy không hiếm. Trong không gian đầy đủ $C[0, 1]$, các hàm không có đạo hàm tại điểm nào tạo thành một tập phần dư.

## Nhìn lại hàm Takagi

Nhắc lại chứng minh cho $T$. Gọi $s(x)$ là khoảng cách từ $x$ tới số nguyên gần nhất. Với một điểm $x_0$ và $n \ge 1$, đặt $u_n = j/2^n \le x_0 < (j + 1)/2^n = v_n$. Hệ số góc $D_n$ của dây cung của $T$ trên $[u_n, v_n]$ là một tổng của $n$ số hạng $\pm 1$. Cụ thể, số hạng thứ $k$ bằng $+1$ khi chữ số nhị phân thứ $(k+1)$ của $x_0$ là $0$, và bằng $-1$ khi chữ số đó là $1$. Vậy $D_n$ là số chữ số $0$ trừ số chữ số $1$ trong $n$ chữ số nhị phân đầu tiên của $x_0$. Nó thay đổi $\pm 1$ ở mỗi bước, nên nó không có giới hạn, và theo @lem:fs-straddle, $T$ không có đạo hàm tại $x_0$.

@fig:baire-takagi-slopes minh họa điều này tại $x_0 = \tfrac{3}{10} = 0.0100110011\ldots_2$. Các hệ số góc lần lượt là $1, 0, 1, 2, 1, 0, 1, 2, \ldots$ và lặp lại với chu kỳ $4$ của các chữ số. Chúng vẫn bị chặn, nhưng không ổn định về một giá trị.

::: figure fig:baire-takagi-slopes {fig=n3-baire-takagi-slopes width=1}
Các dây cung của hàm Takagi vắt qua $x_0 = \tfrac{3}{10}$. (a) Đồ thị của $T$ gần $x_0$, với các dây cung trên $[u_n, v_n]$ cho $n = 2, 3, 4, 5$, có hệ số góc $0, 1, 2, 1$. (b) Các hệ số góc $D_n$ với $n = 1, \dots, 24$. Chúng đi theo các chữ số nhị phân của $x_0$ và lặp lại $1, 2, 1, 0$.
:::

## Hàm của Weierstrass

::: definition def:baire-weierstrass-function (Hàm Weierstrass)
Cho $0 < a < 1$ và $b > 1$. **Hàm Weierstrass** với các hằng số $a$ và $b$ là
$$ W(x) = \sum_{k=0}^\infty a^k \cos(b^k \pi x) , \qquad x \in \mathbb{R} . $$ {#eq:baire-weierstrass}
:::

::: lean def:baire-weierstrass-function
:::

Các số hạng liên tục, và $|a^k \cos(b^k \pi x)| \le a^k$ với $\sum a^k < \infty$. Vậy chuỗi hội tụ đều theo tiêu chuẩn M Weierstrass (@thm:weierstrass-m-test), và $W$ liên tục. Khi $ab < 1$, chuỗi các đạo hàm, với các số hạng $-\pi (ab)^k \sin(b^k \pi x)$, cũng hội tụ đều, và $W$ khả vi tại mọi điểm. Trường hợp thú vị là $ab \ge 1$. Năm 1872, Weierstrass chứng minh rằng $W$ không có đạo hàm tại điểm nào khi $b$ là một số nguyên lẻ và $ab > 1 + \tfrac{3\pi}{2}$ [@duboisreymond1875]. Ta trình bày chứng minh của ông.

::: proposition prop:baire-weierstrass-function (Hàm Weierstrass không có đạo hàm)
Cho $0 < a < 1$, cho $b$ là một số nguyên lẻ, và giả sử $ab > 1 + \tfrac{3\pi}{2}$. Khi đó hàm $W$ của @eq:baire-weierstrass liên tục trên $\mathbb{R}$ và không có đạo hàm hữu hạn tại điểm nào.
:::

::: proof
Cố định $x$ và $m \ge 1$. Gọi $\alpha_m$ là số nguyên với $b^m x = \alpha_m + \xi_m$ và $-\tfrac12 \le \xi_m < \tfrac12$. Đặt
$$ y_m = \frac{\alpha_m - 1}{b^m} , \qquad z_m = \frac{\alpha_m + 1}{b^m} . $$
Khi đó $x - y_m = (1 + \xi_m)/b^m$ và $z_m - x = (1 - \xi_m)/b^m$, và cả hai đều nằm giữa $1/(2b^m)$ và $3/(2b^m)$. Vậy $y_m < x < z_m$, và $y_m \to x$, $z_m \to x$.

Tách thương tại $y_m$ thành các số hạng với $k < m$ và các số hạng với $k \ge m$:
$$ \frac{W(y_m) - W(x)}{y_m - x} = \sum_{k < m} a^k \frac{\cos(b^k \pi y_m) - \cos(b^k \pi x)}{y_m - x} + \sum_{k \ge m} a^k \frac{\cos(b^k \pi y_m) - \cos(b^k \pi x)}{y_m - x} = S_1 + S_2 . $$
Theo định lý giá trị trung bình (@thm:mean-value), $|\cos(b^k \pi y) - \cos(b^k \pi x)| \le b^k \pi |y - x|$. Vậy
$$ |S_1| \le \pi \sum_{k < m} (ab)^k = \pi \frac{(ab)^m - 1}{ab - 1} < \frac{\pi (ab)^m}{ab - 1} . $$
Với $k \ge m$, số $b^{k-m}$ là số lẻ. Số $b^k y_m = b^{k-m}(\alpha_m - 1)$ là một số nguyên cùng tính chẵn lẻ với $\alpha_m - 1$, nên $\cos(b^k \pi y_m) = -(-1)^{\alpha_m}$. Ngoài ra $b^k x = b^{k-m} \alpha_m + b^{k-m} \xi_m$, và công thức cộng cho $\cos(b^k \pi x) = (-1)^{\alpha_m} \cos(b^{k-m} \pi \xi_m)$. Do đó
$$ S_2 = (-1)^{\alpha_m} \sum_{k \ge m} a^k \, \frac{1 + \cos(b^{k-m} \pi \xi_m)}{x - y_m} . $$
Mỗi số hạng của tổng đều không nhỏ hơn $0$. Số hạng với $k = m$ không nhỏ hơn $a^m b^m \cdot \tfrac23$, vì $\cos(\pi \xi_m) \ge 0$ khi $|\xi_m| \le \tfrac12$ và $x - y_m \le 3/(2b^m)$. Vậy $S_2$ có dấu $(-1)^{\alpha_m}$, và $|S_2| \ge \tfrac23 (ab)^m$.

Các bước tương tự tại $z_m$ cho một thương $S_1' + S_2'$ với $|S_1'| < \pi (ab)^m/(ab - 1)$, trong đó $S_2'$ có dấu $-(-1)^{\alpha_m}$ và $|S_2'| \ge \tfrac23 (ab)^m$. Đặt $c = \tfrac23 - \pi/(ab - 1)$. Giả thiết $ab > 1 + \tfrac{3\pi}{2}$ nói rằng $c > 0$. Vậy
$$ (-1)^{\alpha_m} \frac{W(y_m) - W(x)}{y_m - x} > c \, (ab)^m , \qquad (-1)^{\alpha_m} \frac{W(z_m) - W(x)}{z_m - x} < -c \, (ab)^m . $$ {#eq:baire-weierstrass-quotients}
Nếu $W$ có một đạo hàm hữu hạn $L$ tại $x$ thì cả hai thương đều dần tới $L$, và hiệu của chúng dần tới $0$. Theo @eq:baire-weierstrass-quotients, hiệu của chúng có giá trị tuyệt đối lớn hơn $2c (ab)^m \to \infty$. Vậy $W$ không có đạo hàm hữu hạn tại $x$.
:::

Với $a = \tfrac12$, điều kiện đòi hỏi $b \ge 13$. Năm 1916, Hardy chứng minh rằng $W$ không có đạo hàm hữu hạn tại điểm nào mỗi khi $0 < a < 1$, $b > 1$ và $ab \ge 1$ [@hardy1916]. Chứng minh của ông dài hơn. Nó bao gồm hàm $\sum 2^{-k} \cos(3^k \pi x)$ của hình mở đầu chương, với $ab = \tfrac32$.

## Phần lớn các hàm liên tục không có đạo hàm

Takagi và Weierstrass đưa ra từng ví dụ riêng lẻ. Năm 1931, Banach và Mazurkiewicz chỉ ra rằng các ví dụ ấy là điển hình [@banach1931; @mazurkiewicz1931]: trong không gian đầy đủ $C[0, 1]$ với khoảng cách đều, các hàm có đạo hàm tại một điểm nào đó tạo thành một tập gầy. Chứng minh chặn các tỉ sai phân tại một điểm. Với $n \ge 1$, đặt
$$ E_n = \big\{ f \in C[0, 1] : \text{có một } x \in [0, 1] \text{ với } |f(t) - f(x)| \le n |t - x| \text{ với mọi } t \in [0, 1] \big\} . $$ {#eq:baire-e-n}

::: theorem thm:baire-nowhere-differentiable (Phần lớn các hàm liên tục không đâu khả vi)
Mỗi tập $E_n$ là tập đóng có phần trong rỗng trong $C[0, 1]$. Mỗi hàm $f \in C[0, 1]$ có đạo hàm hữu hạn tại một điểm nào đó của $[0, 1]$, đạo hàm một phía tại hai đầu mút, thì nằm trong một $E_n$ nào đó. Vậy các hàm không có đạo hàm hữu hạn tại điểm nào tạo thành một tập phần dư của $C[0, 1]$. Đặc biệt chúng trù mật trong $C[0, 1]$.
:::

::: proof
Tập $E_n$ là tập đóng. Cho $f_k \in E_n$ với $\lVert f_k - f \rVert_\infty \to 0$, và cho $x_k$ là một điểm ứng với $f_k$ như trong @eq:baire-e-n. Khoảng $[0, 1]$ compact, nên có một dãy con $(x_{k_j})$ hội tụ về một $x \in [0, 1]$ (@thm:cpt-sequential-equivalence). Với mỗi $t$,
$$ |f(t) - f(x)| \le 2 \lVert f - f_k \rVert_\infty + |f_k(t) - f_k(x_k)| + |f_k(x_k) - f_k(x)| \le 2 \lVert f - f_k \rVert_\infty + n |t - x_k| + n |x_k - x| . $$
Dọc theo dãy con, vế phải dần tới $n |t - x|$. Vậy $f \in E_n$, với điểm $x$.

Tập $E_n$ có phần trong rỗng. Cho $f \in C[0, 1]$ và $\varepsilon > 0$. Ta tìm một $g \notin E_n$ với $\lVert g - f \rVert_\infty < \varepsilon$. Theo định lý xấp xỉ Weierstrass (@thm:weierstrass-approximation), có một đa thức $p$ với $\lVert f - p \rVert_\infty < \varepsilon/2$. Đặt $M = \max_{[0, 1]} |p'|$, và chọn một số nguyên $m$ với $\varepsilon m > n + M$. Đặt
$$ \varphi(t) = \varepsilon \, s(mt) , \qquad g = p + \varphi . $$
Hàm răng cưa $\varphi$ có giá trị trong $[0, \varepsilon/2]$, nên $\lVert g - f \rVert_\infty < \varepsilon$. Trên mỗi khoảng $I = [\tfrac{i}{2m}, \tfrac{i+1}{2m}]$, nó là hàm tuyến tính với hệ số góc $\pm \varepsilon m$. Cho $x \in [0, 1]$, lấy một khoảng $I$ như vậy chứa $x$, và gọi $t$ là đầu mút của $I$ xa $x$ hơn, khi đó $|t - x| \ge \tfrac{1}{4m} > 0$. Theo định lý giá trị trung bình, $|p(t) - p(x)| \le M |t - x|$, nên
$$ |g(t) - g(x)| \ge \varepsilon m |t - x| - M |t - x| > n |t - x| . $$
Vậy không điểm $x$ nào thỏa mãn điều kiện của @eq:baire-e-n cho $g$, và $g \notin E_n$. @fig:baire-sawtooth vẽ một hàm $g$ như vậy.

Một hàm có đạo hàm thì nằm trong một $E_n$ nào đó. Giả sử $f$ có đạo hàm hữu hạn $f'(x)$ tại $x$. Có một $\delta > 0$ với $|f(t) - f(x)| \le (|f'(x)| + 1) |t - x|$ khi $|t - x| < \delta$. Khi $|t - x| \ge \delta$, ta có $|f(t) - f(x)| \le 2 \lVert f \rVert_\infty \le (2 \lVert f \rVert_\infty / \delta) |t - x|$. Vậy $f \in E_n$ với mỗi số nguyên $n \ge \max(|f'(x)| + 1, 2 \lVert f \rVert_\infty / \delta)$.

Mỗi $E_n$ là tập đóng có phần trong rỗng, nên nó không đâu trù mật, và $\bigcup_n E_n$ là tập gầy. Các hàm có đạo hàm tại một điểm nào đó tạo thành một tập con của hợp này, nên chúng tạo thành một tập gầy. Phần bù của nó là tập phần dư. Không gian $C[0, 1]$ đầy đủ (@cor:cmpl-continuous-functions), nên tập phần dư đó trù mật theo @cor:baire-category.
:::

::: figure fig:baire-sawtooth {fig=n3-baire-sawtooth width=0.7}
Bước của chứng minh @thm:baire-nowhere-differentiable với $p(t) = 0.2 + 1.2 t - t^2$ (nét đứt), $\varepsilon = 0.2$ và $m = 12$. Hàm $g = p + \varepsilon s(12 t)$ nằm trong dải cao $0.1$ phía trên $p$. Các hệ số góc của nó là $\pm 2.4$ cộng với một hệ số góc của $p$ có độ lớn không quá $1.2$, nên mỗi đoạn có hệ số góc với độ lớn ít nhất $1.2$.
:::

Định lý chứng minh rằng các hàm không đâu khả vi tồn tại, mà không cần một công thức. Nó cũng nói rằng mỗi hàm liên tục là một giới hạn đều của những hàm như vậy. Hình vẽ của một hàm liên tục điển hình trông giống đồ thị của $W$, chứ không giống đồ thị của một đa thức.

## Tỉ sai phân bằng máy tính

Một chương trình có thể cho thấy các thương tăng như thế nào. Gọi $Q_k(f, x)$ là giá trị lớn nhất của $|f(x + h) - f(x)|/|h|$ trên các bước $h = \pm i/2^{k+4}$ với $i = 8, \dots, 16$, sao cho $2^{-k-1} \le |h| \le 2^{-k}$. Nếu $f'(x)$ tồn tại thì $Q_k(f, x) \to |f'(x)|$. Với một hàm không nằm trong $E_n$ nào, các thương $|f(t) - f(x)|/|t - x|$ không bị chặn tại mỗi $x$, và $Q_k$ lấy mẫu chúng ở tỉ lệ $2^{-k}$.

::: algorithm alg:baire-difference-quotients (Các tỉ sai phân lớn nhất)
1. cho một hàm $f$ mà một chương trình tính được tại các điểm nhị phân hữu hạn kèm một cận sai số, một điểm nhị phân hữu hạn $x$, và các tỉ lệ $k_0 \le k_1$
2. tính $f(x)$ với một cận sai số $e_0$
3. với $k = k_0, \dots, k_1$
4. | đặt $Q_k = 0$ và $E_k = 0$
5. | với $i = 8, \dots, 16$ và $h = \pm i/2^{k+4}$
6. | | tính $f(x + h)$ với một cận sai số $e_h$
7. | | đặt $Q_k = \max(Q_k, |f(x + h) - f(x)|/|h|)$ và $E_k = \max(E_k, (e_0 + e_h)/|h|)$
8. trả về các số $Q_k$ cùng các cận sai số $E_k$, và hệ số góc của đường thẳng bình phương tối thiểu qua các điểm $(k, \log_2 Q_k)$
:::

Chương trình tính $W$ tại một điểm nhị phân hữu hạn $x = J/2^M$ bằng các tổng riêng của @eq:baire-weierstrass. Nó dừng khi cận phần đuôi $a^n/(1 - a)$ nhỏ hơn một ngưỡng sai số. Đối số của $\cos(b^k \pi x)$ lớn khi $k$ lớn, và một tích dấu phẩy động $b^k x$ sẽ mất hết các chữ số của nó. Vì vậy chương trình rút gọn $b^k x$ theo modulo $2$ một cách chính xác, dưới dạng số nguyên $r$ với $0 \le r < 2^{M+1}$ sao cho $b^k x - r/2^M$ là một số nguyên chẵn, và nhân $r$ với $b$ theo modulo $2^{M+1}$ ở mỗi bước.

```go file=examples/N3/weierstrass/weierstrass.go region=terms
n := int64(1) << (x.M + 1) // b^k x = r / 2^M modulo 2
r := mod(x.J, n)
ak := 1.0
tail = 1 / (1 - a)
for tail > tol {
    sum += ak * math.Cos(math.Pi*math.Ldexp(float64(r), -int(x.M)))
    ak *= a
    tail = ak / (1 - a)
    r = mod(r*b, n)
}
```

Hàm Takagi tại một điểm nhị phân hữu hạn là một tổng hữu hạn, và chương trình tính nó chính xác. Vòng lặp trên các bước $h$ mang theo cận sai số cùng với thương lớn nhất.

```go file=examples/N3/weierstrass/weierstrass.go region=quotients
for i := int64(8); i <= 16; i++ {
    h := Dyadic{i, k + 4}
    for _, y := range []Dyadic{x.Add(h), x.Add(h.Neg())} {
        fy, ey, err := f(y)
        if err != nil {
            return 0, 0, err
        }
        hf := h.Float()
        if d := math.Abs(fy-fx) / hf; d > q {
            q = d
        }
        e = max(e, (ex+ey)/hf)
    }
}
```

@fig:baire-difference-quotients cho kết quả với $k = 0, \dots, 40$ tại điểm nhị phân hữu hạn $x$ có $46$ chữ số nhị phân gần $\tfrac13$ nhất. Với $W$ có $a = \tfrac12$ và $b = 3$, các thương tăng từ $Q_4 \approx 18.9$ tới $Q_{40} \approx 141631$, và hệ số góc của $\log_2 Q_k$ khoảng $0.364$. Giá trị $1 - \log 2/\log 3 \approx 0.369$ dự báo điều đó: $W$ thỏa mãn $|W(x + h) - W(x)| \le C |h|^{\alpha}$ với $\alpha = \log 2/\log 3$ (@exr:baire-holder), nên $Q_k \le C' \, 2^{k(1 - \alpha)}$. Với hàm Takagi tại $0$, các thương thỏa mãn $k + 1 \le Q_k \le k + 3$. Gần $\tfrac13$ chúng vẫn nhỏ hơn $1.8$, dù $T$ không có đạo hàm tại $\tfrac13$. Tại đó $T$ đạt giá trị lớn nhất $\tfrac23$, nên các dây cung bên trái đi lên và các dây cung bên phải đi xuống.

::: figure fig:baire-difference-quotients {fig=n3-baire-difference-quotients width=0.75}
Tỉ sai phân lớn nhất $Q_k$ ở tỉ lệ $2^{-k}$, dưới dạng $\log_2 Q_k$ theo $k$. Trên: hàm Weierstrass $\sum 2^{-j} \cos(3^j \pi x)$ gần $\tfrac13$, với đường nét đứt có hệ số góc $1 - \log 2/\log 3$. Giữa: hàm Takagi tại $0$, nơi $Q_k$ tăng như $k$. Dưới: hàm Takagi gần $\tfrac13$, nơi $Q_k$ vẫn bị chặn.
:::

::: check chk:baire-nowhere
1. Tìm bốn chữ số nhị phân đầu tiên của $\tfrac{5}{8}$ và các hệ số góc $D_1, \dots, D_4$ của hàm Takagi tại $\tfrac58$.
2. Với $a = \tfrac14$, những số nguyên lẻ $b$ nào thỏa mãn điều kiện của @prop:baire-weierstrass-function?
3. Hàm $|x - \tfrac12|$ có nằm trong $E_1$ không? Hàm $\sqrt{x}$ nằm trong những tập $E_n$ nào?
:::
