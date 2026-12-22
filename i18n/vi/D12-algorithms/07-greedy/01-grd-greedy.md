---
title: "Các lựa chọn tham lam"
source: content/D12-algorithms/07-greedy/01-grd-greedy.md
source_hash: "89d14690"
translator: agent
reviewed_by: ""
---

## Lập lịch khoảng

Cho $n$ yêu cầu. Yêu cầu $i$ là một khoảng thời gian nửa mở $[s_i, f_i)$, với thời điểm bắt đầu $s_i$ nhỏ hơn thời điểm kết thúc $f_i$. Hai yêu cầu là tương thích nếu các khoảng của chúng rời nhau, tức là nếu một yêu cầu kết thúc trước hoặc đúng lúc yêu cầu kia bắt đầu. **Bài toán lập lịch khoảng** tìm một tập lớn nhất các yêu cầu đôi một tương thích. Trong @fig:grd-opening, đáp án có sáu yêu cầu.

Một quy tắc tham lam chọn một yêu cầu, bỏ các yêu cầu chồng lên nó, và lặp lại. Có nhiều quy tắc có thể nghĩ tới. Yêu cầu bắt đầu sớm nhất có thể dài và chặn mọi yêu cầu khác. Yêu cầu ngắn nhất có thể chồng lên hai yêu cầu tương thích với nhau. @exr:grd-earliest-start và @exr:grd-shortest cho các đầu vào nhỏ mà hai quy tắc này thất bại. Quy tắc đúng chọn yêu cầu kết thúc sớm nhất. Nó để giảng đường trống sớm nhất có thể cho phần còn lại.

::: algorithm alg:grd-interval-scheduling (Thời điểm kết thúc sớm nhất)
Đầu vào: các khoảng $[s_1, f_1), \dots, [s_n, f_n)$.

1. sắp xếp các khoảng sao cho $f_1 \le f_2 \le \dots \le f_n$
2. đặt $A = \emptyset$ và $\ell = -\infty$, thời điểm kết thúc của khoảng cuối cùng trong $A$
3. với $i = 1, \dots, n$:
4. $\quad$ nếu $s_i \ge \ell$: thêm $i$ vào $A$ và đặt $\ell = f_i$
5. trả về $A$
:::

Phép sắp xếp mất $O(n \log n)$ bước và vòng lặp mất $O(n)$ bước. Mỗi khoảng trong $A$ bắt đầu đúng lúc hoặc sau khi khoảng trước nó kết thúc, nên $A$ đôi một tương thích. Hàm Go `Schedule` chạy vòng lặp trên các chỉ số theo thứ tự đã sắp xếp.

```go file=examples/D12/greedy/intervals.go region=schedule
var chosen []int
last := -1 << 62        // the finish time of the last chosen interval
for _, i := range idx { // the intervals by increasing finish time
    if iv[i].S >= last { // compatible with all chosen intervals
        chosen = append(chosen, i)
        last = iv[i].F
    }
}
```

## Nghiệm tham lam luôn dẫn trước

Tại sao $A$ lớn nhất có thể? So sánh $A$ với một tập tương thích $O$ bất kỳ. Liệt kê cả hai tập theo thời điểm kết thúc. Quy tắc tham lam làm cho khoảng thứ $r$ của $A$ kết thúc không muộn hơn khoảng thứ $r$ của $O$, với mỗi $r$. Vậy $A$ luôn dẫn trước $O$ ở mỗi bước, và $O$ không thể có nhiều khoảng hơn $A$. @fig:grd-stays-ahead cho thấy hai tập tối ưu gồm bốn khoảng. Tập tham lam kết thúc sớm hơn một đơn vị ở mỗi bước.

::: figure fig:grd-stays-ahead {fig=d12-grd-stays-ahead width=0.95}
Các khoảng $a = [0, 2)$, $b = [1, 3)$, $c = [2, 5)$, $d = [3, 6)$, $e = [5, 8)$, $f = [6, 9)$, $g = [8, 10)$ và $h = [9, 11)$. Quy tắc thời điểm kết thúc sớm nhất chọn $a, c, e, g$. Tập $b, d, f, h$ cũng tối ưu. Các đường nét đứt nối các thời điểm kết thúc thứ $r$, và thời điểm của tập tham lam không bao giờ muộn hơn.
:::

::: theorem thm:grd-interval-scheduling (Thời điểm kết thúc sớm nhất là tối ưu)
Cho $A = \{i_1, \dots, i_k\}$ là đầu ra của @alg:grd-interval-scheduling, với $f_{i_1} \le \dots \le f_{i_k}$, và cho $O = \{j_1, \dots, j_m\}$ là một tập bất kỳ các khoảng đôi một tương thích, với $f_{j_1} \le \dots \le f_{j_m}$. Khi đó $f_{i_r} \le f_{j_r}$ với $r = 1, \dots, \min(k, m)$, và $m \le k$. Vậy $A$ là một tập tương thích lớn nhất.
:::

::: proof
Các khoảng của $O$ rời nhau, nên theo thứ tự thời điểm kết thúc, mỗi khoảng bắt đầu đúng lúc hoặc sau khi khoảng trước nó kết thúc: $s_{j_r} \ge f_{j_{r-1}}$.

Ta chứng minh $f_{i_r} \le f_{j_r}$ bằng quy nạp theo $r$. Với $r = 1$, thuật toán thêm khoảng đầu tiên của danh sách đã sắp xếp, khoảng có thời điểm kết thúc nhỏ nhất trong tất cả, nên $f_{i_1} \le f_{j_1}$. Cho $r \ge 2$ và giả sử $f_{i_{r-1}} \le f_{j_{r-1}}$. Khi đó $s_{j_r} \ge f_{j_{r-1}} \ge f_{i_{r-1}}$, và do đó $f_{j_r} > s_{j_r} \ge f_{i_{r-1}}$. Vậy $j_r$ đứng sau $i_{r-1}$ trong thứ tự đã sắp xếp. Khi vòng lặp tới $j_r$, có hai trường hợp. Nếu vòng lặp đã thêm một khoảng sau $i_{r-1}$ và trước $j_r$, thì khoảng này là $i_r$, và $f_{i_r} \le f_{j_r}$ theo thứ tự đã sắp xếp. Nếu không, thì $\ell = f_{i_{r-1}} \le s_{j_r}$, nên $j_r$ qua được phép thử ở dòng 4 và $i_r = j_r$. Trong cả hai trường hợp, $i_r$ tồn tại và $f_{i_r} \le f_{j_r}$.

Phép quy nạp chạy với $r = 1, \dots, m$, và nó cho thấy $i_r$ tồn tại với mỗi $r$ đó. Vậy $m \le k$.
:::

::: lean thm:grd-interval-scheduling
:::

Chứng minh cho thấy nhiều hơn kích thước. Tập tham lam kết thúc yêu cầu thứ $r$ của nó sớm như bất kỳ tập tương thích nào có thể. Dạng chứng minh này là một lập luận luôn dẫn trước. Ta tìm một thước đo tiến độ, ở đây là thời điểm kết thúc của lựa chọn thứ $r$. Sau đó ta chứng minh bằng quy nạp rằng nghiệm tham lam dẫn trước theo thước đo này sau mỗi bước.

## Thuật toán tham lam là gì

Một **thuật toán tham lam** dựng một nghiệm theo từng bước. Ở mỗi bước, nó đưa ra lựa chọn tốt nhất theo một quy tắc cục bộ cố định, và nó không bao giờ hủy một lựa chọn. D1 đã gặp một thuật toán như vậy ở tô màu tham lam (@alg:greedy-coloring), thuật toán cho mỗi đỉnh màu nhỏ nhất mà các láng giềng của nó chưa dùng. Nó dùng nhiều nhất $\Delta + 1$ màu (@thm:greedy-bound), nhưng nó không nhất thiết dùng ít màu nhất. Thuật toán Kruskal và Prim (@alg:kruskal, @alg:prim) cũng là tham lam, và chúng tối ưu.

Một chứng minh rằng một thuật toán tham lam là tối ưu có hai phần, dưới dạng này hay dạng khác.

1. Lựa chọn tham lam là an toàn: một nghiệm tối ưu nào đó chứa lựa chọn đầu tiên của thuật toán.
2. Phần còn lại là một bài toán nhỏ hơn cùng loại: một nghiệm tối ưu của bài toán còn lại sau lựa chọn đầu tiên, cùng với lựa chọn đó, là tối ưu cho cả bài toán.

Với bài toán lập lịch khoảng, phần thứ nhất nói rằng một tập tối ưu nào đó chứa khoảng $i_1$ kết thúc đầu tiên. Thật vậy, trong một tập tối ưu $O$ bất kỳ, ta có thể thay $j_1$ bằng $i_1$: khoảng $i_1$ kết thúc không muộn hơn $j_1$, nên nó tương thích với $j_2, \dots, j_m$. Phần thứ hai nói rằng bài toán còn lại là bài toán lập lịch khoảng trên các khoảng có $s_i \ge f_{i_1}$. Khi đó quy nạp theo $n$ chứng minh @thm:grd-interval-scheduling lần thứ hai. Lập luận luôn dẫn trước gói hai phần vào một phép quy nạp. Các lập luận trao đổi của @sec:grd-exchange chứng minh phần thứ nhất bằng một phép đổi chỗ.

::: check chk:grd-greedy
1. Chạy @alg:grd-interval-scheduling trên $[0, 3)$, $[1, 2)$, $[2, 6)$, $[3, 5)$, $[4, 7)$, $[5, 8)$. Nó chọn những khoảng nào?
2. Cho ba khoảng mà với chúng quy tắc “chọn khoảng bắt đầu muộn nhất, và lặp lại” là tối ưu, và giải thích tại sao quy tắc này luôn tối ưu.
3. Trong chứng minh của @thm:grd-interval-scheduling, ta dùng việc các khoảng của $O$ đôi một tương thích ở đâu?
:::
