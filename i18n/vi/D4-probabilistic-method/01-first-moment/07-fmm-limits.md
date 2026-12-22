---
title: Đường đi Hamilton và những giới hạn của kỳ vọng
source: content/D4-probabilistic-method/01-first-moment/07-fmm-limits.md
source_hash: "01ac2a8f"
translator: agent
reviewed_by: ""
---

Ứng dụng cuối cùng dùng kỳ vọng theo chiều ngược lại: tại một điểm nào đó, một số đếm ít nhất bằng kỳ vọng của nó. Sau đó ta xem kỳ vọng không thể cho ta biết điều gì.

## Định lý Szele

Một [[hamiltonian-path|đường đi Hamilton]] của một giải đấu là một thứ tự $v_1, \dots, v_n$ của mọi đấu thủ, trong đó $v_i$ thắng $v_{i+1}$ với mọi $i$. Rédei đã chứng minh rằng mọi giải đấu đều có một đường đi như vậy (@thm:dig-redei), và thực ra có một số lẻ đường đi như vậy. Một giải đấu có thể có bao nhiêu đường đi như vậy? Giải đấu bắc cầu có đúng một. Năm 1943, Szele hỏi số lớn nhất là bao nhiêu, và ông tìm ra cận dưới đầu tiên bằng một giải đấu ngẫu nhiên [@szele1943].

::: proposition prop:fmm-szele (Szele) {lean="none: a double count of Hamiltonian paths over all tournaments; the proof is long"}
Với mọi $n \ge 1$, có một giải đấu trên $n$ đấu thủ có ít nhất $n!/2^{n-1}$ đường đi Hamilton.
:::

::: proof
Chọn một giải đấu ngẫu nhiên trên các đấu thủ $1, \dots, n$, mỗi trận được quyết định bằng một đồng xu cân đối. Với mỗi thứ tự trong $n!$ thứ tự $\sigma = (v_1, \dots, v_n)$ của các đấu thủ, gọi $A_\sigma$ là biến cố $v_i$ thắng $v_{i+1}$ với $i = 1, \dots, n - 1$. Đây là $n - 1$ trận khác nhau, nên $\mathbb{P}(A_\sigma) = 2^{-(n-1)}$. Số $X$ các đường đi Hamilton là số biến cố $A_\sigma$ xảy ra. Theo @eq:fmm-mean-count,
$$
\mathbb{E} X = \sum_\sigma \mathbb{P}(A_\sigma) = \frac{n!}{2^{n-1}},
$$
và theo @prop:dp-first-moment, có một giải đấu với $X \ge n!/2^{n-1}$.
:::

Hàm `HamPaths` của gói `examples/D4/tournament` đếm các đường đi Hamilton bằng quy hoạch động trên các tập đấu thủ. Với $n = 3, 4, 5, 6$, cận là $1.5$, $3$, $7.5$ và $22.5$, còn các giá trị lớn nhất thật sự là $3$, $5$, $15$ và $45$. Giải đấu $Q_7$ của @fig:fmm-opening có 189 đường đi Hamilton, so với cận $7!/2^6 = 78.75$. Alon đã chứng minh rằng không giải đấu nào trên $n$ đấu thủ có nhiều hơn $c \, n^{3/2} \, n!/2^{n-1}$ đường đi Hamilton, với một hằng số $c$. Vậy giải đấu ngẫu nhiên là tối ưu sai khác một thừa số đa thức theo $n$.

## Kỳ vọng lớn và số đếm bằng không

Phương pháp mômen bậc nhất có hai nửa, và chúng không ngang nhau. Nếu $\mathbb{E} X < 1$ thì $\mathbb{P}(X = 0) > 0$. Nếu $\mathbb{E} X$ lớn, ta có thể muốn $\mathbb{P}(X > 0)$ gần 1, nhưng kỳ vọng không cho điều đó. Một số đếm có thể có kỳ vọng lớn vì nó rất lớn trên một biến cố hiếm.

Đây là một ví dụ tự nhiên. Cho $G$ là một đồ thị ngẫu nhiên trên $n$ đỉnh, trong đó mỗi cặp trong $\binom{n}{2}$ cặp là một cạnh với xác suất $p$, một cách độc lập. Gọi $H$ là đồ thị $K_4$ thêm một đỉnh nối với một đỉnh của $K_4$. Nó có 5 đỉnh và 7 cạnh. Gọi $X$ là số bản sao của $H$ trong $G$, và $Y$ là số bản sao của $K_4$. Một bản sao của $H$ chiếm 5 đỉnh và cần 7 cạnh, nên
$$
\mathbb{E} X \ge c_1 n^5 p^7, \qquad \mathbb{E} Y \le n^4 p^6,
$$
với một hằng số $c_1 > 0$ và $n \ge 5$. Lấy $p = n^{-0.7}$. Khi đó $\mathbb{E} X \ge c_1 n^{0.1} \to \infty$, trong khi $\mathbb{E} Y \le n^{-0.2} \to 0$. Mỗi bản sao của $H$ chứa một bản sao của $K_4$, nên theo @eq:fmm-first-moment,
$$
\mathbb{P}(X > 0) \le \mathbb{P}(Y > 0) \le \mathbb{E} Y \le n^{-0.2} \to 0.
$$
Vậy $X$ có kỳ vọng tiến tới vô cùng, và $X = 0$ với xác suất tiến tới 1. Kỳ vọng lớn là vì, trên biến cố hiếm mà $G$ có một $K_4$, $K_4$ đó có nhiều đỉnh treo.

Trong @fig:fmm-mean, điều tương tự xảy ra theo chiều ngược lại: kỳ vọng của số $K_4$ đơn sắc là $74.375$, nhưng số đếm có thể bằng $0$.

Để chứng minh rằng một số đếm dương với xác suất cao, ta cần nhiều hơn kỳ vọng của nó. Chương 3 chặn $\mathbb{P}(X = 0)$ bằng phương sai: $\mathbb{P}(X = 0) \le \operatorname{Var} X / (\mathbb{E} X)^2$, đó là phương pháp mômen bậc hai. Phương pháp này áp dụng được khi các bản sao của một cấu trúc gần như độc lập, và điều đó không đúng với $H$ ở trên. Chương 2 vẫn dùng mômen bậc nhất nhưng sửa đối tượng ngẫu nhiên: nó xóa các đặc điểm xấu thay vì đòi không có đặc điểm xấu nào.

## Những gì chương này chưa đề cập

Bổ đề địa phương của Chương 5 tô màu các siêu đồ thị mà mỗi cạnh chỉ gặp ít cạnh khác, và Chương 11 biến một số chứng minh của chương này thành các thuật toán tất định. Các cách dựng tường minh, như các cách dựng trong @rem:fmm-paley, cần tổng đặc trưng, và cuốn sách này không phát triển công cụ đó. Chương 6 của tập sách về tổ hợp Olympic viết các lập luận lấy trung bình như vậy thành phép đếm bằng hai cách.

::: check chk:fmm-limits
1. Kỳ vọng của số đường đi Hamilton trong một giải đấu ngẫu nhiên trên 4 đấu thủ là bao nhiêu?
2. Một số đếm $X$ có $\mathbb{E} X = 100$. $\mathbb{P}(X = 0)$ có thể bằng $0.99$ không? Hãy cho một ví dụ.
3. Vì sao mỗi bản sao của $H$ ở trên chứa một bản sao của $K_4$, và vì sao điều đó cho $\mathbb{P}(X > 0) \le \mathbb{P}(Y > 0)$?
:::
