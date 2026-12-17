---
title: Tạo ra các biến ngẫu nhiên
source: content/P3-probability-theory/01-measure-foundations/06-pspace-quantile.md
source_hash: "9de82554"
translator: agent
reviewed_by: ""
---

Một chương trình mô phỏng một phân phối cần một cách biến các số đều thành các giá trị của phân phối đó. P1 đã đưa ra một cách, phép biến đổi phân vị. Mục này chạy nó trên một bảng, trên một công thức và trên phân phối hỗn hợp của Mục 1.5. Sau đó mục chỉ ra rằng một số đều là đủ để tạo ra cả một dãy độc lập.

::: example ex:pspace-heads-table (Số mặt ngửa trong ba lần tung, rút từ một bảng)
Số mặt ngửa trong ba lần tung nhận các giá trị $0, 1, 2, 3$ với các xác suất $1/8, 3/8, 3/8, 1/8$. Các tổng tích lũy là $1/8, 1/2, 7/8, 1$. Để rút một giá trị, lấy $u$ đều trong $(0, 1)$ và trả về giá trị đầu tiên có tổng tích lũy đạt tới $u$. Vậy $u = 0.3$ cho $1$, và $u = 0.9$ cho $3$. Với $n = 100000$ lần rút và hạt giống $2$, mẫu có trung bình $1.4947$ (chính xác $1.5$), phương sai $0.7506$ (chính xác $0.75$), và tỉ lệ $0.4968$ các giá trị lớn hơn hoặc bằng $2$ (chính xác $0.5$).
:::

## Phép biến đổi phân vị

Nhắc lại từ P1 (@def:quantile-function) rằng hàm phân vị của một hàm phân phối $F$ là
$$ F^{-1}(u) = \inf \{ x \in \mathbb{R} : F(x) \ge u \}, \qquad 0 < u < 1 . $$ {#eq:pspace-quantile}
Nó thỏa mãn quy tắc đổi chỗ: $F^{-1}(u) \le x$ đúng khi $u \le F(x)$ (P1, @prop:rv-quantile-switch). @fig:pspace-quantile cho thấy $F^{-1}$ là đồ thị của $F$ lật qua đường chéo. Một bước nhảy của $F$ trở thành một đoạn nằm ngang của $F^{-1}$, và một đoạn nằm ngang của $F$ trở thành một bước nhảy của $F^{-1}$.

::: figure fig:pspace-quantile {fig=p3-pspace-quantile width=1.0 panels=2}
Phép biến đổi phân vị của phân phối hỗn hợp trong Mục 1.5. (a) Bốn mức $u$ đi ngang tới đồ thị của $F$ rồi đi xuống $F^{-1}(u)$: $0.1 \mapsto 0.5$, $0.35 \mapsto 1$, $0.75 \mapsto 2 + 1/12$ và $0.95 \mapsto 2 + 11/12$. Mức $0.35$ nằm trong bước nhảy tại $1$, nên nó đi tới nguyên tử. (b) Đồ thị của $F^{-1}$: một đoạn nằm ngang ở độ cao $1$ với $u$ trong $(0.2, 0.5]$, và một cầu thang các bước nhảy với $u > 0.7$.
:::

::: proposition prop:pspace-quantile-sample (Các biến ngẫu nhiên có phân phối cho trước)
1. Cho $F$ là một hàm phân phối và $U$ là một biến đều trên $(0, 1)$. Khi đó $F^{-1}(U)$ là một biến ngẫu nhiên có hàm phân phối $F$.
2. Cho $\mu_1, \mu_2, \ldots$ là các phân phối trên $\mathbb{R}$. Trên không gian $[0, 1)$ với các tập Borel và độ đo Lebesgue, có các biến ngẫu nhiên độc lập $X_1, X_2, \ldots$ sao cho $X_n$ có phân phối $\mu_n$ với mỗi $n$.
:::

Phần thứ nhất là P1, @thm:quantile-transform, và N6 chứng minh lại nó trong @prop:omeas-quantile. Chứng minh của nó chỉ dài một dòng. Hàm $F^{-1}$ không giảm, nên nó là hàm Borel. Theo quy tắc đổi chỗ, $\mathbb{P}(F^{-1}(U) \le x) = \mathbb{P}(U \le F(x)) = F(x)$. Phần thứ hai cần một ý tưởng mới, và ta chứng minh nó sau thuật toán.

::: algorithm alg:pspace-quantile (Lấy mẫu một phân phối bằng phép biến đổi phân vị)
1. Rút $u$ đều trong $(0, 1)$. Nếu bộ sinh cho $u = 0$, rút lại.
2. Nếu phân phối là một bảng các giá trị $x_1 < \cdots < x_m$ với các tổng tích lũy $c_1 \le \cdots \le c_m = 1$, trả về $x_i$ với $i$ nhỏ nhất thỏa mãn $c_i \ge u$.
3. Nếu phân phối được cho bởi một công thức của $F$, lấy $a < b$ với $F(a) < u \le F(b)$. Khi $b - a$ còn lớn hơn dung sai, gọi $c$ là trung điểm của $[a, b]$. Nếu $F(c) \ge u$, đặt $b = c$, ngược lại đặt $a = c$.
4. Trả về $b$.
:::

Bước 3 giữ nguyên $F(a) < u \le F(b)$. Theo quy tắc đổi chỗ, điều này nói rằng $a < F^{-1}(u) \le b$. Vậy kết quả của bước 4 cách $F^{-1}(u)$ không quá dung sai, kể cả tại các bước nhảy và các đoạn nằm ngang của $F$. Đây là ba bước đó viết bằng Go: tìm trong bảng, chia đôi và rút.

```go file=examples/P3/laws/laws.go region=table
i := sort.Search(len(d.cum), func(i int) bool { return d.cum[i] >= u })
if i == len(d.cum) { // u above the last sum by rounding
    i--
}
return d.vals[i]
```

```go file=examples/P3/laws/laws.go region=bisect
for hi-lo > tol {
    mid := lo + (hi-lo)/2
    if F(mid) >= u {
        hi = mid
    } else {
        lo = mid
    }
}
return hi
```

```go file=examples/P3/laws/laws.go region=quantile
u := rng.Float64()
for u == 0 { // Float64 lies in [0, 1); the quantile function needs (0, 1)
    u = rng.Float64()
}
return q(u)
```

Với phân phối mũ, $F(x) = 1 - e^{-x}$ với $x \ge 0$. Phép chia đôi trên $[-1, 50]$ với dung sai $10^{-12}$ khớp với công thức $F^{-1}(u) = -\log(1 - u)$ tới $10^{-11}$, tại $u = 0.01, 0.02, \ldots, 0.99$. Với $n = 100000$ lần rút và hạt giống $3$, trung bình mẫu là $1.0036$ (chính xác $1$), và tỉ lệ các giá trị lớn hơn $2$ là $0.1365$ (chính xác $e^{-2} = 0.1353$). Phân phối hỗn hợp của @ex:pspace-mixed-simulation được rút theo cùng cách, với dung sai $10^{-10}$. Hàm phân phối của nó được tính bằng @alg:pspace-cantor.

## Một số đều là đủ

Viết một số đều $U$ trong cơ số $2$, dưới dạng $U = 0.d_1 d_2 d_3 \ldots$. Theo @prop:pspace-three-models, các chữ số của nó là các lần tung đồng xu cân đối độc lập. Chia chúng như chia bài cho hai người chơi: $V$ nhận các chữ số $d_1, d_3, d_5, \ldots$ và $W$ nhận $d_2, d_4, d_6, \ldots$. Với $U = 11/16 = 0.1011$ trong cơ số $2$, người chơi $V$ nhận $0.11 = 3/4$, và $W$ nhận $0.01 = 1/4$. Đây là cách chia viết bằng Go, cho $m$ người chơi, mỗi người $k$ chữ số.

```go file=examples/P3/laws/laws.go region=split
out := make([]float64, m)
w := make([]float64, m)
for j := range w {
    w[j] = 0.5
}
for i := range m * k {
    x *= 2
    d := math.Floor(x)
    x -= d
    j := i % m
    out[j] += d * w[j]
    w[j] /= 2
}
return out
```

::: example ex:pspace-split (Hai số đều từ một số)
Với $m = 2$, $k = 26$, $n = 100000$ lần rút và hạt giống $6$, trung bình của $V$ và $W$ là $0.5002$ và $0.4999$. Tỉ lệ các lần rút có $V \le 1/2$ và $W \le 1/2$ là $0.2489$, so với $1/4$ cho các biến đều độc lập. Hệ số tương quan mẫu của $V$ và $W$ là $0.0003$. Hai nửa các chữ số hành xử như hai biến đều độc lập.
:::

::: proof (Chứng minh phần 2 của @prop:pspace-quantile-sample)
Cho $U(\omega) = \omega$ trên $[0, 1)$, với các chữ số nhị phân $d_1, d_2, \ldots$. Mỗi $k \ge 1$ có đúng một cách viết $k = 2^{n-1}(2j - 1)$ với $n, j \ge 1$. Chia chữ số $d_k$ cho người chơi $n$ làm chữ số thứ $j$ của người đó, và đặt
$$ U_n = \sum_{j=1}^{\infty} d_{2^{n-1}(2j - 1)} \, 2^{-j} . $$ {#eq:pspace-deal}
Mỗi $U_n$ là giới hạn của các tổng hữu hạn các chữ số, nên nó là một biến ngẫu nhiên.

Cố định $n$ và $\ell$. Lấy các khoảng nhị phân $I_1, \ldots, I_n$ có độ dài $2^{-\ell}$ trong $[0, 1)$. Biến cố $\{ U_1 \in I_1, \ldots, U_n \in I_n \}$ cố định $\ell$ chữ số của mỗi người trong $n$ người chơi đầu tiên. Đây là $n \ell$ chữ số khác nhau, nên biến cố có xác suất $2^{-n \ell} = \lambda(I_1) \cdots \lambda(I_n)$. Các hộp $I_1 \times \cdots \times I_n$ cùng với tập rỗng tạo thành một π-hệ sinh ra các tập Borel của $[0, 1)^n$. Vậy phân phối của $(U_1, \ldots, U_n)$ là tích của $n$ phân phối đều, theo @thm:pspace-law-unique. Điều này nói rằng $U_1, \ldots, U_n$ độc lập và có phân phối đều. Vì $n$ tùy ý, cả dãy là độc lập (N6, @prop:fub-independent-sequences).

Bây giờ cho $F_n$ là hàm phân phối của $\mu_n$, và đặt $X_n = F_n^{-1}(U_n)$. Theo phần 1, $X_n$ có phân phối $\mu_n$. Các $X_n$ là hàm của các $U_n$ độc lập, mỗi biến là hàm của chỉ một $U_n$, nên chúng độc lập (P1, @prop:jd-functions-independent).
:::

Vậy không gian $[0, 1)$ với độ đo Lebesgue mang được mọi dãy phân phối độc lập mà ta cần cho đến Chương 13, nơi chuyển động Brown cần cả một họ biến có lực lượng continuum. Một chương trình làm điều tương tự với một dòng bit ngẫu nhiên. Trong cả hai trường hợp, không gian là một công cụ, còn các định lý nói về các phân phối.

::: pitfall pit:pspace-split-precision (Một số dấu phẩy động chỉ có hữu hạn chữ số)
Một bộ sinh trả về một số dấu phẩy động với $53$ chữ số nhị phân ngẫu nhiên. Khi chia cho $m$ người chơi, mỗi người nhận $\lfloor 53/m \rfloor$ hoặc $\lceil 53/m \rceil$ chữ số, nên các giá trị của người đó là bội của khoảng $2^{-53/m}$. Với $m = 2$, số này là $2^{-26} \approx 1.5 \times 10^{-8}$, vẫn ổn. Với $m = 20$, mười ba người nhận $3$ chữ số và bảy người nhận $2$ chữ số, nên các biến “đều” chỉ nhận tám hoặc bốn giá trị. Một chương trình cần nhiều biến độc lập thì rút một số mới cho mỗi biến. Cách chia của @eq:pspace-deal là một chứng minh, không phải một phương pháp cho máy tính.
:::

::: check chk:pspace-quantile
1. Hãy dùng bảng của @ex:pspace-heads-table để tìm giá trị được rút với $u = 0.5$ và với $u = 0.51$.
2. Cho $F(x) = x^2$ trên $[0, 1]$. Hãy tìm $F^{-1}(u)$, và một công thức biến một biến đều $U$ thành một biến có hàm phân phối $F$.
3. Trong cách chia cho hai người chơi, $W$ nhận những chữ số nào của $U$? Hãy tìm $V$ và $W$ với $U = 0.375$.
:::
