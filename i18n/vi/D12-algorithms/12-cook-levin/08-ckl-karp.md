---
title: "Danh sách của Karp và các bài toán khó trong thực tế"
source: content/D12-algorithms/12-cook-levin/08-ckl-karp.md
source_hash: "c9f508eb"
translator: agent
reviewed_by: ""
---

## Cây các phép quy dẫn

Bài báo năm 1972 của R. M. Karp liệt kê 21 bài toán và chứng minh mỗi bài toán là NP-đầy đủ bằng một chuỗi phép quy dẫn từ tính thỏa được [@karp1972]. Danh sách chứa hầu hết các bài toán của chương này: tính thỏa được với nhiều nhất ba literal trong mỗi mệnh đề tuyển, clique, phủ đỉnh, sắc số, chu trình Hamilton có hướng và vô hướng, một dạng của bài toán cái túi, và phân hoạch. Nó cũng chứa phủ tập, phủ chính xác, cây Steiner, tập phản hồi và quy hoạch nguyên 0-1. @fig:ckl-opening ở đầu chương cho thấy phần của cây được chứng minh ở đây. Năm 1979 M. R. Garey và D. S. Johnson tập hợp vài trăm bài toán NP-đầy đủ, cùng các phép quy dẫn và các trường hợp riêng đã biết của chúng [@garey1979]. Ngày nay hầu hết các bài toán mới được chứng minh là NP-đầy đủ bằng một phép quy dẫn từ một bài toán của danh sách đó. Các lựa chọn thường gặp là 3-SAT, một bài toán đồ thị của chương này, hoặc tổng tập con và phân hoạch cho các bài toán với số.

Mỗi chứng minh trong chương này đi theo phương pháp của Chương 11. Phép quy dẫn luôn đi từ bài toán đã biết tới bài toán mới. Cả hai chiều của sự tương đương đều phải được chứng minh. Chiều thứ hai, từ một lời giải của thể hiện mới trở lại một phép gán thỏa mãn, cần các khối ghép buộc một cấu trúc gọn gàng. Đó là mục đích của các tam giác ở @sec:ckl-independent-set, bảng màu ở @sec:ckl-colouring, các nút đệm ở @sec:ckl-hamiltonian và việc không có nhớ ở @sec:ckl-subset-sum.

## Làm gì với một bài toán NP-khó

Một chứng minh tính NP-khó không kết thúc công việc trên một bài toán. Nó nói rằng không thuật toán nào sẽ vừa chính xác, vừa nhanh trong trường hợp xấu nhất, vừa tổng quát, trừ khi $\mathrm{P} = \mathrm{NP}$. Mỗi lối thoát từ bỏ một trong ba điều đó.

1. Chính xác và mũ. Bảng Bellman-Held-Karp giải bài toán người du lịch trong $O(2^n n^2)$ bước thay vì $(n-1)!$. Nhiều bài toán NP-khó có những thuật toán như vậy với cơ số của hàm mũ nhỏ hơn, và năm 2003 G. J. Woeginger đã khảo sát chúng [@woeginger2003]. Bước ngẫu nhiên của U. Schöning quyết định 3-SAT với $n$ biến trong thời gian kỳ vọng $O((4/3)^n)$ sai khác một thừa số đa thức [@schoning1999].
2. Trường hợp riêng. Đầu vào có thể có nhiều cấu trúc hơn bài toán tổng quát. 2-SAT và tô màu với hai màu thuộc P. Tập độc lập trong cây tốn thời gian tuyến tính nhờ bảng của Chương 8. Tổng tập con với các số nhỏ tốn thời gian đa thức.
3. Xấp xỉ. Một thuật toán có thể tìm một lời giải trong một thừa số đã biết so với lời giải tốt nhất. Một cặp ghép cực đại cho một phủ đỉnh nhiều nhất gấp đôi phủ đỉnh nhỏ nhất. C7 Tối ưu tổ hợp trình bày các thuật toán như vậy, và D25 Chứng minh kiểm tra được theo xác suất chỉ ra rằng với một số bài toán, như clique, không thừa số tốt nào là khả thi trừ khi $\mathrm{P} = \mathrm{NP}$.
4. Heuristic. Các bộ giải dựa trên DPLL, với học mệnh đề tuyển, quyết định nhiều công thức từ công nghiệp có hàng triệu mệnh đề tuyển, dù không có cận nào cho thời gian của chúng được chứng minh.

## Công thức ngẫu nhiên

Các công thức ngẫu nhiên cho thấy các thể hiện khó nằm ở đâu. Lấy $n$ biến và $m = rn$ mệnh đề tuyển, mỗi mệnh đề tuyển có ba biến khác nhau và dấu ngẫu nhiên. Với tỉ số $r$ nhỏ, hầu như mọi công thức đều thỏa được, và với một tỉ số lớn thì hầu như không công thức nào thỏa được. Hàm Go `SatisfiableFraction` đo tỉ lệ này bằng `DPLL`.

```go file=examples/D12/sat/random.go region=random-3sat
m := int(ratio*float64(n) + 0.5)
yes := 0
for range trials {
    if _, ok := DPLL(Random3CNF(r, n, m)); ok {
        yes++
    }
}
return float64(yes) / float64(trials)
```

Với $n = 20$ và 400 công thức ở mỗi tỉ số, tỉ lệ các công thức thỏa được là 1.000 với $r \le 2.5$, 0.998 tại $r = 3$, 0.973 tại $3.5$ và 0.863 tại $4$. Nó là 0.532 tại $4.5$, 0.263 tại $5$, 0.120 tại $5.5$, 0.045 tại $6$, và 0 tại $r = 7.5$ và $8$. Sự sụt giảm trở nên dốc hơn khi $n$ tăng, và tâm của nó dịch về phía $r \approx 4.27$. Năm 1994 S. Kirkpatrick và B. Selman đo ngưỡng này và liên hệ nó với các chuyển pha trong vật lý [@kirkpatrick1994]. Các công thức gần ngưỡng là khó nhất đối với DPLL, vì một bộ giải phải tìm kiếm lâu cả để tìm một phép gán lẫn để loại bỏ mọi phép gán. @exr:ckl-threshold yêu cầu bạn đo sự sụt giảm này.

::: check chk:ckl-karp
1. Nêu tên ba bài toán trong danh sách của Karp mà chương này không trình bày.
2. Thuật toán Bellman-Held-Karp đi theo cách nào trong bốn cách ở trên?
3. Vì sao DPLL loại bỏ các công thức ngẫu nhiên với tỉ số $r = 10$ nhanh hơn các công thức gần ngưỡng?
:::
