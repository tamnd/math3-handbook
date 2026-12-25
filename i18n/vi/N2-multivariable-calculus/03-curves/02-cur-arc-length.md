---
title: Độ dài cung
source: content/N2-multivariable-calculus/03-curves/02-cur-arc-length.md
source_hash: "195be35a"
translator: agent
reviewed_by: ""
---

Một đường cong dài bao nhiêu? Với một đoạn thẳng câu trả lời là khoảng cách giữa hai đầu của nó. Với một đường gấp khúc ta cộng độ dài các cạnh của nó. Với một đường cong uốn lượn ta xấp xỉ nó bởi các đường gấp khúc có các đỉnh nằm trên đường cong, và ta lấy xấp xỉ tốt nhất.

## Đường gấp khúc nội tiếp

Cho $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ là một đường cong, và cho $P$ là một phân hoạch $a = t_0 < t_1 < \dots < t_m = b$ của $[a, b]$ như trong N1 (@def:mesh). Các điểm $\boldsymbol{\gamma}(t_0), \dots, \boldsymbol{\gamma}(t_m)$ là các đỉnh của một đường gấp khúc nội tiếp trong đường cong, và độ dài của nó là
$$ \ell(\boldsymbol{\gamma}, P) = \sum_{i=1}^{m} \lVert \boldsymbol{\gamma}(t_i) - \boldsymbol{\gamma}(t_{i-1}) \rVert . $$ {#eq:cur-polygon-length}

Nếu ta thêm một điểm $u$ giữa $t_{i-1}$ và $t_i$, cạnh từ $\boldsymbol{\gamma}(t_{i-1})$ tới $\boldsymbol{\gamma}(t_i)$ trở thành hai cạnh qua $\boldsymbol{\gamma}(u)$. Theo bất đẳng thức tam giác hai cạnh mới cộng lại dài ít nhất bằng cạnh cũ. Vậy một phân hoạch mịn hơn $Q$ của $P$, một phân hoạch chứa mọi điểm của $P$, cho $\ell(\boldsymbol{\gamma}, Q) \ge \ell(\boldsymbol{\gamma}, P)$. Các đường gấp khúc mịn hơn ôm sát đường cong hơn và dài hơn, như trong @fig:cur-inscribed-polygons.

::: figure fig:cur-inscribed-polygons {fig=n2-inscribed-polygons width=0.95}
Các đường gấp khúc nội tiếp trong một vòm của đường xicloit @eq:cur-cycloid, với 2, 4 và 8 cạnh ứng với các bước tham số bằng nhau. Độ dài của chúng xấp xỉ 7.45, 7.82 và 7.95. Mỗi lần làm mịn làm đường gấp khúc dài hơn, và các độ dài tăng tới độ dài cung 8 của @ex:cur-cycloid-length.
:::

::: definition def:arc-length (Độ dài cung)
**Độ dài cung** của một đường cong $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ là
$$ L(\boldsymbol{\gamma}) = \sup_P \ell(\boldsymbol{\gamma}, P) , $$
cận trên đúng lấy trên mọi phân hoạch $P$ của $[a, b]$. Đường cong là **khả trường** nếu $L(\boldsymbol{\gamma})$ hữu hạn.
:::

::: lean def:arc-length
:::

Phân hoạch $\{a, b\}$ cho $L(\boldsymbol{\gamma}) \ge \lVert \boldsymbol{\gamma}(b) - \boldsymbol{\gamma}(a) \rVert$: không đường cong nào ngắn hơn đoạn thẳng nối hai đầu của nó. Với đoạn thẳng $\boldsymbol{\gamma}(t) = \mathbf{p} + t(\mathbf{q} - \mathbf{p})$ trên $[0, 1]$, mỗi cạnh của một đường gấp khúc nội tiếp là phần $(t_i - t_{i-1})\lVert \mathbf{q} - \mathbf{p} \rVert$ của đoạn thẳng. Vậy mỗi $\ell(\boldsymbol{\gamma}, P)$ bằng $\lVert \mathbf{q} - \mathbf{p} \rVert$, và đó là độ dài.

::: proposition prop:cur-length-additive (Độ dài cung có tính cộng)
Cho $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ là một đường cong và cho $a < c < b$. Khi đó độ dài của $\boldsymbol{\gamma}$ trên $[a, b]$ là tổng các độ dài của nó trên $[a, c]$ và trên $[c, b]$.
:::

::: proof
Một phân hoạch $P_1$ của $[a, c]$ và một phân hoạch $P_2$ của $[c, b]$ gộp lại thành một phân hoạch $P$ của $[a, b]$ với $\ell(\boldsymbol{\gamma}, P) = \ell(\boldsymbol{\gamma}, P_1) + \ell(\boldsymbol{\gamma}, P_2)$. Ta lấy cận trên đúng theo $P_1$ rồi theo $P_2$, và được rằng độ dài trên $[a, b]$ không nhỏ hơn tổng. Với bất đẳng thức kia, cho $P$ là một phân hoạch của $[a, b]$ và thêm điểm $c$ vào nó. Điều này không làm đường gấp khúc ngắn đi, và phân hoạch mới tách thành các phân hoạch $P_1$ của $[a, c]$ và $P_2$ của $[c, b]$. Vậy $\ell(\boldsymbol{\gamma}, P)$ không vượt quá tổng hai độ dài, và cận trên đúng của nó cũng vậy.
:::

::: lean prop:cur-length-additive
:::

## Độ dài của một đường cong trơn

Với một đường cong lớp $C^1$ độ dài là một tích phân. Trước hết ta cần một bất đẳng thức. Tích phân của một hàm liên tục $\mathbf{f} \colon [a, b] \to \mathbb{R}^n$ là vectơ các tích phân của các tọa độ của nó, $\int_a^b \mathbf{f} = \big( \int_a^b f_1, \dots, \int_a^b f_n \big)$. Nó tuyến tính, và định lý cơ bản của N1 (@thm:ftc-second) cho $\int_a^b \boldsymbol{\gamma}' = \boldsymbol{\gamma}(b) - \boldsymbol{\gamma}(a)$ với một đường cong lớp $C^1$, theo từng tọa độ.

::: lemma lem:cur-integral-norm (Chuẩn của một tích phân)
Với một hàm liên tục $\mathbf{f} \colon [a, b] \to \mathbb{R}^n$,
$$ \Big\lVert \int_a^b \mathbf{f}(t) \, dt \Big\rVert \le \int_a^b \lVert \mathbf{f}(t) \rVert \, dt . $$
:::

::: proof
Đặt $\mathbf{v} = \int_a^b \mathbf{f}$. Nếu $\mathbf{v} = \mathbf{0}$ thì không có gì phải chứng minh. Nếu không, tính tuyến tính của tích phân và bất đẳng thức Cauchy-Schwarz @eq:rn-cauchy-schwarz cho
$$ \lVert \mathbf{v} \rVert^2 = \mathbf{v} \cdot \int_a^b \mathbf{f} = \int_a^b \mathbf{v} \cdot \mathbf{f}(t) \, dt \le \int_a^b \lVert \mathbf{v} \rVert \, \lVert \mathbf{f}(t) \rVert \, dt = \lVert \mathbf{v} \rVert \int_a^b \lVert \mathbf{f}(t) \rVert \, dt , $$
trong đó bất đẳng thức giữa các tích phân là tính đơn điệu của tích phân (@thm:integral-properties). Ta chia cho $\lVert \mathbf{v} \rVert > 0$.
:::

::: lean lem:cur-integral-norm
:::

::: theorem thm:arc-length-integral (Độ dài cung như một tích phân)
Một đường cong $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ lớp $C^1$ là khả trường, và độ dài của nó là tích phân của tốc độ:
$$ L(\boldsymbol{\gamma}) = \int_a^b \lVert \boldsymbol{\gamma}'(t) \rVert \, dt . $$ {#eq:cur-arc-length}
:::

::: proof
Đặt $I = \int_a^b \lVert \boldsymbol{\gamma}' \rVert$. Tích phân tồn tại, vì tốc độ liên tục (@thm:continuous-integrable).

Trước hết, $L(\boldsymbol{\gamma}) \le I$. Cho $P$ là một phân hoạch. Trên mỗi mảnh, định lý cơ bản và @lem:cur-integral-norm cho
$$ \lVert \boldsymbol{\gamma}(t_i) - \boldsymbol{\gamma}(t_{i-1}) \rVert = \Big\lVert \int_{t_{i-1}}^{t_i} \boldsymbol{\gamma}'(t) \, dt \Big\rVert \le \int_{t_{i-1}}^{t_i} \lVert \boldsymbol{\gamma}'(t) \rVert \, dt . $$
Tổng theo $i$ cho $\ell(\boldsymbol{\gamma}, P) \le I$. Điều này đúng với mỗi $P$, nên $L(\boldsymbol{\gamma}) \le I$, và đường cong là khả trường.

Tiếp theo, $L(\boldsymbol{\gamma}) \ge I$. Cho $\varepsilon > 0$. Vận tốc $\boldsymbol{\gamma}'$ liên tục trên tập compact $[a, b]$, nên nó liên tục đều theo @thm:uniform-continuity-rn. Lấy $\delta > 0$ sao cho $\lVert \boldsymbol{\gamma}'(t) - \boldsymbol{\gamma}'(u) \rVert < \varepsilon$ khi $|t - u| < \delta$. Cho $P$ là một phân hoạch có đường kính nhỏ hơn $\delta$, và viết $\Delta t_i = t_i - t_{i-1}$. Trên mảnh $[t_{i-1}, t_i]$ ta viết $\boldsymbol{\gamma}'(t) = \boldsymbol{\gamma}'(t_i) + (\boldsymbol{\gamma}'(t) - \boldsymbol{\gamma}'(t_i))$ và lấy tích phân:
$$ \boldsymbol{\gamma}(t_i) - \boldsymbol{\gamma}(t_{i-1}) = \Delta t_i \, \boldsymbol{\gamma}'(t_i) + \int_{t_{i-1}}^{t_i} \big( \boldsymbol{\gamma}'(t) - \boldsymbol{\gamma}'(t_i) \big) \, dt . $$
Theo @lem:cur-integral-norm tích phân cuối có chuẩn không vượt quá $\varepsilon \Delta t_i$. Vậy bất đẳng thức tam giác đảo cho $\lVert \boldsymbol{\gamma}(t_i) - \boldsymbol{\gamma}(t_{i-1}) \rVert \ge \lVert \boldsymbol{\gamma}'(t_i) \rVert \Delta t_i - \varepsilon \Delta t_i$. Ta cộng theo $i$:
$$ L(\boldsymbol{\gamma}) \ge \ell(\boldsymbol{\gamma}, P) \ge \sum_{i=1}^{m} \lVert \boldsymbol{\gamma}'(t_i) \rVert \, \Delta t_i - \varepsilon (b - a) . $$
Tổng là một tổng Riemann của tốc độ (@def:riemann-sum). Khi đường kính của $P$ dần tới 0 nó dần tới $I$ (@thm:riemann-sums-converge), và bất đẳng thức vẫn đúng với mỗi $P$ như vậy. Vậy $L(\boldsymbol{\gamma}) \ge I - \varepsilon(b - a)$ với mỗi $\varepsilon > 0$, và $L(\boldsymbol{\gamma}) \ge I$.
:::

::: lean thm:arc-length-integral
:::

Công thức @eq:cur-arc-length nói rằng quãng đường là tích phân của tốc độ. Với một điểm chuyển động đây là điều ta chờ đợi: trong một khoảng thời gian ngắn $dt$ điểm đi được khoảng $\lVert \boldsymbol{\gamma}'(t) \rVert \, dt$. Chứng minh cũng giải thích vì sao các đường gấp khúc dùng được. Một dây cung ngắn gần bằng vận tốc nhân với bước thời gian, và sai số dần tới 0 cùng với đường kính phân hoạch vì vận tốc liên tục đều.

::: example ex:cur-cycloid-length (Độ dài của một đường đinh ốc, một đường xicloit và một đồ thị)
1. Một vòng của đường đinh ốc $(r\cos t, r\sin t, ct)$, $0 \le t \le 2\pi$, có tốc độ không đổi $\sqrt{r^2 + c^2}$, nên độ dài của nó là $2\pi\sqrt{r^2 + c^2}$. Nếu ta cắt một hình trụ dọc một đường thẳng và trải phẳng nó, vòng đó trở thành cạnh huyền của một tam giác vuông có các cạnh góc vuông $2\pi r$ và $2\pi c$.
2. Một vòm của đường xicloit @eq:cur-cycloid có tốc độ $2\sin(t/2)$ với $0 \le t \le 2\pi$, nên độ dài của nó là
$$ \int_0^{2\pi} 2\sin\tfrac{t}{2} \, dt = \Big[ -4\cos\tfrac{t}{2} \Big]_0^{2\pi} = 8 . $$
Vòm dài gấp 8 lần bán kính của bánh xe, hơn một chút so với quãng đường $2\pi$ mà bánh xe lăn.
3. Đồ thị của $f \in C^1([a, b])$ là đường cong $(t, f(t))$ với tốc độ $\sqrt{1 + f'(t)^2}$, nên độ dài của nó là $\int_a^b \sqrt{1 + f'(t)^2} \, dt$. Với $f(t) = \tfrac{2}{3} t^{3/2}$ trên $[0, 3]$ tốc độ là $\sqrt{1 + t}$, và độ dài là $\big[ \tfrac{2}{3}(1 + t)^{3/2} \big]_0^3 = \tfrac{14}{3}$.
:::

Ít tích phân của tốc độ có dạng đóng. Elip $(2\cos t, \sin t)$ có tốc độ $\sqrt{4\sin^2 t + \cos^2 t}$, và độ dài $9.6884482205\dots$ của nó là một tích phân elliptic không biểu diễn được bằng các hàm sơ cấp. Khi đó ta tính độ dài bằng một công thức tính gần đúng tích phân của N1, hoặc bằng các đường gấp khúc nội tiếp.

::: algorithm alg:arc-length (Độ dài cung bằng đường gấp khúc và bằng công thức Simpson)
1. cho một đường cong $\boldsymbol{\gamma}$ trên $[a, b]$, tốc độ $v = \lVert \boldsymbol{\gamma}' \rVert$ của nó và một số chẵn $m$
2. đặt $h = (b - a)/m$, $p = 0$ và $\mathbf{x} = \boldsymbol{\gamma}(a)$
3. với $i = 1, \ldots, m$
4. | đặt $\mathbf{y} = \boldsymbol{\gamma}(a + ih)$, cộng $\lVert \mathbf{y} - \mathbf{x} \rVert$ vào $p$, và đặt $\mathbf{x} = \mathbf{y}$
5. đặt $s$ bằng công thức Simpson cho $v$ trên $[a, b]$ với $m$ khoảng con (@alg:simpson)
6. trả về độ dài đường gấp khúc $p$ và tích phân $s$
:::

Độ dài đường gấp khúc $p$ luôn không vượt quá độ dài thực. Với một đường cong lớp $C^2$ sai số của nó giảm như $h^2$, vì dây cung của một mảnh dài $h$ ngắn hơn mảnh đó một lượng cỡ $h^3$. Công thức Simpson cho một tốc độ trơn có sai số cỡ $h^4$. Với elip, phép thử Go in ra $m$, độ dài đường gấp khúc và sai số của nó, rồi giá trị Simpson và sai số của nó:

```text
m=8  9.4498195444  2.4e-01  9.7646514975  7.6e-02
m=16  9.6263503568  6.2e-02  9.6913221492  2.9e-03
m=32  9.6728923825  1.6e-02  9.6884601615  1.2e-05
m=64  9.6845578547  3.9e-03  9.6884482212  6.2e-10
```

Sai số của đường gấp khúc giảm khoảng 4 lần sau mỗi dòng. Sai số của Simpson giảm nhanh hơn nhiều, vì tốc độ của elip trơn và tuần hoàn. Hàm tính độ dài đường gấp khúc làm theo thuật toán.

```go file=examples/N2/arclength/arclength.go region=polygon
h := (b - a) / float64(m)
p := 0.0
x := gamma(a)
for i := 1; i <= m; i++ {
    y := gamma(a + float64(i)*h)
    p += dist(x, y)
    x = y
}
return p
```

## Một đường cong không có độ dài

Một đường cong liên tục không nhất thiết khả trường. Các đường gấp khúc của nó có thể lớn không bị chặn khi đường cong dao động nhanh.

::: example ex:cur-non-rectifiable (Một đường cong có độ dài vô hạn)
Cho $\boldsymbol{\gamma}(t) = (t, \, t\sin(1/t))$ với $0 < t \le 1$ và $\boldsymbol{\gamma}(0) = (0, 0)$. Vì $|t\sin(1/t)| \le t$, đường cong liên tục tại 0, và nó liên tục ở những nơi khác vì là hàm hợp. Vết của nó dao động giữa các đường thẳng $y = t$ và $y = -t$, như trong @fig:cur-non-rectifiable.

Lấy các thời điểm $t_k = 2/((2k + 1)\pi)$, tại đó $\sin(1/t_k) = \pm 1$ với dấu luân phiên. Khi đó các tọa độ thứ hai của $\boldsymbol{\gamma}(t_k)$ và $\boldsymbol{\gamma}(t_{k+1})$ là $\pm t_k$ và $\mp t_{k+1}$, nên cạnh nối chúng dài hơn $t_k$. Phân hoạch gồm các thời điểm $0 < t_m < \dots < t_1 < 1$ cho một đường gấp khúc có độ dài ít nhất
$$ \sum_{k=1}^{m-1} t_k = \frac{2}{\pi} \sum_{k=1}^{m-1} \frac{1}{2k + 1} , $$
dần tới vô cùng cùng với $m$, giống như chuỗi điều hòa. Vậy $L(\boldsymbol{\gamma}) = \infty$. Đường cong khả vi tại mỗi $t > 0$, nhưng $\boldsymbol{\gamma}'$ không bị chặn gần 0, và không thể áp dụng @thm:arc-length-integral.
:::

::: figure fig:cur-non-rectifiable {fig=n2-non-rectifiable width=0.8}
Đường cong $(t, t\sin(1/t))$ với $0 \le t \le 0.4$, giữa các đường nét đứt $y = \pm t$. Các chấm là các điểm tại các thời điểm $t_k = 2/((2k + 1)\pi)$, nơi đường cong chạm các đường thẳng. Đường gấp khúc qua các chấm có độ dài vô hạn, dù nó nằm trong một tập bị chặn.
:::

::: check chk:cur-arc-length
1. Tìm độ dài của đường cong $(e^t\cos t, e^t\sin t)$ với $0 \le t \le 1$.
2. Chứng minh rằng $\ell(\boldsymbol{\gamma}, P) \le L(\boldsymbol{\gamma})$ là một đẳng thức với mỗi $P$ nếu $\boldsymbol{\gamma}$ là một đoạn thẳng, và cho một đường cong mà bất đẳng thức là ngặt với $P = \{a, b\}$.
:::
