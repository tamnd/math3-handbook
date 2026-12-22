---
title: Đồ thị không chứa vuốt
source: content/D3-graph-theory/03-factors/04-fctr-claw-free.md
source_hash: "698cc1c0"
translator: agent
reviewed_by: ""
---

Định lý Petersen đòi hỏi tính chính quy. Sumner tìm ra một điều kiện thuộc loại khác: một đồ thị con cảm sinh bị cấm.

## Vuốt

*Vuốt* là hình sao $K_{1,3}$: một tâm $s$ với ba đỉnh kề $a$, $b$ và $c$, và không có cạnh nào khác. Nó có bốn đỉnh và không có cặp ghép hoàn hảo, và nó là đồ thị liên thông nhỏ nhất có tính chất này.

::: definition def:fctr-claw-free (Đồ thị không chứa vuốt)
Một đồ thị $G$ là một **đồ thị không chứa vuốt** khi không đồ thị con cảm sinh nào của $G$ là một vuốt. Một cách tương đương, không đỉnh nào của $G$ có ba đỉnh kề đôi một không kề nhau.
:::

::: lean def:fctr-claw-free
:::

@fig:fctr-claw cho thấy một vuốt và một đồ thị không chứa vuốt. Một đồ thị con cảm sinh của một đồ thị không chứa vuốt cũng không chứa vuốt, vì một vuốt cảm sinh của đồ thị con cũng là một vuốt cảm sinh của $G$.

::: figure fig:fctr-claw {fig=d3-fctr-claw width=0.6}
Trái: vuốt $K_{1,3}$. Phải: chu trình 8 đỉnh với các dây cung $02$, $24$, $46$ và $60$. Các đỉnh kề của mỗi đỉnh chia thành nhiều nhất hai cặp kề nhau, nên đồ thị không chứa vuốt. Các cạnh đậm tạo thành một cặp ghép hoàn hảo.
:::

## Định lý Sumner

::: theorem thm:fctr-sumner (Sumner, Las Vergnas) {lean="none: Mathlib has no claw-free graphs; the proof is long"}
Mọi đồ thị liên thông không chứa vuốt có số đỉnh chẵn đều có một cặp ghép hoàn hảo.
:::

::: proof
Giả sử $G$ không có cặp ghép hoàn hảo. Theo định lý Tutte (@thm:gmat-tutte), có một tập $S$ với $\operatorname{odd}(G - S) > \lvert S \rvert$. Lấy một tập $S$ như vậy có kích thước nhỏ nhất. Vì $G$ liên thông và có số đỉnh chẵn, $\operatorname{odd}(G - \emptyset) = 0$, nên $S \ne \emptyset$. Vì $n$ chẵn, $\operatorname{odd}(G - S) \equiv \lvert S \rvert \pmod 2$ theo @prop:gmat-deficiency-parity, nên $\operatorname{odd}(G - S) \ge \lvert S \rvert + 2$.

Lấy $s \in S$ và đặt $S' = S - s$. Giả sử $s$ có đỉnh kề trong $a$ thành phần lẻ của $G - S$. Trong $G - S'$, đỉnh $s$ gộp các thành phần này, cùng các thành phần chẵn mà nó gặp, thành một thành phần. Các thành phần khác của $G - S$ không thay đổi. Vậy $G - S'$ có ít nhất $\operatorname{odd}(G - S) - a$ thành phần lẻ, và có thêm ít nhất một nữa khi $a$ chẵn, vì khi đó thành phần mới có số đỉnh lẻ. Theo cách chọn $S$, $\operatorname{odd}(G - S') \le \lvert S' \rvert = \lvert S \rvert - 1$. Vậy
$$ \lvert S \rvert + 2 - a \le \operatorname{odd}(G - S') \le \lvert S \rvert - 1 , $$
và $a \ge 3$. Vậy $s$ có các đỉnh kề $x$, $y$ và $z$ trong ba thành phần khác nhau của $G - S$. Chúng đôi một không kề nhau, nên $s, x, y, z$ cảm sinh một vuốt, mâu thuẫn.
:::

Chứng minh cho thấy nhiều hơn: mọi đỉnh của một tập vi phạm nhỏ nhất $S$ đều là tâm của một vuốt. Trong @fig:tutte-odd của D1, tâm $s$ gặp ba thành phần lẻ, và nó là tâm của một vuốt.

Cả hai điều kiện đều cần thiết. Hai tam giác rời nhau tạo thành một đồ thị không chứa vuốt có sáu đỉnh và không có cặp ghép hoàn hảo. Bản thân vuốt thì liên thông và có bốn đỉnh.

## Đồ thị đường

*Đồ thị đường* của một đồ thị $H$ có các cạnh của $H$ làm đỉnh. Hai đỉnh như vậy kề nhau trong đồ thị đường khi chúng có chung một đầu mút trong $H$. Các đồ thị đường không chứa vuốt. Giả sử cạnh $e = uv$ của $H$ có ba đỉnh kề trong đồ thị đường. Mỗi đỉnh kề đó chứa $u$ hoặc $v$, nên có hai trong số chúng chứa cùng một đầu mút, và hai đỉnh này kề nhau.

Vậy định lý Sumner áp dụng được cho các đồ thị đường. Một cặp ghép hoàn hảo của đồ thị đường ghép các cạnh của $H$ thành từng cặp có chung đầu mút, tức là thành các đường đi độ dài 2. @exr:fctr-paths-two dùng điều này để chia các cạnh của một đồ thị liên thông có số cạnh chẵn thành các đường đi độ dài 2.

::: check chk:fctr-claw-free
1. $K_{2,3}$ có không chứa vuốt không? Khối bát diện của @fig:fctr-euler-split có không chứa vuốt không?
2. Trong chứng minh của @thm:fctr-sumner, vì sao thành phần mới là lẻ khi $a$ chẵn?
3. Chứng minh rằng đồ thị Petersen có chứa vuốt, dù nó có một cặp ghép hoàn hảo.
:::
