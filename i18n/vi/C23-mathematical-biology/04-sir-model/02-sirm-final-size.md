---
title: Mô hình và quy mô cuối cùng của nó
source: content/C23-mathematical-biology/04-sir-model/02-sirm-final-size.md
source_hash: "8536a212"
translator: agent
reviewed_by: ""
---

Trong thị trấn của @sec:sirm-opening, số $R_0 = 2$ và điểm xuất phát cho tỉ phần cuối cùng $s_\infty = 0.20315$. $s_\infty$ là nghiệm của phương trình nào, và nó có phụ thuộc vào điểm xuất phát và vào các tốc độ theo một cách nào khác ngoài qua $R_0$ không?

## Mô hình

[[sir-model|Mô hình SIR]] @eq:lzn-sir của N4 chia một quần thể đóng thành những người dễ nhiễm, những người đang nhiễm và những người đã loại khỏi quá trình lây. Ta viết $s$, $i$ và $r$ cho các tỉ phần của họ, với $s + i + r = 1$. Mô hình dựa trên ba giả thiết. Trong thời gian dịch bệnh không có sinh, không có chết vì các nguyên nhân khác, và không có đi lại. Mọi người trộn lẫn đồng đều, nên một người đang nhiễm gặp một người dễ nhiễm với tốc độ tỉ lệ với $s$, và các ca lây nhiễm mới xảy ra với tốc độ $\beta s i$. Một người đang nhiễm có khả năng lây nhiễm ngay lập tức và rời lớp $i$ với tốc độ $\gamma$. Vậy thời gian mắc bệnh có phân phối mũ với trung bình $1/\gamma$. Do đó
$$ s' = -\beta s i , \qquad i' = \beta s i - \gamma i , \qquad r' = \gamma i , \qquad R_0 = \frac{\beta}{\gamma} . $$ {#eq:sirm-sir}
Trong một quần thể gồm những người dễ nhiễm, một người đang nhiễm lây cho người khác với tốc độ $\beta$ trong một thời gian trung bình $1/\gamma$. Vậy $R_0$ là số người trung bình mà người đó lây nhiễm. @ex:lzn-sir đã tìm tích phân đầu $s + i - \rho \ln s$ với $\rho = 1/R_0$, cùng đỉnh và giá trị cuối cùng với một điểm xuất phát. Định lý dưới đây cho các sự kiện này với mọi điểm xuất phát.

::: theorem thm:sirm-final-size (Quy mô cuối cùng của mô hình SIR) {lean="none: chứng minh dùng lý thuyết phương trình vi phân của N4, lý thuyết này chưa có dạng Lean trong bộ sách này"}
Cho $\beta, \gamma > 0$, và cho $s_0 > 0$ và $i_0 > 0$ với $s_0 + i_0 \le 1$.

1. Hệ @eq:sirm-sir với $s(0) = s_0$ và $i(0) = i_0$ có đúng một nghiệm trên $[0, \infty)$. Với mọi $t$, nghiệm có $s(t) > 0$, $i(t) > 0$ và $s(t) + i(t) \le 1$. Hàm $s$ giảm ngặt tới một giới hạn $s_\infty > 0$, và $i(t) \to 0$.
2. Hàm $s + i - R_0^{-1} \ln s$ không đổi dọc theo nghiệm.
3. Nếu $R_0 s_0 \le 1$, thì $i$ giảm ngặt. Nếu $R_0 s_0 > 1$, thì $i$ tăng ngặt cho tới thời điểm $s = 1/R_0$ và giảm ngặt sau thời điểm đó, và giá trị lớn nhất của nó là
$$ i_{\max} = s_0 + i_0 - \frac{1 + \ln(R_0 s_0)}{R_0} . $$ {#eq:sirm-peak}
4. Giới hạn $s_\infty$ là nghiệm duy nhất $x \in (0, s_0)$ của
$$ \ln \frac{s_0}{x} = R_0 (s_0 + i_0 - x) , $$ {#eq:sirm-final-relation}
và $R_0 s_\infty < 1$.
:::

::: proof
Ta chứng minh phần 4 trước phần 3, vì phần 3 dùng nó.

1\. Vế phải của @eq:sirm-sir là một đa thức, nên @thm:exu-picard-lindelof cho một nghiệm cực đại trên một khoảng $[0, T)$ nào đó. Trên khoảng này, $s$ là nghiệm của phương trình tuyến tính $s' = -(\beta i) s$, và $i$ là nghiệm của $i' = (\beta s - \gamma) i$. Do đó
$$ s(t) = s_0 e^{-\beta \int_0^t i} > 0 , \qquad i(t) = i_0 e^{\int_0^t (\beta s - \gamma)} > 0 . $$
Ngoài ra $(s + i)' = -\gamma i < 0$, nên $s + i \le s_0 + i_0 \le 1$. Nếu $T < \infty$, các điểm $(t, s(t), i(t))$ nằm trong tập compact $[0, T] \times \{ s, i \ge 0, s + i \le 1 \}$, trái với @thm:exu-blowup. Vậy $T = \infty$. Vì $s' = -\beta s i < 0$, hàm $s$ giảm ngặt tới một giới hạn $s_\infty \ge 0$. Tổng $s + i$ giảm và $\ge 0$, nên nó có giới hạn, và do đó $i$ cũng có giới hạn. Lấy tích phân $(s + i)' = -\gamma i$ ta được $\gamma \int_0^t i \le s_0 + i_0 \le 1$ với mọi $t$. Một hàm có giới hạn và có tích phân hữu hạn trên $[0, \infty)$ thì có giới hạn $0$, nên $i(t) \to 0$.

2\. Đạo hàm của $s + i - R_0^{-1} \ln s$ là $-\gamma i + R_0^{-1} \beta i = 0$.

4\. Theo phần 2, với mọi $t$,
$$ s(t) + i(t) - \frac{\ln s(t)}{R_0} = s_0 + i_0 - \frac{\ln s_0}{R_0} . $$
Nếu $s_\infty = 0$, vế trái dần tới $+\infty$. Vậy $s_\infty > 0$, và giới hạn khi $t \to \infty$ cho @eq:sirm-final-relation với $x = s_\infty$. Ngoài ra $s_\infty < s_0$, vì $s$ giảm ngặt. Đặt
$$ f(x) = \ln \frac{s_0}{x} - R_0 (s_0 + i_0 - x) , \qquad 0 < x \le s_0 . $$
Khi đó $f''(x) = x^{-2} > 0$, nên $f$ lồi ngặt, và $f(s_0) = -R_0 i_0 < 0$. Giả sử $f$ có hai nghiệm $x_1 < x_2$ trong $(0, s_0)$. Viết $x_2 = \lambda x_1 + (1 - \lambda) s_0$ với $\lambda \in (0, 1)$. Tính lồi cho $0 = f(x_2) \le \lambda f(x_1) + (1 - \lambda) f(s_0) < 0$, một mâu thuẫn. Vậy $s_\infty$ là nghiệm duy nhất trong $(0, s_0)$. Tính lồi cũng cho $f(s_0) \ge f(s_\infty) + f'(s_\infty)(s_0 - s_\infty)$, nên $f'(s_\infty) < 0$. Vì $f'(x) = R_0 - 1/x$, điều này là $R_0 s_\infty < 1$.

3\. Ta có $i' = \gamma i (R_0 s - 1)$, với $i > 0$. Nếu $R_0 s_0 \le 1$, thì $R_0 s(t) < 1$ với $t > 0$, nên $i$ giảm ngặt. Nếu $R_0 s_0 > 1$, thì theo phần 4, $s$ giảm ngặt từ $s_0 > 1/R_0$ xuống $s_\infty < 1/R_0$. Vậy $s(t^*) = 1/R_0$ với đúng một $t^*$, $i' > 0$ trước $t^*$ và $i' < 0$ sau $t^*$. Phần 2 tại $t^*$ cho $i(t^*) = s_0 + i_0 - R_0^{-1} \ln s_0 - R_0^{-1} + R_0^{-1} \ln R_0^{-1}$, tức là @eq:sirm-peak.
:::

Trong mặt phẳng của $s$ và $i$, có thể thấy các phần của định lý trên các quỹ đạo của @fig:sirm-plane.

::: figure fig:sirm-plane {fig=c23-sirm-plane width=0.7}
Các quỹ đạo của @eq:sirm-sir với $R_0 = 2.5$ trong tam giác $s, i \ge 0$, $s + i \le 1$, từ các điểm xuất phát trên đường thẳng $s + i = 1$. Một quỹ đạo xuất phát ở bên phải đường nét đứt $s = 1/R_0$ có điểm cao nhất trên đường này, và quỹ đạo xuất phát ở bên trái nó chỉ đi xuống. Mọi quỹ đạo đều kết thúc trên trục $i = 0$ ở bên trái đường này, như phần 4 của @thm:sirm-final-size nói.
:::

Với thị trấn, $s_0 = 0.9999$, $i_0 = 0.0001$ và $R_0 = 2$. Khi đó @eq:sirm-peak cho $i_{\max} = 1 - (1 + \ln 1.9998)/2 = 0.15348$, tức là 1 535 người của @sec:sirm-opening. Nghiệm của @eq:sirm-final-relation là $s_\infty = 0.20315$.

Chương trình dưới đây tìm $s_\infty$ bằng một phép lặp không thể đi tới nghiệm sai. Đặt $\varphi(x) = s_0 \exp(-R_0 (s_0 + i_0 - x))$. Khi đó $\varphi$ tăng, $\varphi(s_\infty) = s_\infty$, và $\varphi(x) > x$ khi và chỉ khi $f(x) > 0$, tức là khi và chỉ khi $x \in (0, s_\infty)$. Vậy các phần tử lặp của $\varphi$ từ $x = 0$ tăng, nằm dưới $s_\infty$, và dần tới một điểm bất động. Điểm bất động duy nhất trong $[0, s_\infty]$ là $s_\infty$.

```go file=examples/C23/sir/sir.go region=finalsize
// FinalSize returns the limit s_inf of the SIR model with R0 = beta/gamma and the start
// (s0, i0). It is the smallest root of ln(s0/x) = R0 (s0 + i0 - x). The map
// x -> s0 exp(-R0 (s0 + i0 - x)) increases, so the iterates from x = 0 increase to that root.
// For i0 = 0 and R0 s0 > 1 they find the root below 1/R0 and not the root s0.
func FinalSize(r0, s0, i0 float64) float64 {
    x := 0.0
    for range 10000000 {
        nx := s0 * math.Exp(-r0*(s0+i0-x))
        if nx-x < 1e-15 {
            return nx
        }
        x = nx
    }
    return x
}
```

## Một lần lây nhiễm ban đầu nhỏ

Một dịch bệnh thường bắt đầu với một vài ca trong một quần thể lớn. Khi đó $i_0$ gần $0$, và @eq:sirm-final-relation có dạng giới hạn $\ln(\sigma/x) = R_0(\sigma - x)$. Phương trình này có nghiệm $x = \sigma$ với mọi $R_0$, ứng với trường hợp không ai bị nhiễm. Kết quả tiếp theo cho biết dịch bệnh đi theo nghiệm nào.

::: proposition prop:sirm-final-equation (Phương trình quy mô cuối cùng) {lean="none: giới hạn dùng các nghiệm của phương trình vi phân, các nghiệm này chưa có dạng Lean trong bộ sách này"}
Cho $R_0 > 0$. Với $n \ge 1$, cho $s_0^n > 0$ và $i_0^n > 0$ với $s_0^n + i_0^n \le 1$, $i_0^n \to 0$ và $s_0^n \to \sigma \in (0, 1]$. Gọi $s_\infty^n$ là giới hạn của nghiệm của @eq:sirm-sir xuất phát từ $(s_0^n, i_0^n)$.

1. Nếu $R_0 \sigma > 1$, thì $s_\infty^n \to x^*$, nghiệm duy nhất trong $(0, \sigma)$ của $\ln(\sigma/x) = R_0(\sigma - x)$, và $x^* < 1/R_0$.
2. Nếu $R_0 \sigma \le 1$, thì $s_\infty^n \to \sigma$.

Với $\sigma = 1$, quy mô cuối cùng $z_n = 1 - s_\infty^n$ dần tới nghiệm lớn nhất $z \in [0, 1)$ của **phương trình quy mô cuối cùng**
$$ 1 - z = e^{-R_0 z} . $$ {#eq:sirm-final-size}
Phương trình này có một nghiệm trong $(0, 1)$ khi và chỉ khi $R_0 > 1$, và khi đó có đúng một nghiệm.
:::

::: proof
Đặt $f(x) = \ln(\sigma/x) - R_0(\sigma - x)$ trên $(0, \sigma]$. Hàm này lồi ngặt, $f(\sigma) = 0$ và $f'(x) = R_0 - 1/x$. Theo @eq:sirm-final-relation, $\ln(s_0^n / s_\infty^n) \le R_0 (s_0^n + i_0^n) \le R_0$, nên $s_\infty^n \ge s_0^n e^{-R_0}$. Ngoài ra $s_\infty^n < s_0^n$ và $R_0 s_\infty^n < 1$ theo @thm:sirm-final-size. Vậy mọi điểm giới hạn $x$ của dãy nằm trong $[\sigma e^{-R_0}, \min(\sigma, 1/R_0)]$. Vì cả hai vế của @eq:sirm-final-relation liên tục theo $s_0$, $i_0$ và $x$ khi $x > 0$, mọi điểm giới hạn đều là một nghiệm của $f$.

1\. Ở đây $f'(x) < 0$ trên $(0, 1/R_0)$ và $f'(x) > 0$ trên $(1/R_0, \sigma]$. Vậy $f < f(\sigma) = 0$ trên $[1/R_0, \sigma)$. Vì $f(x) \to +\infty$ khi $x \to 0$ và $f$ giảm ngặt trên $(0, 1/R_0]$, nó có đúng một nghiệm $x^*$ trong $(0, 1/R_0)$, và không có nghiệm nào khác trong $(0, \sigma)$. Các điểm giới hạn nằm trong $(0, 1/R_0]$, nên chúng đều bằng $x^*$. Một dãy bị chặn chỉ có một điểm giới hạn thì hội tụ tới điểm đó.

2\. Ở đây $f'(x) < 0$ với $x < \sigma$, vì $1/x > 1/\sigma \ge R_0$. Vậy $f$ giảm ngặt trên $(0, \sigma]$, và nghiệm duy nhất của nó là $\sigma$. Vậy mọi điểm giới hạn đều bằng $\sigma$.

Với $\sigma = 1$, đặt $x = 1 - z$. Khi đó $f(x) = 0$ là @eq:sirm-final-size. Theo phần 1, với $R_0 > 1$ phương trình có đúng một nghiệm trong $(0, 1)$, và $z_n$ dần tới nghiệm đó. Theo phần 2, với $R_0 \le 1$ phương trình không có nghiệm nào trong $(0, 1)$, và $z_n \to 0$.
:::

Vậy khi $R_0 \sigma > 1$, dịch bệnh tránh nghiệm $x = \sigma$ vì một lý do đúng với từng $n$: cận $R_0 s_\infty^n < 1$ giữ $s_\infty^n$ cách xa $\sigma > 1/R_0$. Nếu $R_0 = 1$ và $\sigma = 1$, nghiệm $z = 0$ là nghiệm kép, và $z_n \to 0$. Nếu $R_0 = 1$ và $\sigma < 1$, phần 2 cũng áp dụng được, và $s_\infty^n \to \sigma$.

@eq:sirm-final-size chính là @eq:brp-final-size của P4. Ở đó, nó chỉ được phát biểu, không chứng minh, cho các đợt bùng phát của một mô hình ngẫu nhiên của một thị trấn. Ở đây, nó đến từ một phương trình vi phân. @sec:sirm-kermack-mckendrick chỉ ra rằng mọi phân phối của thời gian lây nhiễm đều cho phương trình này.

## Sự vượt ngưỡng

@fig:sirm-final cho thấy nghiệm $z$ của @eq:sirm-final-size theo $R_0$. Số người đang nhiễm ngừng tăng khi $s$ đạt tới $1/R_0$, tức là khi tỉ phần $1 - 1/R_0$ đã bị nhiễm. Hiệu $z - (1 - 1/R_0)$ là **sự vượt ngưỡng của dịch bệnh**. Đó là tỉ phần bị nhiễm sau đỉnh, trong giới hạn $i_0 \to 0$.

| $R_0$ | 1.2 | 1.5 | 2 | 2.5 | 3 | 4 |
| --- | --- | --- | --- | --- | --- | --- |
| $z$ | 0.3137 | 0.5828 | 0.7968 | 0.8926 | 0.9405 | 0.9802 |
| $1 - 1/R_0$ | 0.1667 | 0.3333 | 0.5 | 0.6 | 0.6667 | 0.75 |
| vượt ngưỡng | 0.1470 | 0.2495 | 0.2968 | 0.2926 | 0.2738 | 0.2302 |

::: figure fig:sirm-final {fig=c23-sirm-final width=0.7}
Quy mô cuối cùng $z$, nghiệm của $1 - z = e^{-R_0 z}$ trong $(0, 1)$, theo $R_0$. Đường cong nét đứt là $1 - 1/R_0$. Khoảng cách giữa hai đường cong là sự vượt ngưỡng. Nó lớn nhất gần $R_0 = 2.15$.
:::

Sự vượt ngưỡng cho ta biết một điều về các can thiệp. Giả sử một biện pháp làm giảm $\beta$ trong một số tuần rồi chấm dứt trong khi nhiều người vẫn còn dễ nhiễm. Sau khi nó chấm dứt, mô hình lại chạy với $R_0$ cũ, từ một điểm xuất phát mới. Nếu lúc đó $R_0 s > 1$, một làn sóng thứ hai sẽ theo sau. Một can thiệp làm giảm quy mô cuối cùng nhiều nhất khi nó làm cho $s$ kết thúc gần $1/R_0$ với ít người đang ốm. @exr:sirm-lockdown tính điều này cho thị trấn.

::: pitfall pit:sirm-zero-root (Nghiệm $z = 0$)
Phương trình @eq:sirm-final-size luôn có nghiệm $z = 0$. Tương tự, @eq:sirm-final-relation có một nghiệm thứ hai $x > s_0$. Nếu $R_0 > 1$ và $s_0 + i_0 = 1$, nghiệm này dần tới $1$ khi $i_0 \to 0$. Một chương trình giải các phương trình này bằng một phương pháp như phương pháp Newton từ một điểm xuất phát kém có thể trả về nghiệm sai. Phép lặp của `FinalSize` bắt đầu tại $x = 0$, ở dưới nghiệm cần tìm, và phép lặp $z \mapsto 1 - e^{-R_0 z}$ từ $z = 1$ cũng tránh được nghiệm $0$.
:::

::: check chk:sirm-final-size
1. Dùng @eq:sirm-peak để tìm đỉnh với $R_0 = 2.5$, $s_0 = 1$ và $i_0 \to 0$.
2. Vì sao phần 1 của chứng minh @thm:sirm-final-size cần $s + i \le 1$ trước khi dùng @thm:exu-blowup?
3. Cho $R_0 = 2$ và $\sigma = 0.4$, tức là $60\%$ số người có miễn dịch lúc ban đầu. Phần nào của @prop:sirm-final-equation áp dụng được, và giới hạn của $s_\infty^n$ là gì?
:::
