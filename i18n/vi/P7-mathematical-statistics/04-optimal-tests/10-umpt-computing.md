---
title: "Tính các kiểm định tốt nhất"
source: content/P7-mathematical-statistics/04-optimal-tests/10-umpt-computing.md
source_hash: "c4ba0850"
translator: agent
reviewed_by: ""
---

## Các ngưỡng của một kiểm định không chệch

Với một phân phối trên các số nguyên, một phép tìm kiếm cho cả các ngưỡng và các xác suất bác bỏ tại các ngưỡng. Chia khoảng $(0, 1)$ thành các đoạn có độ dài $P(U = 0), P(U = 1), \ldots$ theo thứ tự này. Kiểm định không bác bỏ trong một cửa sổ có độ rộng $1 - \alpha$, như trong @lem:umpt-constants. Phép tìm kiếm dịch chuyển cửa sổ này.

::: algorithm alg:umpt-cuts (Kiểm định hai phía không chệch)
Đầu vào: các xác suất $p_u = P_{\theta_0}(U = u)$ với $u = 0, \ldots, n$, và $\alpha$. Đầu ra: xác suất bác bỏ $\phi(u)$ với mỗi $u$.

1. Với $0 \le a \le \alpha$, gọi $\psi_a(u)$ là tỉ lệ của phần đoạn $u$ nằm trong $(a, a + 1 - \alpha)$.
2. Đặt $G(a) = \sum_u u \, p_u \, (1 - \alpha - \psi_a(u))$. Bắt đầu với $a_- = 0$ và $a_+ = \alpha$.
3. Lặp lại $60$ lần: đặt $a = \frac12 (a_- + a_+)$. Nếu $G(a) > 0$ thì gán $a_- = a$, ngược lại thì gán $a_+ = a$.
4. Trả về $\phi = 1 - \psi_a$.
:::

```go file=examples/P7/umptest/umptest.go region=cuts
// TwoSided returns the chance of a rejection at each u for the test with
// E phi = alpha and E U phi = alpha E U. It rejects at both ends of the law p.
func TwoSided(p []float64, alpha float64) []float64 {
    gap := func(a float64) float64 { // E U phi - alpha E U, for the lower part a
        sum := 0.0
        for u, keep := range Share(p, a, 1-alpha+a) {
            sum += float64(u) * p[u] * (1 - alpha - keep)
        }
        return sum
    }
    a := bisect(gap, 0, alpha)
    phi := Share(p, a, 1-alpha+a)
    for u := range phi {
        phi[u] = 1 - phi[u]
    }
    return phi
}
```

Phép tìm kiếm này đúng. Theo @lem:umpt-constants, hàm $G$ liên tục và không tăng, với $G(0) \ge 0 \ge G(\alpha)$. Vậy luôn có một nghiệm giữa $a_-$ và $a_+$. Điều kiện thứ nhất đúng với mỗi $a$, và $G(a) = 0$ là điều kiện thứ hai. Với một kiểm định bác bỏ bên trong một khoảng, phép tìm kiếm tương tự dùng một cửa sổ có độ rộng $\alpha$ và điều kiện $E_{\theta_2} \psi_a = \alpha$.

Chương trình tìm lực của một kiểm định có điều kiện cho hai tỉ lệ bằng một tổng chính xác của $P(X = u) \, P(Y = t - u) \, \phi(u, t)$ trên mọi bảng. Từ đó ta có bảng trong @sec:umpt-conditional.

## Ba giá trị p cho một bảng

Trong một nhóm nhỏ có $3$ trong $8$ bệnh nhân khỏi bệnh, và trong một nhóm lớn hơn có $15$ trong $18$. Khi biết có tất cả $18$ người khỏi bệnh, số $X$ trong nhóm nhỏ có phân phối siêu bội với trung bình $\frac{72}{13} = 5.54$. Với $X = 3$, ta được:

| Giá trị p hai phía | Kết quả |
| --- | --- |
| hai lần đuôi nhỏ hơn | $0.0642$ |
| mọi giá trị có xác suất không vượt quá $P(X = 3)$ | $0.0601$ |
| mọi giá trị xa trung bình không kém giá trị $3$ | $0.0321$ |

Giá trị $8$ có xác suất $0.0280$ và cách trung bình $2.46$, còn $3$ cách trung bình $2.54$. Vậy giá trị p thứ hai tính cả $8$, còn giá trị p thứ ba thì không. Ở mức $0.05$, chỉ giá trị p thứ ba dẫn tới bác bỏ. Kiểm định UMPU bác bỏ khi $X = 3$ với xác suất $0.725$. Với hai nhóm bằng nhau, như trong @ex:umpt-table, ba giá trị p trùng nhau nếu quan sát không nằm ở tâm. Hãy chọn định nghĩa trước khi xem dữ liệu, và nêu rõ định nghĩa đó trong báo cáo.

::: check chk:umpt-computing
1. @alg:umpt-cuts trả về gì với $n = 1$, $p_0 = p_1 = \frac12$ và $\alpha = 0.05$?
2. Cửa sổ có thể nằm trong một đoạn duy nhất, tức là bên trong một $u$ có $p_u > 1 - \alpha$. Khi đó $\phi$ là gì?
3. Trong bảng với $3$ trong $8$ và $15$ trong $18$, tính giá trị p thứ nhất từ đuôi một phía. Đó là đuôi nào?
:::
