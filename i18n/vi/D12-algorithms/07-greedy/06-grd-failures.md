---
title: "Khi tham lam thất bại"
source: content/D12-algorithms/07-greedy/06-grd-failures.md
source_hash: "ccfb3bd1"
translator: agent
reviewed_by: ""
---

## Đổi tiền bằng đồng xu

Một thu ngân trả một số tiền bằng ít đồng xu nhất có thể. Quy tắc tham lam lấy đồng xu lớn nhất còn vừa, lặp đi lặp lại. Với các đồng xu $1, 5, 10, 25$, quy tắc này tối ưu với mọi số tiền (@exr:grd-coins-us). Với các đồng xu $1, 3, 4$ thì không. Với số tiền 6, nó trả $4 + 1 + 1$, ba đồng xu, nhưng $3 + 3$ chỉ dùng hai. @fig:grd-coins so sánh số đồng xu của tham lam với số nhỏ nhất cho các số tiền từ 1 tới 30. Quy tắc tham lam thua một đồng xu ở bảy số tiền $6, 10, 14, 18, 22, 26, 30$.

::: figure fig:grd-coins {fig=d12-grd-coins width=0.95}
Số đồng xu cho các số tiền từ 1 tới 30 với các đồng xu $1, 3, 4$: quy tắc tham lam (vòng tròn) và số nhỏ nhất (chấm). Hai số khác nhau ở bảy số tiền $6, 10, 14, \dots, 30$, nơi tham lam dùng thêm một đồng xu.
:::

Bước đầu tiên của quy tắc tham lam không an toàn. Với 6, không cách trả tối ưu nào dùng đồng xu 4. Hàm Go `FewestCoins` tìm số nhỏ nhất cho mỗi số tiền từ các số nhỏ nhất cho các số tiền nhỏ hơn. Đây là quy hoạch động, chủ đề của Chương 8.

## Bài toán cái túi

Một tên trộm mang được trọng lượng $W$. Đồ vật $i$ có giá trị $v_i \ge 0$ và trọng lượng $w_i > 0$. Trong bài toán cái túi 0-1, mỗi đồ vật được lấy nguyên vẹn hoặc không lấy, và mục tiêu là giá trị lớn nhất trong trọng lượng $W$. Một quy tắc tham lam tự nhiên lấy các đồ vật theo thứ tự giảm dần của giá trị trên trọng lượng $v_i / w_i$, chừng nào chúng còn vừa. Nó thất bại. Cho $W = 50$ và cho các đồ vật có các giá trị $60, 100, 120$ và các trọng lượng $10, 20, 30$, với các tỉ số $6, 5, 4$. Tham lam lấy hai đồ vật đầu, với giá trị 160. Hai đồ vật cuối có giá trị 220.

Trong bài toán cái túi phân số, tên trộm có thể lấy một phần bất kỳ $x_i \in [0, 1]$ của đồ vật $i$, với trọng lượng $x_i w_i$ và giá trị $x_i v_i$. Bây giờ cùng quy tắc tham lam đó là tối ưu. Nó lấy các đồ vật theo thứ tự giảm dần của $v_i / w_i$, lấy nguyên mỗi đồ vật chừng nào nó còn vừa, và rồi lấy phần của đồ vật tiếp theo vừa lấp đầy cái túi.

::: proposition prop:grd-fractional-knapsack (Bài toán cái túi phân số) {lean="none: chứng minh là một lập luận đổi chỗ trên các phần của đồ vật, và chứng minh này dài"}
Quy tắc tham lam theo $v_i / w_i$ giảm dần cho một giá trị lớn nhất $\sum_i x_i v_i$ dưới các ràng buộc $0 \le x_i \le 1$ và $\sum_i x_i w_i \le W$. Nó chạy trong $O(n \log n)$ bước.
:::

::: proof
Đánh số các đồ vật sao cho $r_1 \ge r_2 \ge \dots \ge r_n$ với các tỉ số $r_i = v_i / w_i$, và đặt $r_{n+1} = 0$. Với một lựa chọn chấp nhận được $x$, cho $y_i = x_i w_i$ là trọng lượng lấy từ đồ vật $i$, và cho $Y_k = y_1 + \dots + y_k$. Giá trị là
$$\sum_{i=1}^n r_i y_i = \sum_{k=1}^n (r_k - r_{k+1}) Y_k,$$
theo phép lấy tổng từng phần. Mỗi thừa số $r_k - r_{k+1}$ ít nhất là 0. Mỗi $Y_k$ nhiều nhất là $\min(W, w_1 + \dots + w_k)$, vì $y_i \le w_i$ và tổng nhiều nhất là $W$. Lựa chọn tham lam làm mỗi $Y_k$ bằng cận này, vì nó lấp đầy cái túi lần lượt bằng các đồ vật $1, 2, \dots$. Vậy nó làm cực đại mỗi số hạng của tổng, và do đó cả giá trị. Phép sắp xếp chiếm phần lớn thời gian.
:::

Bài toán phân số có một bước tham lam an toàn vì một phần của một đồ vật luôn có thể được đổi lấy một phần của một đồ vật tốt hơn. Trong bài toán 0-1, một đồ vật lớn không thể bị chia, và phép trao đổi thất bại. Bài toán cái túi 0-1 là NP-khó (Chương 11), và Chương 8 giải nó bằng quy hoạch động trong $O(nW)$ bước với các trọng lượng nguyên.

## Phủ tập

Một họ tập $S_1, \dots, S_m$ phủ một tập $U$ gồm $n$ phần tử. Bài toán phủ tập tìm số tập ít nhất của họ có hợp bằng $U$. Quy tắc tham lam chọn tập phủ nhiều phần tử chưa được phủ nhất, và lặp lại cho tới khi toàn bộ $U$ được phủ. Nó không nhất thiết tối ưu. Với $U = \{1, \dots, 6\}$ và các tập $A = \{1, 2, 3\}$, $B = \{4, 5, 6\}$ và $C = \{1, 2, 4, 5\}$, tham lam chọn $C$ trước và sau đó cần thêm cả $A$ và $B$, tổng cộng ba tập. Riêng hai tập $A$ và $B$ đã phủ $U$.

Nhưng tham lam không bao giờ cách xa tối ưu. Nếu một phủ tối ưu có $k$ tập, thì phủ tham lam có nhiều nhất $H_n k$ tập, trong đó $H_n = 1 + \frac12 + \dots + \frac1n \le 1 + \ln n$ (@prop:harmonic-log). Cận này cũng đúng khi các tập có trọng số [@chvatal1979]. Bài toán phủ tập là NP-khó, và Chương 11 cho thấy lý do. Không thuật toán thời gian đa thức nào có thể bảo đảm một tỉ số tốt hơn nhiều so với $\ln n$, trừ khi P = NP. C7 Tối ưu tổ hợp và D25 xử lý phép xấp xỉ này và các phép xấp xỉ khác.

Ba câu hỏi giúp đánh giá một quy tắc tham lam. Lựa chọn đầu tiên có an toàn không, theo một lập luận trao đổi? Bài toán còn lại có cùng dạng không? Cấu trúc có phải là một matroid không? Khi câu trả lời là không, các công cụ tiếp theo là quy hoạch động (Chương 8) và xấp xỉ.

::: check chk:grd-failures
1. Tìm số đồng xu của tham lam và số nhỏ nhất cho số tiền 10 với các đồng xu $1, 3, 4$.
2. Giải bài toán cái túi phân số với $W = 50$ và ba đồ vật trong bài.
3. Cho phủ tham lam của $U = \{1, 2, 3, 4\}$ bằng $\{1, 2, 3\}$, $\{1, 4\}$, $\{2, 4\}$ và $\{3\}$.
:::
