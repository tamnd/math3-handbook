---
title: "Bài toán cái túi và tổng tập con"
source: content/D12-algorithms/08-dynamic-programming/04-dyp-knapsack.md
source_hash: "a5a1e959"
translator: agent
reviewed_by: ""
---

## Bài toán cái túi 0-1

Chương 7 đã cho thấy rằng tham lam theo giá trị trên trọng lượng thất bại với bài toán cái túi 0-1, và không bước trao đổi nào sửa được nó (@sec:grd-failures). Một bảng theo các đồ vật và các trọng lượng giải được nó khi các trọng lượng là số nguyên.

::: definition def:dyp-knapsack (Bài toán cái túi)
Trong **bài toán cái túi**, đầu vào là $n$ đồ vật, đồ vật $i$ có trọng lượng nguyên $w_i \ge 1$ và giá trị $v_i \ge 0$, và một sức chứa nguyên $W \ge 0$. Một tập $S$ các đồ vật là *chấp nhận được* nếu $\sum_{i \in S} w_i \le W$. Mục tiêu là một tập chấp nhận được có giá trị $\sum_{i \in S} v_i$ lớn nhất.
:::

::: lean def:dyp-knapsack
:::

Các bài toán con dùng $i$ đồ vật đầu và một sức chứa nhỏ hơn. Cho $K(i, w)$ là giá trị lớn nhất của một tập đồ vật trong số $1, \dots, i$ có tổng trọng lượng nhiều nhất $w$, với $0 \le i \le n$ và $0 \le w \le W$.

::: theorem thm:dyp-knapsack (Bảng của bài toán cái túi)
$K(0, w) = 0$ với mọi $w$. Với $i \ge 1$, $K(i, w) = K(i - 1, w)$ nếu $w_i > w$, và ngược lại
$$
K(i, w) = \max\bigl(K(i - 1, w),\ v_i + K(i - 1, w - w_i)\bigr).
$$
Vậy @alg:dyp-knapsack tìm giá trị tốt nhất $K(n, W)$ và một tập tốt nhất trong $O(nW)$ bước.
:::

::: proof
Khi không có đồ vật nào, chỉ còn tập rỗng, có giá trị 0. Cho $i \ge 1$ và cho $S$ là một tập tốt nhất trong số $1, \dots, i$ với sức chứa $w$. Nếu $i \notin S$, thì $S$ là một tập trong số $1, \dots, i - 1$ với sức chứa $w$, nên giá trị của nó nhiều nhất là $K(i-1, w)$. Nếu $i \in S$, thì $w_i \le w$, và $S \setminus \{i\}$ là một tập trong số $1, \dots, i - 1$ có trọng lượng nhiều nhất $w - w_i$. Vậy giá trị của $S$ nhiều nhất là $v_i + K(i - 1, w - w_i)$. Ngược lại, một tập tốt nhất cho $(i - 1, w)$ là chấp nhận được cho $(i, w)$, và khi $w_i \le w$, một tập tốt nhất cho $(i - 1, w - w_i)$ cùng với đồ vật $i$ cũng chấp nhận được. Vậy $K(i, w)$ là giá trị lớn nhất của các số hạng được phép. Bảng có $(n + 1)(W + 1)$ mục, mỗi mục được tìm trong $O(1)$ bước từ hai mục của hàng phía trên.
:::

::: lean thm:dyp-knapsack
:::

::: algorithm alg:dyp-knapsack (Bài toán cái túi 0-1)
Đầu vào: các trọng lượng $w_1, \dots, w_n \ge 1$, các giá trị $v_1, \dots, v_n \ge 0$ và một sức chứa $W$, tất cả là số nguyên.

1. đặt $K(0, w) = 0$ với $w = 0, \dots, W$
2. với $i = 1, \dots, n$, với $w = 0, \dots, W$: tính $K(i, w)$ theo @thm:dyp-knapsack
3. đặt $w = W$ và $S = \emptyset$; với $i = n, n - 1, \dots, 1$:
4. $\quad$ nếu $K(i, w) \ne K(i - 1, w)$: thêm $i$ vào $S$ và đặt $w = w - w_i$
5. trả về $K(n, W)$ và $S$
:::

Ở bước 4, một thay đổi giá trị từ hàng $i - 1$ sang hàng $i$ có nghĩa là mọi tập tốt nhất cho $(i, w)$ đều lấy đồ vật $i$. Vậy việc đi ngược đi theo một tập tốt nhất, và nó mất $O(n)$ bước.

@fig:dyp-knapsack cho thấy bảng cho năm đồ vật. Hàng cuối là $0, 4, 9, 13, 13, 13, 14, 18, 18, 19, 19$. Tham lam theo giá trị trên trọng lượng lấy các đồ vật 2, 1 và 3, có trọng lượng 7, và sau đó cả đồ vật 4 lẫn đồ vật 5 đều không vừa, nên nó dừng tại giá trị 18. Bảng tìm được 19. Hàm Go `Knapsack` điền cùng bảng đó.

::: figure fig:dyp-knapsack {fig=d12-dyp-knapsack width=0.9}
Bảng $K(i, w)$ cho năm đồ vật với các trọng lượng và giá trị $(1, 4)$, $(2, 9)$, $(4, 5)$, $(5, 3)$, $(6, 6)$ và sức chứa 10. Các ô đậm hơn chứa các giá trị lớn hơn. Việc đi ngược từ $(5, 10)$ lấy một đồ vật tại các ô có màu nhấn, nên tập tốt nhất là các đồ vật 1, 2 và 5, có trọng lượng 9 và giá trị 19.
:::

```go file=examples/D12/dynprog/knapsack.go region=knapsack
k := make([][]int, n+1) // k[i][w] is the best value of the first i items within weight w
for i := range k {
    k[i] = make([]int, c+1)
}
for i := 1; i <= n; i++ {
    it := items[i-1]
    for w := 0; w <= c; w++ {
        k[i][w] = k[i-1][w] // leave item i out
        if it.W <= w {
            k[i][w] = max(k[i][w], k[i-1][w-it.W]+it.V) // or take it
        }
    }
}
```

## Tổng tập con

**Bài toán tổng tập con** hỏi, với các số nguyên dương $a_1, \dots, a_n$ và một đích $t$, liệu có tập con nào của các $a_i$ có tổng $t$ không. Đó là bài toán cái túi với $w_i = v_i = a_i$ và $W = t$, trong đó câu trả lời là có đúng khi $K(n, t) = t$. Một bảng các giá trị chân lý là đủ. Cho $R_i$ là tập các tổng của các tập con của $a_1, \dots, a_i$ nhiều nhất bằng $t$. Khi đó $R_0 = \{0\}$ và $R_i = R_{i-1} \cup \{s + a_i : s \in R_{i-1}\}$, cắt tại $t$. Một mảng gồm $t + 1$ giá trị chân lý chứa $R_i$, nếu vòng lặp theo $s$ chạy đi xuống: khi đó mỗi mục $s - a_i$ mà nó đọc vẫn thuộc $R_{i-1}$.

```go file=examples/D12/dynprog/knapsack.go region=subset-sum
reach := make([]bool, t+1) // reach[s] is true when some subset of the items so far sums to s
reach[0] = true
for _, x := range a {
    for s := t; s >= x; s-- { // downwards, so that each item is used once
        reach[s] = reach[s] || reach[s-x]
    }
}
```

Với $3, 5, 7$, các tổng tới 15 là $0, 3, 5, 7, 8, 10, 12, 15$, nên đích 11 có câu trả lời là không.

## Thời gian giả đa thức

Cận $O(nW)$ trông như một đa thức, nhưng nó không phải là một đa thức theo kích thước của đầu vào. Sức chứa $W$ được viết bằng khoảng $\log_2 W$ bit. Vậy một thể hiện với $n$ đồ vật có trọng lượng dưới $W$ có độ dài khoảng $n \log_2 W$ bit, và $W$ có thể lớn theo hàm mũ của độ dài đó. Với 50 đồ vật và các trọng lượng 60 bit, đầu vào có vài nghìn bit, nhưng bảng có khoảng $50 \cdot 2^{60}$ mục.

::: definition def:dyp-pseudo-polynomial (Thời gian giả đa thức)
Cho đầu vào của một thuật toán chứa các số nguyên, và cho $U$ là giá trị tuyệt đối lớn nhất của các số nguyên này. Thuật toán chạy trong **thời gian giả đa thức** nếu số bước của nó nhiều nhất là một đa thức theo $U$ và độ dài của đầu vào.
:::

::: lean def:dyp-pseudo-polynomial
:::

Bảng của bài toán cái túi và bảng của bài toán tổng tập con chạy trong thời gian giả đa thức. Chúng chạy trong thời gian đa thức khi các số nhỏ, chẳng hạn khi $W \le n^2$, hoặc khi các số được viết ở hệ đơn phân. Chương 12 chứng minh rằng bài toán tổng tập con là NP-đầy đủ. Vậy một thuật toán đa thức cho bài toán tổng tập con theo độ dài nhị phân của đầu vào sẽ cho một thuật toán như vậy cho mọi bài toán trong NP. Bảng không mâu thuẫn với điều này, vì thời gian của nó tăng theo giá trị $t$, không theo số bit của nó (@exr:dyp-subset-sum-pseudo).

::: check chk:dyp-knapsack
1. Điền bảng $K(i, w)$ cho các đồ vật $(2, 3)$, $(3, 4)$, $(4, 5)$ và sức chứa 5.
2. Trong mảng của bài toán tổng tập con, điều gì hỏng nếu vòng lặp theo $s$ chạy đi lên? Thử $a_1 = 2$ và $t = 4$.
3. Bảng các số Fibonacci trong @sec:dyp-subproblems có đa thức theo độ dài của đầu vào $n$ không?
:::
