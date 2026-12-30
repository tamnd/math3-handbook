---
title: "Đếm gần đúng"
source: content/D15-randomized-algorithms/06-streaming-sketches/07-skch-morris.md
source_hash: "8b70faa6"
translator: agent
reviewed_by: ""
---

Câu hỏi đơn giản nhất về một luồng là độ dài $N$ của nó. Một bộ đếm chính xác tới $N$ cần $\lceil \log_2(N+1) \rceil$ bit (@exr:skch-exact-count). Năm 1978, Robert Morris mô tả một bộ đếm gần đúng với $O(\log\log N)$ bit [@morris1978]. Chương này dùng dạng cơ số $2$ của nó: thanh ghi tăng thêm $1$ với một xác suất giảm một nửa mỗi khi thanh ghi tăng. Trong mục này, $n$ là số phần tử đã đếm cho tới lúc này, và $X_n$ là trạng thái sau $n$ phần tử.

::: algorithm alg:skch-morris (Bộ đếm Morris)
Trạng thái là một số nguyên $X \ge 0$.

1. Bắt đầu với $X = 0$.
2. Với mỗi phần tử: với xác suất $2^{-X}$, cộng $1$ vào $X$; nếu không, giữ nguyên $X$.
3. Khi kết thúc, báo $2^X - 1$.
:::

Đây là một **bộ đếm Morris**. Đồng xu của bước 2 hỏi xem $X$ bit cân đối có đều là $0$ hay không; trong mã dưới đây, một số ngẫu nhiên nhỏ hơn $2^x$ giữ vai trò này.

```go file=examples/D15/sketch/sketch.go region=morris
// MorrisStep adds 1 to the counter x with probability 2^-x (for x < 63).
func MorrisStep(x int, r *rand.Rand) int {
    if x < 63 && r.Uint64N(uint64(1)<<x) == 0 {
        return x + 1
    }
    return x
}
```

Phần tử đầu tiên luôn nâng $X$ từ $0$ lên $1$. Phần tử thứ hai nâng nó lên $2$ với xác suất $1/2$. Sau $n$ phần tử, $X_n$ có một phân phối trên $\{1, \dots, n\}$ với $n \ge 1$, và mã của chương tính phân phối này một cách chính xác bằng các số hữu tỷ. Với $n = 8$, nó là
$$
\begin{aligned}
    &\mathbb{P}(X_8 = 1) = \tfrac{1}{128}, \quad
    \mathbb{P}(X_8 = 2) = \tfrac{2059}{8192}, \quad
    \mathbb{P}(X_8 = 3) = \tfrac{137277}{262144}, \\
    &\mathbb{P}(X_8 = 4) = \tfrac{832211}{4194304}, \quad
    \mathbb{P}(X_8 = 5) = \tfrac{614269}{33554432},
    \end{aligned}
$$
và $\mathbb{P}(X_8 \ge 6) = 15211/2^{25}$, nhỏ hơn $0.00046$. Giá trị báo $2^{X_8} - 1$ có trung bình đúng bằng $8$. @fig:skch-morris cho thấy phân phối này.

::: figure fig:skch-morris {fig=d15-skch-morris width=0.85}
Bên trái: phân phối chính xác của bộ đếm Morris $X_8$ sau $8$ phần tử; các giá trị $6$, $7$ và $8$ có xác suất quá nhỏ để nhìn thấy. Bên phải: trung bình của giá trị báo $2^{X_n} - 1$, đúng bằng $n$, cùng dải một độ lệch chuẩn $\sqrt{n(n-1)/2}$, với $n = 1, \dots, 30$.
:::

::: proposition prop:skch-morris (Trung bình và phương sai của bộ đếm Morris) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet; an exercise checks one step"}
Cho $X_n$ là trạng thái của @alg:skch-morris sau $n$ phần tử. Khi đó
$$
\mathbb{E}\bigl[2^{X_n} - 1\bigr] = n, \qquad
    \mathrm{Var}\bigl(2^{X_n} - 1\bigr) = \frac{n(n-1)}{2} .
$$
Với mọi $\lambda > 0$, $\mathbb{P}\bigl(X_n \ge \log_2(n+1) + \lambda\bigr) \le 2^{-\lambda}$.
:::

::: proof
Cho $\psi$ là một hàm trên các số nguyên. Khi biết $X_n = x$, trạng thái tiếp theo là $x + 1$ với xác suất $2^{-x}$ và là $x$ nếu không. Theo @thm:total-probability, phân phối của $X_{n+1}$ thỏa mãn
$$
\mathbb{E}\,\psi(X_{n+1}) = \sum_x \mathbb{P}(X_n = x)
    \bigl((1 - 2^{-x})\,\psi(x) + 2^{-x} \psi(x+1)\bigr) .
$$
Với $\psi(x) = 2^x$, biểu thức trong ngoặc là $2^x - 1 + 2 = 2^x + 1$. Với $\psi(x) = 4^x$, nó là $4^x - 2^x + 4 \cdot 2^x = 4^x + 3 \cdot 2^x$. Do đó
$$
\mathbb{E}\,2^{X_{n+1}} = \mathbb{E}\,2^{X_n} + 1, \qquad
    \mathbb{E}\,4^{X_{n+1}}
    = \mathbb{E}\,4^{X_n} + 3\,\mathbb{E}\,2^{X_n} .
$$
Vì $X_0 = 0$, quy nạp theo $n$ cho $\mathbb{E}\,2^{X_n} = n + 1$. Khi đó hệ thức truy hồi thứ hai cho
$$
\mathbb{E}\,4^{X_n} = 1 + 3\sum_{j=0}^{n-1} (j + 1)
    = 1 + \frac{3n(n+1)}{2} .
$$
Vậy $\mathrm{Var}(2^{X_n}) = 1 + \frac{3n(n+1)}{2} - (n+1)^2 = \frac{n(n-1)}{2}$, và việc trừ $1$ không làm thay đổi phương sai.

Về phần đuôi, $X_n \ge \log_2(n+1) + \lambda$ nghĩa là $2^{X_n} \ge 2^\lambda(n+1)$. Theo bất đẳng thức Markov (@thm:markov-inequality), điều này có xác suất nhiều nhất là $\mathbb{E}\,2^{X_n}/(2^\lambda(n+1)) = 2^{-\lambda}$.
:::

Với $n = 8$, mệnh đề cho $\mathbb{E}\,2^{X_8} = 9$, $\mathbb{E}\,4^{X_8} = 109$ và phương sai $28$, và phân phối chính xác ở trên phù hợp với các số này. Các phép thử của chương kiểm tra trung bình và phương sai từ các phân phối chính xác với mọi $n \le 30$.

Bộ nhớ suy ra từ cận đuôi. Với xác suất ít nhất là $1 - 2^{-\lambda}$, trạng thái $X_n$ là một số nguyên nhỏ hơn $\log_2(n+1) + \lambda$, nên nó vừa trong $\lceil \log_2(\log_2(n+1) + \lambda + 1) \rceil$ bit. Đó là $\log_2\log_2 n + O(1)$ bit với một $\lambda$ cố định. Với $n = 2^{32}$ và $\lambda = 10$, đó là $6$ bit. Với $\lambda = \log_2 n$, xác suất ít nhất là $1 - 1/n$, và trạng thái nhỏ hơn $2\log_2(n + 1)$, vẫn chỉ chiếm $\log_2\log_2 n + O(1)$ bit.

Một bộ đếm có độ lệch chuẩn khoảng $n/\sqrt{2}$, nên giá trị báo của nó thường lệch theo một thừa số hằng. Chạy $\ell$ bộ đếm độc lập và lấy trung bình $A$ của các giá trị báo của chúng. Khi đó $\mathrm{Var}A = n(n-1)/(2\ell) \le n^2/(2\ell)$, và theo bất đẳng thức Chebyshev, $\mathbb{P}(|A - n| > \varepsilon n) \le 1/(2\ell\varepsilon^2)$. Số này nhiều nhất là $1/4$ khi $\ell \ge 2/\varepsilon^2$. Trung vị của $g$ trung bình như vậy, với $g \ge 8\ln(1/\delta)$ lẻ, có sai số không quá $\varepsilon n$ với xác suất ít nhất là $1 - \delta$, theo @prop:bins-median-trick. Một bộ đếm với cơ số $1 + a$ thay cho $2$ cho một sự đánh đổi khác giữa bộ nhớ và độ chính xác (@exr:skch-base).

::: check chk:skch-morris

1. Hãy nêu phân phối của $X_2$, và kiểm tra rằng $\mathbb{E}\,2^{X_2} = 3$.
2. Trước khi dùng mẹo trung vị, trung bình cần bao nhiêu bộ đếm khi $\varepsilon = 0.1$?
3. Vì sao $X_n$ không bao giờ vượt quá $n$?
:::
