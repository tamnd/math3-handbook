---
title: "Dừng khi khoảng đủ ngắn"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/07-mcin-sequential.md
source_hash: "864beb26"
translator: agent
reviewed_by: ""
---

Trong thực hành, ta hiếm khi cố định $n$ từ trước. Ta muốn nửa độ rộng của khoảng nhỏ hơn một mục tiêu $\varepsilon$, và $\sigma$ chưa biết. Kế hoạch tự nhiên là lấy mẫu cho đến khi nửa độ rộng ước lượng $z s_n/\sqrt{n}$ xuống dưới $\varepsilon$. Mục này chỉ ra rằng kế hoạch đó thành công nếu quy tắc được xây dựng cẩn thận, và thất bại nếu không.

::: definition def:mcin-sequential-stopping-rule (Quy tắc dừng tuần tự) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Cho $z > 0$, $\varepsilon > 0$ và một số nguyên $n_0 \ge 2$. *Quy tắc đơn giản* dừng tại

$$ N = \inf\{ n \ge n_0 : z s_n \le \varepsilon \sqrt{n} \} . $$

*Quy tắc Chow và Robbins* dừng tại $N = \inf\{ n \ge n_0 : z^2 (s_n^2 + 1/n) \le n \varepsilon^2 \}$. Mỗi **quy tắc dừng tuần tự** trả về $\hat{\theta}_N$ và khoảng $\hat{\theta}_N \pm \varepsilon$.
:::

Cả hai quy tắc dừng hầu chắc chắn khi $\pi(f^2) < \infty$. Thật vậy, $s_n^2 \to \sigma^2$ hầu chắc chắn: theo @thm:mcin-clt-interval nếu $\sigma > 0$, và vì $s_n = 0$ với mọi $n$ nếu $\sigma = 0$. Vậy $z^2 (s_n^2 + 1/n)/n \to 0$, và điều kiện đúng với mọi $n$ lớn. Biến cố $\{N = n\}$ chỉ phụ thuộc vào $Y_1, \dots, Y_n$. Theo ngôn ngữ của P3, $N$ là một [[stopping-time|thời điểm dừng]].

Để chạy một quy tắc như vậy, chương trình cập nhật $\hat{\theta}_n$ và $s_n^2$ sau mỗi mẫu, trong một lượt duyệt, bằng công thức truy hồi Welford. Với $m_n = \hat{\theta}_n$ và $S_n = \sum_{i \le n} (Y_i - m_n)^2$, một giá trị mới $x = Y_n$ cho $m_n = m_{n-1} + (x - m_{n-1})/n$ và $S_n = S_{n-1} + (x - m_{n-1})(x - m_n)$, rồi $s_n^2 = S_n/(n - 1)$.

```go file=examples/C13/mcint/mcint.go region=welford
w.n++
d := x - w.mean
w.mean += d / float64(w.n)
w.m2 += d * (x - w.mean)
```

Để kiểm tra bước cập nhật $S_n$, đặt $\delta = x - m_{n-1}$. Khi đó $m_n - m_{n-1} = \delta/n$ và $x - m_n = \delta(n - 1)/n$. Việc dời tâm của $n - 1$ giá trị đầu từ $m_{n-1}$ sang $m_n$ thêm vào $(n - 1)(\delta/n)^2$, và giá trị mới thêm vào $(x - m_n)^2$. Tổng là $\delta^2 (n - 1)/n = (x - m_{n-1})(x - m_n)$. Công thức truy hồi tránh được sự mất chữ số trong $\sum Y_i^2 - n m_n^2$ khi kỳ vọng lớn so với $\sigma$. Vòng lặp của quy tắc ngắn; `extra` bằng 0 với quy tắc đơn giản và bằng 1 với quy tắc Chow và Robbins.

```go file=examples/C13/mcint/mcint.go region=sequential
for w.N() < nmax {
    w.Add(sample())
    n := float64(w.N())
    if w.N() >= n0 && z*z*(w.Var()+extra/n) <= n*eps*eps {
        break
    }
}
```

## Định lý Chow và Robbins

Nếu biết $\sigma$, ta sẽ lấy $n = C$ với $C = z^2 \sigma^2/\varepsilon^2$. Định lý nói rằng quy tắc Chow và Robbins hoạt động giống như $n$ này khi $\varepsilon$ nhỏ. Ta phát biểu định lý mà không chứng minh.

::: theorem thm:mcin-chow-robbins (Chow và Robbins) {lean="none: not in Mathlib"}
Cho $Y_1, Y_2, \dots$ độc lập, có cùng một phân phối, kỳ vọng $\theta$ và phương sai $0 < \sigma^2 < \infty$. Cố định $a \in (0, 1)$, $z = \Phi^{-1}(1 - a/2)$ và $n_0 \ge 2$. Gọi $N_\varepsilon$ là quy tắc Chow và Robbins với mục tiêu $\varepsilon$, và đặt $C_\varepsilon = z^2 \sigma^2/\varepsilon^2$. Khi đó, khi $\varepsilon \to 0$,

1. $N_\varepsilon/C_\varepsilon \to 1$ hầu chắc chắn;
2. $\mathbb{E} N_\varepsilon/C_\varepsilon \to 1$;
3. $\mathbb{P}(\lvert \hat{\theta}_{N_\varepsilon} - \theta \rvert \le \varepsilon) \to 1 - a$.
:::

Định lý này là của [@chowrobbins1965]. Ta phát biểu nó theo dạng của [@mukhopadhyaydatta1996, Section 1], hai tác giả này phát biểu lại quy tắc và các tính chất bậc nhất của nó. Phần 1 nói rằng trong giới hạn quy tắc không lãng phí mẫu nào, và phần 3 nói rằng trong giới hạn độ phủ là đúng.

## Một quy tắc dừng quá sớm

Lấy phần tư hình tròn, nên $Y_i$ là một hàm chỉ thị với $p = 0.785398$ và $\sigma^2 = 0.168548$. Đặt $z = 1.959964$. Chương trình chạy mỗi quy tắc $10^5$ lần với $\varepsilon = 0.05$ và $2 \cdot 10^4$ lần với $\varepsilon = 0.01$, với các hạt giống $(13, r)$. Độ phủ nghĩa là $\lvert \hat{\theta}_N - p \rvert \le \varepsilon$.

| quy tắc | độ phủ, $\varepsilon = 0.05$ | trung bình của $N$ | độ phủ, $\varepsilon = 0.01$ | trung bình của $N$ |
| --- | --- | --- | --- | --- |
| đơn giản, $n_0 = 2$ | $0.316$ | $88.5$ | $0.318$ | $2166$ |
| đơn giản, $n_0 = 30$ | $0.935$ | $257.4$ | $0.947$ | $6466$ |
| Chow và Robbins, $n_0 = 2$ | $0.941$ | $263.5$ | $0.948$ | $6479$ |
| biết $\sigma$, $n = C$ | | $259.0$ | | $6474.7$ |

Quy tắc đơn giản với $n_0 = 2$ thất bại, và một $\varepsilon$ nhỏ hơn không giúp gì. Lý do nằm ở hai mẫu đầu tiên. Nếu chúng bằng nhau, thì $s_2 = 0$, và quy tắc dừng ngay với $\hat{\theta}_2 = 0$ hoặc $1$. Điều này xảy ra với xác suất $p^2 + (1 - p)^2 = 0.6629$, với mọi $\varepsilon$. Chương trình tìm được $N = 2$ ở một tỉ lệ $0.6645$ số lần chạy, cách giá trị này không quá hai sai số chuẩn. Số hạng $1/n$ của Chow và Robbins buộc $n^2 \varepsilon^2 \ge z^2$, tức là $N \ge z/\varepsilon$, nên nó loại bỏ những lần dừng sớm này. Một $n_0$ lớn hơn cũng giúp ích, nhưng nó cần đoán đúng cỡ. @fig:mcin-sequential theo dõi một lần chạy của quy tắc Chow và Robbins.

::: figure fig:mcin-sequential {fig=c13-mcin-sequential width=0.85}
Một lần chạy của quy tắc Chow và Robbins trên phần tư hình tròn với $z = 1.96$ và $\varepsilon = 0.05$, với một hạt giống cố định. Đường cong là nửa độ rộng ước lượng $z\sqrt{s_n^2 + 1/n}/\sqrt{n}$ theo $n$, trên thang lôgarit. Đường nét đứt là $\varepsilon$, và quy tắc dừng ở chỗ đường cong gặp nó lần đầu, tại $N = 244$. Nếu biết $\sigma$, cỡ mẫu sẽ là $C = 259$. Đường cong mờ là $z\sigma/\sqrt{n}$ với $\sigma$ đúng.
:::

::: pitfall pit:mcin-peeking (Nhìn trộm làm thay đổi độ phủ)
Nếu bạn nhìn khoảng sau mỗi mẫu và dừng khi nó trông tốt, thì độ phủ của @thm:mcin-clt-interval không còn áp dụng được. Thời điểm dừng phụ thuộc vào dữ liệu. Hãy dùng một quy tắc có định lý giới hạn đã biết, và một mẫu ban đầu không quá nhỏ.
:::

::: check chk:mcin-sequential

1. Vì sao trên một hàm chỉ thị, quy tắc đơn giản với $n_0 = 2$ dừng ngay với xác suất $p^2 + (1 - p)^2$?
2. Chỉ ra rằng quy tắc Chow và Robbins không bao giờ dừng trước $n = z/\varepsilon$.
3. Với $\sigma = 2$, $z = 1.96$ và $\varepsilon = 0.01$, quy tắc sẽ lấy khoảng bao nhiêu mẫu?
:::
