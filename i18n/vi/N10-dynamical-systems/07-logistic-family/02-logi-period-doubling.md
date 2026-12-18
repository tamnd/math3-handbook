---
title: Nhân đôi chu kỳ
source: content/N10-dynamical-systems/07-logistic-family/02-logi-period-doubling.md
source_hash: "705072f5"
translator: agent
reviewed_by: ""
---

Tại $\mu = 3$ điểm bất động $p_\mu$ mất tính ổn định, và biểu đồ mạng nhện của @fig:logi-cobwebs thay vào đó đi vào một chu trình chu kỳ $2$. Mục này theo dõi chu trình từ lúc nó ra đời cho tới khi đến lượt nó mất tính ổn định, rồi theo dõi cả dãy các sự kiện như vậy, dãy này kết thúc tại $\mu_\infty = 3.5699$.

## Sự ra đời của chu trình 2 điểm

@ex:orb-logistic-two-cycle đã tìm chu trình $2$ điểm của $f_\mu$ và nhân tử của nó. Ta tập hợp những gì ví dụ đó cho.

::: proposition prop:logi-two-cycle (Chu trình 2 điểm)
Với $\mu > 3$, ánh xạ logistic $f_\mu$ có đúng một chu trình chu kỳ nguyên tố $2$,
$$ q_{1,2} = \frac{(\mu + 1) \mp \sqrt{(\mu + 1)(\mu - 3)}}{2\mu} , $$
với $0 < q_1 < p_\mu < q_2 < 1$. Nhân tử của nó là $4 + 2\mu - \mu^2 = 5 - (\mu - 1)^2$. Chu trình hút khi $3 < \mu < 1 + \sqrt6$ và đẩy khi $\mu > 1 + \sqrt6$, và $q_1, q_2 \to p_3 = \frac23$ khi $\mu \to 3$.
:::

::: proof
Các điểm bất động của $f_\mu^2$ là các nghiệm của một đa thức bậc $4$, và theo @ex:orb-logistic-two-cycle chúng là $0$, $p_\mu$, $q_1$ và $q_2$. Với $\mu > 3$ các số $q_1 < q_2$ là thực và phân biệt, và chúng khác $0$ và $p_\mu$, vì một điểm bất động của $f_\mu$ không đổi chỗ với một điểm khác. Vậy $\{ q_1, q_2 \}$ là chu trình $2$ điểm duy nhất. Cả hai điểm đều dương, vì tổng và tích của chúng dương. Bất đẳng thức $q_2 < 1$ có nghĩa là $\sqrt{(\mu + 1)(\mu - 3)} < \mu - 1$, điều này đúng vì $(\mu + 1)(\mu - 3) = (\mu - 1)^2 - 4$.

Theo @eq:logi-above-diagonal, $f_\mu(x) > x$ trên $(0, p_\mu)$ và $f_\mu(x) < x$ trên $(p_\mu, 1)$. Nếu cả $q_1$ và $q_2$ đều nhỏ hơn $p_\mu$, ta sẽ có $q_2 = f_\mu(q_1) > q_1$ và $q_1 = f_\mu(q_2) > q_2$, điều này không thể. Cùng lập luận đó loại trừ trường hợp cả hai đều lớn hơn $p_\mu$. Nhân tử đã được tính trong @ex:orb-logistic-two-cycle. Nó nằm trong $(-1, 1)$ đúng khi $4 < (\mu - 1)^2 < 6$, tức là với $3 < \mu < 1 + \sqrt6$, và nó nhỏ hơn $-1$ khi $\mu > 1 + \sqrt6$. Khẳng định cuối suy ra từ công thức, vì căn bằng không tại $\mu = 3$.
:::

@fig:logi-two-cycle cho thấy sự ra đời đó. Độ dốc của $f_\mu^2$ tại $p_\mu$ là $(2 - \mu)^2$, theo @eq:orb-cycle-derivative. Nó nhỏ hơn $1$ khi $1 < \mu < 3$ và lớn hơn $1$ khi $\mu > 3$. Khi nó vượt qua $1$, đồ thị của $f_\mu^2$ xoay quanh $p_\mu$, và hai giao điểm mới với đường chéo xuất hiện ở hai phía của $p_\mu$. Chúng là các điểm của chu trình $2$ điểm. Điểm bất động trao tính ổn định của nó cho chu trình: nó đẩy sau $\mu = 3$, và chu trình hút. Chương 5 nghiên cứu rẽ nhánh này, phép lật, trong một họ ánh xạ bất kỳ; nó xảy ra khi một nhân tử đi qua $-1$.

::: figure fig:logi-two-cycle {fig=n10-logi-two-cycle panels=2 width=1.0}
Sự ra đời của chu trình $2$ điểm. (a) Đồ thị của $f_\mu^2$ gần $p_\mu$ với $\mu = 2.8$, $3$ và $3.2$, cùng đường chéo (nét đứt). Độ dốc của nó tại $p_\mu$ là $(2 - \mu)^2$, lần lượt nhỏ hơn $1$, bằng $1$ và lớn hơn $1$. Tại $\mu = 3.2$ đồ thị cắt đường chéo tại $q_1 < p_\mu < q_2$. (b) Điểm bất động $p_\mu$ và chu trình $2$ điểm $q_1, q_2$ theo $\mu$, nét liền ở nơi chúng hút và nét đứt ở nơi chúng đẩy. Các vạch đánh dấu $3$ và $1 + \sqrt6$.
:::

## Thác

Tại $\mu_2 = 1 + \sqrt6$ nhân tử của chu trình $2$ điểm đi qua $-1$, và câu chuyện lặp lại với $f_\mu^2$. Mỗi điểm $q_j$ của chu trình là một điểm bất động của $f_\mu^2$ có nhân tử đi qua $-1$. Gần $q_j$, đồ thị của $f_\mu^2$ xoay giống như đồ thị của $f_\mu$ đã xoay gần $p_\mu$, và một chu trình $2$ điểm của $f_\mu^2$ xuất hiện quanh $q_j$. Gộp lại chúng tạo thành một chu trình của $f_\mu$ có chu kỳ nguyên tố $4$, chu trình này hút trong khi chu trình $2$ điểm đẩy. Về mặt số, chu trình $4$ điểm mất tính ổn định tại $\mu_3 = 3.544090$, nơi một chu trình hút chu kỳ $8$ xuất hiện, và cứ thế.

Dãy này là **thác nhân đôi chu kỳ** của họ logistic: một dãy tham số $\mu_1 < \mu_2 < \mu_3 < \cdots$ sao cho với $\mu_n < \mu < \mu_{n+1}$ ánh xạ $f_\mu$ có một chu trình hút chu kỳ $2^n$. Chu trình này ra đời tại $\mu_n$ từ chu trình chu kỳ $2^{n-1}$, khi nhân tử của chu trình đó đi qua $-1$. Các giá trị đầu tiên là

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\mu_n$ | $3$ | $3.449490$ | $3.544090$ | $3.564407$ | $3.568759$ | $3.569692$ |

và chúng hội tụ tới
$$ \mu_\infty = 3.5699456\ldots . $$ {#eq:logi-mu-infinity}
Các khoảng cách $\mu_{n+1} - \mu_n$ co lại theo các hệ số $4.75$, $4.66$, $4.67$, $4.67$. @sec:logi-feigenbaum giải thích các hệ số này. Tại $\mu_\infty$ ánh xạ có các chu trình với mọi chu kỳ $2^n$, tất cả đều đẩy, và không có chu trình nào khác. Vượt quá $\mu_\infty$, tập hút của @fig:logi-opening lấp đầy các dải của khoảng, và quỹ đạo của $\frac12$ không cho thấy chu kỳ nào. Các dải bị ngắt quãng bởi các cửa sổ, nơi một chu trình có chu kỳ khác hút. Cửa sổ rộng nhất, chu kỳ ba, là chủ đề của @sec:logi-li-yorke.

## Tính biểu đồ rẽ nhánh

Một biểu đồ rẽ nhánh, như với các phương trình của N4, vẽ tập hút theo tham số. Với một ánh xạ, ta tính nó bằng cách theo dõi một quỹ đạo, bỏ phần đầu của nó, và ghi lại phần còn lại. Theo dõi quỹ đạo nào? @sec:logi-schwarzian chứng minh rằng nếu $f_\mu$ có một chu trình hút thì quỹ đạo của điểm tới hạn $\frac12$ dần tới nó, và có nhiều nhất một chu trình như vậy. Vậy quỹ đạo của $\frac12$ là đủ.

::: algorithm alg:logi-diagram (Tập hút của ánh xạ logistic)
1. đầu vào: một tham số $\mu$, một độ dài $T$ của giai đoạn chuyển tiếp, một chu kỳ lớn nhất $P$, một số mẫu $N$ và một dung sai $\varepsilon$
2. $x \leftarrow \frac12$; lặp lại $T$ lần: $x \leftarrow f_\mu(x)$
3. $y \leftarrow x$; với $p = 1, \ldots, P$: $y \leftarrow f_\mu(y)$; nếu $|y - x| < \varepsilon$, trả về $p$ điểm $y, f_\mu(y), \ldots, f_\mu^{p-1}(y)$ theo thứ tự tăng dần và chu kỳ $p$
4. trả về $N$ điểm tiếp theo của quỹ đạo và chu kỳ $0$
:::

Bước 3 phát hiện một chu trình khi quỹ đạo đã đến gần nó trong phạm vi $\varepsilon$, và khi đó nó trả về chu kỳ nhỏ nhất $p$ với $|f_\mu^p(x) - x| < \varepsilon$. Hàm `Attractor` của gói Go `logistic` làm theo thuật toán.

```go file=examples/N10/logistic/logistic.go region=diagram
x := 0.5
for k := 0; k < transient; k++ {
    x = F(mu, x)
}
y := x
for p := 1; p <= maxPeriod; p++ {
    y = F(mu, y)
    if math.Abs(y-x) < tol {
        pts := make([]float64, p)
        for i := range pts {
            pts[i] = y
            y = F(mu, y)
        }
        sort.Float64s(pts)
        return pts, p
    }
}
pts := make([]float64, samples)
for i := range pts {
    x = F(mu, x)
    pts[i] = x
}
return pts, 0
```

Các phép thử chạy nó với $T = 5000$, $P = 64$ và $\varepsilon = 10^{-9}$. Chúng tìm thấy các chu kỳ $1$, $2$, $4$ và $8$ tại $\mu = 2.5$, $3.2$, $3.5$ và $3.55$, các chu kỳ $3$ và $5$ tại $\mu = 3.83$ và $3.74$, và không có chu kỳ nào tại $\mu = 3.9$. @fig:logi-opening theo dõi cùng các quỹ đạo đó tại $260$ giá trị của $\mu$, với giai đoạn chuyển tiếp $1000$. Nó dùng $5000$ mẫu thay cho một chu kỳ phát hiện được, và tô các ô của một lưới theo số mẫu rơi vào chúng.

::: pitfall pit:logi-near-flip
Gần một phép lật, chu trình hút có một nhân tử gần $-1$ trước phép lật, và chu trình mới có một nhân tử gần $1$ sau phép lật. Vậy các quỹ đạo tiến tới chu trình một cách chậm chạp, và một giai đoạn chuyển tiếp có độ dài cố định có thể không đủ. Tại $\mu = 3.45$, hơi trên $\mu_2$, chu trình $4$ điểm có nhân tử $0.99$. Sau $T = 1000$ bước từ $\frac12$, điểm $x$ có $|f_\mu^4(x) - x| = 3 \cdot 10^{-6}$, lớn hơn rất nhiều so với $\varepsilon = 10^{-9}$. Khi đó thuật toán báo không có chu kỳ, dù có một chu trình hút. Gần $\mu_n$, biểu đồ cho thấy một nhánh dày hơn chu trình.
:::

::: check chk:logi-period-doubling
1. Tính chu trình $2$ điểm của $f_\mu$ với $\mu = 1 + \sqrt5$, và nhân tử của nó.
2. Nhân tử của chu trình $2$ điểm tại $\mu = 1 + \sqrt6$ là bao nhiêu, và điều gì xảy ra với chu trình ở đó?
3. Tại $\mu = 3.5$ quỹ đạo của $\frac12$ dần tới một chu trình $4$ điểm. $f_{3.5}$ có một chu trình $2$ điểm không, và nó có hút không?
:::
