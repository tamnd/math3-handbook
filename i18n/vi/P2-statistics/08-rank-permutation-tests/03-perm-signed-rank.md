---
title: Kiểm định hạng có dấu Wilcoxon
source: content/P2-statistics/08-rank-permutation-tests/03-perm-signed-rank.md
source_hash: "ac946811"
translator: agent
reviewed_by: ""
---

Kiểm định dấu bỏ đi độ lớn của các giá trị. Khi phân phối đối xứng, các hạng của độ lớn cũng mang thông tin, và một kiểm định có thể dùng chúng mà vẫn kiểm soát chính xác mức của nó như trước. Mục này tính phân phối dưới giả thuyết không của kiểm định đó bằng một [[probability-generating-function|hàm sinh]] và rút ra một ước lượng từ nó.

## Thống kê và phân phối của nó dưới giả thuyết không

Cho $X_1, \dots, X_n$ là một mẫu i.i.d. từ một phân phối liên tục đối xứng quanh $\theta$, và kiểm định $H_0 : \theta = 0$. Xếp hạng các độ lớn $|X_1|, \dots, |X_n|$, và cho $R_i^+$ là hạng của $|X_i|$.

::: definition def:perm-signed-rank (Thống kê hạng có dấu)
Thống kê hạng có dấu là tổng các hạng của độ lớn của các giá trị dương,
$$ W^+ = \sum_{i : X_i > 0} R_i^+ . $$
**Kiểm định hạng có dấu Wilcoxon** của $H_0 : \theta = 0$ bác bỏ khi $W^+$ ở xa $\frac{n(n+1)}{4}$.
:::

::: lean def:perm-signed-rank
:::

::: theorem thm:perm-signed-rank-null (Phân phối của thống kê hạng có dấu dưới giả thuyết không)
Dưới $H_0$, $W^+$ có phân phối của $\sum_{k=1}^n k B_k$, trong đó $B_1, \dots, B_n$ là các biến Bernoulli độc lập với tham số $\frac12$. Hàm sinh xác suất của nó là
$$ E z^{W^+} = 2^{-n} \prod_{k=1}^n (1 + z^k) , $$
và phân phối của nó đối xứng quanh $\frac{n(n+1)}{4}$.
:::

::: proof
Cho $X$ có một phân phối liên tục đối xứng quanh 0, và $t \ge 0$. Tính đối xứng cho $P(0 < X \le t) = P(-t \le X < 0)$, và $P(X = 0) = 0$, nên $P(X > 0, |X| \le t) = \frac12 P(|X| \le t)$. Do đó dấu của $X$ độc lập với $|X|$ và dương với xác suất $\frac12$. Với mẫu, các dấu khi đó là những đồng xu cân đối độc lập, độc lập với vectơ các độ lớn.

Cho $D_k$ là chỉ số của giá trị có độ lớn mang hạng $k$, và $B_k = 1$ khi $X_{D_k} > 0$. Các chỉ số $D_k$ chỉ phụ thuộc vào các độ lớn, nên khi biết các độ lớn, $B_1, \dots, B_n$ là những đồng xu cân đối độc lập. Phân phối của chúng không phụ thuộc vào các độ lớn, nên chúng cũng là những đồng xu cân đối độc lập khi không có điều kiện. Bây giờ $W^+ = \sum_k k B_k$. Hàm sinh của $k B_k$ là $\frac{1 + z^k}{2}$, và hàm sinh của một tổng các số hạng độc lập là tích (@thm:pgf-sum-independent). Thay mỗi $B_k$ bằng $1 - B_k$ giữ nguyên phân phối và biến $W^+$ thành $\frac{n(n+1)}{2} - W^+$, điều này cho tính đối xứng.
:::

::: lean thm:perm-signed-rank-null
:::

Phân phối này không phụ thuộc vào phân phối đối xứng của dữ liệu. Khai triển tích sẽ cho nó: hệ số của $z^w$ đếm các tập con của $\{1, \dots, n\}$ có tổng bằng $w$. Với $n = 3$, $(1 + z)(1 + z^2)(1 + z^3) = 1 + z + z^2 + 2z^3 + z^4 + z^5 + z^6$, nên $P(W^+ = 3) = \frac{2}{8}$.

::: proposition prop:perm-signed-rank-moments (Trung bình và phương sai)
Dưới $H_0$, $E W^+ = \frac{n(n+1)}{4}$ và $\operatorname{Var} W^+ = \frac{n(n+1)(2n+1)}{24}$.
:::

::: proof
Theo @thm:perm-signed-rank-null, $E W^+ = \sum_k \frac k2 = \frac{n(n+1)}{4}$, và theo tính độc lập, $\operatorname{Var} W^+ = \sum_k \frac{k^2}{4} = \frac{n(n+1)(2n+1)}{24}$.
:::

::: lean prop:perm-signed-rank-moments
:::

Với $n$ lớn hơn, $W^+$ gần với phân phối chuẩn có các mômen này. Dạng tích cho một thuật toán chính xác, nhân vào từng thừa số $1 + z^k$ một.

::: algorithm alg:perm-signed-rank-null (Phân phối chính xác của $W^+$ dưới giả thuyết không)
1. Đặt $c(0) = 1$ và $c(w) = 0$ với $w = 1, \dots, \frac{n(n+1)}{2}$.
2. Với $k = 1, \dots, n$, và với $w$ đi từ $\frac{k(k+1)}{2}$ xuống đến $k$, đặt $c(w) \leftarrow c(w) + c(w - k)$.
3. Trả về $P(W^+ = w) = 2^{-n} c(w)$.
:::

Vòng lặp theo $w$ chạy xuống để mỗi $c(w - k)$ vẫn là số đếm trước khi hạng $k$ được đưa vào. Khối lượng công việc có bậc $n^3$. Trong Go:

```go file=examples/P2/rank/rank.go region=signed-rank-null
c := make([]float64, n*(n+1)/2+1) // c[w] = number of sign patterns with W+ = w
c[0] = 1
for k := 1; k <= n; k++ { // give rank k a sign
    for w := k * (k + 1) / 2; w >= k; w-- {
        c[w] += c[w-k] // rank k positive adds k to W+
    }
}
scale := math.Pow(2, -float64(n))
for w := range c {
    c[w] *= scale
}
return c
```

Với $n = 10$, thuật toán cho $P(W^+ \le 8) = \frac{25}{1024} = 0.024$ và $P(W^+ \le 10) = \frac{43}{1024} = 0.042$. Một kiểm định một phía ở mức 0.05 bác bỏ khi $W^+ \le 10$, và một kiểm định hai phía ở mức 0.05 bác bỏ khi $W^+ \le 8$ hoặc $W^+ \ge 47$. @fig:perm-signed-rank-null so sánh phân phối chính xác với xấp xỉ chuẩn.

::: figure fig:perm-signed-rank-null {fig=p2-perm-signed-rank-null width=0.68}
Phân phối chính xác dưới giả thuyết không của $W^+$ với $n = 10$ (các cột), cùng mật độ chuẩn có trung bình 27.5 và phương sai 96.25 (đường cong).
:::

::: example ex:perm-darwin (Cây ngô của Darwin)
Darwin trồng 15 cặp cây ngô trong chậu, mỗi cặp có một cây từ hạt giao phấn chéo và một cây từ hạt tự thụ phấn, và đo chiều cao của chúng. Fisher phân tích các hiệu số, cây giao phấn trừ cây tự thụ, tính bằng phần tám inch [@fisher1935, Section 21]:
$$ 49, \; -67, \; 8, \; 16, \; 6, \; 23, \; 28, \; 41, \; 14, \; 29, \; 56, \; 24, \; 75, \; 60, \; -48 . $$
Các giá trị này là của bộ dữ liệu ZeaMays trong gói R HistData. Hai hiệu số âm. Độ lớn 67 và 48 của chúng có hạng 14 và 10 trong 15 độ lớn, nên $W^- = 24$ và $W^+ = 120 - 24 = 96$. Theo @alg:perm-signed-rank-null, $P(W^+ \ge 96) = P(W^+ \le 24) = \frac{676}{32768} = 0.021$, và giá trị p hai phía là 0.041. Xấp xỉ chuẩn, với trung bình 60 và độ lệch chuẩn 17.61, cho $\Phi\bigl(\frac{24.5 - 60}{17.61}\bigr) = 0.022$ cho một phía. Kiểm định $t$ cho $t = 2.15$ và giá trị p hai phía 0.050.
:::

## Ước lượng Hodges-Lehmann

Một kiểm định cho một ước lượng: lấy giá trị của $\theta$ mà kiểm định thấy dễ chấp nhận nhất. Với kiểm định hạng có dấu, điều này cần một mô tả thứ hai của $W^+$. Các trung bình Walsh của mẫu là $\frac{n(n+1)}{2}$ trung bình $\frac{X_i + X_j}{2}$ với $i \le j$.

::: lemma lem:perm-walsh (Thống kê hạng có dấu đếm các trung bình Walsh)
Khi không có độ lớn nào bằng nhau, $W^+$ là số trung bình Walsh dương.
:::

::: proof
Một trung bình Walsh $\frac{X_i + X_j}{2}$ dương khi giá trị có độ lớn lớn hơn là dương. Một $X_j$ dương có độ lớn mang hạng $r$ là giá trị có độ lớn lớn hơn trong đúng $r$ cặp $\{i, j\}$, tính cả cặp với $i = j$. Lấy tổng trên các giá trị dương cho $W^+$.
:::

::: lean lem:perm-walsh
:::

Vậy kiểm định của $H_0 : \theta = \theta_0$ dùng số trung bình Walsh lớn hơn $\theta_0$. Dưới giả thuyết, số này có tâm tại một nửa số trung bình. Giá trị của $\theta_0$ đặt một nửa số trung bình Walsh ở mỗi phía là trung vị của chúng.

::: definition def:perm-hodges-lehmann (Ước lượng Hodges-Lehmann)
**Ước lượng Hodges-Lehmann** của tâm $\theta$ của một phân phối đối xứng là trung vị của các trung bình Walsh $\frac{X_i + X_j}{2}$, $1 \le i \le j \le n$.
:::

::: lean def:perm-hodges-lehmann
:::

Với dữ liệu của Darwin, 120 trung bình Walsh có trung vị 25 phần tám inch, tức là 3.1 inch (@fig:perm-walsh). Trung bình là 20.9 và trung vị là 24. Ước lượng 25 cao hơn cả hai một chút. Giống trung vị, ước lượng Hodges-Lehmann chống chịu được một vài giá trị bất thường, và giống trung bình, nó dùng toàn bộ dữ liệu. Hodges và Lehmann đề xuất nó năm 1963 [@hodges1963].

::: figure fig:perm-walsh {fig=p2-perm-walsh width=0.82}
15 hiệu số của Darwin (hàng trên cùng) và 120 trung bình Walsh của chúng (các chấm bên dưới, xếp chồng trong các ô rộng 4). Đường nét đứt là trung vị của các trung bình Walsh, 25, giá trị ước lượng Hodges-Lehmann.
:::

Đảo ngược kiểm định theo cùng cách cho một khoảng tin cậy cho $\theta$ giữa hai thống kê thứ tự của các trung bình Walsh. Với $n = 15$ và $P(W^+ \le 25) = 0.024$, khoảng từ trung bình Walsh nhỏ thứ 26 đến trung bình Walsh lớn thứ 26 có độ tin cậy $1 - 2 \cdot 0.024 = 0.952$. Với dữ liệu của Darwin, nó là $[4.0, 41.5]$ phần tám inch.

::: check chk:perm-signed-rank
1. Tìm phân phối dưới giả thuyết không của $W^+$ với $n = 2$.
2. Với mẫu $-1.5, 0.4, 2.2, 3.1$, tìm $W^+$ và bốn trung bình Walsh có chứa $-1.5$.
3. Vì sao kiểm định hạng có dấu cần một phân phối đối xứng, còn kiểm định dấu thì không?
:::
