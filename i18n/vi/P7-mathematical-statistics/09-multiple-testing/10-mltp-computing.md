---
title: "Tính các quy tắc bằng máy"
source: content/P7-mathematical-statistics/09-multiple-testing/10-mltp-computing.md
source_hash: "9c6a3a43"
translator: agent
reviewed_by: ""
---

Các giá trị p hiệu chỉnh chứa kết quả của một quy tắc ở mọi mức.

## Giá trị p hiệu chỉnh

*Giá trị p hiệu chỉnh* của một giả thuyết theo một quy tắc là mức nhỏ nhất mà tại đó quy tắc bác bỏ giả thuyết ấy, hoặc là $1$ nếu không có mức nào nhỏ hơn $1$ như vậy. Các quy tắc bước lên của chương này so sánh $w_k \, p_{(k)}$ với mức, trong đó thừa số $w_k$ không tăng theo $k$. Thừa số này là $m$ cho Bonferroni, $m - k + 1$ cho Hochberg và $\frac mk$ cho Benjamini và Hochberg. Với Benjamini và Yekutieli, nó là $\frac{m s_m}{k}$, và với Storey, nó là $\frac{\hat\pi m}{k}$.

::: algorithm alg:mltp-adjusted (Các giá trị p hiệu chỉnh của một quy tắc bước lên)
Đầu vào: các giá trị p $p_1, \ldots, p_m$ và các thừa số $w_1 \ge \cdots \ge w_m$. Đầu ra: các giá trị p hiệu chỉnh.

1. Sắp xếp các giá trị p và đặt $a = 1$.
2. Với $k = m, m - 1, \ldots, 1$, thay $a$ bằng $\min(a, \, w_k \, p_{(k)})$ và gán giá trị này cho giả thuyết ứng với $p_{(k)}$.
:::

Quy tắc bác bỏ giả thuyết thứ $k$ khi và chỉ khi $w_j \, p_{(j)}$ không vượt quá mức với một $j \ge k$ nào đó, và $a$ là giá trị nhỏ nhất trong các tích này và $1$. Với thủ tục Holm, hướng đi ngược lại: giá trị hiệu chỉnh là số nhỏ hơn giữa $1$ và giá trị lớn nhất của $(m - j + 1) \, p_{(j)}$ với $j \le k$.

```go file=examples/P7/manytests/manytests.go region=adjusted
// Adjusted returns the adjusted p-values of the step-up rule that compares
// factor(k) times the k-th smallest p-value with the level.
func Adjusted(p []float64, factor func(k int) float64) []float64 {
    idx, least := Order(p), 1.0
    adj := make([]float64, len(p))
    for k := len(p); k > 0; k-- {
        i := idx[k-1]
        least = math.Min(least, factor(k)*p[i])
        adj[i] = least
    }
    return adj
}
```

Dưới đây là các giá trị hiệu chỉnh của năm trong mười lăm giá trị p của @eq:mltp-fifteen, với $\lambda = \frac12$:

| Giá trị p | Holm | Hochberg | Benjamini-Hochberg | Benjamini-Yekutieli | Storey |
| --- | --- | --- | --- | --- | --- |
| 0.0001 | 0.0015 | 0.0015 | 0.0015 | 0.0050 | 0.0010 |
| 0.0095 | 0.1140 | 0.1140 | 0.0356 | 0.1182 | 0.0238 |
| 0.0278 | 0.2780 | 0.2682 | 0.0639 | 0.2119 | 0.0426 |
| 0.0298 | 0.2780 | 0.2682 | 0.0639 | 0.2119 | 0.0426 |
| 0.0459 | 0.3213 | 0.3213 | 0.0765 | 0.2538 | 0.0510 |

Với $q = 0.05$, năm quy tắc lần lượt cho $3$, $3$, $4$, $3$ và $8$ kết quả. Một giá trị hiệu chỉnh là một mức cho cả danh sách, không phải là xác suất để giả thuyết này đúng.

## Một phép so sánh

Ta mô phỏng $10000$ nghiên cứu với $100$ kiểm định chuẩn một phía, $80$ giả thuyết đúng và $20$ hiệu ứng bằng ba sai số chuẩn, với mức $0.05$ và $\lambda = \frac12$. Các thống kê độc lập, hoặc mỗi cặp có hệ số tương quan $\rho = 0.5$. Bảng cho biết xác suất $P(V \ge 1)$, tỉ lệ phát hiện sai kỳ vọng và tỉ phần trung bình các hiệu ứng tìm được.

| Quy tắc | $V \ge 1$, $\rho = 0$ | tỉ lệ kỳ vọng | tìm được | $V \ge 1$, $\rho = 0.5$ | tỉ lệ kỳ vọng | tìm được |
| --- | --- | --- | --- | --- | --- | --- |
| Bonferroni | 0.041 | 0.005 | 0.387 | 0.023 | 0.002 | 0.386 |
| Hochberg | 0.044 | 0.006 | 0.396 | 0.027 | 0.002 | 0.395 |
| Benjamini-Hochberg | 0.452 | 0.039 | 0.716 | 0.209 | 0.034 | 0.677 |
| Benjamini-Yekutieli | 0.077 | 0.008 | 0.455 | 0.061 | 0.007 | 0.443 |
| Storey | 0.536 | 0.049 | 0.748 | 0.314 | 0.121 | 0.677 |

Sai số chuẩn không vượt quá $0.0025$ với mỗi tỉ lệ kỳ vọng và không vượt quá $0.005$ với mỗi số khác. Khi các thống kê độc lập, tỉ lệ kỳ vọng của Benjamini và Hochberg khớp với $\frac{q m_0}{m} = 0.04$, và quy tắc của họ tìm ra số hiệu ứng gần gấp đôi quy tắc Bonferroni. Với $\rho = 0.5$, điều kiện của @prop:mltp-gaussian-prds được thỏa mãn, và chỉ thủ tục Storey không còn giữ được cận của mình (@pit:mltp-storey).

## Trước khi chạy chương trình

- Quyết định họ giả thuyết, quy tắc và mức trước khi bạn nhìn thấy các giá trị p. Không có định lý nào ở đây áp dụng được cho một quy tắc mà bạn chọn sau đó.
- Báo cáo $m$ và mọi giá trị p, không chỉ các kết quả.
- Trong một [[permutation-test|kiểm định hoán vị]], hãy hoán vị các nhóm cho mọi kiểm định cùng lúc, để sự phụ thuộc giữa các kiểm định được giữ nguyên.

::: check chk:mltp-computing
1. Tính các giá trị p hiệu chỉnh của @alg:mltp-bh cho $0.01$, $0.03$, $0.04$.
2. Hai giả thuyết trong bảng có cùng giá trị hiệu chỉnh $0.0639$, nhưng có giá trị p khác nhau. Vì sao như vậy?
3. Vì sao xác suất mô phỏng $P(V \ge 1)$ của thủ tục Benjamini-Hochberg không mâu thuẫn với @thm:mltp-bh?
:::
