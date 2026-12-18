---
title: Độ chính xác thấp và cận sai số chạy cùng phép tính
source: content/C3-numerical-linear-algebra/02-backward-stability/07-bks-precision.md
source_hash: "78550dd7"
translator: agent
reviewed_by: ""
---

Các cận của các mục trước là tiên nghiệm: chúng đúng trước khi phép tính bắt đầu, với mọi dữ liệu. Chúng cũng bi quan, bởi thừa số $\sqrt n$ hoặc hơn mà @fig:bks-dot-error cho thấy. Mục này bàn về ba cách để làm tốt hơn: các cận được tính cùng với kết quả, các cận xác suất, và một cách dùng cẩn thận độ chính xác thấp.

## Cận sai số chạy cùng phép tính

C1 đã tính một cận cho lược đồ Horner trong khi nó tính giá trị đa thức (@alg:flp-horner-running). Ý tưởng này dùng được cho mọi thuật toán được xây từ các tổng và các tích.

::: definition def:bks-running-bound (Cận sai số chạy cùng phép tính) {lean="none: a definition for the analysis of rounding errors, as in A2"}
Một **cận sai số chạy cùng phép tính** của một thuật toán là một cận cho sai số của kết quả của nó mà thuật toán tính cùng với kết quả, từ các giá trị trung gian tính được.
:::

Một [[running-error-bound|cận sai số chạy cùng phép tính]] dùng dạng thứ hai của mô hình @eq:bks-model, $\operatorname{fl}(x \operatorname{op} y) = (x \operatorname{op} y)/(1 + \eta)$. Khi đó sai số của mỗi phép toán bằng $\eta$ nhân kết quả tính được, mà chương trình biết.

::: proposition prop:bks-running-dot (Một cận chạy cùng phép tính cho tích trong) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Cho $\hat{z}_i = \operatorname{fl}(x_i y_i)$, $\hat{s}_1 = \hat{z}_1$ và $\hat{s}_i = \operatorname{fl}(\hat{s}_{i - 1} + \hat{z}_i)$ với $i = 2, \dots, n$. Khi đó
$$ \lvert \hat{s}_n - x^{\mathsf T} y \rvert \le u \sum_{i = 1}^{n} \bigl( \lvert \hat{s}_i \rvert + \lvert \hat{z}_i \rvert \bigr) . $$ {#eq:bks-running-dot}
:::

::: proof
Theo dạng thứ hai của mô hình, $\hat{z}_i (1 + \epsilon_i) = x_i y_i$ và $\hat{s}_i (1 + \eta_i) = \hat{s}_{i - 1} + \hat{z}_i$, với $\lvert \epsilon_i \rvert , \lvert \eta_i \rvert \le u$ và $\eta_1 = 0$. Vậy $\hat{z}_i = x_i y_i - \epsilon_i \hat{z}_i$ và $\hat{s}_i = \hat{s}_{i - 1} + \hat{z}_i - \eta_i \hat{s}_i$. Cộng các phương trình này với $i = 1, \dots, n$, với $\hat{s}_0 = 0$:
$$ \hat{s}_n = \sum_{i = 1}^{n} x_i y_i - \sum_{i = 1}^{n} (\epsilon_i \hat{z}_i + \eta_i \hat{s}_i) . $$
Bất đẳng thức tam giác cho @eq:bks-running-dot.
:::

Chương trình cộng $\lvert \hat{s}_i \rvert + \lvert \hat{z}_i \rvert$ ở mỗi bước. Bản thân tổng này được tính bằng dấu phẩy động, với sai số tương đối nhiều nhất khoảng $\gamma_{2n}$, điều này không quan trọng đối với một cận.

```go file=examples/C3/fpa/fpa.go region=running-dot
mu := 0.0
for i := range x {
    z := float64(x[i] * y[i]) // rounded, so no fused multiply-add
    s += z
    mu += math.Abs(s) + math.Abs(z)
}
return s, mu * Double.U()
```

Phép thử `TestRunningDot` dùng dữ liệu chuẩn ngẫu nhiên trong độ chính xác kép. Với $n = 10^6$, sai số là $2.09 \cdot 10^{-11}$, cận chạy cùng phép tính là $1.03 \cdot 10^{-7}$, và cận tiên nghiệm $\gamma_n \lvert x \rvert^{\mathsf T} \lvert y \rvert$ là $7.07 \cdot 10^{-5}$. Cận chạy cùng phép tính tốt hơn 700 lần, vì nó thấy được rằng các tổng riêng phần vẫn nhỏ. Nó tốn thêm hai phép cộng ở mỗi bước.

## Cận xác suất

Tốc độ $\sqrt n$ của @fig:bks-dot-error có lý do của nó. Nếu các sai số làm tròn $\delta_i$ là các biến ngẫu nhiên độc lập với kỳ vọng 0, thì tổng của chúng sẽ tăng như $\sqrt n \, u$, như một bước ngẫu nhiên. N. Higham và T. Mary đã làm cho điều này chính xác [@highammary2019].

::: proposition prop:bks-probabilistic (Một cận xác suất) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Cho $\delta_1, \dots, \delta_n$ là các biến ngẫu nhiên độc lập với kỳ vọng 0 và $\lvert \delta_i \rvert \le u$, và cho $\rho_i = \pm 1$. Với mọi $\lambda > 0$,
$$ \Bigl\lvert \prod_{i = 1}^{n} (1 + \delta_i)^{\rho_i} - 1 \Bigr\rvert \le \exp \Bigl( \lambda \sqrt n \, u + \frac{n u^2}{1 - u} \Bigr) - 1 = \lambda \sqrt n \, u + O(u^2) $$ {#eq:bks-probabilistic}
với xác suất ít nhất $1 - 2 \exp(-\lambda^2 (1 - u)^2/2)$. Nếu các sai số làm tròn của một tích trong độ dài $n$ thỏa các giả thiết này, thì $\lvert \hat{s} - s \rvert \le (\lambda \sqrt n \, u + O(u^2)) \lvert x \rvert^{\mathsf T} \lvert y \rvert$ với xác suất ít nhất $1 - 2n \exp(-\lambda^2 (1 - u)^2/2)$.
:::

Chứng minh lấy lôgarit, để tích trở thành một tổng của các số hạng độc lập bị chặn, và áp dụng một bất đẳng thức tập trung của Hoeffding cho tổng đó [@highammary2019]. Với $\lambda = 10$, xác suất thất bại vào khoảng $4n \cdot 10^{-22}$, nên trong thực hành cận này đúng, với $10 \sqrt n$ thay cho $n$. Với $n = 10^6$ trong độ chính xác đơn, đây là sự khác biệt giữa $6 \cdot 10^{-2}$ và $6 \cdot 10^{-4}$.

Các giả thiết không phải lúc nào cũng đúng. Phép làm tròn đến số gần nhất là một hàm cố định, không phải một hàm ngẫu nhiên. @fig:bks-dot-error cho thấy một ví dụ: với dữ liệu dương, các tổng riêng phần tăng, khoảng cách giữa các số dấu phẩy động gần chúng cũng tăng, và sai số của các phép cộng về sau có chung một dấu. Ở đó sai số vượt lên trên $\sqrt n \, u$ tại $n = 10^6$. Trường hợp xấu nhất $nu$ cũng có thể xảy ra, như ví dụ tiếp theo cho thấy.

## Độ chính xác nửa và những cạm bẫy của nó

Miền giá trị của độ chính xác nửa nhỏ: số lớn nhất của nó là $65504$, nên $300^2 = 90000$ bị tràn số. Dưới $6.1 \cdot 10^{-5}$, các số là dưới chuẩn và mất độ chính xác tương đối, và dưới $2^{-25} \approx 3 \cdot 10^{-8}$ chúng được làm tròn thành 0. Một thuật toán trong độ chính xác nửa phải co giãn dữ liệu của nó để tránh cả hai đầu. Định dạng bfloat16 có miền giá trị của độ chính xác đơn, nên nó hiếm khi tràn số, nhưng nó chỉ có khoảng hai chữ số thập phân.

Phép làm tròn đến số gần nhất cũng có thể làm một tổng ngừng tăng. Trong độ chính xác nửa, các số từ 2048 tới 4096 có khoảng cách 2. Vậy $2048 + 1 = 2049$ là một trường hợp hòa giữa 2048 và 2050, và làm tròn về số chẵn cho 2048. Một tổng của 4096 số một trong độ chính xác nửa dừng ở 2048, và trong bfloat16 nó dừng ở 256. Hiện tượng này được gọi là sự đình trệ. Sai số tương đối là $1/2$ và $15/16$, vượt xa $\sqrt n \, u$.

## Làm tròn ngẫu nhiên

**Làm tròn ngẫu nhiên** làm tròn $x$ lên hoặc xuống một cách ngẫu nhiên. Nếu $x$ nằm giữa hai số kề $a < b$ của định dạng, nó trả về $b$ với xác suất $(x - a)/(b - a)$ và trả về $a$ trong trường hợp còn lại. Khi đó kỳ vọng của kết quả chính là $x$. Vậy mỗi sai số làm tròn có kỳ vọng 0, bất kể dữ liệu là gì.

```go file=examples/C3/fpa/fpa.go region=stochastic
if x == 0 || math.IsInf(x, 0) || math.IsNaN(x) {
    return x
}
q := f.spacing(x)
lo := math.Floor(x / q)
p := x/q - lo // the probability of rounding up, in [0, 1)
r := lo * q
if rng.Float64() < p {
    r = (lo + 1) * q
}
if math.Abs(r) > f.Max() {
    return math.Copysign(math.Inf(1), x)
}
return r
```

Với [[stochastic-rounding|làm tròn ngẫu nhiên]], tổng của các số một không còn đình trệ. Tại 2048, tổng tiếp theo được làm tròn lên 2050 với xác suất $\frac12$, và trung bình tổng tăng 1 ở mỗi bước. Phép thử `TestSumOnes` tìm được các tổng 4152, 4100, 4042, 4068 và 4048 trong độ chính xác nửa với các hạt giống từ 1 tới 5, với trung bình 4082. Trong bfloat16, các tổng biến thiên nhiều hơn, từ 3680 tới 4256, vì khoảng cách từ 2048 tới 4096 là 16 trong định dạng này. @fig:bks-stochastic cho thấy các tổng.

::: figure fig:bks-stochastic {fig=c3-bks-stochastic width=0.95}
Tổng của $n$ số một với $n$ tới 4096. Với phép làm tròn đến số gần nhất, tổng trong độ chính xác nửa dừng ở 2048, và tổng trong bfloat16 dừng ở 256. Với làm tròn ngẫu nhiên trong độ chính xác nửa, tổng luôn ở gần giá trị chính xác $n$.
:::

Sai số của làm tròn ngẫu nhiên có kỳ vọng 0 theo cách xây dựng, và chúng thỏa mô hình với $2u$ thay cho $u$ (@exr:bks-stochastic-mean). Chúng không độc lập, nhưng mỗi sai số có kỳ vọng 0 khi biết các sai số trước đó. M. Connolly, N. Higham và T. Mary đã chứng minh bằng một lập luận martingale rằng khi đó một cận kiểu @prop:bks-probabilistic, với $2u$, đúng mà không cần giả thiết nào về dữ liệu [@connollyhighammary2021]. Một số phần cứng dành cho học máy cung cấp nó vì lý do này.

## Độ chính xác hỗn hợp

**Độ chính xác hỗn hợp** dùng hai định dạng hoặc nhiều hơn trong một thuật toán: một độ chính xác thấp cho phần tốn kém và một độ chính xác cao hơn ở những chỗ cần độ chính xác. Một tích của hai số có độ chính xác nửa có nhiều nhất 22 bit có nghĩa, nên nó chính xác trong độ chính xác đơn. Nhiều bộ xử lý nhân trong độ chính xác nửa và cộng các tích trong độ chính xác đơn. Khi đó @prop:bks-dot-order đúng với $u$ của độ chính xác đơn cho các tổng, và sai số duy nhất của độ chính xác nửa nằm ở việc lưu dữ liệu. Kế hoạch của Chương 3 thuộc loại này: nó phân tích $A$ trong độ chính xác thấp và tính các phần dư của tinh chỉnh lặp trong độ chính xác cao. Các nhân tử là thô, nhưng phép tinh chỉnh khôi phục độ chính xác của độ chính xác cao.

::: check chk:bks-precision
1. Chạy bằng tay thuật toán của @prop:bks-running-dot với $x = (1, 2, 3)$ và $y = (1, 1, 1)$ trong số học chính xác. Cận chạy cùng phép tính là bao nhiêu theo đơn vị $u$?
2. Số nguyên đầu tiên không có trong độ chính xác nửa là số nào? Một tổng của các số một dừng ở đâu trong một định dạng với $p$ bit?
3. Làm tròn ngẫu nhiên $x = 2049$ trong độ chính xác nửa cho 2048 hoặc 2050. Với các xác suất nào? Kiểm tra rằng trung bình là 2049.
:::
