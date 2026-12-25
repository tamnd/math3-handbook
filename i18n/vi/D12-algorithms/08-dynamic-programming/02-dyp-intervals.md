---
title: "Lập lịch khoảng có trọng số"
source: content/D12-algorithms/08-dynamic-programming/02-dyp-intervals.md
source_hash: "fb7ff7c2"
translator: agent
reviewed_by: ""
---

## Giá trị trên các yêu cầu

Chương 7 đã chọn một tập lớn nhất các khoảng rời nhau theo thời điểm kết thúc sớm nhất (@alg:grd-interval-scheduling). Bây giờ mỗi yêu cầu $j$ có một giá trị $v_j > 0$, chẳng hạn tiền thuê mà nó trả, và giảng đường muốn tổng giá trị lớn nhất. Đầu vào là $n$ khoảng nửa mở $[s_j, f_j)$ với các giá trị $v_j$, và mục tiêu là một tập các khoảng đôi một rời nhau có tổng giá trị lớn nhất.

Không có quy tắc tham lam nào được biết là đúng. @fig:dyp-weighted-intervals cho thấy tám yêu cầu. Thời điểm kết thúc sớm nhất lấy các yêu cầu 1, 4 và 6, với giá trị $7 + 6 + 3 = 16$. Giá trị lớn nhất trước lấy 2 và sau đó 8, lại là 16. Tập tốt nhất là $\{1, 4, 8\}$ với giá trị 20. Một lựa chọn trông tốt lúc đầu có thể chặn một yêu cầu về sau có giá trị cao, và chỉ một phép so sánh hai trường hợp mới phân định được.

::: figure fig:dyp-weighted-intervals {fig=d12-dyp-weighted-intervals width=0.95}
Tám yêu cầu, được đánh số theo thời điểm kết thúc, với các giá trị $v_j$. Một đường nét đứt nối điểm bắt đầu của yêu cầu $j$ với điểm cuối của yêu cầu $p(j)$, yêu cầu cuối cùng kết thúc không muộn hơn $s_j$. Các cột cho $v_j$, $p(j)$ và $\mathrm{OPT}(j)$. Tập tốt nhất $\{1, 4, 8\}$, có màu nhấn, có giá trị 20.
:::

## Hệ thức truy hồi

Đánh số các yêu cầu sao cho $f_1 \le f_2 \le \dots \le f_n$. Với mỗi $j$, cho $p(j)$ là $i < j$ lớn nhất với $f_i \le s_j$, hoặc 0 nếu không có. Các yêu cầu $1, \dots, p(j)$ đúng là các yêu cầu trước $j$ kết thúc không muộn hơn thời điểm bắt đầu của $j$, vì các thời điểm kết thúc tăng dần. Cho $\mathrm{OPT}(j)$ là giá trị lớn nhất của một tập các yêu cầu rời nhau trong số $1, \dots, j$, với $\mathrm{OPT}(0) = 0$. Các bài toán con là $n + 1$ tiền tố.

::: proposition prop:dyp-weighted-intervals (Hệ thức truy hồi cho các khoảng có trọng số)
Với $j = 1, \dots, n$,
$$
\mathrm{OPT}(j) = \max\bigl(\mathrm{OPT}(j - 1),\ v_j + \mathrm{OPT}(p(j))\bigr).
$$
:::

::: proof
Cả hai số hạng là giá trị của các tập trong số $1, \dots, j$. Một tập cho $\mathrm{OPT}(j - 1)$ là một tập như vậy. Một tập tốt nhất trong số $1, \dots, p(j)$, cùng với $j$, là một tập khác, vì mọi yêu cầu của nó kết thúc không muộn hơn $s_j$. Vậy $\mathrm{OPT}(j)$ ít nhất bằng giá trị lớn nhất này.

Với chiều kia, cho $O$ là một tập tốt nhất trong số $1, \dots, j$. Nếu $j \notin O$, thì $O$ nằm trong $1, \dots, j - 1$, và giá trị của nó nhiều nhất là $\mathrm{OPT}(j - 1)$. Nếu $j \in O$, lấy một yêu cầu khác bất kỳ $i \in O$. Khi đó $i < j$, nên $f_i \le f_j$. Hai yêu cầu rời nhau, nên $f_i \le s_j$ hoặc $f_j \le s_i$. Trường hợp thứ hai sẽ cho $f_j \le s_i < f_i \le f_j$, điều này sai. Vậy $f_i \le s_j$ và $i \le p(j)$. Do đó $O \setminus \{j\}$ là một tập trong số $1, \dots, p(j)$, giá trị của nó nhiều nhất là $\mathrm{OPT}(p(j))$, và giá trị của $O$ nhiều nhất là $v_j + \mathrm{OPT}(p(j))$.
:::

::: lean prop:dyp-weighted-intervals
:::

Chứng minh có dạng của mọi chứng minh trong chương này. Yêu cầu cuối cùng hoặc nằm trong một nghiệm tối ưu hoặc không. Trong mỗi trường hợp, phần còn lại của nghiệm là một nghiệm của một bài toán con, và nó phải là một nghiệm tối ưu, nếu không một nghiệm tốt hơn có thể thay thế nó.

::: algorithm alg:dyp-weighted-intervals (Lập lịch khoảng có trọng số)
Đầu vào: các yêu cầu $[s_j, f_j)$ với các giá trị $v_j > 0$.

1. sắp xếp các yêu cầu sao cho $f_1 \le \dots \le f_n$
2. với $j = 1, \dots, n$: tìm $p(j)$ bằng tìm kiếm nhị phân cho $s_j$ trong số $f_1, \dots, f_{j-1}$
3. đặt $M[0] = 0$, và với $j = 1, \dots, n$ đặt $M[j] = \max(M[j-1], v_j + M[p(j)])$
4. đặt $j = n$ và $A = \emptyset$; chừng nào $j > 0$:
5. $\quad$ nếu $v_j + M[p(j)] \ge M[j - 1]$: thêm $j$ vào $A$ và đặt $j = p(j)$
6. $\quad$ ngược lại đặt $j = j - 1$
7. trả về $M[n]$ và $A$
:::

Phép sắp xếp và $n$ lần tìm kiếm nhị phân mất $O(n \log n)$ bước. Bảng và việc đi ngược mất $O(n)$ bước, vì mỗi mục dùng hai mục trước đó. Trong @fig:dyp-weighted-intervals, bảng là $7, 9, 9, 13, 13, 16, 18, 20$. Việc đi ngược bắt đầu tại $j = 8$: $v_8 + M[4] = 7 + 13 = 20 \ge 18$, nên yêu cầu 8 được chọn và $j = p(8) = 4$. Sau đó $6 + M[1] = 13 \ge 9$, nên 4 được chọn và $j = 1$, và $7 + 0 \ge 0$ đưa 1 vào. Tập là $\{1, 4, 8\}$.

Hàm Go `WeightedIntervals` sắp xếp các chỉ số theo thời điểm kết thúc và tìm $p(j)$ bằng `sort.Search`. Đoạn mã là bảng và việc đi ngược.

```go file=examples/D12/dynprog/intervals.go region=weighted-intervals
opt := make([]int, n+1) // opt[j] is the best value of the first j jobs
for j := 1; j <= n; j++ {
    opt[j] = max(opt[j-1], jobs[idx[j-1]].V+opt[p[j]])
}
var chosen []int
for j := n; j > 0; { // walk back through the table
    if jobs[idx[j-1]].V+opt[p[j]] >= opt[j-1] { // job j is in an optimal set
        chosen = append(chosen, idx[j-1])
        j = p[j]
    } else {
        j--
    }
}
```

Việc đi ngược là đúng nhờ chứng minh của @prop:dyp-weighted-intervals. Nếu $v_j + M[p(j)] \ge M[j-1]$, thì một tập tốt nhất nào đó trong số $1, \dots, j$ chứa $j$, và phần còn lại của nó là một tập tốt nhất trong số $1, \dots, p(j)$. Ngược lại, không tập tốt nhất nào chứa $j$. Vậy không cần một bảng thứ hai cho các lựa chọn: việc đi ngược so sánh lại cùng hai số đó.

## Bình phương tối thiểu từng đoạn

Cùng các bài toán con đó giải một bài toán khớp đường cong. Các điểm $(x_1, y_1), \dots, (x_n, y_n)$ với $x_1 < \dots < x_n$ cần được khớp bằng một đường cong gồm các đoạn thẳng. Mỗi đoạn khớp một dãy các điểm liên tiếp bằng bình phương tối thiểu và thêm một mức phạt $c > 0$. Với $e(i, j)$ là sai số bình phương nhỏ nhất của một đường thẳng qua các điểm $i, \dots, j$, chi phí tốt nhất của $j$ điểm đầu thỏa mãn
$$
\mathrm{OPT}(j) = \min_{1 \le i \le j} \bigl(e(i, j) + c + \mathrm{OPT}(i - 1)\bigr), \qquad \mathrm{OPT}(0) = 0,
$$
vì đoạn cuối cùng phủ các điểm $i, \dots, j$ với một $i$ nào đó. Ở đây mỗi bài toán con xét $j$ lựa chọn, không phải hai. Khi $n(n+1)/2$ sai số $e(i, j)$ đã biết, bảng mất $O(n^2)$ bước theo @prop:dyp-memo-cost.

::: check chk:dyp-intervals
1. Các yêu cầu $[0, 3)$, $[2, 5)$, $[4, 7)$, $[6, 9)$ có các giá trị $2, 5, 3, 5$. Tìm $p(j)$, bảng và một tập tốt nhất.
2. Tại sao @alg:dyp-weighted-intervals sắp xếp theo thời điểm kết thúc mà không theo thời điểm bắt đầu?
3. Với mọi giá trị $v_j = 1$, việc đi ngược có cho cùng tập như @alg:grd-interval-scheduling không?
:::
