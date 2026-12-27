---
title: "Các định lý của Ray và Knight"
source: content/P6-stochastic-calculus/09-local-time/08-ltim-ray-knight.md
source_hash: "646d2da6"
translator: agent
reviewed_by: ""
---

Các thời gian địa phương $L^a_t$ tại mọi mức $a$ lập thành một hàm ngẫu nhiên của $a$, tức là biên dạng trong @fig:ltim-density. Tại một thời điểm cố định $t$, phân phối của nó phức tạp. Tại một thời điểm ngẫu nhiên thích hợp, nó là một quá trình khuếch tán theo biến $a$. Cho $B$ là một chuyển động Brown xuất phát từ $0$ và
$$ T_1 = \inf\{t \ge 0 : B_t = 1\} . $$
Thời điểm này hữu hạn hầu chắc chắn, vì $\mathbb{P}(T_1 > t) = \mathbb{P}(S_t < 1) = \mathbb{P}(\lvert B_t \rvert < 1) \to 0$ theo @thm:ltim-levy. Trước $T_1$, quỹ đạo ở dưới $1$, nên $L^a_{T_1} = 0$ khi $a > 1$, và cũng vậy khi $a = 1$ nhờ tính liên tục theo $a$ (@thm:ltim-trotter).

::: theorem thm:ltim-ray-knight (Ray và Knight)
Cho $B$ là một chuyển động Brown xuất phát từ $0$, $T_1$ là thời điểm nó chạm mức $1$ lần đầu, và $Z_a = L^{1 - a}_{T_1}$ với $0 \le a \le 1$.

1. Quá trình $(Z_a)_{0 \le a \le 1}$ có cùng phân phối với $(\lvert W_a \rvert^2)_{0 \le a \le 1}$, trong đó $W$ là một chuyển động Brown trong $\mathbb{R}^2$ xuất phát từ $0$: đó là một quá trình Bessel bình phương có số chiều $2$ xuất phát từ $0$.
2. Với $0 \le a < 1$, $L^a_{T_1}$ có phân phối mũ với trung bình $2(1 - a)$.
:::

Phần 1 là **định lý Ray-Knight**. Phần 2 suy ra từ phần 1: $\lvert W_a \rvert^2 / a$ là tổng các bình phương của hai biến chuẩn tắc độc lập, có phân phối mũ với trung bình $2$. Theo @def:itof-bessel và nhận xét sau đó, $Z$ là nghiệm của @eq:itof-squared-bessel khi $d = 2$, tức là $dZ_a = 2 \sqrt{Z_a} \, d\beta_a + 2 \, da$ với một chuyển động Brown $\beta$ theo biến $a$. Dưới mức $0$, biên dạng tiếp tục như nghiệm của cùng phương trình khi $d = 0$, xuất phát từ $L^0_{T_1}$, cho đến khi nó chạm $0$ tại mức bằng giá trị nhỏ nhất của $B$ trên $[0, T_1]$. Ta phát biểu định lý mà không chứng minh. Chứng minh của nó cần lý thuyết các chuyến đi, hoặc việc nghiên cứu biên dạng như một quá trình theo $a$ với bộ lọc riêng; [@revuzyor1999, Chapter XI] chứng minh cả hai phần.

Trung bình trong phần 2 có một chứng minh ngắn. Cố định $a < 1$. Công thức @eq:ltim-plus tại thời điểm $t \wedge T_1$ cho
$$ (B_{t \wedge T_1} - a)^+ = (-a)^+ + \int_0^t \mathbf{1}\{s \le T_1\} \mathbf{1}\{B_s > a\} \, dB_s + \tfrac12 L^a_{t \wedge T_1} . $$
Hàm dưới dấu tích phân bị chặn, nên tích phân có trung bình $0$ (@cor:itoi-isometry), và $\mathbb{E} L^a_{t \wedge T_1} = 2 \, \mathbb{E} (B_{t \wedge T_1} - a)^+ - 2 (-a)^+$. Cho $t \to \infty$. Vế trái tăng tới $\mathbb{E} L^a_{T_1}$ theo hội tụ đơn điệu. Ở vế phải, $0 \le (B_{t \wedge T_1} - a)^+ \le 1 - a$ và $B_{t \wedge T_1} \to 1$, nên theo hội tụ bị trội
$$ \mathbb{E} L^a_{T_1} = 2 (1 - a) - 2 (-a)^+ . $$ {#eq:ltim-ray-knight-mean}
Với $0 \le a < 1$, giá trị này là $2(1 - a)$, đúng như phần 2 khẳng định.

Ở đây việc mô phỏng cần cẩn thận. Thời điểm $T_1$ có trung bình vô hạn (@prop:ctm-first-passage): $\mathbb{P}(T_1 > t) = \mathbb{P}(\lvert B_t \rvert < 1)$ có cấp $t^{-1/2}$. Vì vậy các quỹ đạo Brown trên một lưới cố định đôi khi cần một số bước rất lớn để đạt tới $1$. Knight đã làm việc với các bước ngẫu nhiên, và ta cũng vậy. Lấy bước ngẫu nhiên có các bước $+1$ và $-1$, xuất phát từ $0$ và dừng khi đạt tới $n$. Thay mỗi bước đi xuống từ $0$ bằng một bước đứng yên tại $0$. Một bước đi xuống từ $0$ bắt đầu một chuyến đi ở dưới $0$, không thăm vị trí nào ở trên $0$ và quay về $0$, nên sự thay đổi này giữ nguyên số lần thăm mỗi vị trí $j \ge 0$. Với bước $1/n$ theo không gian và $1/n^2$ theo thời gian, thời gian ở tại $j$ chia cho độ rộng $1/n$ ước lượng thời gian địa phương tại $a = j/n$, như trong @eq:ltim-band-average. Ước lượng này là $v_j = V_j / n$, trong đó $V_j$ là số lần thăm $j$.

::: algorithm alg:ltim-rayknight (Biên dạng tại thời điểm chạm)
Hàm `RayKnight` cộng $\delta = 1/n$ vào `v[j]` mỗi lần thăm vị trí $j$ và dừng tại $n$.

```go file=examples/P6/localtime/localtime.go region=rayknight
for j < n {
    v[j] += delta
    if s.Uniform() >= 0.5 {
        j++
    } else if j > 0 {
        j--
    }
}
```
:::

Với bước ngẫu nhiên này, ta biết chính xác phân phối của $V_j$. Từ $j$, nó quay lại $j$ trước khi đến $n$, trừ khi bước tiếp theo đi lên và sau đó nó đạt tới $n$ trước $j$. Trường hợp ngoại lệ này có xác suất $\frac12 \cdot \frac{1}{n - j}$: bước ngẫu nhiên là một martingale, nên từ $j + 1$ nó đạt tới $n$ trước $j$ với xác suất $1/(n - j)$. Vậy $V_j$ có phân phối hình học, $\mathbb{E} V_j = 2(n - j)$, và $\mathbb{E} v_j = 2(1 - j/n)$. Một biến có phân phối hình học với xác suất thành công nhỏ, chia cho trung bình của nó, có phân phối gần với phân phối mũ, và đó là dạng rời rạc của phần 2. Bước ngẫu nhiên đi trung bình $\sum_j \mathbb{E} V_j = n(n + 1)$ bước. Với hạt giống $96$ và $n = 50$, $20000$ bước ngẫu nhiên cho các trung bình của $v_j$ trong bảng dưới đây. Phương sai mẫu của $v_0$ là $3.7987$. Phân phối hình học cho $4 (1 - \frac{1}{2n}) = 3.96$, và phân phối giới hạn cho $4$; sai số chuẩn của phương sai mẫu là khoảng $0.08$, nên phương sai mẫu thấp hơn $3.96$ hai sai số chuẩn, trong phạm vi ba sai số chuẩn thường dùng.

| $a = j/n$ | $0$ | $0.2$ | $0.5$ | $0.8$ |
|---|---|---|---|---|
| trung bình của $v_j$ | $1.9750$ | $1.5751$ | $0.9945$ | $0.3962$ |
| sai số chuẩn | $0.0138$ | $0.0110$ | $0.0070$ | $0.0027$ |
| $2(1 - a)$ | $2$ | $1.6$ | $1$ | $0.4$ |

Cả bốn trung bình đều cách @eq:ltim-ray-knight-mean không quá ba sai số chuẩn. @fig:ltim-ray-knight cho thấy một biên dạng và phân phối của $v_0$.

::: figure fig:ltim-ray-knight {fig=p6-ltim-ray-knight width=0.95 panels=2}
(a) Một biên dạng $a \mapsto v_j$, $a = j/n$, của @alg:ltim-rayknight với $n = 100$ (nét liền), các trung bình của $v_j$ trên $20000$ bước ngẫu nhiên với $n = 50$ cứ năm mức lấy một mức (các chấm), và trung bình $2(1 - a)$ của @eq:ltim-ray-knight-mean (nét đứt). (b) Biểu đồ tần suất của $v_0$ trên cùng $20000$ bước ngẫu nhiên đó, với các khoảng có độ rộng $0.5$, và mật độ mũ $\frac12 e^{-x/2}$ của phần 2 (nét đứt).
:::

::: check chk:ltim-ray-knight
1. Phân phối của $L^{1/2}_{T_1}$ là gì, và $\mathbb{P}(L^{1/2}_{T_1} > 1)$ bằng bao nhiêu?
2. Theo @eq:ltim-ray-knight-mean, $\mathbb{E} L^a_{T_1} = 2$ với mọi $a \le 0$. Vì sao điều này khớp với phương trình khi $d = 0$ ở dưới mức $0$?
:::
