---
title: "k-means++"
source: content/C5-data-analysis/07-k-means/04-kmc-plusplus.md
source_hash: "2a568333"
translator: agent
reviewed_by: ""
---

Một khởi tạo đều đặt các tâm vào nơi các điểm dày đặc. Một khởi tạo tốt còn phải chạm tới các nhóm nhỏ và ở xa. Arthur và Vassilvitskii đề xuất chọn mỗi tâm mới với một xác suất tăng theo khoảng cách của nó tới các tâm đã chọn [@arthur2007].

::: definition def:kmc-plusplus (Khởi tạo k-means++)
Cho $M$ là một tập tâm khác rỗng. Với một điểm $x$, đặt $D(x) = \min_{m \in M} \lVert x - m \rVert$. Phép khởi tạo **k-means++** chọn $k$ tâm từ các điểm. Tâm đầu tiên là một điểm được chọn đều. Khi số tâm đã chọn còn ít hơn $k$, tâm tiếp theo là $x_i$ với xác suất
$$ \frac{D(x_i)^2}{\sum_{l=1}^{n} D(x_l)^2} , $$ {#eq:kmc-d2}
trong đó $D$ tính theo các tâm đã chọn. Quy tắc này được gọi là lấy mẫu $D^2$.
:::

::: lean def:kmc-plusplus
:::

Một điểm đã là tâm có $D = 0$, nên nó không bao giờ được chọn hai lần. Nếu mọi $D(x_l)$ đều bằng 0, thì số điểm phân biệt ít hơn $k$, và chương trình dừng. Thuật toán Lloyd sau đó bắt đầu từ $k$ điểm khởi tạo.

::: algorithm alg:kmc-plusplus (Khởi tạo k-means++)
1. chọn $c$ đều từ $\{1, \dots, n\}$, và đặt $M \leftarrow (x_c)$
2. $d_i \leftarrow \lVert x_i - x_c \rVert^2$ với $i = 1, \dots, n$
3. trong khi $M$ có ít hơn $k$ tâm:
4. | rút $u$ đều từ $[0, d_1 + \dots + d_n)$
5. | $c \leftarrow$ chỉ số nhỏ nhất với $d_1 + \dots + d_c > u$
6. | thêm $x_c$ vào cuối $M$, và đặt $d_i \leftarrow \min(d_i, \lVert x_i - x_c \rVert^2)$ với mỗi $i$
7. trả về $M$
:::

Các dòng 4 và 5 rút $c$ theo @eq:kmc-d2, qua các tổng tích lũy của các $d_i$. Dòng 6 giữ $d_i = D(x_i)^2$ luôn cập nhật, nên phép khởi tạo tốn $O(nkp)$ phép toán, bằng một bước của thuật toán Lloyd. Hàm `SeedPlusPlus` của gói `cluster` theo đúng các dòng này.

```go file=examples/C5/cluster/kmeans.go region=kmc-plusplus
n := len(X)
M := [][]float64{append([]float64(nil), X[r.Intn(n)]...)}
d2 := make([]float64, n)
for i, x := range X {
    d2[i] = SqDist(x, M[0])
}
cum := make([]float64, n)
for len(M) < k {
    total := 0.0
    for i := range d2 {
        total += d2[i]
        cum[i] = total
    }
    u, c := r.Float()*total, 0
    for c < n-1 && cum[c] <= u { // the first point with cum[c] > u
        c++
    }
    M = append(M, append([]float64(nil), X[c]...))
    for i, x := range X {
        d2[i] = math.Min(d2[i], SqDist(x, X[c]))
    }
}
```

## Bảo đảm

::: theorem thm:kmc-plusplus (Arthur và Vassilvitskii) {lean="none: Mathlib không có mô hình của khởi tạo k-means++ như một dãy ngẫu nhiên các tâm, trên đó chứng minh chạy phép quy nạp; lem:kmc-uncovered-cluster được phát biểu cho một bước"}
Cho $M$ là $k$ tâm của phép khởi tạo k-means++. Khi đó
$$ E \, \varphi(M) \le 8 (\ln k + 2) \, W_k . $$
:::

Ta phát biểu định lý mà không chứng minh, và @exr:kmc-plusplus đi theo chứng minh. Cận này dành cho các điểm khởi tạo trước khi chạy thuật toán Lloyd. Thuật toán Lloyd chỉ có thể làm giảm chi phí, theo phần 1 của @thm:kmc-lloyd-terminates, vì $\varphi$ của các điểm khởi tạo là chi phí của phân hoạch đầu tiên quanh các điểm khởi tạo. Arthur và Vassilvitskii cũng đưa ra dữ liệu mà trên đó thừa số cấp $\log k$ là cần thiết. Không có cận nào như vậy cho khởi tạo đều. Hai nhóm gần nhau và một điểm ở xa có thể làm tỉ số lớn bao nhiêu tùy ý (@chk:kmc-plusplus).

Chứng minh dựa trên hai bổ đề về một cụm $A$ của một phân hoạch tối ưu. Với một tập chỉ số $A$ và các tâm $M$, viết $\varphi_A(M) = \sum_{i \in A} \min_{m \in M} \lVert x_i - m \rVert^2$, phần của $\varphi(M)$ đến từ $A$. Bổ đề thứ nhất xét tâm đầu tiên, được chọn đều.

::: lemma lem:kmc-first-centre (Tâm đầu tiên)
Cho $A$ là một tập chỉ số khác rỗng, và cho $a$ được chọn đều từ $A$. Khi đó $E \, \varphi_A(\{x_a\}) = 2 W(A)$.
:::

::: proof
Theo @eq:kmc-pairs,
$$ E \, \varphi_A(\{x_a\}) = \frac{1}{|A|} \sum_{a \in A} \sum_{i \in A} \lVert x_i - x_a \rVert^2 = 2 W(A) . $$
:::

::: lean lem:kmc-first-centre
:::

Bổ đề thứ hai nói rằng một tâm chọn sau cũng tốt gần bằng như vậy, dù nó được rút theo @eq:kmc-d2 chứ không đều. Với điều kiện lấy mẫu $D^2$ chọn một điểm của $A$, điểm đó là $x_a$ với xác suất $D(x_a)^2 / \sum_{i \in A} D(x_i)^2$.

::: lemma lem:kmc-uncovered-cluster (Một cụm chưa có tâm)
Cho $M$ là một tập tâm và $A$ là một tập chỉ số với $\sum_{i \in A} D(x_i)^2 > 0$. Chọn $a \in A$ với xác suất $D(x_a)^2 / \sum_{i \in A} D(x_i)^2$. Khi đó
$$ E \, \varphi_A(M \cup \{x_a\}) \le 8 W(A) . $$
:::

::: proof
Sau khi $x_a$ gia nhập các tâm, điểm $x_i$ có chi phí $\min \bigl( D(x_i), \lVert x_i - x_a \rVert \bigr)^2$. Cố định $a$. Với mỗi $l \in A$, bất đẳng thức tam giác cho $D(x_a) \le D(x_l) + \lVert x_l - x_a \rVert$, và $(s + t)^2 \le 2 s^2 + 2 t^2$ cho $D(x_a)^2 \le 2 D(x_l)^2 + 2 \lVert x_l - x_a \rVert^2$. Lấy trung bình theo $l \in A$ được
$$ D(x_a)^2 \le \frac{2}{|A|} \sum_{l \in A} D(x_l)^2 + \frac{2}{|A|} \sum_{l \in A} \lVert x_l - x_a \rVert^2 . $$
Đặt $\Sigma = \sum_{l \in A} D(x_l)^2$. Khi đó
$$ E \, \varphi_A(M \cup \{x_a\}) = \sum_{a \in A} \frac{D(x_a)^2}{\Sigma} \sum_{i \in A} \min \bigl( D(x_i), \lVert x_i - x_a \rVert \bigr)^2 . $$
Thay $D(x_a)^2$ bằng cận của nó. Trong phần thứ nhất, chặn giá trị nhỏ nhất bởi $\lVert x_i - x_a \rVert^2$, và trong phần thứ hai bởi $D(x_i)^2$. Phần thứ nhất trở thành $\frac{2}{|A|} \sum_{a \in A} \sum_{i \in A} \lVert x_i - x_a \rVert^2$. Trong phần thứ hai, thừa số $\sum_{i \in A} D(x_i)^2 = \Sigma$ bị triệt tiêu, và nó trở thành $\frac{2}{|A|} \sum_{a \in A} \sum_{l \in A} \lVert x_l - x_a \rVert^2$. Theo @eq:kmc-pairs, mỗi phần bằng $2 \cdot 2 W(A)$, nên tổng không vượt quá $8 W(A)$.
:::

::: lean lem:kmc-uncovered-cluster
:::

Định lý suy ra từ các bổ đề bằng quy nạp theo số cụm tối ưu chưa có tâm. Một lần rút có thể rơi vào một cụm đã có tâm, và những lần rút phí này nhân thừa số 8 với $1 + H_{k-1}$, với số điều hòa $H_{k-1} = 1 + \frac12 + \dots + \frac{1}{k-1} \le 1 + \ln k$. Điều này cho $8 (\ln k + 2)$.

## Một phép thử với tối ưu đã biết

Để so sánh các cách khởi tạo, ta cần dữ liệu có tối ưu đã biết. Dữ liệu mô phỏng của @fig:kmc-plusplus có chín nhóm có số điểm từ 10 đến 50, tăng dần mỗi lần 5 điểm, tổng cộng 270 điểm, phân bố đều trong các đĩa bán kính 1 quanh các điểm $(20 i, 20 j)$ với $i, j = 0, 1, 2$. Các nhóm có $W^* = 130.36$, và hai điểm thuộc hai nhóm khác nhau cách nhau ít nhất $\Delta = 18.13$.

Các nhóm là phân hoạch tối ưu với $k = 9$. Lấy một phân hoạch thành nhiều nhất chín cụm. Nếu mỗi cụm nằm trong một nhóm, thì mỗi nhóm cần một cụm riêng, và phân hoạch chính là các nhóm. Nếu không, có một cụm $C$ chứa điểm của ít nhất hai nhóm. Cho $q$ là số điểm lớn nhất của nó thuộc cùng một nhóm. Có ít nhất $|C|(|C| - q)$ cặp có thứ tự của $C$ đến từ hai nhóm khác nhau, mỗi cặp có bình phương khoảng cách ít nhất $\Delta^2$. Theo @eq:kmc-pairs,
$$ W(C) \ge \frac{1}{2 |C|} \, |C| (|C| - q) \, \Delta^2 \ge \frac{\Delta^2}{2} = 164.41 > W^* . $$

@fig:kmc-plusplus chạy thuật toán Lloyd 100 lần từ các điểm khởi tạo đều và 100 lần từ các điểm khởi tạo k-means++. Các điểm khởi tạo đều đạt tối ưu trong 4 lần chạy. Tỉ số trung bình của chúng so với $W^*$ là 63.56, và tệ nhất là 176.34. Các điểm khởi tạo k-means++ đạt tối ưu trong 94 lần chạy, với tỉ số trung bình 2.16 và tệ nhất 22.57. Các điểm khởi tạo của k-means++ có chi phí trung bình $4.29 W^*$ trước khi thuật toán Lloyd bắt đầu, thấp hơn nhiều so với cận $8 (\ln 9 + 2) = 33.58$ của @thm:kmc-plusplus. Các điểm khởi tạo đều có chi phí trung bình $243.65 W^*$.

::: figure fig:kmc-plusplus {fig=c5-kmc-plusplus width=0.8}
Tỉ số $W / W^*$ của chi phí cuối cùng của thuật toán Lloyd so với tối ưu, cho 100 lần chạy từ các điểm khởi tạo đều và 100 lần chạy từ các điểm khởi tạo k-means++, trên thang lôgarit. Mỗi hộp trải trên nửa giữa của các tỉ số, với trung vị là một đường kẻ và các râu kéo tới tỉ số nhỏ nhất và lớn nhất. Các chấm là 100 tỉ số. Các trung vị là 57.67 và 1.
:::

::: check chk:kmc-plusplus
1. Các tâm hiện có là 0 và 10 trên đường thẳng, và các điểm còn lại là 1, 4 và 9. Hãy tìm xác suất mà lấy mẫu $D^2$ chọn mỗi điểm.
2. Vì sao cận của @thm:kmc-plusplus vẫn đúng sau khi thuật toán Lloyd chạy từ các điểm khởi tạo?
3. Dữ liệu gồm $m$ điểm tại 0, $m$ điểm tại 1 và một điểm tại $L$, với $k = 2$ và $L$ lớn. Hãy tìm $W_2$. Chứng minh rằng hai điểm khởi tạo đều bỏ lỡ điểm tại $L$ với xác suất $(2m - 1)/(2m + 1)$, và khi đó các điểm khởi tạo có chi phí ít nhất $(L - 1)^2$.
:::
