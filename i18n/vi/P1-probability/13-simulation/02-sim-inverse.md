---
title: Phép biến đổi ngược
source: content/P1-probability/13-simulation/02-sim-inverse.md
source_hash: "e78665a0"
translator: agent
reviewed_by: ""
---

Phép biến đổi phân vị của Chương 3 biến một số đều thành một mẫu của bất kỳ phân phối nào trên đường thẳng (@thm:quantile-transform). Đó là phương pháp mô phỏng đầu tiên và tổng quát nhất. Mục này phát biểu nó như một phương pháp, bổ sung mệnh đề đảo của nó, và cho thấy khi nào nó nhanh và khi nào nó chậm.

## Phương pháp và mệnh đề đảo

Nhắc lại hàm phân vị $F^{-1}(u) = \inf \{x : F(x) \ge u\}$ của một hàm phân phối $F$, với $0 < u < 1$ (@def:quantile-function), và quy tắc đổi chỗ $F^{-1}(u) \le x \iff u \le F(x)$ (@prop:rv-quantile-switch).

::: theorem thm:inverse-transform (Phép biến đổi ngược)
Cho $F$ là một hàm phân phối.

1. Nếu $U$ có phân phối đều trên $(0, 1)$, thì $X = F^{-1}(U)$ có hàm phân phối $F$.
2. Nếu $X$ có hàm phân phối $F$ và $F$ liên tục, thì $F(X)$ có phân phối đều trên $(0, 1)$.
:::

::: proof
Phần 1 là @thm:quantile-transform: theo quy tắc đổi chỗ, $\mathbb{P}(X \le x) = \mathbb{P}(U \le F(x)) = F(x)$.

Với phần 2, trước hết cho $0 < u < 1$ và $y = F^{-1}(u)$. Ta chứng minh $F(y) = u$. Theo quy tắc đổi chỗ với $x = y$, $u \le F(y)$. Mỗi $x < y$ có $F(x) < u$, cũng theo quy tắc đổi chỗ. Vì $F$ liên tục, $F(y) = \lim_{x \uparrow y} F(x) \le u$. Vậy $F(y) = u$.

Bây giờ quy tắc đổi chỗ cho $\{F(X) \ge u\} = \{X \ge y\}$. Vậy
$$ \mathbb{P}(F(X) \ge u) = 1 - \mathbb{P}(X < y) = 1 - F(y) = 1 - u , $$
trong đó $\mathbb{P}(X < y) = \mathbb{P}(X \le y) = F(y)$ vì $F$ không có bước nhảy tại $y$. Vậy $\mathbb{P}(F(X) < u) = u$ với mọi $u \in (0, 1)$. Các biến cố $\{F(X) < u + \frac1n\}$ giảm về $\{F(X) \le u\}$, nên $\mathbb{P}(F(X) \le u) = \lim_n (u + \frac1n) = u$ theo tính liên tục của xác suất (@thm:continuity-of-probability). Với $u$ gần 1, hãy dùng giới hạn qua các số nhỏ hơn 1, và $F(X) \in [0, 1]$ với $\mathbb{P}(F(X) = 0) = \mathbb{P}(F(X) = 1) = 0$ theo cùng công thức đó. Đây là hàm phân phối của phân phối đều trên $(0, 1)$.
:::

Phần 2 được gọi là phép biến đổi tích phân xác suất. Nó cần tính liên tục của $F$: với một đồng xu có $X \in \{0, 1\}$, $F(X)$ chỉ nhận các giá trị $\frac12$ và 1. @sec:sim-testing dùng phần 2 để biến mọi phép kiểm định một bộ lấy mẫu liên tục thành một phép kiểm định các số đều.

::: algorithm alg:inverse-transform (Lấy mẫu bằng biến đổi ngược)
Đầu vào: hàm phân vị $F^{-1}$ của một phân phối. Đầu ra: một mẫu của phân phối đó.

1. Rút $U$ đều trên $(0, 1)$. Nếu bộ sinh trả về 0, hãy rút lại.
2. Trả về $F^{-1}(U)$.
:::

Hàm Go `Inverse` của `examples/P1/sampling` chính là thuật toán này. Nó nhận hàm phân vị làm đối số.

```go file=examples/P1/sampling/sampling.go region=inverse
u := rng.Float64()
for u == 0 { // Float64 can return 0; the quantile at 0 may be infinite
    u = rng.Float64()
}
return q(u)
```

Với phân phối mũ có tham số tốc độ $\lambda$, $F(x) = 1 - e^{-\lambda x}$ và $F^{-1}(u) = -\ln(1 - u)/\lambda$. Gói tính giá trị này bằng `-math.Log1p(-u) / lambda`. Hàm `Log1p(t)` tính $\ln(1 + t)$ với đầy đủ độ chính xác khi $t$ nhỏ, trong khi $1 + t$ sẽ làm mất các chữ số của $t$. Phép thử rút $10^5$ mẫu của $\operatorname{Exp}(2)$ với một hạt giống cố định. Trung bình của chúng là $0.5006$ và phương sai là $0.2531$, so với các giá trị đúng $\frac12$ và $\frac14$ của @prop:cl-exponential-moments. Khoảng cách lớn nhất giữa hàm phân phối thực nghiệm và $F$ là $0.00209$, thấp hơn nhiều so với cận $0.00430$ của @sec:sim-testing.

@fig:inverse-transform minh họa phương pháp. Các số đều trên trục đứng đi ngang sang đồ thị của $F$ rồi đi xuống trục ngang. Ở chỗ $F$ dốc, nhiều giá trị của $u$ cho các giá trị của $x$ gần nhau, và mật độ cao. Ở chỗ $F$ thoải, các giá trị trải rộng ra.

::: figure fig:inverse-transform {fig=p1-inverse-transform width=1}
Phép biến đổi ngược cho $\operatorname{Exp}(1)$. (a) Tám số đều $u$ đi ngang sang đồ thị của $F(x) = 1 - e^{-x}$ rồi đi xuống $x = F^{-1}(u) = -\ln(1 - u)$. Các khoảng cách bằng nhau theo $u$ cho các khoảng cách rộng theo $x$ ở chỗ $F$ thoải. (b) Tổ chức đồ của $10^4$ mẫu $-\ln(1 - U)$, so với mật độ $e^{-x}$.
:::

## Các phân phối có công thức cho phân vị

@sec:cl-sampling đã cho các hàm phân vị của các phân phối đều, mũ, Cauchy và $\operatorname{Beta}(\alpha, 1)$. Nhiều phân phối khác cũng làm được theo cùng cách: giải $F(x) = u$ theo $x$.

::: example ex:sim-inverse-laws (Một ví dụ mẫu: các mẫu Pareto và Weibull)
Phân phối Pareto với chỉ số $\alpha > 0$ có $F(x) = 1 - x^{-\alpha}$ với $x \ge 1$. Giải $1 - x^{-\alpha} = u$: $x = (1 - u)^{-1/\alpha}$. Vì $1 - U$ cũng có phân phối đều (@prop:cl-uniform-facts), $U^{-1/\alpha}$ cũng là một mẫu. Với $\alpha = 2$ và $u = 0.75$, mẫu là $0.25^{-1/2} = 2$.

Phân phối Weibull với tham số hình dạng $k > 0$ có $F(x) = 1 - e^{-x^k}$ với $x \ge 0$. Giải $e^{-x^k} = 1 - u$: $x = (-\ln(1 - u))^{1/k}$. Vậy một mẫu Weibull là một lũy thừa của một mẫu mũ. Với $k = 2$, đây là phân phối Rayleigh, phân phối của khoảng cách $R$ trong @ex:jd-polar-normal, sai khác thừa số $\sqrt 2$.
:::

Phép biến đổi ngược cũng dùng được cho các phân phối trên tập số nguyên. Hàm phân phối của chúng là một hàm bậc thang, và hàm phân vị tìm ra bậc.

::: example ex:sim-geometric (Một ví dụ mẫu: phân phối hình học bằng phép nghịch đảo)
Cho $X$ có phân phối hình học với tham số $p$ trên $\{1, 2, \dots\}$ (@def:geometric), nên $\mathbb{P}(X > k) = (1 - p)^k$ với $k \ge 0$. Cho $U$ có phân phối đều trên $(0, 1)$, và đặt
$$ X = \left\lceil \frac{\ln U}{\ln(1 - p)} \right\rceil . $$
Với một số nguyên $k \ge 0$, $X > k$ nghĩa là $\ln U / \ln(1 - p) > k$. Số $\ln(1 - p)$ âm, nên điều này là $\ln U < k \ln(1 - p)$, tức là $U < (1 - p)^k$. Vậy $\mathbb{P}(X > k) = (1 - p)^k$, và $X$ có phân phối hình học. Một phép tính logarit cho ra mẫu, trong khi việc đếm số phép thử cho đến lần thành công đầu tiên cần $X$ số đều, với trung bình $1/p$.
:::

## Khi nào phép biến đổi ngược chậm

Với phân phối chuẩn, không có công thức cho $\Phi^{-1}$. Một chương trình có thể giải $\Phi(x) = u$ bằng phương pháp chia đôi, như hàm `Quantile` của `examples/P1/normalcdf` làm trong @sec:cl-sampling, với chi phí khoảng 100 lần tính $\Phi$. Có những xấp xỉ đa thức và hữu tỉ tốt hơn của $\Phi^{-1}$, với sai số gần $10^{-15}$, và các phần mềm thống kê dùng chúng. Với các phân phối gamma và beta có tham số tổng quát, chính $F$ không có công thức, và phép biến đổi ngược chậm. @sec:sim-rejection và @sec:sim-normal đưa ra các phương pháp nhanh hơn cho những phân phối như vậy.

Phép biến đổi ngược có một ưu điểm mà các phương pháp khác không có: nó đơn điệu. Một $u$ lớn hơn cho một $x$ lớn hơn. Vậy hai mô phỏng với cùng các số đều và hai phân phối gần nhau cho các mẫu gần nhau. @sec:sim-monte-carlo dùng điều này để tạo hai ước lượng biến động cùng nhau, và để tạo các cặp đối nghịch.

::: pitfall pit:sim-inverse-tail (Lưới ở phần đuôi)
Phương thức `Float64` trả về các bội của $2^{-53}$. Vậy $1 - U$ nhận các giá trị $2^{-53}, 2 \cdot 2^{-53}, \dots$, và $-\ln(1 - U)$ không quá $53 \ln 2 \approx 36.7$. Các giá trị lớn hơn 30 của nó nằm trên một lưới thưa. Với $\operatorname{Exp}(1)$ điều này không quan trọng, vì phần đuôi vượt quá $36.7$ có xác suất $e^{-36.7} \approx 2^{-53}$. Nó quan trọng khi một mô phỏng phải chạm tới các biến cố có xác suất gần $2^{-53}$, hoặc khi một phân phối có đuôi nặng. Những câu hỏi như vậy cần các phương pháp khác, như phương pháp lấy mẫu theo tầm quan trọng của @exr:sim-importance.
:::

::: check chk:sim-inverse
1. Mật độ $f(x) = 3x^2$ trên $[0, 1]$. Tìm $F^{-1}$ và mẫu ứng với $u = 0.125$.
2. Phân phối của giá trị lớn nhất của $n$ số đều độc lập có $F(x) = x^n$ trên $[0, 1]$. Hãy đưa ra một bộ lấy mẫu dùng một số đều.
3. Một chương trình dùng $X = \lfloor 6U \rfloor + 1$ cho một con xúc xắc. Chứng minh rằng đây là phép biến đổi ngược cho phân phối đều trên $\{1, \dots, 6\}$.
:::
