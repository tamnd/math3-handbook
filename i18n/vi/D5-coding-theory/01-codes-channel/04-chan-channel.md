---
title: "Kênh nhị phân đối xứng"
source: content/D5-coding-theory/01-codes-channel/04-chan-channel.md
source_hash: "cfde24f6"
translator: agent
reviewed_by: ""
---

Cho đến nay, một đối thủ lật nhiều nhất $t$ bit. Nhiễu thật thì ngẫu nhiên: mỗi bit bị lật với một xác suất nhỏ, một cách độc lập, và ta hỏi một mã thất bại thường xuyên đến mức nào.

::: definition def:chan-bsc (Kênh nhị phân đối xứng và kênh xóa nhị phân)
Cho $0 \le p \le 1$. **Kênh nhị phân đối xứng** với xác suất lật $p$ nhận một từ $x \in \{0, 1\}^n$ và trả về $y = x + z$. Nhiễu $z \in \mathbb{F}_2^n$ được rút từ tích (@def:dp-product-space) của $n$ bản sao của không gian $\{0, 1\}$ trong đó 1 có trọng số $p$ và 0 có trọng số $1 - p$. **Kênh xóa nhị phân** với xác suất xóa $p$ thay mỗi bit của $x$ bằng $?$ với xác suất $p$, một cách độc lập.
:::

::: lean def:chan-bsc
:::

Vậy nhiễu sống trên một [[finite-probability-space|không gian xác suất hữu hạn]], và một vị trí có $z_i = 1$ là một lỗi. Với một từ cố định $x$, kênh trả về $y$ với xác suất
$$ \mathbb{P}(y \mid x) = p^{d(x, y)} (1 - p)^{n - d(x, y)} , $$ {#eq:chan-bsc-law}
vì $y = x + z$ khi và chỉ khi $z = x + y$, một vectơ có trọng số $d(x, y)$. @fig:chan-channels vẽ cả hai kênh cho một bit.

::: figure fig:chan-channels {fig=d5-chan-channels width=1}
Hai kênh trên một bit. Trái: kênh nhị phân đối xứng lật bit với xác suất $p$. Phải: kênh xóa nhị phân thay bit bằng $?$ với xác suất $p$.
:::

::: algorithm alg:chan-bsc (Kênh nhị phân đối xứng)
1. với $i = 1, 2, \dots, n$
2. | rút $u$ phân phối đều trong $[0, 1)$
3. | nếu $u < p$, đặt $y_i \leftarrow 1 - x_i$, ngược lại đặt $y_i \leftarrow x_i$
4. trả về $y$
:::

```go file=examples/D5/channel/channel.go region=bsc
y := make([]int, len(x))
for i, b := range x {
    y[i] = b
    if rng.Float64() < p {
        y[i] = 1 - b
    }
}
return y
```

## Từ mã có khả năng nhất

Giải mã hợp lý cực đại chọn một từ mã $c$ có $\mathbb{P}(y \mid c)$ lớn nhất có thể. Khi mọi thông điệp có khả năng như nhau, đó là từ mã có khả năng nhất khi biết $y$.

::: proposition prop:chan-ml-nearest (Hợp lý cực đại là từ mã gần nhất)
Trên kênh nhị phân đối xứng với $0 < p < 1/2$, một từ mã làm $\mathbb{P}(y \mid c)$ lớn nhất khi và chỉ khi nó làm $d(y, c)$ nhỏ nhất. Vậy giải mã hợp lý cực đại chính là giải mã theo từ mã gần nhất.
:::

::: proof
Theo @eq:chan-bsc-law, $\mathbb{P}(y \mid c) = (1 - p)^n \lambda^{d(y, c)}$ với $\lambda = p/(1 - p)$. Vì $0 < p < 1/2$, ta có $0 < \lambda < 1$, nên xác suất này giảm thực sự khi $d(y, c)$ tăng.
:::

::: lean prop:chan-ml-nearest
:::

Với $p = 0$, kênh trả về từ mã đã gửi, là từ mã duy nhất ở khoảng cách 0 tính từ $y$. Với $p > 1/2$, bên nhận nên lật mọi bit trước, và với $p = 1/2$ đầu ra không nói lên điều gì. Vì vậy ta giả sử $p < 1/2$.

## Một mã thất bại thường xuyên đến mức nào

Số lỗi $\operatorname{wt}(z)$ có phân phối nhị thức (@prop:dp-binomial), với $\mathbb{P}(\operatorname{wt}(z) = i) = \binom{n}{i} p^i (1 - p)^{n - i}$, trung bình $pn$ và phương sai $p(1 - p) n$. Một mã sửa được $t$ lỗi chỉ thất bại khi có hơn $t$ lỗi xảy ra.

::: example ex:chan-fail-small (Mã lặp và mã Hamming)
Mã lặp độ dài 3 thất bại khi và chỉ khi 2 hoặc 3 bit bị lật, với xác suất $3p^2(1 - p) + p^3$, bằng $0.028$ khi $p = 0.1$. Mã Hamming thất bại khi và chỉ khi 2 bit trở lên bị lật. Khi đó bộ giải mã trả về từ mã cách $y$ không quá 1, từ mã này tồn tại vì các quả cầu lấp đầy mọi từ (@ex:chan-no-six), và nó không phải là $c$. Vậy mã Hamming thất bại với xác suất $1 - (1 - p)^7 - 7p(1 - p)^6$, bằng $0.00203$ khi $p = 0.01$. Khi không dùng mã, 4 bit thất bại với xác suất $1 - 0.99^4 = 0.0394$.
:::

Hàm `Simulate` gửi $10^5$ từ dữ liệu ngẫu nhiên gồm 4 bit qua kênh với $p = 0.05$ (hạt giống 1). Cách lặp (12 bit) thất bại 2799 lần, so với dự đoán $10^5 (1 - (1 - 3p^2 + 2p^3)^4) = 2868.6 \pm 52.8$. Cách Hamming (7 bit) thất bại 4399 lần, so với $4438.1 \pm 65.1$.

Các mã lặp dài hơn thất bại ít thường xuyên hơn (@fig:chan-repetition).

::: proposition prop:chan-repetition (Phép lặp đưa xác suất thất bại về 0) {lean="none: môđun chưa có cận cho đuôi nhị thức và giới hạn của nó; chứng minh dài"}
Cho $0 < p < 1/2$ và $n = 2m + 1$. Mã lặp độ dài $n$ với phép bỏ phiếu theo đa số thất bại với xác suất
$$ P_n = \sum_{i=m+1}^{n} \binom{n}{i} p^i (1 - p)^{n - i} \le p \, \bigl(4p(1 - p)\bigr)^m , $$
và $P_n \to 0$ khi $m \to \infty$.
:::

::: proof
Kết quả bỏ phiếu sai khi và chỉ khi ít nhất $m + 1$ bản sao bị lật. Với $i \ge m + 1$, $p^i (1 - p)^{n - i} = p^{m+1} (1 - p)^m \lambda^{i - m - 1} \le p^{m+1} (1 - p)^m$ với $\lambda = p/(1 - p) < 1$. Các số $\binom{n}{i}$ với $i \ge m + 1$ có tổng bằng một nửa của $2^n$, vì $\binom{n}{i} = \binom{n}{n - i}$. Vậy
$$ P_n \le 2^{2m} p^{m+1} (1 - p)^m = p \, \bigl(4p(1 - p)\bigr)^m . $$
Bây giờ $4p(1 - p) = 1 - (1 - 2p)^2 < 1$, nên cận này dần tới 0.
:::

::: figure fig:chan-repetition {fig=d5-chan-repetition width=1}
Xác suất thất bại $P_n$ của các mã lặp độ dài $n = 1, 3, 5, 7$ theo $p$, trên thang lôgarit. Tại $p = 0.1$, các giá trị là $0.1$, $0.028$, $0.0086$ và $0.0027$.
:::

Cái giá phải trả là tốc độ $1/n$, dần tới 0. Hai mục tiếp theo chỉ ra rằng các mã có tốc độ cố định $R > 0$ cũng có thể đưa xác suất thất bại về 0.

::: check chk:chan-channel
1. Trên kênh nhị phân đối xứng với $p = 0.2$, tính $\mathbb{P}(y \mid x)$ với $x = 00000$ và $y = 01001$.
2. Mã lặp độ dài 5 nhận được $10110$. Giải mã hợp lý cực đại trả về bit nào khi $p = 0.1$, và bit nào khi $p = 0.9$?
3. Vì sao mã Hamming thất bại mỗi khi đúng hai bit của nó bị lật?
:::
