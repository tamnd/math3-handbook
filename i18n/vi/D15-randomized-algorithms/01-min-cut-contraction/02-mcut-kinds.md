---
title: "Hai loại thuật toán ngẫu nhiên hóa"
source: content/D15-randomized-algorithms/01-min-cut-contraction/02-mcut-kinds.md
source_hash: "017052e0"
translator: agent
reviewed_by: ""
---

Trò chơi của Mục 1.1 gieo một con xúc xắc. D12, Chương 1 đã đo chi phí kỳ vọng của một thuật toán có các lựa chọn ngẫu nhiên (@sec:amz-expected), và D12, Chương 2 gọi một thuật toán như vậy là một [[randomized-algorithm|thuật toán ngẫu nhiên hóa]]. Cuốn sách này cần mô hình đó một lần ở dạng chính xác. Ta thêm một lệnh vào máy RAM theo từ (@def:amz-word-ram).

::: definition def:mcut-random-ram (Máy RAM theo từ có số ngẫu nhiên) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Máy RAM theo từ có số ngẫu nhiên là máy RAM theo từ với thêm một phép toán: với một thanh ghi chứa một số $k$ thỏa mãn $1 \le k \le 2^w - 1$, ghi vào một thanh ghi một số có phân phối đều trên $\{0, 1, \dots, k - 1\}$. Phép toán này tốn một bước, và các số của các lần gọi khác nhau là độc lập.
:::

Bây giờ một lần chạy trên một đầu vào cố định $x$ là một đối tượng ngẫu nhiên. Nếu nó dừng sau các lần gọi với các khoảng $k_1, \dots, k_s$ và các kết quả $r_1, \dots, r_s$, thì xác suất của nó là $1/(k_1 k_2 \cdots k_s)$. Vậy đầu ra của lần chạy và số bước $T(x)$ của nó là các biến ngẫu nhiên. Mọi xác suất trong cuốn sách này được lấy theo các số ngẫu nhiên này, với một đầu vào cố định. Ta không cần một phân phối nào trên các đầu vào, và một cận phải đúng với mọi đầu vào.

Điều này khác với một trung bình trên các đầu vào. Sắp xếp nhanh với khóa đầu tiên làm phần tử chốt thực hiện $\binom{n}{2}$ phép so sánh trên một danh sách đã sắp xếp gồm $n$ khóa. Trên một thứ tự ngẫu nhiên đều của các khóa, trung bình nó thực hiện số phép so sánh đúng bằng số mà sắp xếp nhanh ngẫu nhiên hóa thực hiện trên mỗi đầu vào. Hai trung bình bằng nhau, nhưng chỉ thuật toán ngẫu nhiên hóa giữ được trung bình của nó trên một danh sách đã sắp xếp, hay trên bất kỳ danh sách nào mà một đối thủ chọn.

Mô hình đòi hỏi các số nguyên đều, không đòi hỏi các số thực ngẫu nhiên. Trò chơi của Mục 1.1 cần chọn đều một cạnh trong $m$ cạnh, và một lần gọi với $k = m$ cho cạnh đó. Một con xúc xắc là trường hợp $k = 6$.

## Las Vegas và Monte Carlo

::: definition def:mcut-las-vegas (Thuật toán Las Vegas) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Cho $A$ là một thuật toán cho máy RAM theo từ có số ngẫu nhiên. Khi đó $A$ là một **thuật toán Las Vegas** cho một bài toán nếu trên mỗi đầu vào $x$ nó dừng với xác suất 1 và mỗi đầu ra mà nó đưa ra là một câu trả lời đúng cho $x$. Thời gian chạy kỳ vọng của $A$ trên các đầu vào có kích thước $n$ là trung bình $\mathbb{E}[T(x)]$ lớn nhất trên các đầu vào $x$ có kích thước $n$.
:::

Sắp xếp nhanh ngẫu nhiên hóa là một thuật toán Las Vegas. Nó luôn sắp xếp đúng, và trên mỗi đầu vào gồm $n$ khóa phân biệt, trung bình nó thực hiện nhiều nhất $2n \ln n$ phép so sánh (@thm:srt-quicksort-expected). Phép chọn ngẫu nhiên hóa là một thuật toán Las Vegas khác: nó luôn trả về khóa có hạng cần tìm, và nó thực hiện ít hơn $8n$ phép so sánh theo kỳ vọng (@thm:srt-randomized-select). Với cả hai, một lần chạy xấu thì chậm nhưng không bao giờ sai.

::: definition def:mcut-monte-carlo (Thuật toán Monte Carlo) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Cho $A$ là một thuật toán cho máy RAM theo từ có số ngẫu nhiên, và cho $t(n)$ và $q(n) > 0$ là các hàm của $n$. Khi đó $A$ là một **thuật toán Monte Carlo** cho một bài toán, với cận thời gian $t(n)$ và xác suất thành công $q(n)$, nếu hai điều sau đúng trên mỗi đầu vào $x$ có kích thước $n$. Mỗi lần chạy dừng trong vòng $t(n)$ bước, và lần chạy cho một câu trả lời đúng cho $x$ với xác suất ít nhất là $q(n)$. Số $1 - q(n)$ chặn xác suất sai của nó.
:::

Với một bài toán có các câu trả lời có và không, có hai loại sai sót. Một thuật toán Monte Carlo có [sai số một phía]{.idx} nếu một trong hai câu trả lời luôn đúng. Chẳng hạn, nó có thể trả lời không trên mỗi đầu vào có câu trả lời là không, và chỉ sai trên một số đầu vào có câu trả lời là có. Nó có [sai số hai phía]{.idx} nếu nó có thể sai trên cả hai loại đầu vào. Khi đó nó chỉ có ích khi $q(n)$ lớn hơn $1/2$ một khoảng nào đó, vì một đồng xu cân đối đã đạt $q(n) = 1/2$. Chương 2 làm cho điều này chính xác.

Lát cắt nhỏ nhất không phải là một câu hỏi có câu trả lời có hoặc không, nhưng cùng ý tưởng đó vẫn dùng được. Cho $G$ là một [[multigraph|đa đồ thị]] liên thông với $n \ge 2$ đỉnh. Với một tập đỉnh $S$ thỏa mãn $\emptyset \ne S \ne V$, lát cắt $(S, V \setminus S)$ là tập các cạnh có một đầu trong $S$ và một đầu trong $V \setminus S$, trong đó mỗi cạnh song song đều được đếm (@def:dp-cut). Bài toán [lát cắt nhỏ nhất]{.idx} hỏi một lát cắt có kích thước nhỏ nhất, và ta viết $\lambda(G)$ cho kích thước này. Mọi lát cắt có ít nhất $\lambda(G)$ cạnh. Vậy một thuật toán luôn đưa ra một lát cắt không bao giờ có thể cho một câu trả lời quá nhỏ. Sai sót duy nhất của nó là một lát cắt quá lớn, và kết quả nhỏ nhất trong nhiều đầu ra là kết quả tốt nhất trong số đó. Đây là sai số một phía của thuật toán co cạnh.

## Cách tất định

D12, Chương 9 tìm một lát cắt nhỏ nhất thuộc loại khác. Trong một mạng, một lát cắt $s$-$t$ tách hai đỉnh cho trước. Theo định lý luồng cực đại lát cắt cực tiểu (@thm:flw-max-flow-min-cut), khả năng thông qua nhỏ nhất của nó là giá trị của một luồng cực đại từ $s$ tới $t$. Thay mỗi cạnh $uv$ của $G$ bằng hai cung $(u, v)$ và $(v, u)$, mỗi cung có khả năng thông qua là số cạnh giữa $u$ và $v$. Khi đó khả năng thông qua của lát cắt của một tập $S$ chứa $s$ và không chứa $t$ là kích thước của $(S, V \setminus S)$ trong $G$.

Cố định một đỉnh $s$. Một lát cắt nhỏ nhất của $G$ có một đỉnh $t$ nào đó ở phía không chứa $s$. Vậy $\lambda(G)$ là số nhỏ nhất trong $n - 1$ giá trị của các luồng cực đại từ $s$ tới mỗi đỉnh $t$ khác. Với thuật toán của Edmonds và Karp, mỗi luồng mất $O(n m^2)$ bước (@thm:flw-edmonds-karp), trong đó $m$ là số cạnh. Vậy $n - 1$ luồng tìm được một lát cắt nhỏ nhất trong $O(n^2 m^2)$ bước, hoàn toàn không có sai số. Gói `examples/D15/mincut` dùng phương pháp này để kiểm tra.

```go file=examples/D15/mincut/mincut.go region=flow
func MinCutFlow(g Graph) int {
    best := -1
    for t := 1; t < g.N; t++ {
        if f := maxFlow(g, 0, t); best < 0 || f < best {
            best = f
        }
    }
    return best
}
```

Lấy đồ thị gồm hai bản sao của $K_4$ được nối bằng một cạnh, đồ thị sẽ trở lại trong Mục 1.4, và cho $s$ nằm trong bản sao thứ nhất. Các luồng từ $s$ tới ba đỉnh khác trong bản sao của nó có giá trị 3. Các luồng tới bốn đỉnh của bản sao kia có giá trị 1, vì mỗi luồng đó phải đi qua cạnh duy nhất giữa hai bản sao. Vậy $\lambda(G) = 1$, tìm được bằng 7 luồng.

Phần còn lại của chương làm tốt hơn nhờ các lựa chọn ngẫu nhiên. Cho $G$ dưới dạng bảng $n \times n$ các số cạnh song song của nó. Khi đó thuật toán của Karger và Stein trong Mục 1.6 tìm một lát cắt nhỏ nhất với xác suất ít nhất là $1 - 1/n$ trong $O(n^2 \log^3 n)$ bước.

::: check chk:mcut-kinds

1. Một thuật toán chọn một phần tử ngẫu nhiên của một danh sách gồm $n$ số phân biệt và nói rằng đó là số lớn nhất. Nó là một thuật toán Las Vegas hay Monte Carlo? $q(n)$ là gì?
2. Một thuật toán chỉ trả lời “hợp số” cho các hợp số, và nó trả lời “số nguyên tố” cho mỗi số nguyên tố. Câu trả lời nào luôn đúng?
3. Tìm $\lambda(K_4)$ và số luồng mà phương pháp của mục này tính cho $K_4$.
:::
