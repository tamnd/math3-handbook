---
title: "Las Vegas và Monte Carlo: lát cắt nhỏ nhất bằng phép co cạnh"
source: content/D15-randomized-algorithms/01-min-cut-contraction/index.md
source_hash: "d8e93728"
translator: agent
reviewed_by: ""
---

Một mạng dây cáp rời ra khi có đủ nhiều dây bị đứt. Số dây ít nhất mà việc mất chúng làm mạng tách đôi là kích thước của một lát cắt nhỏ nhất. Các luồng cực đại của D12 tìm được số này, nhưng chúng cần $n - 1$ luồng cho một mạng có $n$ đỉnh. Chương này tìm nó bằng một quy tắc mà một đứa trẻ cũng làm theo được: chọn ngẫu nhiên một dây, gộp hai đầu của nó thành một điểm, và tiếp tục cho đến khi còn hai điểm. Các dây giữa hai điểm tạo thành một lát cắt. Quy tắc này thường cho một câu trả lời sai. Nhưng nó cho một lát cắt nhỏ nhất với một xác suất mà ta chặn dưới được trên mọi đồ thị, và đủ nhiều lần lặp lại làm cho sai sót trở nên hiếm. @fig:mcut-k4 thực hiện quy tắc này một lần trên đồ thị đầy đủ $K_4$.

::: figure fig:mcut-k4 {fig=d15-mcut-k4 width=0.95}
Một lần chạy của quy tắc trên $K_4$. Bên trái: sáu cạnh, và cạnh $ab$ được chọn đầu tiên. Ở giữa: sau khi gộp, đỉnh $ab$ có hai cạnh tới $c$ và hai cạnh tới $d$, và còn năm cạnh; lần chọn thứ hai là một cạnh từ $ab$ tới $c$. Bên phải: các đỉnh $abc$ và $d$ với ba cạnh giữa chúng, một lát cắt có kích thước 3.
:::

Chương dùng ví dụ này để dựng ngôn ngữ của cả cuốn sách. Một thuật toán Las Vegas luôn đúng, và thời gian chạy của nó là ngẫu nhiên. Một thuật toán Monte Carlo chạy trong một thời gian cố định, và câu trả lời của nó đúng với một xác suất nào đó. Mục 1.3 đổi loại này thành loại kia và lặp lại một thuật toán Monte Carlo để làm sai số của nó nhỏ đi. Sau đó chương chứng minh cận của Karger cho quy tắc co cạnh, và đếm các lát cắt nhỏ nhất cùng các lát cắt gần nhỏ nhất của một đồ thị bằng cùng một lập luận. Nó làm cho quy tắc nhanh hơn bằng phép đệ quy của Karger và Stein. Hai mục cuối cho thấy quy tắc này là thuật toán Kruskal với một thứ tự ngẫu nhiên của các cạnh, và nói những gì đã biết ngoài chương này.

## Mục tiêu

Học xong chương này, bạn có thể:

- phân biệt một thuật toán Las Vegas với một thuật toán Monte Carlo, và nói sai số một phía và sai số hai phía nghĩa là gì;
- dừng sớm một thuật toán Las Vegas, chạy lại một thuật toán Monte Carlo mà câu trả lời kiểm tra được, và tính số lần lặp lại làm cho sai số nhỏ hơn một $\delta$ cho trước;
- co một cạnh của một đa đồ thị, và chứng minh rằng một lần chạy của thuật toán co cạnh trả về một lát cắt nhỏ nhất cho trước với xác suất ít nhất là $2/(n(n-1))$;
- chứng minh rằng một đa đồ thị liên thông có nhiều nhất $\binom{n}{2}$ lát cắt nhỏ nhất và ít hơn $n^{2\alpha}$ lát cắt có số cạnh nhiều nhất gấp $\alpha$ lần;
- phân tích phép đệ quy của Karger và Stein, thời gian $O(n^2 \log n)$ và xác suất thành công $\Omega(1/\log n)$ của nó;
- chạy thuật toán co cạnh dưới dạng thuật toán Kruskal trên một thứ tự ngẫu nhiên của các cạnh.

## Kiến thức cần có

Từ D12, bạn cần máy RAM theo từ (@def:amz-word-ram) của D12, Chương 1, cùng sắp xếp nhanh và phép chọn ngẫu nhiên hóa (@thm:srt-quicksort-expected, @thm:srt-randomized-select) của D12, Chương 2. Bạn cũng cần định lý luồng cực đại lát cắt cực tiểu (@thm:flw-max-flow-min-cut) của D12, Chương 9. Từ D1, bạn cần [[multigraph|đa đồ thị]] (D1, Chương 9), thuật toán Kruskal (@alg:kruskal) và cấu trúc union-find (@alg:union-find) của D1, Chương 11, và [[graph-cut|lát cắt]] của một đồ thị (@def:dp-cut). Phép co một cạnh của một đồ thị đơn (@def:kcon-contraction) đến từ D3, Chương 1. Từ P1, bạn cần [[independent-events|các biến cố độc lập]], cận hợp (@thm:union-bound) và bất đẳng thức Markov (@thm:markov-inequality).
