---
title: Thành phần khổng lồ
source: content/D4-probabilistic-method/04-random-graphs/06-gnp-giant.md
source_hash: "59165e8f"
translator: agent
reviewed_by: ""
---

Tại $p = c/n$ với $c > 1$, một thành phần chứa một tỉ lệ cố định các đỉnh, và mọi thành phần khác vẫn nhỏ. Hãy khám phá thành phần của một đỉnh $v$: số láng giềng của nó xấp xỉ phân phối Poisson với trung bình $c$, và mỗi láng giềng ấy có số láng giềng mới xấp xỉ Poisson($c$). Khi mới tìm được ít đỉnh, đây là một [[branching-process|quá trình phân nhánh]]. Quá trình tắt với [[extinction-probability|xác suất tuyệt chủng]] $q$ của nó, và khi đó thành phần là nhỏ. Nếu không, nó lớn dần cho đến khi gặp phần còn lại của đồ thị.

## Tỉ lệ beta(c)

::: lemma lem:gnp-beta (Phương trình của thành phần khổng lồ) {lean="none: branching processes are not in Mathlib"}
Cho $c > 1$. Phương trình $1 - \beta = e^{-c\beta}$ có đúng một nghiệm $\beta = \beta(c)$ trong $(0, 1)$. Số $q = 1 - \beta$ là xác suất tuyệt chủng của quá trình phân nhánh có số con cháu phân phối Poisson với trung bình $c$, và $c q < 1$.
:::

::: proof
Đặt $f(x) = 1 - x - e^{-cx}$. Khi đó $f(0) = 0$, $f'(0) = c - 1 > 0$, $f(1) = -e^{-c} < 0$, và $f'' < 0$, nên $f$ lõm. Một hàm lõm với $f(0) = 0$, tăng tại 0 và âm tại 1, có đúng một không điểm trong $(0, 1)$. Phân phối con cháu có hàm sinh $G(s) = e^{c(s - 1)}$. Theo @thm:extinction-probability, xác suất tuyệt chủng là nghiệm nhỏ nhất của $s = G(s)$ trong $[0, 1]$, và nó nhỏ hơn 1 vì trung bình $c$ lớn hơn 1. Với $s = 1 - x$, phương trình $s = G(s)$ trở thành $f(x) = 0$, có các nghiệm trong $[0, 1)$ là $0$ và $\beta$. Vậy $q = 1 - \beta$. Cuối cùng $f'(\beta) < 0$ do tính lõm, và $f'(\beta) = -1 + c e^{-c\beta} = -1 + cq$, nên $cq < 1$.
:::


::: algorithm alg:gnp-giant-fraction (Tỉ lệ của thành phần khổng lồ bằng phép lặp điểm bất động)
1. nếu $c \le 1$, trả về 0
2. bắt đầu tại $\beta_0 = 1$ và đặt $\beta_{j + 1} = 1 - e^{-c \beta_j}$
3. dừng khi hai bước liên tiếp chênh nhau ít hơn $10^{-13}$, và trả về giá trị cuối cùng
:::

```go file=examples/D4/gnp/gnp.go region=giant
b := 1.0
for {
    next := 1 - math.Exp(-c*b)
    if b-next < 1e-13 {
        return next
    }
    b = next
}
```

Ánh xạ $h(x) = 1 - e^{-cx}$ là hàm tăng, và $h(x) < x$ với $x > \beta$, vì ở đó $f < 0$. Vậy dãy giảm dần tới $\beta$, và vì $h'(\beta) = cq < 1$ nên sai số co lại xấp xỉ theo thừa số $cq$ sau mỗi bước. Chương trình cho $\beta(1.5) = 0.5828$, $\beta(2) = 0.7968$ và $\beta(3) = 0.9405$.

## Quá trình khám phá

Ta có thể tìm thành phần của một đỉnh $v$ lần lượt từng đỉnh một. Mỗi đỉnh ở một trong ba trạng thái: đã khám phá, hoạt động hoặc trung tính. Lúc đầu $v$ hoạt động và mọi đỉnh khác đều trung tính.

1. Lấy một đỉnh hoạt động $u$, chẳng hạn đỉnh trở thành hoạt động sớm nhất.
2. Làm lộ các cặp từ $u$ đến các đỉnh trung tính. Các đầu mút trung tính của những cặp là cạnh trong số đó trở thành hoạt động.
3. Đánh dấu $u$ là đã khám phá. Dừng khi không còn đỉnh nào hoạt động.

Mỗi bước khám phá một đỉnh. Gọi $\xi_t$ là số đỉnh trở thành hoạt động ở bước $t$, và $A_t$ là số đỉnh hoạt động sau $t$ bước. Khi đó
$$ A_0 = 1 , \qquad A_t = A_{t - 1} - 1 + \xi_t . $$ {#eq:gnp-walk}
Quá trình dừng tại $t$ đầu tiên có $A_t = 0$, và $t$ này bằng $\lvert C(v) \rvert$, số đỉnh của thành phần chứa $v$. Các cặp được làm lộ ở bước $t$ chưa từng được làm lộ trước đó, nên với điều kiện quá khứ, $\xi_t$ có phân phối nhị thức với số lần thử là số đỉnh trung tính hiện có và xác suất $p$. Đến bước $t$, quá trình đã tìm được $1 + \xi_1 + \dots + \xi_t$ đỉnh, nên ở bước $t$ có $n - 1 - (\xi_1 + \dots + \xi_{t-1})$ đỉnh trung tính.

Vậy $A_t$ là một bước ngẫu nhiên với các bước nhảy $\xi_t - 1$, có số lần thử giảm chậm. Khi mới tìm được ít đỉnh, nó gần với bước ngẫu nhiên của một quá trình phân nhánh có phân phối con cháu $\operatorname{Bin}(n, c/n)$. Với $c > 1$, bước ngẫu nhiên có độ trôi $c - 1$ lúc đầu, và nó hoặc sớm tắt hoặc đi lên. Nó chỉ quay về 0 khi các đỉnh trung tính cạn dần, sau khoảng $\beta n$ bước, như trong @fig:gnp-exploration.

::: figure fig:gnp-exploration {fig=d4-gnp-exploration width=1}
(a) Quá trình khám phá một đồ thị nhỏ sau bốn bước: đỉnh đã khám phá tô đặc, đỉnh hoạt động để rỗng, đỉnh trung tính vẽ nhỏ. Các cạnh đã làm lộ vẽ nét liền. (b) Bước ngẫu nhiên $A_t$ của $G(400, 2/400)$ với hạt giống 2026, được khởi động lại tại một đỉnh mới mỗi khi chạm 0. Các chuyến đi ngắn là các thành phần nhỏ. Đỉnh 0 cô lập, và chuyến đi tiếp theo có 296 bước, là kích thước của thành phần khổng lồ, so với $\beta(2) \cdot 400 \approx 319$.
:::

## Định lý

Ta cần cả hai đuôi của một số đếm nhị thức. Cả hai đều suy ra từ cận Chernoff.

::: lemma lem:gnp-lower-tail (Các đuôi của phân phối nhị thức) {lean="none: Chernoff bounds for the binomial law are not in Mathlib in this form"}
Cho $X$ có phân phối nhị thức với $N$ lần thử và xác suất $r$, đặt $\mu = N r$ và $0 < \delta < 1$. Khi đó
$$ \mathbb{P}\big( X \le (1 - \delta) \mu \big) \le e^{-\delta^2 \mu / 2} , \qquad \mathbb{P}(X \ge 2\mu) \le (e/4)^{\mu} . $$
:::

::: proof
Áp dụng @thm:chernoff-bound cho $-X$ và số $-(1 - \delta)\mu$. Với $s \ge 0$,
$$ \mathbb{P}\big( X \le (1 - \delta)\mu \big) \le e^{s(1 - \delta)\mu} \, \mathbb{E}[e^{-sX}] = e^{s(1 - \delta)\mu} (1 - r + r e^{-s})^N \le e^{s(1 - \delta)\mu} e^{\mu(e^{-s} - 1)} , $$
theo $1 + x \le e^x$. Chọn $e^{-s} = 1 - \delta$. Số mũ trở thành $-\mu \big( \delta + (1 - \delta) \ln(1 - \delta) \big)$. Hàm $g(\delta) = \delta + (1 - \delta)\ln(1 - \delta)$ có $g(0) = 0$ và $g'(\delta) = -\ln(1 - \delta) \ge \delta$, nên $g(\delta) \ge \delta^2 / 2$. Với đuôi trên, @thm:chernoff-bound với $s = \ln 2$ và cùng cận đó cho $\mathbb{E}[e^{sX}]$ cho $\mathbb{P}(X \ge 2\mu) \le e^{-2\mu \ln 2} e^{\mu(2 - 1)} = (e/4)^\mu$.
:::

::: theorem thm:gnp-giant (Thành phần khổng lồ) {lean="none: the giant component theorem is a long proof"}
Cho $c > 1$, $p = c/n$, và gọi $\beta = \beta(c)$ là nghiệm của $1 - \beta = e^{-c\beta}$ trong $(0, 1)$. Tồn tại một hằng số $K = K(c)$ sao cho với mọi $\varepsilon > 0$, whp $G(n, p)$ có một thành phần với số đỉnh nằm giữa $(\beta - \varepsilon) n$ và $(\beta + \varepsilon) n$, và mọi thành phần khác có nhiều nhất $K \ln n$ đỉnh.
:::

Thành phần đó là **thành phần khổng lồ**. Chứng minh có ba bước. Đặt $\delta = (c - 1)/(4c)$, $K = 16/(\delta^2 c)$, $k_- = K \ln n$ và $k_+ = n^{2/3}$.

Bước 1 nói rằng một lần khám phá sống sót qua $k_-$ bước thì tiếp tục lớn lên đến $k_+$. Ta phát biểu nó cho một lần khám phá còn phải tránh một tập $D$ gồm nhiều nhất $3c k_+$ đỉnh. Một lần chạy như vậy coi các đỉnh của $D$ không phải trung tính cũng không phải hoạt động, và nó dừng khi xuất hiện một cạnh tới $D$.

::: lemma lem:gnp-exploration (Các lần khám phá sống sót thì tiếp tục lớn lên) {lean="none: the exploration process is not modeled"}
Cho $D$ là một tập ngẫu nhiên gồm nhiều nhất $3c k_+$ đỉnh sao cho, với điều kiện $D$, các cặp không có đầu mút nào trong $D$ vẫn là các cạnh độc lập với xác suất $p$, và cho $v \notin D$. Chạy quá trình khám phá từ $v$ trong $G(n, p)$, tránh $D$. Với $n$ đủ lớn và mỗi $t$ với $k_- \le t \le k_+$, xác suất để lần chạy kéo dài $t$ bước và sau các bước đó có ít hơn $(c - 1)t/2$ đỉnh hoạt động là nhiều nhất $n^{-4}$.
:::

::: proof
Trên biến cố này $\xi_1 + \dots + \xi_t = A_t - 1 + t < (c + 1)t/2$, nên tìm được ít hơn $c k_+$ đỉnh. Vậy ở mỗi bước, số đỉnh trung tính ít nhất là $n' = n - \lceil 5c k_+ \rceil$. Ở bước $i$, gọi $\eta_i$ là số cạnh từ đỉnh đang khám phá đến $n'$ đỉnh trung tính đầu tiên theo một thứ tự cố định, với các đồng xu độc lập mới thay cho các đỉnh còn thiếu. Các $\eta_i$ dùng các tập cặp rời nhau, nên chúng độc lập với phân phối $\operatorname{Bin}(n', p)$, và trên biến cố này $\xi_i \ge \eta_i$ với $i \le t$. Vậy xác suất nhiều nhất là $\mathbb{P}(X < (c + 1)t/2)$, trong đó $X = \eta_1 + \dots + \eta_t$ có phân phối nhị thức với trung bình $\mu = t n' c / n = ct(1 - o(1))$. Vì $(1 - \delta) c = (3c + 1)/4 > (c + 1)/2$, với $n$ lớn ta có $(c + 1)t/2 \le (1 - \delta)\mu$, và @lem:gnp-lower-tail cho cận $e^{-\delta^2 \mu / 2} \le e^{-\delta^2 c t / 4} \le n^{-\delta^2 c K / 4} = n^{-4}$.
:::

::: proof
Chứng minh của @thm:gnp-giant.

Bước 1, không có kích thước trung gian. Áp dụng @lem:gnp-exploration với $D$ rỗng cho cả $n$ đỉnh và mọi $t$ với $k_- \le t \le k_+$. Với xác suất ít nhất $1 - n^{-2}$, mọi lần khám phá kéo dài $t$ bước trong khoảng này đều có ít nhất $(c - 1)t/2 > 0$ đỉnh hoạt động sau các bước đó. Một thành phần có $s$ đỉnh, $k_- \le s \le k_+$, sẽ cho một lần khám phá với $A_s = 0$. Vậy whp mọi thành phần có ít hơn $k_-$ hoặc nhiều hơn $k_+$ đỉnh, và mọi lần khám phá kéo dài $k_+$ bước có ít nhất $(c - 1)k_+/2$ đỉnh hoạt động tại thời điểm đó.

Bước 2, phần nhỏ. Gọi $S$ là số đỉnh $v$ có $\lvert C(v) \rvert < k_-$. Ta chỉ ra $\mathbb{P}(\lvert C(v) \rvert < k_-) \to q = 1 - \beta$. Khi số đỉnh tìm được còn ít hơn $k_-$, mỗi $\xi_t$ nằm giữa các phân phối $\operatorname{Bin}(n - k_-, p)$ và $\operatorname{Bin}(n, p)$, được ghép cặp như trong chứng minh của @lem:gnp-exploration. Vậy $\lvert C(v) \rvert$ nằm giữa các kích thước toàn phần $T'$ và $T''$ của các quá trình phân nhánh với các phân phối con cháu này, chừng nào chúng còn nhỏ hơn $k_-$:
$$ \mathbb{P}(T'' < k_-) \le \mathbb{P}(\lvert C(v) \rvert < k_-) \le \mathbb{P}(T' < k_-) \le \mathbb{P}(T' < \infty) . $$
Vế phải là xác suất tuyệt chủng của $\operatorname{Bin}(n - k_-, c/n)$, và nó dần tới $q$. Thật vậy, các hàm sinh $(1 - c(1 - s)/n)^{n - k_-}$ dần tới $e^{-c(1 - s)}$ đều trên $[0, 1]$, và nghiệm $q$ của giới hạn là nghiệm đơn, vì hệ số góc $cq$ tại đó nhỏ hơn 1. Tương tự, $\mathbb{P}(T'' < \infty) \to q$. Cuối cùng, $T'' = t$ đòi hỏi $t$ biến $\operatorname{Bin}(n, p)$ độc lập có tổng $t - 1$. Theo @lem:gnp-lower-tail với $1 - \delta' = 1/c$, điều này có xác suất nhiều nhất $e^{-\delta'^2 c t/2}$, nên $\mathbb{P}(k_- \le T'' < \infty) \to 0$. Do đó $\mathbb{E} S = (q + o(1)) n$.

Với phương sai, ta viết $\mathbb{E}[S^2]$ thành tổng trên các cặp $(v, w)$ của $\mathbb{P}(\lvert C(v) \rvert < k_-, \lvert C(w) \rvert < k_-)$. Các cặp với $w \in C(v)$ đóng góp nhiều nhất $n k_-$. Nếu $C(v)$ là một tập $J$ gồm $j < k_-$ đỉnh với $w \notin J$, thì chỉ các cặp chạm $J$ đã được làm lộ, và đồ thị trên $[n] \setminus J$ là $G(n - j, p)$. Các cận ở trên đúng cho nó với $\operatorname{Bin}(n - 2k_-, p)$ thay cho $\operatorname{Bin}(n - k_-, p)$, và xác suất tuyệt chủng của nó cũng dần tới $q$, nên $\mathbb{P}(\lvert C(w) \rvert < k_- \mid C(v) = J) = q + o(1)$ đều theo $J$. Vậy $\mathbb{E}[S^2] \le n k_- + (q + o(1))^2 n^2$, và $\operatorname{Var} S = o(n^2)$. Theo bất đẳng thức Chebyshev, whp $S = (q + o(1)) n$.

Bước 3, chỉ một thành phần khổng lồ. Cho $v, w$ là hai đỉnh. Chạy quá trình khám phá từ $v$ trong $k_+$ bước, gọi $D_v$ là các đỉnh đã tìm được và $A_v$ là các đỉnh hoạt động. Lần chạy chỉ làm lộ các cặp có một đầu mút đã khám phá, và đầu mút này nằm trong $D_v$. Số đỉnh tìm được khác $v$ nhiều nhất bằng một số đếm nhị thức với $n k_+$ lần thử và trung bình $c k_+$. Theo @lem:gnp-lower-tail, $\lvert D_v \rvert \le 3c k_+$ ngoại trừ trên một biến cố có xác suất nhiều nhất $(e/4)^{c k_+}$. Sau đó chạy quá trình khám phá từ $w$ trong $k_+$ bước, tránh $D_v$. Giả sử $C(v)$ và $C(w)$ đều có nhiều hơn $k_+$ đỉnh và khác nhau. Khi đó lần chạy thứ hai không bao giờ gặp $D_v$, và cả hai lần chạy đều kéo dài $k_+$ bước. Theo bước 1 và @lem:gnp-exploration, ngoại trừ trên một biến cố có xác suất nhiều nhất $2n^{-4} + (e/4)^{c k_+}$, mỗi lần chạy kết thúc với ít nhất $(c - 1)k_+/2$ đỉnh hoạt động. Các cặp giữa $A_v$ và $A_w$ chưa được làm lộ, vì không đầu mút nào đã được khám phá. Không cặp nào trong số đó là cạnh, điều này có xác suất nhiều nhất
$$ (1 - p)^{(c - 1)^2 k_+^2 / 4} \le \exp\Big( -\frac{c (c - 1)^2}{4} \, n^{1/3} \Big) . $$
Cận hợp trên $n^2$ cặp $(v, w)$ cho thấy whp mọi đỉnh trong các thành phần có nhiều hơn $k_+$ đỉnh đều nằm trong một thành phần.

Gộp lại, whp các đỉnh nằm ngoài các thành phần có ít hơn $k_-$ đỉnh tạo thành một thành phần với $n - S = (\beta + o(1)) n$ đỉnh, và mọi thành phần khác có ít hơn $k_- = K \ln n$ đỉnh.
:::

@fig:gnp-giant so sánh @thm:gnp-giant với các mẫu.

::: figure fig:gnp-giant {fig=d4-gnp-giant width=1}
Tỉ lệ các đỉnh nằm trong thành phần lớn nhất của $G(n, c/n)$ theo $c$, với $n = 1000$ và $n = 10\,000$, từ một mẫu tại mỗi $c$ với hạt giống 2026, cùng đường cong $\beta(c)$ vẽ bằng mực. Dưới $c = 1$ tỉ lệ gần 0, và phía trên đó các mẫu bám theo $\beta(c)$, sát hơn với $n$ lớn hơn.
:::

Một chứng minh khác cho bước 3 dùng kỹ thuật rắc cạnh: xem $G(n, p)$ là hợp của $G(n, p_1)$ và một $G(n, p_2)$ độc lập với $p_2$ nhỏ. Số ít cạnh thêm vào của $G(n, p_2)$ nối hai thành phần lớn bất kỳ của $G(n, p_1)$. @exr:gnp-sprinkling làm chi tiết điều này.

::: remark rem:gnp-critical (Gần c = 1)
Tại $c = 1$, không định lý nào áp dụng được. Ở đó thành phần lớn nhất có số đỉnh cỡ $n^{2/3}$. Erdős và Rényi gọi sự thay đổi tại $c = 1$ là bước nhảy kép, vì thành phần lớn nhất tăng từ cỡ $\ln n$ qua $n^{2/3}$ lên cỡ $n$ [@erdosrenyi1960]. D18 Đồ thị ngẫu nhiên xét cửa sổ $p = (1 + \lambda n^{-1/3})/n$.
:::

::: check chk:gnp-giant
1. Chạy ba bước của @alg:gnp-giant-fraction với $c = 2$ từ $\beta_0 = 1$.
2. Vì sao @lem:gnp-beta cần $c > 1$? Các nghiệm của $1 - \beta = e^{-c\beta}$ trong $[0, 1]$ với $c = 1/2$ là gì?
3. Trong $G(10^6, 3/10^6)$, có khoảng bao nhiêu đỉnh nằm ngoài thành phần khổng lồ, và bao nhiêu đỉnh trong số đó là đỉnh cô lập?
:::
