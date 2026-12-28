---
title: "Tính toán"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/09-chba-computing.md
source_hash: "46e2a029"
translator: agent
reviewed_by: ""
---

## Một chương trình tốt cho phương pháp thay điểm

Bốn lựa chọn sau làm cho phương pháp thay điểm nhanh và an toàn.

*Đa thức.* Khi $n$ lớn, các hệ số của các lũy thừa của $x$ là một lựa chọn không tốt, vì khi đó các phương trình tuyến tính nhạy với sai số làm tròn. Tốt hơn là giữ các giá trị của $p$ tại $n + 2$ điểm hiện tại. Đặt $c_i = \prod_{j \ne i} (x_i - x_j)^{-1}$, đây là các trọng số như trong @eq:chba-weights cho $\mathcal{P}_n$, và đặt $\ell(t) = \prod_i (t - x_i)$. Công thức của @prop:dual-lagrange với $n + 2$ điểm là $p(t) = \ell(t) \sum_i \frac{c_i \, p(x_i)}{t - x_i}$. Ta chia cho cùng công thức ấy viết cho hằng số 1 và được *công thức trọng tâm* (barycentric formula)
$$ p(t) = \Big( \sum_{i=0}^{n+1} \frac{c_i}{t - x_i} \, p(x_i) \Big) \Big/ \Big( \sum_{i=0}^{n+1} \frac{c_i}{t - x_i} \Big) . $$ {#eq:chba-barycentric}
Các trọng số có thể có một thừa số chung. Vậy có thể co giãn chúng để $\sum |c_i| = 1$, và không có số nào bị tràn. Cũng các trọng số này cho mức theo @eq:chba-leveled, và không còn phải giải phương trình tuyến tính nào. Trong đoạn chương trình, `p.W` chứa các trọng số đã co giãn, và `p.Y` nhận các giá trị của $p$ tại các điểm.

```go file=examples/N23/bestapprox/exchange.go region=leveled
for i := range x {
    p.Y[i] = f(x[i])
    p.Level += p.W[i] * p.Y[i]
}
for i := range x {
    if i%2 == 0 {
        p.Y[i] -= p.Level
    } else {
        p.Y[i] += p.Level
    }
}
```

Hàm `Eval` là @eq:chba-barycentric. Nếu $t$ là một trong các điểm, hàm này trả về giá trị đã lưu.

```go file=examples/N23/bestapprox/exchange.go region=eval
num, den := 0.0, 0.0
for i, x := range p.X {
    if t == x {
        return p.Y[i]
    }
    c := p.W[i] / (t - x)
    num += c * p.Y[i]
    den += c
}
return num / den
```

*Bước khởi đầu.* Một lựa chọn tốt cho các điểm đầu tiên là $n + 2$ điểm mà tại đó $T_{n+1}$ bằng $\pm 1$, được chuyển sang $[a, b]$. Khi đó mức đầu tiên là cận @eq:chba-chebyshev-bound, thường gần với khoảng cách. Đối với $e^x$ và $n = 2$, mức đầu tiên là $0.0443369$, còn khoảng cách là $0.0450174$.

*Sai số lớn nhất.* Đây là phần tốn kém, vì gần lúc kết thúc, hàm $f - p$ có ít nhất $n + 2$ điểm cực trị địa phương. Chương trình xét một lưới có nhiều điểm hơn ở gần hai đầu của đoạn, rồi tính chính xác hơn mỗi cực đại địa phương của $|f - p|$. Nếu chương trình chỉ tìm được một phần các cực đại, thì mức vẫn thật sự là một cận dưới, nhưng số $M$ quá nhỏ.

*Kết thúc.* Chương trình dừng nếu $M \le (1 + \tau) |h|$. Việc làm tròn đặt ra một giới hạn cho $\tau$: trong số học với 53 chữ số nhị phân, các giá trị $f(x) - p(x)$ có sai số khoảng $10^{-16}$. Vậy độ chính xác tương đối của mức là khoảng $10^{-16} / \operatorname{dist}(f, V)$.

::: example ex:chba-many-degrees (Trở lại hàm mũ)
Với $\tau = 10^{-6}$, chương trình cho các khoảng cách sau đây đối với $e^x$ trên $[-1, 1]$.

| $n$ | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $E_n(e^x)$ | $0.278802$ | $0.0450174$ | $0.00552837$ | $5.46668 \cdot 10^{-4}$ | $4.52055 \cdot 10^{-5}$ |

Đa thức cuối cùng có sáu hệ số, và đường cong sai số của nó là đường trong @fig:chba-alternation.
:::

## Đa thức tốt nhất có đáng công tính không?

Phép nội suy tại $n + 1$ điểm được chọn tốt là một ánh xạ tuyến tính $I$ từ $C[-1, 1]$ vào $\mathcal{P}_n$ với $Iq = q$ khi $q \in \mathcal{P}_n$. Gọi $\Lambda$ là chuẩn của ánh xạ này, nên $\lVert If \rVert \le \Lambda \lVert f \rVert$. Đối với đa thức tốt nhất $p$ ta có $f - If = (f - p) - I(f - p)$, và do đó
$$ \lVert f - If \rVert \le (1 + \Lambda) \, E_n(f) . $$ {#eq:chba-near-best}
Đối với các điểm $\cos \frac{i\pi}{n}$, $0 \le i \le n$, ta tính được $\Lambda = 2.421$, $2.868$ và $3.894$ với $n = 10$, $20$ và $100$. Vậy với $n \le 100$, phép nội suy tại các điểm này có sai số không vượt quá 5 lần sai số tốt nhất, và không cần phép lặp nào.

Đối với $|x|$, sai số nội suy tại các điểm này là $0.0592200$ với $n = 10$ và $0.0297870$ với $n = 20$. Các số này gấp $2.127$ và $2.130$ lần $E_n(|x|)$. Vậy đối với phần lớn các mục đích, người ta dùng phép nội suy, có thể với $n$ lớn hơn một ít. Đa thức tốt nhất đáng giá khi một hàm được tính nhiều lần với một bậc nhỏ cố định, như trong một thư viện các hàm sơ cấp. Cận dưới của @prop:chba-lower-bound có ích trong mọi trường hợp: cận này cho biết dùng một đa thức tốt hơn thì sai số có thể giảm được bao nhiêu.

::: pitfall pit:chba-coefficients (Làm tròn các hệ số)
Đa thức tốt nhất với các hệ số thực không phải là đa thức tốt nhất với các hệ số có 24 hay 53 chữ số nhị phân. Sau khi làm tròn, sai số lớn hơn, và sự luân phiên bị mất. Trong @ex:chba-rounded, sai số tăng từ $0.0450$ lên $0.0461$ sau khi làm tròn thành $0.99$, $1.13$ và $0.554$. Hãy luôn tính lại sai số của đa thức đã làm tròn.
:::

## Các hàm hữu tỉ

Đối với kiểu $(m, n)$, ta cũng có thể thay điểm, lần này với $m + n + 2$ điểm. Nhưng các phương trình cho mức không còn tuyến tính, và ở gần một điểm góc của $f$ các điểm dồn lại theo hàm mũ. Khi đó các hệ số của $p$ và $q$ không dùng được trong số học với 53 chữ số nhị phân. Filip, Nakatsukasa, Trefethen và Beckermann viết $r$ thành thương của hai tổng $\sum \frac{\alpha_i}{x - t_i}$ và $\sum \frac{\beta_i}{x - t_i}$, và chọn lại các điểm $t_i$ trong mỗi bước [@filip2018]. Trong bài báo năm 2018 của họ, cách này cho xấp xỉ tốt nhất của $|x|$ có kiểu $(80, 80)$, với sai số $4.39 \cdot 10^{-12}$, trong chưa đến 15 giây trên một máy tính để bàn.

Thuật toán AAA của Nakatsukasa, Sète và Trefethen từ bỏ yêu cầu sai số tốt nhất [@nakatsukasasetetrefethen2018]. Thuật toán này dùng một thương tương tự của hai tổng, thương này nội suy $f$ tại các điểm $t_i$. Trong mỗi bước, thuật toán thêm điểm có sai số lớn nhất, và tìm các trọng số bằng bình phương tối thiểu trên một tập hữu hạn các điểm mẫu. Thuật toán không cần một đoạn: các điểm mẫu có thể ở trên một tập bất kỳ của đường thẳng thực hay của mặt phẳng phức.

*Tình hình vào ngày 27 tháng 12 năm 2026.* Bài tổng quan của Nakatsukasa và Trefethen [@nakatsukasatrefethen2026] so sánh hai cách làm. Đối với các hàm thực trên một đoạn, phương pháp thay điểm có một chương trình cài đặt tốt ở dạng trọng tâm, đó là lệnh `minimax` của hệ thống Chebfun. Phương pháp này chậm hơn AAA nhiều, và kết quả thường chính xác hơn khoảng một chữ số. Đối với các hàm hữu tỉ trên các tập khác, phương pháp thay điểm không áp dụng được. Khi đó có thể bắt đầu bằng AAA và cải thiện kết quả bằng một phương pháp bình phương tối thiểu có trọng số được lặp lại. Phương pháp này thường hội tụ, nhưng không phải luôn luôn.

::: check chk:chba-computing
1. Chỉ ra rằng có thể nhân mọi $c_i$ trong @eq:chba-barycentric với cùng một số. Vì sao $\sum_i \frac{c_i}{t - x_i}$ khác 0 khi $t \ne x_i$?
2. Một đa thức nội suy của $f$ có sai số lớn nhất $3 \cdot 10^{-7}$, và @eq:chba-chebyshev-bound cho $E_n(f) \ge 1.4 \cdot 10^{-7}$. Đa thức tốt nhất cùng bậc có thể tốt hơn bao nhiêu lần?
3. Vì sao một lưới bỏ sót một cực đại có thể làm cho chương trình dừng quá sớm?
:::
