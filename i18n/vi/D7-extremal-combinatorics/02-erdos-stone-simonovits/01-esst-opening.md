---
title: "Khối bát diện"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/01-esst-opening.md
source_hash: "e13b4b7d"
translator: agent
reviewed_by: ""
---

Viết $K_{r+1}(t)$ cho [[complete-multipartite-graph|đồ thị đa phần đầy đủ]] có $r + 1$ phần kích thước $t$, như trong D3. Khối bát diện là $K_3(2) = K_{2,2,2}$. Hai đỉnh kề nhau trừ khi chúng đối diện nhau, nên có $\binom{6}{2} - 3 = 12$ cạnh. [[chromatic-number|Sắc số]] của nó là 3: ba cặp đỉnh đối diện là các lớp màu, và nó chứa các tam giác.

## Sáu đỉnh

Với $n = 6$ ta xét các cạnh còn thiếu. Một đồ thị $G$ trên 6 đỉnh chứa $K_{2,2,2}$ khi và chỉ khi các cạnh còn thiếu của nó nằm trong ba cặp đỉnh rời nhau. Điều này nói rằng không có hai cạnh còn thiếu nào chung một đỉnh.

::: example ex:esst-six (Số $\operatorname{ex}(6, K_{2,2,2}) = 13$)
Nếu $G$ có 14 hoặc 15 cạnh thì còn thiếu không quá một cạnh, và $G$ chứa khối bát diện. Cho $G$ có 13 cạnh, vậy còn thiếu hai cạnh. Nếu chúng rời nhau thì $G$ chứa khối bát diện. Nếu chúng chung một đỉnh $v$ thì $v$ không kề với hai đỉnh. Trong khối bát diện, mỗi đỉnh chỉ không kề với một đỉnh khác, nên $G$ không chứa khối bát diện. Đây là đồ thị của @fig:esst-opening (b), và $\operatorname{ex}(6, K_{2,2,2}) = 13$.
:::

Số 13 lớn hơn nhiều so với $6^2/4 = 9$, số cực trị của tam giác. Với $n = 6$, khối bát diện cần gần như mọi cạnh, nên trường hợp nhỏ này cho biết rất ít về $n$ lớn.

## Hai cận cho $n$ lớn

[[turan-graph|Đồ thị Turán]] $T_2(n)$ là đồ thị hai phía và có $\lfloor n^2/4 \rfloor$ cạnh. Mỗi đồ thị con của nó đều là đồ thị hai phía, còn khối bát diện thì không. Vậy
$$ \operatorname{ex}(n, K_{2,2,2}) \ge \left\lfloor \frac{n^2}{4} \right\rfloor . $$
Ta có thể thêm vài cạnh vào $T_2(n)$ mà không mất gì. Các đồ thị con [[bipartite-graph|hai phía]] của khối bát diện có nhiều nhất 8 cạnh. Thật vậy, nếu một tập $s$ đỉnh là một phía thì số cạnh giữa hai phía không quá $4s$ và không quá $4(6 - s)$. Với $s = 3$, ba đỉnh đó có tổng các bậc bằng 12 và có ít nhất 2 cạnh giữa chúng, nên có nhiều nhất $12 - 4 = 8$ cạnh đi ra khỏi tập này. Vậy ít nhất $12 - 8 = 4$ cạnh của một khối bát diện nằm bên trong hai phía, và một đồ thị hai phía thêm 3 cạnh không chứa khối bát diện nào.

Từ phía trên, một đồ thị có nhiều hơn $n^2/4$ cạnh có một tam giác theo định lý Mantel (@thm:tur-mantel). Khối bát diện là một tam giác trong đó mỗi đỉnh được thay bằng hai đỉnh. Ta gọi một đồ thị như vậy là một *đồ thị thổi phồng* của tam giác, và @sec:esst-blowup cho định nghĩa. Nếu các tam giác hiếm thì một đồ thị thổi phồng sẽ đòi hỏi nhiều cạnh hơn hẳn một tam giác. @prop:tur-triangle-count nói rằng chúng không hiếm: với $n$ đỉnh và $m = (\frac{1}{4} + \varepsilon) n^2$ cạnh, có ít nhất
$$ \frac{m (4m - n^2)}{3n} \ge \frac{\frac{1}{4} n^2 \cdot 4 \varepsilon n^2}{3n} = \frac{\varepsilon n^3}{3} $$
tam giác. Đó là một tỉ lệ dương trong tất cả $\binom{n}{3}$ bộ ba. Một tập bộ ba dày, xem như một siêu đồ thị, chứa một siêu đồ thị 3-phần đầy đủ có 2 đỉnh trong mỗi lớp. Tám bộ ba của nó là 8 tam giác của một khối bát diện. Vậy
$$ \operatorname{ex}(n, K_{2,2,2}) = \frac{n^2}{4} + o(n^2) . $$

## Kế hoạch

Lập luận có ba bước, và mỗi bước là một mục.

1. Khi vượt ngưỡng cho $H$, ta có nhiều bản sao của $H$: các tập đỉnh của chúng chiếm một tỉ lệ dương trong tất cả các tập gồm $v(H)$ đỉnh. Đó là nội dung của @sec:esst-density.
2. Một siêu đồ thị có các cạnh chiếm một tỉ lệ dương trong tất cả các tập $k$ phần tử thì chứa mỗi siêu đồ thị $k$-phần đầy đủ có kích thước cố định. Đó là nội dung của @sec:esst-partite.
3. Vậy một đồ thị thổi phồng của $H$ có cùng ngưỡng với $H$, sai khác $o(n^2)$. Đó là nội dung của @sec:esst-blowup.

@sec:esst-logarithm hỏi đồ thị thổi phồng có thể lớn đến đâu, và @sec:esst-second-term hỏi về độ lớn của số hạng $o(n^2)$ cho khối bát diện. Các mục cuối chuyển sang siêu đồ thị, nơi ngay cả số hạng thứ nhất cũng chưa được biết cho trường hợp nhỏ nhất.

::: check chk:esst-opening
1. Đồ thị $K_3(t)$ có bao nhiêu đỉnh, bao nhiêu cạnh và bao nhiêu tam giác?
2. Một đồ thị trên 7 đỉnh chỉ thiếu 4 cạnh của một chu trình 4 đỉnh. Nó có chứa khối bát diện không?
3. Bước nào trong ba bước của kế hoạch không còn đúng nếu ta đòi hỏi một khối bát diện trong một đồ thị có $\lfloor n^2/4 \rfloor + 1$ cạnh?
:::
