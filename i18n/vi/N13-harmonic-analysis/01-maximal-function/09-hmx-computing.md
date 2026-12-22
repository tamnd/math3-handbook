---
title: "Tính toán"
source: content/N13-harmonic-analysis/01-maximal-function/09-hmx-computing.md
source_hash: "b8b61801"
translator: agent
reviewed_by: ""
---

Một bảng $a_0, \dots, a_{N-1}$ các số $a_j \ge 0$ biểu diễn hàm bậc thang $f$ có giá trị $a_j$ trên $[j, j + 1)$ và $0$ ngoài $[0, N)$. Ta tính $M_d f$ và tập $\{M_+ f > \alpha\}$ từ các công thức chính xác, trong thời gian tỉ lệ với $N$.

## Hàm cực đại nhị phân

Cho $N = 2^m$. Các khoảng nhị phân trong $[0, N)$ có độ dài ít nhất $1$ tạo thành một cây nhị phân với $2N - 1$ nút: gốc là $[0, N)$, và các lá là $N$ bậc. Tại mỗi lá, định nghĩa đòi hỏi giá trị lớn nhất của các trung bình trên lá đó và trên $m$ nút phía trên nó. Hai lá có chung phần lớn các nút của chúng. Vậy ta đi lên cây một lần để tính các trung bình và đi xuống một lần để tính các giá trị lớn nhất.

::: algorithm alg:hmx-dyadic (Hàm cực đại nhị phân của một bảng)
1. đầu vào: các số $a_0, \dots, a_{N-1} \ge 0$ với $N = 2^m$
2. cho $t_{N + j} = a_j$ với $j = 0, \dots, N - 1$
3. với $i = N - 1, \dots, 1$, cho $t_i = \frac12 (t_{2i} + t_{2i+1})$
4. với $i = 2, \dots, 2N - 1$, cho $t_i = \max(t_i, t_{\lfloor i/2 \rfloor})$
5. trả về $t_N, \dots, t_{2N-1}$, các giá trị của $M_d f$ trên các bậc
:::

Nút $i$ có các con $2i$ và $2i + 1$ và cha $\lfloor i/2 \rfloor$. Sau bước 3, $t_i$ là trung bình trên nút $i$. Sau bước 4 nó là trung bình lớn nhất trên nút này và mọi nút phía trên nó, vì cha được xét trước các con. Các khoảng lớn hơn $[0, N)$ không có trung bình lớn hơn, và các khoảng ngắn hơn $1$ có trung bình bằng trung bình của bậc chứa chúng, nên chúng không làm thay đổi gì.

```go file=examples/N13/maximal/maximal.go region=dyadic
n := len(a)
t := make([]float64, 2*n)
copy(t[n:], a)
for i := n - 1; i >= 1; i-- {
    t[i] = (t[2*i] + t[2*i+1]) / 2
}
for i := 2; i < 2*n; i++ {
    t[i] = math.Max(t[i], t[i/2])
}
return t[n:]
```

Với bảng $0, 0, 1, 4, 0, 0, 3, 0$ các trung bình trên các cặp là $0, \frac52, 0, \frac32$, trên các nửa là $\frac54$ và $\frac34$, và trên toàn bộ là $1$. Kết quả là $\frac54, \frac54, \frac52, 4, 1, 1, 3, \frac32$. Ở độ cao $2$ tập $\{M_d f > 2\}$ là $[2, 4) \cup [6, 7)$ có độ dài $3$, và $\int f = 8$ trên nó. Cận yếu nói rằng $2 \cdot 3 \le 8$.

## Tập nằm trong bóng

Với $\{M_+ f > \alpha\}$ ta dùng hàm $F(x) = \int_0^x f \, dy - \alpha x$ của @lem:hmx-rising-sun. Nó tuyến tính trên mỗi bậc với độ dốc $a_j - \alpha$. Ta đi từ phải sang trái và giữ giá trị lớn nhất $T$ của $F$ trên phần đã đi qua. Một điểm của $[j, j + 1)$ nằm trong bóng nếu có một điểm ở bên phải nó trong bậc này cao hơn, hoặc nếu $F(x) < T$.

::: algorithm alg:hmx-rising-sun (Tập $\{M_+ f > \alpha\}$ của một bảng)
1. đầu vào: các số $a_0, \dots, a_{N-1} \ge 0$ và $\alpha > 0$
2. cho $F_0 = 0$ và $F_{j+1} = F_j + a_j - \alpha$ với $j = 0, \dots, N - 1$, và cho $T = F_N$
3. với $j = N - 1, \dots, 0$: cho $s = 0$ nếu $a_j > \alpha$ hoặc $F_j < T$, và nếu không thì $s = \min\big( 1, \frac{F_j - T}{\alpha - a_j} \big)$. Phần của tập trong bậc này là $(j + s, j + 1)$, sai khác nhiều nhất điểm $j$. Sau đó thay $T$ bằng $\max(T, F_j)$
4. phần của tập ở bên trái $0$ là $(-\frac{T}{\alpha}, 0)$
:::

Trong bước 3, độ dốc $a_j - \alpha \le 0$ nghĩa là $F$ đi xuống trên bậc này, từ $F_j$, và nó thấp hơn $T$ sau độ dài $\frac{F_j - T}{\alpha - a_j}$. Với $F_j = T$ và $a_j = \alpha$ thương được hiểu là $1$, vì khi đó $F$ không đổi trên bậc này. Ở bên phải $N$ hàm $F$ đi xuống, nên không có điểm nào ở đó nằm trong bóng. Ở bên trái $0$ ta có $F(x) = -\alpha x$, và số này nhỏ hơn $T$ với $x > -\frac{T}{\alpha}$.

Với cùng bảng đó và $\alpha = 2$, hàm `RisingSun` của gói tìm ra hai bóng của @fig:hmx-rising-sun. Các kiểm thử kiểm tra đẳng thức @eq:hmx-rising-sun cho các bảng ngẫu nhiên tới $12$ chữ số. Tập của $M_-$ có được từ bảng theo thứ tự ngược lại. Theo @eq:hmx-uncentred-line hợp của hai tập là $\{\widetilde{M}f > \alpha\}$.

Hàm có tâm không có đẳng thức nào như vậy, và ta tính các giá trị của nó tại từng điểm. Trung bình trên $(x - r, x + r)$ đơn điệu theo $r$ giữa hai bán kính mà tại đó $x - r$ hoặc $x + r$ là số nguyên. Vậy $Mf(x)$ là số lớn nhất trong nhiều nhất $N + 2$ trung bình. @exr:hmx-compute dùng điều này.

::: check chk:hmx-computing
1. Áp dụng @alg:hmx-dyadic cho bảng $2, 0, 0, 6$.
2. Áp dụng @alg:hmx-rising-sun cho bảng $3$ với $N = 1$ và $\alpha = 1$. Kiểm tra đẳng thức.
3. @alg:hmx-dyadic dùng bao nhiêu phép cộng và phép so sánh với $N = 2^m$?
:::
