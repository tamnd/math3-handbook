---
title: Mô hình của số học
source: content/C3-numerical-linear-algebra/02-backward-stability/02-bks-model.md
source_hash: "88953be1"
translator: agent
reviewed_by: ""
---

Mọi cận sai số của tập sách này dựa trên một giả thiết về phần cứng. Đó là mô hình chuẩn của C1 (@def:flp-standard-model): với các số $x$ và $y$ của một hệ dấu phẩy động $F$ và một phép toán $\operatorname{op}$ trong số $+$, $-$, $\times$ và $/$,
$$ \operatorname{fl}(x \operatorname{op} y) = (x \operatorname{op} y)(1 + \delta) = \frac{x \operatorname{op} y}{1 + \eta} , \qquad \lvert \delta \rvert , \lvert \eta \rvert \le u , $$ {#eq:bks-model}
miễn là kết quả không tràn số và không rơi xuống dưới miền chuẩn. [[unit-roundoff|Đơn vị làm tròn]] $u$ bằng một nửa [[machine-epsilon|epsilon máy]] của A2 (@def:nla-machine-epsilon, @def:flp-unit-roundoff). Dạng thứ hai thường tiện hơn, như @sec:bks-precision cho thấy.

## Bốn định dạng

Một định dạng nhị phân có phần định trị $p$ bit và các số mũ $e_{\min}, \dots, e_{\max}$ của các số chuẩn có $u = 2^{-p}$. Số lớn nhất của nó là $(2 - 2^{1 - p}) 2^{e_{\max}}$ và số chuẩn dương nhỏ nhất của nó là $2^{e_{\min}}$. Bên dưới số đó là các số dưới chuẩn, với khoảng cách cố định $2^{e_{\min} - p + 1}$. @fig:bks-floats vẽ mọi số của một định dạng đồ chơi với $p = 3$.

::: figure fig:bks-floats {fig=c3-bks-floats width=0.95}
Các số không âm của định dạng nhị phân với $p = 3$, $e_{\min} = -1$ và $e_{\max} = 2$. Có bốn số từ mỗi lũy thừa của 2 tới lũy thừa tiếp theo, nên khoảng cách tăng gấp đôi tại mỗi lũy thừa của 2, trong khi khoảng cách tương đối luôn nằm giữa $2^{-3}$ và $2^{-2}$. Số lớn nhất là 7, số chuẩn nhỏ nhất là $0.5$, và các số dưới chuẩn $0.125$, $0.25$ và $0.375$ lấp khoảng trống xuống tới 0.
:::

Chuẩn IEEE [@ieee2019] định nghĩa các định dạng binary64, binary32 và binary16, gọi là độ chính xác kép, độ chính xác đơn và **độ chính xác nửa**. Định dạng bfloat16 đến từ học máy. Nó giữ 8 bit số mũ của độ chính xác đơn và chỉ 8 bit phần định trị. Bảng dưới đây liệt kê bốn định dạng, và @fig:bks-formats so sánh miền giá trị của chúng. Phép thử `TestFormats` của gói `fpa` tính mọi số của bảng từ $p$, $e_{\min}$ và $e_{\max}$.

| định dạng | $p$ | $e_{\min}$ | $e_{\max}$ | $u$ | số lớn nhất | số chuẩn nhỏ nhất |
| --- | --- | --- | --- | --- | --- | --- |
| kép | 53 | $-1022$ | 1023 | $2^{-53} \approx 1.11 \cdot 10^{-16}$ | $1.80 \cdot 10^{308}$ | $2.23 \cdot 10^{-308}$ |
| đơn | 24 | $-126$ | 127 | $2^{-24} \approx 5.96 \cdot 10^{-8}$ | $3.40 \cdot 10^{38}$ | $1.18 \cdot 10^{-38}$ |
| nửa | 11 | $-14$ | 15 | $2^{-11} \approx 4.88 \cdot 10^{-4}$ | $65504$ | $6.10 \cdot 10^{-5}$ |
| bfloat16 | 8 | $-126$ | 127 | $2^{-8} \approx 3.91 \cdot 10^{-3}$ | $3.39 \cdot 10^{38}$ | $1.18 \cdot 10^{-38}$ |

::: figure fig:bks-formats {fig=c3-bks-formats width=0.95}
Miền của các số chuẩn của bốn định dạng trên một thang lũy thừa của mười, cùng với đơn vị làm tròn của mỗi định dạng. Độ chính xác kép chạy từ $10^{-308}$ tới $10^{308}$, vượt xa khỏi hình. Độ chính xác đơn và bfloat16 có cùng miền giá trị, nhưng các giá trị $u$ của chúng khác nhau một thừa số $2^{16}$. Độ chính xác nửa có miền giá trị chưa tới mười lũy thừa của mười.
:::

Độ chính xác nửa giữ khoảng 3 chữ số thập phân, và bfloat16 khoảng 2. Số $0.1$ được lưu là $0.0999755859375$ trong độ chính xác nửa và là $0.10009765625$ trong bfloat16, so với $0.100000001490116$ trong độ chính xác đơn và $0.1000000000000000055511$ trong độ chính xác kép. Các định dạng [[half-precision|độ chính xác nửa]] này tốn một nửa bộ nhớ so với độ chính xác đơn, và nhiều phần cứng dành cho học máy nhân chúng nhanh hơn nhiều lần. @sec:bks-precision quay lại với chúng.

Không máy tính nào mà cuốn sách dùng có độ chính xác nửa trong trình biên dịch Go của nó. Vì vậy gói `fpa` làm tròn một số có độ chính xác kép về một định dạng nhị phân bất kỳ bằng phần mềm. Một số $x$ trong miền chuẩn của định dạng nằm giữa hai số kề với khoảng cách $q = 2^{e - p + 1}$, trong đó $2^e \le \lvert x \rvert < 2^{e + 1}$. Trong miền dưới chuẩn, khoảng cách là $q = 2^{e_{\min} - p + 1}$. Phép làm tròn đến số gần nhất chọn bội của $q$ gần $x$ nhất, và khi hòa thì chọn bội có bit cuối bằng 0.

::: algorithm alg:bks-half (Làm tròn về một định dạng nhị phân)
1. nếu $x = 0$ hoặc $x$ vô hạn, trả về $x$
2. $q \leftarrow$ khoảng cách của định dạng tại $x$
3. $r \leftarrow q \cdot (x/q \text{ làm tròn đến số nguyên gần nhất, hòa thì về số chẵn})$
4. nếu $\lvert r \rvert >$ số lớn nhất của định dạng, trả về $\pm \infty$
5. trả về $r$
:::

```go file=examples/C3/fpa/fpa.go region=round
if x == 0 || math.IsInf(x, 0) || math.IsNaN(x) {
    return x
}
q := f.spacing(x)
r := math.RoundToEven(x/q) * q // x/q and the product are exact: q is a power of 2
if math.Abs(r) > f.Max() {
    return math.Copysign(math.Inf(1), x)
}
return r
```

Vì $q$ là một lũy thừa của 2, phép chia và phép nhân ở dòng 3 là chính xác trong độ chính xác kép, nên chương trình chỉ làm tròn một lần. Phép thử kiểm tra các biên của độ chính xác nửa: $65519$ được làm tròn thành $65504$, và $65520$, trung điểm giữa $65504$ và giá trị tiếp theo $65536$ mà định dạng không có, được làm tròn thành $\infty$.

## Phép nhân cộng hợp nhất

Hầu hết các bộ xử lý từ khoảng năm 2010 có một **phép nhân cộng hợp nhất**: một lệnh tính $xy + z$ với một lần làm tròn,
$$ \operatorname{fl}(xy + z) = (xy + z)(1 + \delta) , \qquad \lvert \delta \rvert \le u . $$ {#eq:bks-fma}
Nó nhanh hơn một phép nhân và một phép cộng, và sai số của nó nhỏ hơn. Các cận của chương này đếm hai lần làm tròn cho $xy + z$, nên chúng đúng dù có hay không có [[fused-multiply-add|FMA]]. Tuy vậy, có một điều của mô hình không còn đúng: với FMA, cùng một biểu thức có thể cho các kết quả khác nhau trên hai máy. Đặc tả Go cho phép trình biên dịch hợp nhất $x * y + z$. Một phép chuyển kiểu tường minh như `float64(x * y)` buộc tích phải được làm tròn. Các chương trình của gói `fpa` dùng những phép chuyển kiểu như vậy ở những chỗ chúng đo sai số làm tròn, nên các phép thử của chúng cho cùng các số trên mọi máy.

## Tích của các thừa số làm tròn

Một phân tích sai số làm tròn gom các thừa số $1 + \delta_i$ và nghịch đảo của chúng. A2 đã chặn tích của chúng bởi
$$ \gamma_n = \frac{nu}{1 - nu} \qquad (nu < 1) $$ {#eq:bks-gamma}
(@lem:nla-gamma). Ta viết $\theta_n$ cho mọi số với $\lvert \theta_n \rvert \le \gamma_n$ là một tích của $n$ thừa số như vậy trừ đi 1. Giống như $O(\cdot)$, ký hiệu này che giá trị chính xác: hai số cùng được gọi là $\theta_n$ không nhất thiết bằng nhau. Các quy tắc sau làm cho việc ghi chép ngắn gọn.

::: lemma lem:bks-gamma-rules (Các quy tắc cho $\gamma_n$)
Cho $\lvert \delta_i \rvert \le u$ và $\rho_i = \pm 1$ với $i = 1, \dots, n$, và cho $nu < 1$. Khi đó

1. $\prod_{i = 1}^{n} (1 + \delta_i)^{\rho_i} = 1 + \theta_n$ với $\lvert \theta_n \rvert \le \gamma_n$;
2. $(1 + \theta_k)(1 + \theta_j) = 1 + \theta_{k + j}$ và $(1 + \theta_k)/(1 + \theta_j) = 1 + \theta_{k + j}$;
3. $\gamma_k + \gamma_j + \gamma_k \gamma_j \le \gamma_{k + j}$;
4. $j \gamma_k \le \gamma_{jk}$ với mọi số nguyên $j \ge 1$, và $\gamma_k + u \le \gamma_{k + 1}$;

trong đó, ở 2 tới 4, mọi chỉ số xuất hiện đều thỏa $(\text{chỉ số}) \cdot u < 1$.
:::

::: proof
1. Mỗi thừa số nằm giữa $1 - u$ và $1/(1 - u)$. Với $\rho_i = 1$ điều này là $1 - u \le 1 + \delta_i \le 1 + u \le 1/(1 - u)$. Với $\rho_i = -1$ nó là $1 - u \le 1/(1 + u) \le 1/(1 + \delta_i) \le 1/(1 - u)$. Vậy tích nằm giữa $(1 - u)^n$ và $(1 - u)^{-n}$. Theo bất đẳng thức Bernoulli, $(1 - u)^n \ge 1 - nu$. Vậy tích trừ 1 nằm giữa $-nu \ge -\gamma_n$ và $1/(1 - nu) - 1 = \gamma_n$.
2. Tích và thương của hai tích là các tích của $k + j$ thừa số $(1 + \delta)^{\pm 1}$, nên phần 1 áp dụng cho chúng.
3. Vì $1 + \gamma_k = 1/(1 - ku)$, vế trái là $(1 + \gamma_k)(1 + \gamma_j) - 1 = 1/((1 - ku)(1 - ju)) - 1$. Mà $(1 - ku)(1 - ju) = 1 - (k + j)u + kju^2 \ge 1 - (k + j) u$, nên vế trái không quá $1/(1 - (k + j)u) - 1 = \gamma_{k + j}$.
4. Thứ nhất, $j \gamma_k = jku/(1 - ku) \le jku/(1 - jku) = \gamma_{jk}$. Thứ hai, $\gamma_k + u = (ku + u - ku^2)/(1 - ku) \le (k + 1)u/(1 - ku) \le (k + 1)u/(1 - (k + 1)u) = \gamma_{k + 1}$.
:::

::: lean lem:bks-gamma-rules
:::

Phép thử `TestGammaRules` kiểm tra các quy tắc 3 và 4 cho bốn định dạng của @sec:bks-model và cho $k$ và $j$ tới 20. @exr:bks-lean-gamma-two kiểm tra trường hợp $n = 2$ của phần 1 với cả hai số mũ bằng $+1$ trong Lean. Trong thực hành, $nu$ rất nhỏ: trong độ chính xác kép, $\gamma_n \le 1.01 \, nu$ với $n \le 10^{13}$. Khi đó $\gamma_n$ bằng $nu$ ở mọi chữ số có ý nghĩa, và các cận của tập sách này được đọc là “$n$ lần làm tròn có cỡ tương đối $u$”.

::: check chk:bks-model
1. Tính $u$, số lớn nhất và số chuẩn dương nhỏ nhất của định dạng nhị phân với $p = 4$, $e_{\min} = -2$ và $e_{\max} = 3$.
2. Làm tròn $2049$, $2050$ và $2051$ về độ chính xác nửa. Những trường hợp hòa nào xảy ra?
3. Chứng minh rằng $(1 + \theta_2)(1 + \theta_3)/(1 + \theta_1) = 1 + \theta_6$, và chặn $\lvert \theta_6 \rvert$ với $u = 2^{-11}$.
:::
