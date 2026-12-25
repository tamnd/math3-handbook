---
title: "Tổng tập con, cái túi và phân hoạch"
source: content/D12-algorithms/12-cook-levin/07-ckl-subset-sum.md
source_hash: "f87bbf33"
translator: agent
reviewed_by: ""
---

## Chữ số làm khối ghép

[[subset-sum-problem|Bài toán tổng tập con]] của Chương 8 hỏi có một số số trong các số nguyên dương $a_1, \dots, a_k$ có tổng bằng $t$ không. Các khối ghép của nó là các chữ số. Phép quy dẫn từ 3-SAT viết các số trong cơ số 10, với một chữ số cho mỗi biến và một chữ số cho mỗi mệnh đề tuyển. Cho $\varphi$ có các biến $x_1, \dots, x_n$ và các mệnh đề tuyển $C_1, \dots, C_m$.

1. Với mỗi biến $x_i$ có hai số, $y_i$ cho $x_i = 1$ và $z_i$ cho $x_i = 0$. Cả hai có chữ số 1 ở vị trí của $x_i$. Ngoài ra, $y_i$ có chữ số 1 ở vị trí của mỗi mệnh đề tuyển chứa $x_i$, và $z_i$ ở vị trí của mỗi mệnh đề tuyển chứa $\neg x_i$.
2. Với mỗi mệnh đề tuyển $C_j$ có hai số bù $g_j$ và $h_j$, với chữ số 1 ở vị trí của $C_j$.
3. Đích $t$ có chữ số 1 ở vị trí của mỗi biến và 3 ở vị trí của mỗi mệnh đề tuyển.

Mọi chữ số khác bằng 0. Ở mỗi vị trí có nhiều nhất năm số có chữ số 1: hai số cho một biến, và ba literal và hai số bù cho một mệnh đề tuyển. Vậy không tổng nào của các số này có nhớ từ một vị trí sang vị trí tiếp theo, và một tổng bằng $t$ khi và chỉ khi nó bằng $t$ ở mọi vị trí. @fig:ckl-subset-sum cho thấy các số cho hai mệnh đề tuyển đầu tiên của ví dụ xuyên suốt.

::: figure fig:ckl-subset-sum {fig=d12-ckl-subset-sum width=0.85}
Các số cho $C_1 = (x_1 \vee \neg x_2 \vee x_3)$ và $C_2 = (\neg x_1 \vee x_2 \vee x_3)$, một chữ số cho mỗi biến và mỗi mệnh đề tuyển. Các hàng được tô sáng, cho $x_1 = x_2 = 1$ và $x_3 = 0$, cùng với cả bốn số bù, có tổng bằng đích 11133.
:::

::: theorem thm:ckl-subset-sum (Tổng tập con là NP-đầy đủ) {lean="none: chứng minh là một phép quy dẫn từ 3-SAT với các số được viết theo từng chữ số, và chứng minh này dài"}
$\varphi$ thỏa được khi và chỉ khi có một số số trong các số ở trên có tổng bằng $t$. Vậy SUBSET-SUM là NP-đầy đủ.
:::

::: proof
SUBSET-SUM thuộc NP theo Chương 11. Cho một phép gán thỏa mãn $\varphi$. Chọn $y_i$ nếu $x_i = 1$ và $z_i$ nếu $x_i = 0$. Khi đó mỗi vị trí biến có tổng 1. Vị trí của $C_j$ có tổng bằng số literal đúng của $C_j$, là 1, 2 hoặc 3. Thêm 2, 1 hoặc 0 số bù của $C_j$ để đạt 3.

Ngược lại, cho một tập các số có tổng bằng $t$. Không có nhớ, nên mỗi vị trí có tổng do $t$ cho. Vị trí của $x_i$ có tổng 1, nên tập chứa đúng một trong $y_i$ và $z_i$, và điều này xác định một phép gán. Vị trí của $C_j$ có tổng 3, và các số bù góp nhiều nhất 2 vào đó. Vậy ít nhất một $y_i$ hoặc $z_i$ được chọn có chữ số 1 ở vị trí của $C_j$, nghĩa là phép gán làm một literal của $C_j$ đúng.

Có $2n + 2m$ số, mỗi số có $n + m$ chữ số, nên thể hiện có $O((n + m)^2)$ chữ số và được viết ra trong thời gian đa thức.
:::

```go file=examples/D12/sat/reduce.go region=three-sat-to-subset-sum
n, m := f.N, len(f.Clauses)
pow := make([]int64, n+m) // the clause j has the digit j, the variable i the digit m+i
pow[0] = 1
for d := 1; d < n+m; d++ {
    pow[d] = 10 * pow[d-1]
}
var nums []int64
var target int64
for i := range n {
    yes, no := pow[m+i], pow[m+i] // x_i true, x_i false
    for j, c := range f.Clauses {
        for _, l := range c {
            if l == Pos(i) {
                yes += pow[j]
            }
            if l == Neg(i) {
                no += pow[j]
            }
        }
    }
    nums = append(nums, yes, no)
    target += pow[m+i]
}
for j := range m {
    nums = append(nums, pow[j], pow[j]) // two slack numbers for each clause
    target += 3 * pow[j]
}
return nums, target
```

Các phép kiểm thử kiểm tra phép quy dẫn bằng một phép tìm kiếm trên mọi tập con. Chú ý kích thước của đích: nó có $n + m$ chữ số, nên $t \ge 10^{n+m-1}$. Trên các thể hiện này bảng của Chương 8, với $O(kt)$ bước, tốn thời gian mũ. Vậy @thm:ckl-subset-sum không mâu thuẫn với thuật toán [[pseudo-polynomial-time|giả đa thức]] (@def:dyp-pseudo-polynomial). Tính khó cần các số có nhiều chữ số. Nếu các số được viết ở dạng đơn phân, hoặc bị chặn bởi một đa thức theo $k$, bảng chạy trong thời gian đa thức. @fig:ckl-pseudo-polynomial so sánh hai loại cận.

::: figure fig:ckl-pseudo-polynomial {fig=d12-ckl-pseudo-polynomial width=0.85}
Số bước của bảng tổng tập con, $n \cdot 2^b$ với $n = 20$ số $b$ bit, so với kích thước $n b$ của đầu vào và bình phương của nó, trên thang lôgarit. Bảng chạy nhanh khi $b$ vào khoảng $\log_2 n$ và chậm khi $b$ tăng như $n$.
:::

Các bài toán khác của chương này vẫn là NP-đầy đủ khi mọi số trong chúng đều nhỏ. Các bài toán như vậy được gọi là NP-đầy đủ theo nghĩa mạnh [@garey1979]. Tổng tập con không thuộc loại này, trừ khi $\mathrm{P} = \mathrm{NP}$, vì bảng của nó chạy trong thời gian đa thức với các số nhỏ.

## Cái túi và phân hoạch

**Bài toán phân hoạch** hỏi các số nguyên dương $a_1, \dots, a_k$ có thể chia thành hai tập có tổng bằng nhau không.

::: corollary cor:ckl-knapsack-partition (Cái túi và phân hoạch) {lean="none: chứng minh cần tính NP-đầy đủ của bài toán tổng tập con, mà thư viện này chưa phát biểu"}
Dạng quyết định của [[knapsack-problem|bài toán cái túi]] (@def:dyp-knapsack), “có một tập khả thi có giá trị ít nhất $V$ không?”, và PARTITION là NP-đầy đủ.
:::

::: proof
Cả hai đều thuộc NP. Với cái túi, ánh xạ một thể hiện $a_1, \dots, a_k$, $t$ của SUBSET-SUM thành các đồ vật với $w_i = v_i = a_i$, sức chứa $W = t$ và $V = t$. Một tập khả thi có giá trị ít nhất $t$ có trọng lượng nhiều nhất $t$ và giá trị ít nhất $t$, và trọng lượng bằng giá trị, nên tổng của nó là $t$.

Với phân hoạch, cho $S = a_1 + \dots + a_k$. Nếu $t > S$, câu trả lời là không, nên ánh xạ thể hiện thành thể hiện không cố định $1, 2$. Ngược lại thêm hai số $p = 2S - t$ và $q = S + t$. Tổng mới là $4S$, nên mỗi phía của một phân hoạch có tổng $2S$. Vì $p + q = 3S > 2S$, các số $p$ và $q$ nằm ở hai phía khác nhau. Phía của $p$ có tổng $2S$ khi và chỉ khi các số còn lại của nó có tổng bằng $t$. Vậy thể hiện mới có một phân hoạch khi và chỉ khi có một số số trong các $a_i$ có tổng bằng $t$.
:::

::: check chk:ckl-subset-sum
1. Viết các số và đích cho mệnh đề tuyển duy nhất $(x_1 \vee x_2 \vee \neg x_3)$.
2. Vì sao phép dựng dùng cơ số 10 mà không dùng cơ số 2?
3. Áp dụng phép quy dẫn về phân hoạch cho các số 3, 5, 7 và đích 10.
:::
