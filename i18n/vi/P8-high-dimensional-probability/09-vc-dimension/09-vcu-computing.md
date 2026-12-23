---
title: "Tính toán"
source: content/P8-high-dimensional-probability/09-vc-dimension/09-vcu-computing.md
source_hash: "c5c6cda6"
translator: agent
reviewed_by: ""
---

Với một lớp hữu hạn gồm các tập con của $\{1, \ldots, n\}$, hàm tăng trưởng và số chiều VC là các phép đếm hữu hạn.

::: algorithm alg:vcu-dimension (Hàm tăng trưởng và số chiều VC của một lớp hữu hạn)
1. cho trước một lớp khác rỗng $\mathcal{A}$ gồm các tập con của $\{1, \ldots, n\}$
2. đặt $\Pi(k) = 0$ với $k = 0, \ldots, n$, và $d = 0$, $s = 0$
3. với mỗi tập con $F$ của $\{1, \ldots, n\}$
4. | cho $k = \lvert F \rvert$, và đếm các tập khác nhau $A \cap F$ với $A \in \mathcal{A}$; gọi $t$ là số này
5. | nếu $t > \Pi(k)$, đặt $\Pi(k) = t$
6. | nếu $t = 2^k$, cộng $1$ vào $s$, và đặt $d = k$ nếu $k > d$
7. trả về $\Pi$, $d$ và số $s$ của các tập bị tách hoàn toàn
:::

Bước 4 duyệt qua lớp $2^n$ lần, nên chi phí có cỡ $2^n \lvert \mathcal{A} \rvert$. Để tìm số chiều, chỉ cần xét các tập $F$ với $2^{\lvert F \rvert} \le \lvert \mathcal{A} \rvert$, vì một lớp có ít phần tử hơn không thể tách hoàn toàn $F$. Với mười điểm của mặt phẳng ở vị trí tổng quát và $92$ tập con mà các nửa mặt phẳng cắt ra, chương trình tìm được $d = 3$, $\Pi(4) = 14$ và $s = 176$. Ở đây mọi tập có nhiều nhất ba điểm đều bị tách hoàn toàn, nên $s$ là toàn bộ tổng trong @eq:vcu-sauer. @lem:vcu-pajor chỉ đòi hỏi $s \ge 92$.

## Sai số lớn nhất

Với các nửa đường thẳng và phân phối đều trên $[0, 1]$, hàm $F_N(t) - t$ nhảy lên tại các điểm của mẫu và giảm giữa các điểm đó. Vậy giá trị lớn nhất của hàm này đạt được tại một điểm của mẫu, và cận dưới đúng của hàm là một giới hạn bên trái tại một điểm của mẫu (hoặc là $0$).

```go file=examples/P8/vc/vc.go region=halfline
// HalfLineError returns the supremum over t of |F_n(t) - t|, where F_n(t) is
// the share of the points xs of [0, 1] in (-infinity, t]. It sorts xs.
func HalfLineError(xs []float64) float64 {
    slices.Sort(xs)
    n, worst := float64(len(xs)), 0.0
    for i, x := range xs {
        worst = max(worst, float64(i+1)/n-x, x-float64(i)/n)
    }
    return worst
}
```

Với các nửa mặt phẳng và phân phối Gauss chuẩn tắc trên $\mathbb{R}^2$, xác suất của $\{x : \langle u, x \rangle > t\}$, với $\lvert u \rvert = 1$, chỉ phụ thuộc vào $t$. Xét mọi nửa mặt phẳng cắt ra một tập con cố định của mẫu, và tìm $t$ lớn nhất hoặc nhỏ nhất. Với một $u$ cố định, đường thẳng tốt nhất đi qua một điểm $p$ của mẫu, nên $t = \langle u, p \rangle$. Bây giờ quay đường thẳng này quanh $p$. Tại hướng tốt nhất, hoặc $u$ song song với $p$, hoặc đường thẳng gặp một điểm thứ hai của mẫu. Vậy chỉ cần xét các đường thẳng đi qua hai điểm của mẫu và các đường thẳng đi qua một điểm $p$ và vuông góc với $p$. Hàm `HalfPlaneError` làm điều này với chi phí có cỡ $N^2 \log N$. @exr:vcu-table yêu cầu lập một bảng.

## Các trung bình Rademacher từ một mẫu

Số $r(\mathcal{F}(X))$ trong @def:vcu-rademacher chỉ chứa mẫu và các dấu. Vậy một chương trình có thể ước lượng số này bằng một trung bình trên nhiều lần lấy mẫu các dấu. Một dấu làm thay đổi cận trên đúng nhiều nhất $\frac2N$ nếu $\lvert f \rvert \le 1$, nên theo @prop:mart-azuma, khi $N$ lớn, chỉ một lần lấy mẫu cũng đã cho một số gần kỳ vọng. Với $100$ điểm có phân phối Gauss chuẩn tắc trên mặt phẳng và mọi nửa mặt phẳng, trung bình trên $1000$ lần lấy mẫu các dấu là $0.130$. Cận từ @eq:vcu-one-sided với $c(100) = 9902$ là $0.429$.

Vậy người dùng có thể tính một cận của sai số từ dữ liệu. Ý tưởng này là của Vladimir Koltchinskii [@koltchinskii2001], và của Peter Bartlett và Shahar Mendelson [@bartlettmendelson2002].

::: proposition prop:vcu-data (Một cận từ dữ liệu) {lean="none: Mathlib không có độ phức tạp Rademacher"}
Cho $\mathcal{F}$ thỏa mãn quy tắc về cận trên đúng, trong đó $0 \le f \le 1$ với mọi $f \in \mathcal{F}$, và cho $0 < \delta < 1$. Khi đó với xác suất ít nhất là $1 - \delta$
$$ \sup_{f \in \mathcal{F}} (P_N f - Pf) \le 2 \, r(\mathcal{F}(X)) + 3 \sqrt{\frac{2 \log(2/\delta)}{N}} . $$ {#eq:vcu-data}
:::

::: proof
Đặt $t = \sqrt{2 \log(2/\delta)/N}$. Khi đó $e^{-Nt^2/2} = \frac\delta2$. Theo @prop:vcu-tail và @thm:vcu-symmetrization, vế trái nhỏ hơn $2R_N(\mathcal{F}) + t$, ngoại trừ một biến cố có xác suất không vượt quá $\frac\delta2$. Khi ta thay một điểm $X_i$, số $r(\mathcal{F}(X))$ thay đổi nhiều nhất $\frac1N$. Vậy @prop:mart-azuma cho $r(\mathcal{F}(X)) > R_N(\mathcal{F}) - t$, ngoại trừ một biến cố có xác suất không vượt quá $\frac\delta2$. Ở ngoài cả hai biến cố, vế trái không vượt quá $2r(\mathcal{F}(X)) + 3t$.
:::

Cận này không cần số chiều VC, và tự thích nghi với phân phối $P$.

::: check chk:vcu-computing
1. @alg:vcu-dimension trả về kết quả nào với lớp gồm mọi tập con của $\{1, 2, 3\}$?
2. Hãy tính kết quả của `HalfLineError` với các điểm $0.2$, $0.5$ và $0.9$.
3. Số hạng cuối của @eq:vcu-data lớn đến mức nào khi $N = 10000$ và $\delta = 0.05$?
:::
