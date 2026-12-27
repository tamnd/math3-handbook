---
title: "Tính toán, và những điều đã biết"
source: content/C7-combinatorial-optimization/11-semidefinite/09-sdpr-computing.md
source_hash: "dd864697"
translator: agent
reviewed_by: ""
---

Ma trận của một đồ thị có 1000 đỉnh có nửa triệu phần tử khác nhau. Theo @thm:sdpr-low-rank, các vectơ trong 44 chiều là đủ, tức là 44000 số. Vậy ta tính với các vectơ.

## Từng vectơ một

Giữ cố định mọi vectơ trừ $v_i$. Giá trị chỉ phụ thuộc $v_i$ qua số hạng $-\frac12 v_i \cdot s_i$ với $s_i = \sum_j w_{ij} v_j$. Theo bất đẳng thức Cauchy-Schwarz, vectơ đơn vị tốt nhất chỉ ngược hướng với $s_i$: ta có $-v_i \cdot s_i \le \lVert s_i \rVert$, với dấu bằng khi $v_i = -s_i / \lVert s_i \rVert$. Ta làm điều này cho lần lượt từng đỉnh.

::: algorithm alg:sdpr-low-rank (Bước theo hàng, chứng chỉ và làm tròn)
**Đầu vào.** Một đồ thị có các trọng số nguyên $w \ge 0$, một số chiều $r$, một số $\tau > 0$, số mặt phẳng $N$, và một số nguyên $q \ge 1$.

**Đầu ra.** Một lát cắt, và một phân số là cận trên cho mọi lát cắt.

1. Chọn các vectơ đơn vị ngẫu nhiên $v_1, \dots, v_n \in \mathbb{R}^r$.
2. Với $i = 1, \dots, n$, tính $s_i = \sum_j w_{ij} v_j$. Nếu $s_i \neq 0$, đặt $v_i = - s_i / \lVert s_i \rVert$. Nếu $s_i = 0$, giữ nguyên $v_i$.
3. Lặp lại bước 2 cho đến khi một vòng làm giá trị tăng ít hơn $\tau$.
4. Tính $\frac14 (d_i + \lVert s_i \rVert)$ với mỗi $i$, và làm tròn lên thành một phân số $y_i$ có mẫu số $q$.
5. Chừng nào $4 \operatorname{Diag}(y) - L$ chưa xác định dương, cộng cùng một bước vào mọi $y_i$. Bắt đầu với bước $\frac1q$ và gấp đôi nó mỗi lần. Kiểm tra bằng phân số chính xác.
6. Cắt bằng $N$ mặt phẳng ngẫu nhiên. Trả về lát cắt tốt nhất và số $\sum_i y_i$.
:::

Đây là bước 2 trong chương trình. Danh sách `near[i]` có các cạnh tại đỉnh `i`.

```go file=examples/C7/maxcut/vectors.go region=row-steps
for i := range v {
    s := make([]float64, r)
    for _, e := range near[i] {
        for k := range s {
            s[k] += float64(e.Cost) * v[e.V][k]
        }
    }
    if length := math.Sqrt(Dot(s, s)); length > 0 {
        v[i] = scale(s, -1/length)
    }
}
```

Điều gì là chắc chắn ở đây?

- *Chắc chắn:* một bước theo hàng không bao giờ làm giảm giá trị. Nó cộng thêm $\frac12 (\lVert s_i \rVert + v_i \cdot s_i) \ge 0$. Giá trị nhiều nhất là $W$, nên có nhiều nhất $1 + \frac W\tau$ vòng.
- *Chắc chắn:* số được trả về là một cận trên cho mỗi lát cắt. Các số $y_i$ đã qua một phép kiểm tra chính xác, nên chúng chấp nhận được cho @eq:sdpr-cut-dual. Mọi phần tử trụ của một ma trận đối xứng là dương khi và chỉ khi ma trận xác định dương (@thm:positive-definite-tests). Vòng lặp kết thúc, vì với $y$ lớn thì ma trận xác định dương.
- *Một hy vọng:* các vectơ gần tối ưu. Nói chung, điều này không được chứng minh ở đây. Nếu giá trị và cận gần nhau, thì chính cận chứng minh điều đó cho lần chạy này.

Hy vọng này có thể không thành với các điểm xuất phát xấu. Đặt 12 vectơ cho chu trình $C_{12}$ trong mặt phẳng, và quay 150 độ trong mỗi bước. Hai vectơ kề của một vectơ có tổng $-\sqrt3 \, v_i$, nên không bước theo hàng nào làm thay đổi gì. Giá trị là $12 \cdot \frac12 (1 - \cos 150^\circ) = 11.196\ldots$, nhưng giá trị tốt nhất là 12. Ý tưởng tính với một thừa số có hạng thấp là của Burer và Monteiro [@burermonteiro2003]. Với $\frac{r(r+1)}{2} > n$, Boumal, Voroninski và Bandeira chứng minh rằng với hầu hết mọi ma trận chi phí, mỗi điểm qua được các phép kiểm tra bằng đạo hàm bậc nhất và bậc hai là tối ưu [@boumal2020]. Chương trình của chúng tôi lấy $r$ nhỏ nhất như vậy.

## Tám thị trấn

Chương 1 đã hỏi về một cách chia tám thị trấn (@sec:gopt-opening). Với mười hai con đường, phép tìm kiếm tìm được 48 km trong 57 km. Ở đây chương trình kết thúc với các vectơ có giá trị $48.7810\ldots$, và phép kiểm tra chính xác chấp nhận các số $y_i$ có tổng dưới $48.79$. Một cách chia có số kilômét nguyên. Vậy điều này chứng minh, không cần tìm kiếm gì, rằng không cách chia nào có nhiều hơn 48.

Bây giờ lấy cả 28 cặp thị trấn với các khoảng cách của chúng, có tổng là 226 km. Các bước theo hàng kết thúc với các vectơ trên một đường thẳng: không kể sai số làm tròn, mọi vectơ là $e$ hoặc $-e$. Hai nhóm là A, B, E, H và C, D, F, G, và các khoảng cách giữa hai nhóm có tổng 156. Đây có phải là cách chia tốt nhất không? Cận nói là có. Các số trong bước 4 gần với các số bán nguyên:

| | A | B | C | D | E | F | G | H |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $d_i$ | 62 | 48 | 48 | 50 | 52 | 70 | 66 | 56 |
| $\lVert s_i \rVert$ | 24 | 22 | 10 | 12 | 18 | 28 | 28 | 30 |
| $y_i$ | $21\frac12$ | $17\frac12$ | $14\frac12$ | $15\frac12$ | $17\frac12$ | $24\frac12$ | $23\frac12$ | $21\frac12$ |

Tổng của các $y_i$ đúng bằng 156. Ma trận $4 \operatorname{Diag}(y) - L$ có trị riêng 0 với các dấu của cách chia làm vectơ riêng. Vậy nó không thể xác định dương. Ta cộng $10^{-6}$ vào mỗi $y_i$, và khi đó mọi phần tử trụ là phân số dương. Do đó mỗi cách chia có nhiều nhất $156 + 8 \cdot 10^{-6}$ km. Các khoảng cách là số nguyên, nên 156 là giá trị lớn nhất.

## Một nghìn mặt phẳng

Để thử trên một ví dụ lớn hơn, chúng tôi lấy một đồ thị ngẫu nhiên có 100 đỉnh bậc 3. Nó có 150 cạnh, và $2^{99}$ cách chia là quá nhiều cho một phép tìm kiếm. Các vectơ có giá trị 143.694, và chứng chỉ nói rằng không lát cắt nào có nhiều hơn 143 cạnh. Theo các góc, một mặt phẳng ngẫu nhiên cắt trung bình 132.4 cạnh. @fig:sdpr-rounds có kết quả của 1000 mặt phẳng.

::: figure fig:sdpr-rounds {fig=c7-sdpr-rounds width=0.9}
Các lát cắt của 1000 mặt phẳng ngẫu nhiên cho một đồ thị có 100 đỉnh bậc 3. Cột ở số $c$ cho thấy bao nhiêu mặt phẳng cắt đúng $c$ cạnh. Đường chấm ở 126.2 là mức bảo đảm của định lý cho giá trị trung bình, $\alpha_{\mathrm{GW}} \cdot 143.69$. Đường nét liền ở 132.4 là trung bình của 1000 lát cắt, và đường nét đứt ở 143.7 là cận từ chứng chỉ.
:::

Mặt phẳng tốt nhất cắt 137 cạnh. Vậy lát cắt lớn nhất có từ 137 đến 143 cạnh, và lát cắt của chúng tôi có ít nhất 95 phần trăm của giá trị tối ưu. Định lý chỉ bảo đảm chưa đến 88 phần trăm.

## Có thể có thuật toán tốt hơn không?

Hai định lý giới hạn mọi thuật toán đa thức chứ không chỉ bài toán quy hoạch này. Ta phát biểu chúng mà không chứng minh.

*Dưới một giả thuyết thì không.* Khot, Kindler, Mossel và O'Donnell chứng minh một giới hạn dùng giả thuyết trò chơi duy nhất (unique games conjecture). Nếu giả thuyết này đúng, thì với mỗi $\varepsilon > 0$, việc tìm một lát cắt có trọng số ít nhất $(\alpha_{\mathrm{GW}} + \varepsilon) \operatorname{opt}$ là NP-khó [@khotkindlermosselodonnell2007]. Giả thuyết này là của Khot [@khot2002]. Nó nói rằng một bài toán nào đó về các phương trình có hai ẩn là NP-khó, ngay cả khi gần như mọi phương trình có thể cùng được thỏa mãn.

*Không có giả thuyết thì có một giới hạn yếu hơn.* Håstad chứng minh: nếu P $\neq$ NP, thì với mỗi $\varepsilon > 0$ không thuật toán đa thức nào luôn tìm được một lát cắt có trọng số ít nhất $(\frac{16}{17} + \varepsilon) \operatorname{opt}$ [@hastad2001]. Số $\frac{16}{17} = 0.941\ldots$ đến từ định lý của ông về các phương trình có ba ẩn cùng với một đồ thị nhỏ chuyển một phương trình như vậy thành một lát cắt. Đồ thị này là của Trevisan, Sorkin, Sudan và Williamson [@trevisanetal2000].

Các bài báo đã qua bình duyệt để ngỏ khoảng giữa $0.8785\ldots$ và $\frac{16}{17}$. Phần ghi chú nêu các bài viết năm 2026 tuyên bố nhiều hơn. Với các mệnh đề tuyển có nhiều nhất hai literal, tỉ số của chương này không phải là tỉ số tốt nhất: người ta đã biết tỉ số $0.940$ [@lewinlivnatzwick2002].

::: check chk:sdpr-computing
1. Một lần chạy kết thúc với các vectơ có giá trị 31.2 và với một chứng chỉ 34.9 cho một đồ thị có các trọng số bằng 1. Bạn biết gì về lát cắt lớn nhất và về các vectơ?
2. Thực hiện một vòng các bước theo hàng trong mặt phẳng cho tam giác với $v_1 = (1, 0)$, $v_2 = (0, 1)$, $v_3 = (0, 1)$. Giá trị thay đổi thế nào ở bước đầu tiên?
3. Một người bạn tìm ra một thuật toán đa thức có tỉ số 0.95 với mọi đồ thị. Điều gì suy ra từ đó?
:::
