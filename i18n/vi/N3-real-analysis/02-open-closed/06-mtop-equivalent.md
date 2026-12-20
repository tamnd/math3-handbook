---
title: Các mêtric tương đương
source: content/N3-real-analysis/02-open-closed/06-mtop-equivalent.md
source_hash: "2bee80ff"
translator: agent
reviewed_by: ""
---

Các tập mở và các dãy hội tụ của một không gian chỉ phụ thuộc vào mêtric của nó thông qua các hình cầu, và các mêtric khác nhau có thể cho cùng các tập mở. Trên mặt phẳng, $d_1$, $d_2$ và $d_\infty$ cho các hình cầu khác nhau, nhưng mỗi hình cầu của một mêtric chứa một hình cầu của mỗi mêtric kia có cùng tâm (@fig:mtop-equivalent-balls).

::: definition def:mtop-equivalent-metrics (Các mêtric tương đương)
Hai mêtric $d$ và $d'$ trên cùng một tập $X$ là **các mêtric tương đương** khi chúng cho cùng các tập mở.
:::

::: lean def:mtop-equivalent-metrics
:::

::: proposition prop:mtop-equivalent-same-open (Các tiêu chuẩn cho mêtric tương đương)
Với hai mêtric $d$ và $d'$ trên $X$, các điều sau là tương đương:

1. $d$ và $d'$ tương đương;
2. với mỗi $x \in X$ và $r > 0$ có một $s > 0$ với $B_{d'}(x, s) \subseteq B_d(x, r)$, và điều tương tự khi đổi vai trò của $d$ và $d'$;
3. $d$ và $d'$ cho cùng các dãy hội tụ với cùng các giới hạn.

Nói riêng, nếu có các hằng số $a, b > 0$ với $a\, d \le d' \le b\, d$, như trong @eq:ms-comparable, thì $d$ và $d'$ tương đương.
:::

::: proof
Từ 1 suy ra 2: hình cầu $B_d(x, r)$ là mở đối với $d$ (@prop:mtop-ball-open), nên nó là mở đối với $d'$, và nó chứa một hình cầu $B_{d'}(x, s)$. Nửa còn lại tương tự.

Từ 2 suy ra 1: cho $U$ là mở đối với $d$, và cho $x \in U$. Một hình cầu $B_d(x, r)$ nào đó nằm trong $U$, và theo 2 một hình cầu $B_{d'}(x, s)$ nào đó nằm trong $B_d(x, r)$. Vậy $U$ là mở đối với $d'$, và chiều ngược lại tương tự.

Từ 2 suy ra 3: cho $d'(x_n, x) \to 0$ và $r > 0$. Chọn $s$ như trong 2. Với $n$ lớn, điểm $x_n$ thuộc $B_{d'}(x, s)$, do đó thuộc $B_d(x, r)$, và vì vậy $d(x_n, x) \to 0$.

Từ 3 suy ra 2: giả sử 2 sai với một $x$ và một $r$ nào đó, chẳng hạn không hình cầu $B_{d'}(x, s)$ nào nằm trong $B_d(x, r)$. Với mỗi $n$ chọn $x_n \in B_{d'}(x, 1/n)$ với $d(x_n, x) \ge r$. Khi đó $x_n \to x$ đối với $d'$ nhưng không đối với $d$, mâu thuẫn với 3.

Với khẳng định cuối cùng, $B_{d'}(x, a r) \subseteq B_d(x, r)$ và $B_d(x, r/b) \subseteq B_{d'}(x, r)$, nên 2 đúng.
:::

::: lean prop:mtop-equivalent-same-open
:::

::: figure fig:mtop-equivalent-balls {fig=n3-mtop-equivalent-balls width=0.5}
Các hình cầu bán kính 1 quanh gốc tọa độ đối với $d_1$ (một hình vuông đứng trên một đỉnh), $d_2$ (một hình tròn) và $d_\infty$ (một hình vuông), với hình vuông đứng trên một đỉnh nằm trong hình tròn và hình tròn nằm trong hình vuông. Một hình vuông có nửa cạnh $\tfrac12$ nằm vừa trong hình vuông đứng trên một đỉnh, nên mỗi hình cầu của một mêtric chứa một hình cầu của mỗi mêtric kia.
:::

::: example ex:mtop-equivalent-examples (Các mêtric tương đương)
1. Trên $\mathbb{R}^n$, các mêtric $d_1$, $d_2$ và $d_\infty$ tương đương, vì $d_\infty \le d_2 \le d_1 \le n\, d_\infty$. Vậy “tập mở của $\mathbb{R}^n$” có cùng một nghĩa với cả ba mêtric.
2. Với mỗi mêtric $d$, các mêtric $d' = \min(d, 1)$ và $d'' = d/(1 + d)$ của @exr:ms-truncated-metric tương đương với $d$. Với $d'$, các hình cầu bán kính $r \le 1$ là các hình cầu của $d$, và phần 2 của mệnh đề chỉ cần các bán kính nhỏ. Với $d''$, hình cầu bán kính $r < 1$ là hình cầu theo $d$ bán kính $r/(1 - r)$. Trên $\mathbb{R}$, các mêtric này bị chặn còn $d$ thì không, nên không có bất đẳng thức $d \le b\, d'$ nào đúng. Các mêtric tương đương không nhất thiết so sánh được.
3. Trên $\mathbb{R}$, mêtric thông thường và mêtric rời rạc không tương đương: tập $\{0\}$ là mở đối với mêtric rời rạc nhưng không mở đối với mêtric thông thường. Dãy $1/n$ hội tụ về 0 đối với mêtric thông thường và không có giới hạn đối với mêtric rời rạc.
4. Trên $C[0, 1]$, các mêtric $d_1$ và $d_\infty$ không tương đương. Các hàm $x^n$ hội tụ về $0$ đối với $d_1$ nhưng không đối với $d_\infty$ (@eq:ms-l1-uniform). Tập $F$ của @ex:mtop-closed-depends là đóng đối với mêtric này nhưng không đóng đối với mêtric kia.
:::

Các mêtric tương đương có chung các tập mở, các tập đóng, các bao đóng, các tập trù mật và các dãy hội tụ, vì mỗi khái niệm này được định nghĩa từ các tập mở. Chúng không nhất thiết có chung các tập bị chặn, như phần 2 của ví dụ cho thấy. Chương 3 chỉ ra rằng chúng cũng không nhất thiết có chung các dãy Cauchy. Một tính chất chỉ phụ thuộc vào các tập mở là một tính chất tôpô, và G1 lấy các tập mở làm điểm xuất phát. Các mêtric so sánh được của @eq:ms-comparable có chung nhiều hơn: các tập bị chặn và các dãy Cauchy.

## Kiểm tra một mêtric bằng máy tính

Máy tính không thể chứng minh rằng một hàm là một mêtric, nhưng nó có thể tìm các điểm tại đó một quy tắc bị vi phạm. Phép kiểm tra dưới đây thử ba quy tắc trên mọi cặp và mọi bộ ba của một danh sách hữu hạn các điểm. Nó cho phép một sai số nhỏ $\tau$, vì máy tính làm tròn các số thực.

::: algorithm alg:mtop-axiom-check (Kiểm tra các quy tắc của một mêtric)
1. cho một hàm $d$, các điểm $p_1, \dots, p_N$ và một dung sai $\tau \ge 0$
2. với mỗi $i$ và $j$
3. | nếu $d(p_i, p_j) < -\tau$, hoặc $d(p_i, p_j)$ lớn hơn $\tau$ khi $p_i = p_j$ hoặc không quá $\tau$ khi $p_i \ne p_j$, báo lỗi tính dương
4. | nếu $|d(p_i, p_j) - d(p_j, p_i)| > \tau$, báo lỗi tính đối xứng
5. | với mỗi $k$, nếu $d(p_i, p_k) > d(p_i, p_j) + d(p_j, p_k) + \tau$, báo lỗi quy tắc tam giác
6. báo rằng không quy tắc nào bị vi phạm tại các điểm này
:::

Phép kiểm tra tốn khoảng $N^3$ lần tính $d$. Hàm Go đi theo thuật toán, cho các điểm thuộc một kiểu `P` bất kỳ:

```go file=examples/N3/metrics/metrics.go region=check
for _, x := range pts {
    for _, y := range pts {
        dxy := d(x, y)
        if dxy < -tol || (same(x, y) && dxy > tol) || (!same(x, y) && dxy <= tol) {
            return &Violation[P]{"positivity", x, y, zero}
        }
        if math.Abs(dxy-d(y, x)) > tol {
            return &Violation[P]{"symmetry", x, y, zero}
        }
        for _, z := range pts {
            if d(x, z) > dxy+d(y, z)+tol {
                return &Violation[P]{"triangle", x, y, z}
            }
        }
    }
}
return nil
```

Trên các điểm $0, 1, 2$ của $\mathbb{R}$, phép kiểm tra loại $(x - y)^2$, vì $(0 - 2)^2 = 4 > 1 + 1$, và nó loại $|x - 2y|$ vì tính đối xứng. Cùng gói đó có một hàm `Ratios` trả về giá trị nhỏ nhất và giá trị lớn nhất của $d'/d$ trên các cặp điểm. Với $d_1$ so với $d_\infty$ trên $\mathbb{R}^4$, các giá trị nằm trong $[1, 4]$, như @eq:ms-comparable dự đoán. Với $d/(1 + d)$ so với $d$, giá trị nhỏ nhất dần tới 0 với các điểm ở xa, nên hai mêtric tương đương này không so sánh được. Các gói sau trong tập sách dùng phép kiểm tra này trong các bài kiểm thử của chúng.

::: check chk:mtop-equivalent
1. Hãy tìm $s$ với $B_{d_\infty}(x, s) \subseteq B_{d_1}(x, r)$ trong $\mathbb{R}^3$.
2. Mêtric 2-adic trên $\mathbb{Q}$ có tương đương với mêtric thông thường không? Hãy dùng dãy $2^n$.
3. Chứng minh rằng các mêtric $|x - y|$ và $|x^3 - y^3|$ trên $\mathbb{R}$ là tương đương và không so sánh được.
:::
