---
title: Bổ đề Urysohn
source: content/G1-topology/07-urysohn-tietze/02-ury-lemma.md
source_hash: "fd235318"
translator: agent
reviewed_by: ""
---

Một không gian chuẩn tắc cho ta từng tập mở một: theo phần 2 của @prop:sax-regular-nbhd, một tập đóng $F$ nằm trong một tập mở $W$ có một tập mở $V$ với $F \subseteq V \subseteq \overline{V} \subseteq W$. Ta dùng bước này lần lượt cho từng số hữu tỉ nhị phân.

::: theorem thm:ury-urysohn (Bổ đề Urysohn)
Cho $A$ và $B$ là hai tập đóng rời nhau của một không gian chuẩn tắc $X$. Khi đó có một hàm liên tục $f \colon X \to [0, 1]$ với $f = 0$ trên $A$ và $f = 1$ trên $B$.
:::

::: proof
Cho $D_n$ là tập các số $k/2^n$ với $0 \le k \le 2^n$, và $D$ là hợp của các $D_n$. Ta chọn các tập mở $U_r$ với $r \in D_0$, rồi với $r \in D_1$, và cứ thế, sao cho
$$ A \subseteq U_0, \qquad U_1 = X \setminus B, \qquad \overline{U_r} \subseteq U_s \quad \text{với } r < s . $$
Với $D_0 = \{ 0, 1 \}$, đặt $U_1 = X \setminus B$. Nó mở và chứa tập đóng $A$, nên bước ở trên cho một tập mở $U_0$ với $A \subseteq U_0 \subseteq \overline{U_0} \subseteq U_1$.

Giả sử các tập cho $D_{n-1}$ đã được chọn. Một điểm mới của $D_n$ có dạng $r = (2k + 1)/2^n$, và nó nằm giữa hai điểm kề $r^- = k/2^{n-1}$ và $r^+ = (k + 1)/2^{n-1}$ trong $D_{n-1}$. Tập đóng $\overline{U_{r^-}}$ nằm trong tập mở $U_{r^+}$, nên bước đó cho một tập mở $U_r$ với
$$ \overline{U_{r^-}} \subseteq U_r \subseteq \overline{U_r} \subseteq U_{r^+} . $$
Giờ $\overline{U_r} \subseteq U_s$ đúng với mỗi cặp điểm kề $r < s$ trong $D_n$. Với $r < s$ bất kỳ trong $D_n$, cho $r'$ là điểm kề bên phải của $r$. Khi đó $\overline{U_r} \subseteq U_{r'}$, và $U_{r'} \subseteq U_s$ vì các tập lớn dần dọc theo $D_n$. Vậy điều kiện đúng với mọi cặp trong $D_n$.

Các tập $(U_r)_{r \in D}$ thỏa các điều kiện của @lem:ury-family, nên hàm $f$ của bổ đề liên tục. Trên $A \subseteq U_0$ ta có $f \le 0$, nên $f = 0$. Một điểm của $B$ không thuộc $U_1$, nên tại đó $f \ge 1$, và $f = 1$.
:::

::: lean thm:ury-urysohn
:::

Chứng minh đưa ra một lựa chọn ở mỗi bước, tổng cộng đếm được lựa chọn. @fig:ury-dyadic cho thấy các tập sau bước thứ nhất và sau bước thứ ba, cho hai đĩa trong mặt phẳng.

::: figure fig:ury-dyadic {fig=g1-ury-dyadic width=0.95}
Các tập mở $U_r$ của chứng minh cho hai đĩa $A$ và $B$. (a) Sau bước thứ nhất: $U_0$ quanh $A$, $U_{1/2}$ là nửa mặt phẳng bên trái, và $U_1 = X \setminus B$. (b) Sau bước thứ ba: chín tập ứng với mẫu số $8$, các tập của bước cuối vẽ nét đứt. Mỗi đường cong bao một tập chứa bao đóng của tập nằm bên trong nó. Trong hình, các tập là các tập mức của hàm mêtric của @sec:ury-metric.
:::

Một hàm cho bởi bổ đề Urysohn là một *hàm Urysohn* cho $A$ và $B$. Nó còn xa mới là duy nhất. Khi $X$ là một không gian mêtric, hàm của @prop:mcont-urysohn là một hàm như vậy, và @fig:ury-surface cho thấy đồ thị của nó trên mặt phẳng. Không phải lúc nào ta cũng đòi được đúng $f^{-1}(0) = A$: nếu điều đó đúng, thì $A$ là giao của các tập mở $f^{-1}([0, 1/n))$, mà một tập đóng không nhất thiết là một giao đếm được của các tập mở.

::: figure fig:ury-surface {fig=g1-ury-surface width=0.9}
Đồ thị của hàm Urysohn $d(x, A)/(d(x, A) + d(x, B))$ cho hai đĩa của @fig:ury-dyadic, dưới dạng một mặt trên mặt phẳng. Nó phẳng ở độ cao $0$ trên $A$ và ở độ cao $1$ trên $B$. Ba đường cong trên nó nằm phía trên biên của $U_{1/4}$, $U_{1/2}$ và $U_{3/4}$ của @fig:ury-dyadic.
:::

Bổ đề có một mệnh đề đảo, nên sự tồn tại của các hàm Urysohn là một dạng khác của tính chuẩn tắc.

::: proposition prop:ury-converse (Hàm cho tính chuẩn tắc)
Cho $X$ là một không gian $T_1$ trong đó hai tập đóng rời nhau bất kỳ $A$ và $B$ có một hàm liên tục $f \colon X \to [0, 1]$ với $f = 0$ trên $A$ và $f = 1$ trên $B$. Khi đó $X$ chuẩn tắc.
:::

::: lean prop:ury-converse
:::

Chứng minh ngắn, và @exr:ury-converse-proof yêu cầu bạn viết nó.

## Cách dựng trên một lưới

Chứng minh có thể chạy trên máy tính nếu không gian là một lưới điểm ảnh. Hai điểm ảnh là kề nhau khi chúng khác nhau nhiều nhất $1$ ở mỗi tọa độ. Bao đóng của một tập thêm vào các điểm kề của các điểm ảnh của nó, và $P$ nằm hẳn bên trong $Q$ khi bao đóng của $P$ nằm trong $Q$. Đây là dạng lưới của $\overline{U_r} \subseteq U_s$. Với bước chuẩn tắc, chương trình lấy các điểm ảnh gần $P$ hơn gần phần bù của $Q$, tức là tập $\{ g < \tfrac12 \}$ của @cor:mcont-closed-sets trên một lưới.

::: algorithm alg:ury-dyadic (Cách dựng nhị phân trên một lưới)
1. cho các tập điểm ảnh $A$ và $B$ và một độ sâu $n$
2. $U_0 \gets$ bao đóng của $A$; $U_{2^n} \gets$ phần bù của $B$
3. với $k = 1$ đến $n$, với $s = 2^{n-k}$
4. | với mỗi bội lẻ $i$ của $s$ nhỏ hơn $2^n$
5. | | $U_i \gets$ các điểm ảnh gần $U_{i-s}$ hơn gần phần bù của $U_{i+s}$
6. | | nếu $U_{i-s}$ không nằm hẳn bên trong $U_i$, hoặc $U_i$ không nằm hẳn bên trong $U_{i+s}$: thất bại
7. trả về $f(x) = i/2^n$ với $i$ nhỏ nhất có $x \in U_i$, hoặc $f(x) = 1$ nếu không có chỉ số nào như vậy
:::

Ở đây $U_i$ là tập của số hữu tỉ nhị phân $i/2^n$. Vòng lặp của gói Go là:

```go file=examples/G1/urysohn/urysohn.go region=dyadic
for k := 1; k <= n; k++ {
    step := m >> k // the new sets have odd multiples of step
    for i := step; i < m; i += 2 * step {
        u[i], ok = g.Between(u[i-step], u[i+step])
        if !ok {
            return nil, nil, fmt.Errorf("depth %d is too fine for the grid", k)
        }
    }
}
```

Kết quả có một dạng lưới của tính liên tục. Nếu $x \in U_i$ và $y$ là một điểm kề của $x$, thì $y \in \overline{U_i} \subseteq U_{i+1}$. Vậy hai điểm kề nhau khác nhau nhiều nhất một bước $1/2^n$, và các phép kiểm thử của gói kiểm tra điều này. @fig:ury-opening cho thấy kết quả ở độ sâu $3$. Trên lưới này cách dựng chạy được đến độ sâu $4$ và thất bại ở độ sâu $5$, khi khe giữa hai tập trở nên quá hẹp để chứa một tập ở giữa. Trong một không gian chuẩn tắc điều này không bao giờ xảy ra, vì tính chuẩn tắc cho chỗ cho một tập mới ở mỗi bước.

::: check chk:ury-lemma
1. Trong chứng minh, những tập nào được chọn ở bước thứ hai, cho $D_2$?
2. Cho $X = [0, 3]$, $A = [0, 1]$ và $B = [2, 3]$. Hãy cho các tập mở $U_r$, $r \in D$, thỏa các điều kiện của chứng minh, và hàm mà chúng xác định.
3. Trên một lưới hữu hạn, vì sao @alg:ury-dyadic phải thất bại khi $n$ lớn?
:::
