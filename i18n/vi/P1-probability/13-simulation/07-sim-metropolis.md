---
title: Xích Markov và thuật toán Metropolis
source: content/P1-probability/13-simulation/07-sim-metropolis.md
source_hash: "46b45401"
translator: agent
reviewed_by: ""
---

Các bộ lấy mẫu cho đến giờ đều tạo ra các mẫu độc lập. Với nhiều phân phối, việc này quá khó. Có thể kể phân phối vị trí của một nghìn nguyên tử trong một chất khí, và phân phối của các tham số của một mô hình khi biết dữ liệu. Mỗi phân phối như vậy có một mật độ mà một chương trình tính được, sai khác một hằng số. Không gian có số chiều cao, và không ai biết một hàm bao tốt cho phép loại bỏ. Năm 1953, Nicholas Metropolis, Arianna Rosenbluth, Marshall Rosenbluth, Augusta Teller và Edward Teller tìm ra một lối đi vòng qua khó khăn này trên một trong những máy tính đầu tiên [@metropolis1953]. Hãy từ bỏ tính độc lập. Hãy dựng một xích Markov có phân phối dừng là phân phối đích, và chạy nó. Định lý ergodic của Chương 12 lo phần còn lại.

## Mô phỏng một xích

@alg:markov-simulate mô phỏng một xích Markov với một ma trận chuyển cho trước: ở mỗi bước, nó lấy trạng thái tiếp theo từ hàng của trạng thái hiện tại, bằng phương pháp bảng của @sec:sim-discrete. Với một xích tối giản trên một tập hữu hạn có phân phối dừng $\pi$, định lý ergodic (@thm:markov-ergodic) nói rằng với mỗi hàm $f$,
$$ \frac1n \sum_{t=0}^{n-1} f(X_t) \to \sum_{i} \pi(i) f(i) \quad \text{với xác suất 1} . $$
Vậy đường đi của xích là một nguồn mẫu của $\pi$. Các mẫu phụ thuộc nhau, và những mẫu đầu tiên vẫn còn nhớ điểm xuất phát, nhưng các trung bình của chúng hội tụ đến các trung bình theo $\pi$. Nếu xích còn không tuần hoàn, thì phân phối của $X_n$ hội tụ đến $\pi$ (@thm:markov-convergence), và một trạng thái ở cuối đường đi gần với một mẫu của $\pi$.

Câu hỏi là làm sao dựng một xích có một phân phối dừng cho trước. Cân bằng chi tiết cho câu trả lời: một phân phối $\pi$ với $\pi(i) P(i, j) = \pi(j) P(j, i)$ với mọi $i, j$ là phân phối dừng của $P$ (@prop:detailed-balance-stationary).

## Xích Metropolis

Cho $S$ là một tập hữu hạn và $\pi$ là một phân phối trên $S$ với $\pi(i) > 0$ với mọi $i$. Cho $Q$ là một ma trận chuyển đối xứng trên $S$: $Q(i, j) = Q(j, i)$. Ta gọi $Q$ là đề xuất. Nó là một cách di chuyển đơn giản, chẳng hạn một bước đến một láng giềng ngẫu nhiên, và nó không biết gì về $\pi$.

::: algorithm alg:metropolis (Thuật toán Metropolis)
Đầu vào: một phân phối $\pi$ trên $S$, đã biết sai khác một thừa số hằng, một đề xuất đối xứng $Q$, một điểm xuất phát $x_0$ và một số bước $n$. Đầu ra: một đường đi $x_0, x_1, \dots, x_n$.

1. Với $t = 1, 2, \dots, n$:
2. | Đặt $i = x_{t-1}$. Lấy một đề xuất $j$ từ hàng $Q(i, \cdot)$.
3. | Lấy $V$ đều trên $[0, 1)$. Nếu $V \, \pi(i) < \pi(j)$, chấp nhận: $x_t = j$.
4. | Ngược lại thì loại bỏ: $x_t = i$.
5. Trả về $x_0, x_1, \dots, x_n$.
:::

Bước 3 chấp nhận với xác suất $\min\big(1, \pi(j) / \pi(i)\big)$. Một bước đi lên đến một trạng thái có xác suất cao hơn luôn được chấp nhận. Một bước đi xuống được chấp nhận với tỉ số của hai xác suất. Thuật toán chỉ dùng các tỉ số giữa các giá trị của $\pi$, nên một thừa số hằng của $\pi$ bị triệt tiêu. Đây là tính chất làm cho phương pháp hữu ích: hằng số của một phân phối trên một tập khổng lồ là một tổng trên cả tập, và không ai tính được nó.

::: theorem thm:metropolis-stationary (Xích Metropolis có phân phối dừng π)
Đường đi của @alg:metropolis là một xích Markov với ma trận chuyển
$$ P(i, j) = Q(i, j) \min\Big( 1, \frac{\pi(j)}{\pi(i)} \Big) \quad (j \ne i) , \qquad P(i, i) = 1 - \sum_{j \ne i} P(i, j) . $$
Phân phối $\pi$ thỏa mãn cân bằng chi tiết với $P$, nên nó là phân phối dừng. Nếu $Q$ tối giản, thì $P$ tối giản, và các trung bình dọc theo đường đi hội tụ đến các trung bình theo $\pi$. Nếu thêm nữa $P(i, i) > 0$ với một $i$ nào đó, thì phân phối của $x_n$ hội tụ đến $\pi$.
:::

::: proof
Mỗi bước chỉ dùng trạng thái hiện tại và các lần rút mới độc lập, nên đường đi là một xích Markov, như trong @alg:markov-simulate. Từ $i$, trạng thái tiếp theo là $j \ne i$ khi đề xuất là $j$ và bước 3 chấp nhận. Hai biến cố này có các xác suất $Q(i, j)$ và $\min(1, \pi(j) / \pi(i))$, và lần rút thứ hai độc lập với lần rút thứ nhất. Điều này cho $P(i, j)$ với $j \ne i$. Mọi trường hợp khác giữ xích ở $i$, và $P(i, i)$ là phần còn lại của hàng. Nó không âm, vì $P(i, j) \le Q(i, j)$ và hàng của $Q$ có tổng bằng 1.

Với cân bằng chi tiết, lấy $i \ne j$. Khi đó
$$ \pi(i) P(i, j) = Q(i, j) \min\big( \pi(i), \pi(j) \big) = Q(j, i) \min\big( \pi(j), \pi(i) \big) = \pi(j) P(j, i) , $$
nhờ tính đối xứng của $Q$ và của hàm min. Với $i = j$, hai vế bằng nhau. Vậy $\pi$ là phân phối dừng theo @prop:detailed-balance-stationary.

Nếu $Q(i, j) > 0$, thì $P(i, j) > 0$, vì $\pi(j) > 0$. Vậy mỗi đường đi có xác suất dương theo $Q$ cũng có xác suất dương theo $P$, và $P$ tối giản khi $Q$ tối giản. Định lý ergodic (@thm:markov-ergodic) cho sự hội tụ của các trung bình. Một trạng thái $i$ với $P(i, i) > 0$ có chu kỳ 1, nên xích tối giản là không tuần hoàn (@prop:markov-period-class), và @thm:markov-convergence cho sự hội tụ của phân phối.
:::

Điều kiện $P(i, i) > 0$ đúng ngay khi có một đề xuất nào đó có thể bị loại bỏ, nên nó chỉ sai khi $\pi$ đều trên mỗi tập mà $Q$ nối trong một bước. Khi đó một bước lười sẽ giúp: cho xích đứng yên với xác suất $\frac12$ ở mỗi bước, điều này giữ nguyên cân bằng chi tiết.

::: example ex:sim-metropolis-three (Một ví dụ mẫu: ba trạng thái)
Cho $S = \{1, 2, 3\}$ và $\pi \propto (1, 2, 4)$, nên $\pi = (\frac17, \frac27, \frac47)$. Đề xuất di chuyển đến một láng giềng trên đường $1 - 2 - 3$, với $Q(1, 2) = Q(2, 1) = Q(2, 3) = Q(3, 2) = \frac12$, và đứng yên với $Q(1, 1) = Q(3, 3) = \frac12$. Ma trận Metropolis là
$$ P = \begin{pmatrix} \frac12 & \frac12 & 0 \\ \frac14 & \frac14 & \frac12 \\ 0 & \frac14 & \frac34 \end{pmatrix} . $$
Chẳng hạn $P(2, 1) = \frac12 \min(1, \frac12) = \frac14$, và $P(2, 2) = 1 - \frac14 - \frac12 = \frac14$. Kiểm tra phân phối dừng trên cột đầu tiên: $\frac17 \cdot \frac12 + \frac27 \cdot \frac14 = \frac17$. Thuật toán không hề dùng hằng số $\frac17$.
:::

Định lý vẫn đúng với một đề xuất không đối xứng nếu bước 3 chấp nhận với xác suất $\min\big(1, \pi(j) Q(j, i) / (\pi(i) Q(i, j))\big)$. Đây là thuật toán Metropolis-Hastings của Keith Hastings (1970) [@hastings1970], và @exr:sim-hastings chứng minh điều đó.

## Một xích trên đường thẳng thực

Cùng thuật toán đó chạy được trên đường thẳng thực, với một mật độ $f$ thay cho $\pi$. Từ trạng thái $x$, đề xuất $y = x + w (2V' - 1)$, một điểm đều trong $[x - w, x + w]$. Đề xuất này đối xứng: mật độ của $y$ khi biết $x$ là $\frac1{2w}$ trên $|y - x| \le w$, bằng mật độ của $x$ khi biết $y$. Chấp nhận $y$ với xác suất $\min(1, f(y) / f(x))$. Chứng minh của @thm:metropolis-stationary với tích phân thay cho tổng cho thấy $f$ là mật độ dừng: nếu $X_0$ có mật độ $f$, thì $X_1$ cũng vậy. Ta dùng điều này mà không chứng minh. Sự hội tụ của các xích trên đường thẳng cần nhiều lý thuyết hơn, và Sean Meyn cùng Richard Tweedie trình bày nó [@meyn2009].

```go file=examples/P1/sampling/sampling.go region=metropolis
xs := make([]float64, n)
x, fx, acc := x0, f(x0), 0
for k := range xs {
    y := x + w*(2*rng.Float64()-1) // a symmetric proposal
    fy := f(y)
    if rng.Float64()*fx < fy { // accept with the probability min(1, f(y)/f(x))
        x, fx = y, fy
        acc++
    }
    xs[k] = x
}
return xs, float64(acc) / float64(n)
```

Phép kiểm tra là `rng.Float64()*fx < fy`, phép kiểm tra của bước 3 mà không có phép chia. Hàm $f$ có thể thiếu hằng số của nó.

::: example ex:sim-two-humps (Một ví dụ mẫu: một mật độ có hai bướu)
Cho $f(x) \propto e^{-(x - 2)^2/2} + e^{-(x + 2)^2/2}$, hỗn hợp của $\mathcal N(-2, 1)$ và $\mathcal N(2, 1)$ với các trọng số bằng nhau. Trung bình của nó là 0 và $\mathbb{E}[X^2] = 1 + 4 = 5$. Phép thử của gói chạy $2 \cdot 10^5$ bước từ $x_0 = 0$ với ba cỡ bước $w$, và bỏ đi 1000 trạng thái đầu tiên.

| $w$ | tỉ lệ chấp nhận | trung bình | $\mathbb{E}[X^2]$ | tỉ lệ $> 0$ |
|---:|---:|---:|---:|---:|
| $0.5$ | $0.915$ | $0.145$ | $5.047$ | $0.533$ |
| $2.5$ | $0.649$ | $0.010$ | $5.009$ | $0.502$ |
| $20$ | $0.155$ | $-0.004$ | $4.993$ | $0.499$ |

Với $w = 0.5$, hầu hết các đề xuất được chấp nhận, nhưng xích di chuyển chậm. Nó ở lại một bướu trong hàng trăm bước, và lần chạy dài dành 53 phần trăm thời gian ở bên phải. Trung bình $0.145$ cách xa 0 so với $2 \cdot 10^5$ mẫu. Với $w = 20$, phần lớn các đề xuất rơi xa ngoài đuôi và bị loại bỏ, và xích đứng yên 85 phần trăm thời gian. Bước ở giữa $w = 2.5$ di chuyển giữa các bướu thường xuyên, và trung bình $0.010$ của nó gần 0.
:::

@fig:metropolis-trace cho thấy hai đường đi và tổ chức đồ của một lần chạy dài.

::: figure fig:metropolis-trace {fig=p1-metropolis-trace width=1}
Xích Metropolis cho mật độ có hai bướu tại $-2$ và $2$, với các đề xuất đều trên $[x - w, x + w]$. (a) 2000 trạng thái đầu tiên với $w = 0.5$: xích ở gần một bướu trong những quãng dài. (b) 2000 trạng thái đầu tiên với $w = 2.5$: nó di chuyển giữa các bướu thường xuyên. (c) Tổ chức đồ của $10^5$ trạng thái với $w = 2.5$, sau 1000 bước của giai đoạn khởi động, so với mật độ.
:::

## Khoảng sai số cho một xích

Các trạng thái của một xích phụ thuộc nhau, nên sai số chuẩn $s_n / \sqrt n$ của @def:monte-carlo-estimator sai đối với trung bình của chúng. Chương 12 đã phát biểu một định lý giới hạn trung tâm cho các xích, trong đó phương sai chứa các tương quan giữa $f(X_t)$ và $f(X_{t+s})$ với mọi độ trễ $s$. Với một xích di chuyển chậm, các tương quan này dương và lớn, và sai số thực lớn gấp nhiều lần $s_n / \sqrt n$.

Một cách khắc phục đơn giản là phương pháp trung bình theo lô. Cắt đường đi độ dài $n$ thành $b$ lô có độ dài $n / b$, chẳng hạn $b = 20$. Nếu các lô dài hơn nhiều so với thời gian xích cần để quên trạng thái của nó, thì các trung bình của chúng gần như độc lập. Khi đó sai số chuẩn của $b$ trung bình lô, tức là độ lệch chuẩn mẫu của chúng chia cho $\sqrt b$, là một khoảng sai số trung thực. Hàm `BatchMeans` của gói tính nó.

```go file=examples/P1/sampling/sampling.go region=batch-means
l := len(x) / b // the length of a batch
m := make([]float64, b)
for k := range m {
    for _, v := range x[k*l : (k+1)*l] {
        m[k] += v
    }
    m[k] /= float64(l)
}
e := estimate(m)
e.N = b * l
return e
```

Với các lần chạy của @ex:sim-two-humps, sai số chuẩn ngây thơ $s_n / \sqrt n$ là $0.0050$ cho cả hai cỡ bước. Với 20 lô, khoảng sai số là $0.0250$ với $w = 2.5$, lớn gấp năm lần, và $0.0957$ với $w = 0.5$, lớn gấp mười chín lần. Vậy trung bình $0.145$ của xích chậm nằm trong phạm vi hai sai số chuẩn trung thực của nó tính từ trung bình thực 0, còn khoảng sai số ngây thơ sẽ coi nó là một thất bại rõ ràng. Các trung bình lô của xích chậm dao động giữa hai bướu, và khoảng sai số rộng, đúng như nó phải thế.

Từ ví dụ còn suy ra hai quy tắc thực hành nữa. Thứ nhất, điểm xuất phát quan trọng lúc đầu: một xích xuất phát ở đuôi dành những bước đầu tiên trên đường đến phần chính, và các trạng thái này bị bỏ đi như giai đoạn khởi động. Thứ hai, cỡ bước quan trọng. Với một đề xuất dạng bước ngẫu nhiên trong số chiều cao, một quy tắc kinh nghiệm từ lý thuyết của Gareth Roberts và các cộng sự đặt tỉ lệ chấp nhận tốt nhất gần $0.23$, và trong một chiều thì gần $0.44$.

::: pitfall pit:sim-mcmc-no-mixing (Một xích chưa trộn đều)
Một xích có thể trông ổn định mà vẫn sai. Dời các bướu của @ex:sim-two-humps đến $-4$ và $4$, lấy $w = 0.5$ và xuất phát tại $x_0 = 4$. Trong 100 lần chạy, mỗi lần $10^4$ bước, 88 lần chạy không bao giờ vào nửa trái của đường thẳng, và các tổ chức đồ của chúng trông như một phân phối chuẩn tốt quanh 4. Không có gì trong một đường đi như vậy cho thấy bướu còn lại. Với $w = 2.5$, 99 trong 100 lần chạy đã vượt qua. Hãy chạy nhiều xích từ các điểm xuất phát khác nhau, so sánh các trung bình của chúng, và ưu tiên các đề xuất có thể vượt qua các khoảng trống giữa các vùng có mật độ cao.
:::

::: check chk:sim-metropolis
1. Trong @alg:metropolis với $\pi(i) = 0.1$ và $\pi(j) = 0.04$, xác suất để một bước đề xuất từ $i$ đến $j$ được chấp nhận là bao nhiêu? Còn một bước từ $j$ đến $i$ thì sao?
2. Vì sao thuật toán Metropolis không cần hằng số của $\pi$?
3. Một xích chấp nhận 99 phần trăm các đề xuất của nó. Điều này có tốt không?
:::
