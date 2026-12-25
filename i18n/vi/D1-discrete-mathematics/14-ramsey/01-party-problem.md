---
title: Bài toán bữa tiệc
source: content/D1-discrete-mathematics/14-ramsey/01-party-problem.md
source_hash: "f8371e88"
translator: agent
reviewed_by: ""
---

Đặt sáu người của bữa tiệc lên các đỉnh của đồ thị đầy đủ $K_6$. Vẽ cạnh giữa hai người bằng màu đỏ nếu họ đã gặp nhau trước đó, và bằng màu xanh nếu họ là người lạ với nhau. Ba người đôi một quen nhau là một tam giác đỏ, và ba người đôi một không quen nhau là một tam giác xanh. Vậy bài toán bữa tiệc là một câu hỏi về các cách tô màu các cạnh của $K_6$.

## Tô màu các cạnh

::: definition def:monochromatic (Cách tô màu các cạnh, đơn sắc)
Cho $n \ge 1$ và $r \ge 1$. Một cách tô màu các cạnh của $K_n$ bằng $r$ màu là một hàm $c$ từ tập các cạnh của $K_n$ vào $\{1, \dots, r\}$. Một tập $S$ các đỉnh là **đơn sắc** theo màu $i$ nếu mọi cạnh có cả hai đầu mút trong $S$ đều có màu $i$. Nếu $|S| = s$, ta gọi $S$ là một $K_s$ màu $i$. Một tam giác đơn sắc là một tập đơn sắc gồm 3 đỉnh.
:::

::: lean def:monochromatic
:::

Khi có hai màu, ta gọi chúng là đỏ và xanh. Một tập gồm một đỉnh không có cạnh nào, nên nó đơn sắc theo mọi màu.

::: pitfall pit:ram-not-proper (Không phải cách tô màu cạnh đúng)
Các cách tô màu của chương này không có điều kiện nào. Hai cạnh có chung một đầu mút có thể cùng màu, và thường là như vậy. Các cách tô màu cạnh của @def:edge-coloring ở Chương 13 thì khác: ở đó, các cạnh có chung một đầu mút phải có màu khác nhau.
:::

Một cách tô màu các cạnh của $K_n$ bằng đỏ và xanh chính là một đồ thị $G$ trên $n$ đỉnh đó. Các cạnh đỏ là các cạnh của $G$, và các cạnh xanh là các cạnh của đồ thị bù $\overline{G}$ của nó (@def:complement-graph). Một $K_s$ đỏ là một clique cỡ $s$ trong $G$, và một $K_t$ xanh là một tập độc lập cỡ $t$ trong $G$ (@def:col-clique-independent). Ta dùng cả hai ngôn ngữ. Các màu làm lộ rõ sự đối xứng giữa hai trường hợp, còn đồ thị nối các kết quả với Chương 13.

## Sáu người là đủ

::: theorem thm:r33 (Bài toán bữa tiệc)
Mọi cách tô màu các cạnh của $K_6$ bằng đỏ và xanh đều có một tam giác đơn sắc.
:::

::: proof
Cố định một đỉnh $v$. Nó có 5 cạnh, và mỗi cạnh là đỏ hoặc xanh. Theo nguyên lý chuồng bồ câu tổng quát (@thm:pigeonhole-general), có ít nhất $\lceil 5/2 \rceil = 3$ cạnh trong số đó cùng màu. Giả sử các cạnh từ $v$ tới $a$, $b$ và $c$ là đỏ; trường hợp kia giống hệt khi đổi chỗ hai màu. Xét ba cạnh $ab$, $bc$ và $ac$. Nếu một trong số chúng là đỏ, chẳng hạn $ab$, thì $v$, $a$ và $b$ tạo thành một tam giác đỏ. Nếu không cạnh nào là đỏ, thì $a$, $b$ và $c$ tạo thành một tam giác xanh.
:::

::: lean thm:r33
:::

@fig:k6-coloring minh họa chứng minh trên một cách tô màu. Lập luận không tìm tam giác bằng cách dò tìm. Nó xét một đỉnh, và nguyên lý chuồng bồ câu chỉ ra ba đỉnh kề của đỉnh đó.

Theo ngôn ngữ đồ thị, @thm:r33 nói rằng: mọi đồ thị trên 6 đỉnh đều có một tam giác, hoặc đồ thị bù của nó có một tam giác. Chẳng hạn, chu trình $C_6$ không có tam giác nào, và đồ thị bù của nó chứa các tam giác $\{1, 3, 5\}$ và $\{2, 4, 6\}$.

## Năm người là chưa đủ

Định lý không đúng với $K_5$. @fig:k5-no-triangle cho một cách tô màu các cạnh của $K_5$ không có tam giác đơn sắc nào.

::: figure fig:k5-no-triangle {fig=d1-k5-no-triangle width=0.85}
Một cách tô màu các cạnh của $K_5$ không có tam giác đơn sắc nào. (a) Các cạnh đỏ tạo thành ngũ giác, một chu trình $C_5$. (b) Các cạnh xanh tạo thành ngôi sao năm cánh, một chu trình $C_5$ khác. (c) Cả hai cùng lúc. Một chu trình độ dài 5 không có tam giác nào, nên không màu nào có tam giác.
:::

::: example ex:ram-k5 (Ngũ giác và ngôi sao năm cánh)
Đặt các đỉnh $0, 1, 2, 3, 4$ trên một đường tròn. Tô cạnh $\{i, j\}$ màu đỏ nếu $j - i \equiv \pm 1 \pmod 5$, và màu xanh nếu $j - i \equiv \pm 2 \pmod 5$. Các cạnh đỏ tạo thành chu trình $0, 1, 2, 3, 4$, và các cạnh xanh tạo thành chu trình $0, 2, 4, 1, 3$. Một tam giác $\{i, j, k\}$ trong một chu trình độ dài 5 cần ba đỉnh đôi một kề nhau trên chu trình, và một chu trình độ dài 5 không có ba đỉnh như thế. Vậy không màu nào có tam giác.
:::

Vậy 6 là số người nhỏ nhất để phát biểu của bài toán bữa tiệc đúng. Theo ngôn ngữ của Mục 2, đó là $R(3, 3) = 6$.

Cách tô màu của @ex:ram-k5 là cách tô màu duy nhất thuộc loại này, nếu không kể tên các đỉnh. Lấy một cách tô màu bất kỳ của $K_5$ không có tam giác đơn sắc. Nếu một đỉnh có ba cạnh đỏ, chứng minh của @thm:r33 sẽ tìm được một tam giác đơn sắc trong số các đỉnh kề của nó và chính nó. Vậy mỗi đỉnh có nhiều nhất hai cạnh đỏ và nhiều nhất hai cạnh xanh. Nó có bốn cạnh, nên nó có đúng hai cạnh mỗi màu. Khi đó đồ thị đỏ là 2-chính quy trên 5 đỉnh, nên nó là hợp của các chu trình rời nhau. Mỗi chu trình có ít nhất 3 đỉnh, và 5 không phải là tổng của hai hay nhiều số mà mỗi số đều ít nhất là 3. Vậy đồ thị đỏ là một chu trình duy nhất độ dài 5, và đồ thị xanh cũng vậy.

## Thêm nhiều tam giác

@thm:r33 cho một tam giác đơn sắc. Thật ra một cách tô màu của $K_6$ có ít nhất hai tam giác như vậy (@exr:ram-goodman). Với các đồ thị đầy đủ lớn hơn, số này tăng lên. Trong mọi cách tô màu các cạnh của $K_n$, khoảng một phần tư tổng số tam giác hoặc nhiều hơn là đơn sắc. A. W. Goodman đã tìm ra giá trị nhỏ nhất chính xác năm 1959 [@goodman1959].

::: check chk:ram-party
1. Tô màu các cạnh của $K_6$ trên các đỉnh $1, \dots, 6$: cạnh $\{i, j\}$ là đỏ nếu $i + j$ chẵn. Tìm một tam giác đơn sắc.
2. Bảy người gặp nhau. Hãy chỉ ra rằng có ba người đôi một quen nhau hoặc ba người đôi một không quen nhau, bằng @thm:r33.
3. Trong cách tô màu của @ex:ram-k5, có bao nhiêu cạnh đỏ và bao nhiêu cạnh xanh gặp nhau tại mỗi đỉnh?
:::
