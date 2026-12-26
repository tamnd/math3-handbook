---
title: "Hạ gradient ngẫu nhiên"
source: content/C4-optimization/11-stochastic-gradient/02-sgd-method.md
source_hash: "6b095293"
translator: agent
reviewed_by: ""
---

Phương pháp hạ gradient bước theo hướng $-\nabla f(x_k)$. Phương pháp ngẫu nhiên bước theo gradient của một số hạng ngẫu nhiên, tốn ít hơn $n$ lần và đúng theo trung bình.

## Phương pháp

::: definition def:sgd-method (Hạ gradient ngẫu nhiên)
Cho $f$ là một tổng hữu hạn @eq:sgd-finite-sum. **Hạ gradient ngẫu nhiên**, hay SGD, bắt đầu tại $x_0$ với các bước $\alpha_0, \alpha_1, \dots > 0$ được cố định trước. Ở mỗi bước $k = 0, 1, 2, \dots$ nó rút một chỉ số $i_k$ ngẫu nhiên đều từ $\{1, \dots, n\}$, độc lập với các chỉ số trước đó, và đặt
$$ x_{k+1} = x_k - \alpha_k \nabla f_{i_k}(x_k) . $$ {#eq:sgd-step}
:::

::: lean def:sgd-method
:::

::: algorithm alg:sgd-basic (Hạ gradient ngẫu nhiên) {lean="none: thủ tục rút các chỉ số ngẫu nhiên, nên kết quả của nó là ngẫu nhiên và không có giá trị chính xác để chứng minh"}
Đầu vào: các số hạng $f_1, \dots, f_n$ cùng một quy tắc tính $\nabla f_i$, một điểm xuất phát $x_0$, các bước $\alpha_k$, một số bước $K$, và một nguồn chỉ số ngẫu nhiên.
1. đặt $x = x_0$
2. với $k = 0, 1, \dots, K - 1$:
3. | rút $i$ ngẫu nhiên đều từ $\{1, \dots, n\}$
4. | đặt $x = x - \alpha_k \nabla f_i(x)$
5. trả về $x$
:::

Hàm `SGD` trong `examples/C4/stochastic/` có thân vòng lặp

```go file=examples/C4/stochastic/stochastic.go region=sgd
i := r.Intn(p.N()) // one term, chosen uniformly and independently of the past
p.GradI(i, x, g)   // the stochastic gradient g = ∇f_i(x_k)
a := step(k)
for j := range x {
    x[j] -= a * g[j]
}
```

Điểm lặp $x_k$ là một vectơ ngẫu nhiên: nó phụ thuộc vào các chỉ số $i_0, \dots, i_{k-1}$ và không phụ thuộc vào gì khác. Ta nghiên cứu sai số kỳ vọng $\mathbb{E} \lVert x_k - x^* \rVert^2$ và khoảng cách giá trị kỳ vọng $\mathbb{E} f(x_k) - f^*$, tức là các trung bình trên mọi lần chạy.

Các trung bình này cũng là những tổng hữu hạn. $k + 1$ chỉ số đầu tiên tạo thành một dãy $(i_0, \dots, i_k)$ với $n^{k+1}$ giá trị có thể, tất cả đều có xác suất $n^{-k-1}$, và $\mathbb{E}$ là trung bình trên các dãy này. Để tính trung bình của một biểu thức theo $x_k$ và $i_k$, ta có thể lấy tổng theo chỉ số cuối $i_k$ trước. Với mỗi bộ $i_0, \dots, i_{k-1}$ cố định, điểm $x_k$ cố định, và trung bình theo $i_k$ của $\nabla f_{i_k}(x_k)$ là $\nabla f(x_k)$ theo @prop:sgd-unbiased. Sau đó trung bình theo các chỉ số còn lại cho
$$ \mathbb{E}\, \nabla f_{i_k}(x_k) = \mathbb{E}\, \nabla f(x_k) , \qquad \mathbb{E} \langle \nabla f_{i_k}(x_k), v_k \rangle = \mathbb{E} \langle \nabla f(x_k), v_k \rangle $$ {#eq:sgd-last-index}
với mọi vectơ $v_k$ chỉ phụ thuộc vào $i_0, \dots, i_{k-1}$. Trong ngôn ngữ của P1, đây là một kỳ vọng có điều kiện, và mục Liên hệ ở cuối chương làm rõ mối liên hệ này.

## Ví dụ trung bình

Trên ví dụ trung bình của @sec:sgd-finite-sums, mọi thứ đều tính được. Một bước của SGD đưa $x_k$ về phía số $a_{i_k}$:
$$ x_{k+1} = (1 - \alpha_k) x_k + \alpha_k a_{i_k} . $$

::: proposition prop:sgd-mean-example (SGD trên trung bình của n số) {lean="none: khẳng định nói về các kỳ vọng trên các dãy chỉ số ngẫu nhiên, điều cần xác suất dài để thiết lập trong Lean"}
Chạy SGD trên ví dụ trung bình từ $x_0$, và đặt $e_0 = (x_0 - \bar a)^2$.

1. Với các bước $\alpha_k = 1/(k + 1)$, điểm lặp $x_k$ với $k \ge 1$ là trung bình $\frac1k (a_{i_0} + \dots + a_{i_{k-1}})$ của các số đã rút đến lúc đó, và $\mathbb{E} (x_k - \bar a)^2 = \sigma^2/k$.
2. Với một bước hằng $0 < \alpha < 2$, với mỗi $k \ge 0$
$$ \mathbb{E} (x_k - \bar a)^2 = (1 - \alpha)^{2k} e_0 + F \big( 1 - (1 - \alpha)^{2k} \big) , \qquad F = \frac{\alpha \sigma^2}{2 - \alpha} . $$ {#eq:sgd-mean-floor}
:::

::: proof
Với phần 1, bước đầu tiên có $\alpha_0 = 1$ và cho $x_1 = a_{i_0}$, bất kể $x_0$ là gì. Nếu $x_k$ là trung bình của $k$ số, thì $x_{k+1} = \frac{k}{k+1} x_k + \frac{1}{k+1} a_{i_k}$ là trung bình của $k + 1$ số. Các số $a_{i_0}, a_{i_1}, \dots$ độc lập, mỗi số có trung bình $\bar a$ và phương sai $\sigma^2$. Phương sai của một tổng các biến ngẫu nhiên độc lập là tổng các phương sai của chúng (@thm:rvr-independent), và thừa số $1/k$ chia nó cho $k^2$ (@prop:rvr-var-linear). Vậy trung bình của $k$ số trong chúng có phương sai $k \sigma^2/k^2 = \sigma^2/k$.

Với phần 2, đặt $d_k = x_k - \bar a$ và $z_k = a_{i_k} - \bar a$. Khi đó $d_{k+1} = (1 - \alpha) d_k + \alpha z_k$, và
$$ d_{k+1}^2 = (1 - \alpha)^2 d_k^2 + 2 \alpha (1 - \alpha) d_k z_k + \alpha^2 z_k^2 . $$
Lấy tổng theo chỉ số cuối $i_k$ trước. Số $z_k$ có trung bình $0$ và trung bình bình phương $\sigma^2$, còn $d_k$ không phụ thuộc vào $i_k$. Vậy $\mathbb{E}\, d_k z_k = 0$ và $\mathbb{E}\, d_{k+1}^2 = (1 - \alpha)^2 \mathbb{E}\, d_k^2 + \alpha^2 \sigma^2$. Số $F$ là điểm bất động của hệ thức truy hồi này, vì $(1 - (1 - \alpha)^2) F = \alpha (2 - \alpha) F = \alpha^2 \sigma^2$. Vậy $\mathbb{E}\, d_{k+1}^2 - F = (1 - \alpha)^2 (\mathbb{E}\, d_k^2 - F)$, và quy nạp cho @eq:sgd-mean-floor.
:::

@fig:sgd-mean cho thấy hai lần chạy trên $1000$ số được rút từ phân phối đều trên $[-1, 1]$. Với $\alpha_k = 1/(k + 1)$, bước đầu tiên nhảy tới số đầu tiên được rút, và sau đó lần chạy đi theo trung bình tích lũy. Với $\alpha = 0.1$, lần chạy quên $x_0$ sau khoảng $30$ bước rồi dao động ngẫu nhiên quanh $\bar a$, với độ lệch chuẩn gần $\sqrt{F} = 0.132$.

::: figure fig:sgd-mean {fig=c4-sgd-mean width=1}
SGD trên trung bình của $1000$ số với $\bar a = -0.0362$ và $\sigma^2 = 0.329$, từ $x_0 = 3$, với cùng các chỉ số ngẫu nhiên cho cả hai lần chạy. Với các bước $\alpha_k = 1/(k + 1)$, $x_k$ là trung bình của $k$ số đầu tiên được rút, và $x_{100} = -0.0211$. Với bước hằng $\alpha = 0.1$, lần chạy dao động quanh $\bar a$ và không dừng lại ở một điểm. Các đường nét đứt đánh dấu $\bar a \pm \sqrt{F}$ với mức nhiễu nền $F = 0.0173$ của @eq:sgd-mean-floor.
:::

## Hai giai đoạn

Công thức @eq:sgd-mean-floor có hai phần. Phần $(1 - \alpha)^{2k} e_0$ là điều mà phương pháp hạ gradient với bước $\alpha$ sẽ làm: $f$ có $L = \mu = 1$, và mỗi bước chính xác nhân $x - \bar a$ với $1 - \alpha$. Phần $F$ là cái giá của nhiễu. Nó là một mức nền: sai số tiến tới $F$, không tới $0$. Vậy một lần chạy với bước hằng có hai giai đoạn. Trong giai đoạn đầu, sai số giảm với tốc độ tuyến tính của phương pháp hạ gradient. Trong giai đoạn thứ hai, nó ở gần $F$.

Bước quyết định cả hai giai đoạn. Mức nền $F = \alpha \sigma^2/(2 - \alpha)$ xấp xỉ $\alpha \sigma^2/2$, tỉ lệ với $\alpha$. Giai đoạn đầu kết thúc khi $(1 - \alpha)^{2k} e_0 = F$, sau khoảng $\log(e_0/F)/(2\alpha)$ bước. @fig:sgd-two-phases cho thấy điều này với ba bước. Một bước nhỏ hơn mười lần cho mức nền thấp hơn mười lần, và cần hơn mười lần thời gian để đạt tới mức đó, vì $\log(e_0/F)$ cũng tăng (@exr:sgd-floor).

::: figure fig:sgd-two-phases {fig=c4-sgd-two-phases width=1}
Sai số bình phương trung bình $\mathbb{E}(x_k - \bar a)^2$ của SGD trên ví dụ trung bình của @fig:sgd-mean, từ $e_0 = 9.22$, theo $k$ trên thang lôgarit. Các đường liền là công thức @eq:sgd-mean-floor cho các bước hằng $\alpha = 0.1$, $0.01$ và $0.001$, và các chấm là trung bình trên $1000$ lần chạy. Mỗi đường giảm như phương pháp hạ gradient rồi dừng ở mức nền $F$ của nó (đường chấm chấm). Đường nét đứt là $\sigma^2/k$, sai số của các bước $1/(k + 1)$, đường này đạt tới mỗi mức nền sớm hơn bước hằng tương ứng một chút.
:::

Các bước $1/(k + 1)$ làm tốt hơn mọi bước hằng. Sai số $\sigma^2/k$ của chúng tiến tới $0$, và ở bước $k$ nó xấp xỉ gấp đôi mức nền $\alpha \sigma^2/2$ của bước hằng $\alpha = 1/k$. Một bước giảm theo $k$ đi qua các mức nền của mọi bước hằng.

Các bước có thể giảm nhanh đến mức nào? Robbins và Monro đã trả lời câu hỏi này năm 1951 cho nghiệm của một hàm được quan sát có nhiễu [@robbins1951].

::: definition def:sgd-robbins-monro (Điều kiện Robbins-Monro)
Các bước $\alpha_k > 0$ thỏa mãn **điều kiện Robbins-Monro** nếu
$$ \sum_{k=0}^\infty \alpha_k = \infty \quad \text{and} \quad \sum_{k=0}^\infty \alpha_k^2 < \infty . $$ {#eq:sgd-robbins-monro}
:::

::: lean def:sgd-robbins-monro
:::

Điều kiện thứ nhất cho phép các điểm lặp đi một quãng đường bất kỳ, để điểm xuất phát bị quên: trên ví dụ trung bình, $\prod_k (1 - \alpha_k)^2 \to 0$. Điều kiện thứ hai giữ cho tổng nhiễu hữu hạn: nhiễu cộng thêm $\alpha_k^2 \sigma^2$ vào sai số ở bước $k$. Robbins và Monro đã chứng minh rằng phương pháp của họ hội tụ theo trung bình bình phương dưới @eq:sgd-robbins-monro cùng với các cận đối với hàm. Trên ví dụ trung bình, điều này suy ra từ hệ thức truy hồi trong chứng minh của @prop:sgd-mean-example, và @exr:sgd-robbins-monro-paper yêu cầu chứng minh nó.

::: check chk:sgd-method
Lấy ví dụ trung bình với các số $0, 1, 5$, điểm xuất phát $x_0 = 10$ và các chỉ số $3, 1, 3$, tức là rút các số $5, 0, 5$. Tính $x_1, x_2, x_3$ với các bước $\alpha_k = 1/(k + 1)$ và với bước hằng $\alpha = \frac12$. Lần chạy nào kết thúc gần $\bar a = 2$ hơn? Tính mức nền $F$ cho $\alpha = \frac12$.
:::
