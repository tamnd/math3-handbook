---
title: Đi một vòng quanh đa giác
source: content/S12-geometry-and-transformations/02-triangle-angle-sum/05-asum-walk.md
source_hash: "18b69020"
translator: agent
reviewed_by: ""
---

Mai đi một vòng quanh một công viên có hình ngũ giác lồi. Tại mỗi góc, cô rẽ trái và đi dọc theo cạnh tiếp theo. Khi trở lại điểm xuất phát, cô quay mặt về cùng hướng như lúc bắt đầu. Cô đã quay tất cả bao nhiêu?

## Các góc ngoài của một đa giác

Tại mỗi đỉnh của một đa giác lồi, hãy kéo dài một cạnh ra ngoài đỉnh đó. Góc giữa phần kéo dài và cạnh tiếp theo là một góc ngoài của đa giác tại đỉnh đó, như với tam giác trong @def:asum-exterior. Khi bạn đi một vòng quanh đa giác, góc ngoài tại một đỉnh là góc mà bạn quay tại đó.

Tại mỗi đỉnh, góc trong và góc ngoài nằm cạnh nhau trên một đường thẳng, nên chúng bù nhau.

::: theorem thm:asum-exterior-sum (Các góc ngoài của một đa giác)
Tại mỗi đỉnh của một đa giác lồi, lấy một góc ngoài. Các góc ngoài này có tổng bằng $360^\circ$.
:::

::: proof
Giả sử đa giác có $n$ cạnh. Tại mỗi đỉnh trong $n$ đỉnh, góc trong và góc ngoài có tổng bằng $180^\circ$. Vì vậy tất cả các góc trong và góc ngoài cùng nhau có tổng bằng $n \times 180^\circ$. Theo @thm:asum-polygon-sum, các góc trong có tổng bằng $(n - 2) \times 180^\circ$. Vì vậy các góc ngoài có tổng bằng
$$n \times 180^\circ - (n - 2) \times 180^\circ = 2 \times 180^\circ = 360^\circ.$$
:::

Kết quả không phụ thuộc vào $n$. Đây chính là góc quay trong chuyến đi của Mai, như trong @fig:asum-walk. Tại mỗi góc, cô quay một góc bằng góc ngoài. Cuối cùng cô lại quay mặt về hướng ban đầu, sau một vòng quay trọn. Ở (b), năm góc ngoài được chuyển về một điểm, và chúng lấp đầy một vòng quay trọn.

::: figure fig:asum-walk {fig=s12-asum-walk width=0.9}
(a) Một chuyến đi quanh một ngũ giác, rẽ trái một góc bằng góc ngoài tại mỗi góc. (b) Năm lần quay, chuyển về một điểm, tạo thành một vòng quay trọn $360^\circ$.
:::

## Trở lại với đa giác đều

$n$ góc ngoài của một đa giác đều bằng nhau, vì các góc trong bằng nhau. Vì vậy mỗi góc ngoài bằng $360^\circ \div n$, và mỗi góc trong bằng $180^\circ - 360^\circ \div n$. Đây thường là cách nhanh nhất để tìm góc trong.

::: example ex:asum-twenty (Một đa giác đều có 20 cạnh)
Mỗi góc ngoài bằng $360^\circ \div 20 = 18^\circ$. Vì vậy mỗi góc trong bằng $180^\circ - 18^\circ = 162^\circ$. Với @cor:asum-regular-angle, cũng góc đó bằng $18 \times 180^\circ \div 20 = 162^\circ$.
:::

::: example ex:asum-robot (Một rô-bốt vẽ lục giác)
Một rô-bốt nhỏ có gắn bút chỉ biết đi thẳng và rẽ trái. Để vẽ một lục giác đều có cạnh $10$ cm, nó lặp lại sáu lần: “đi thẳng $10$ cm, rẽ trái $60^\circ$”. Góc rẽ là góc ngoài, $360^\circ \div 6 = 60^\circ$, không phải góc trong $120^\circ$. Với các góc rẽ $120^\circ$, rô-bốt vẽ một tam giác đều, và nó đi quanh tam giác hai lần.
:::

## Gạch lát sàn

Một mặt sàn được lát bằng các viên gạch cùng hình một đa giác đều, không có khe hở và không chồng lên nhau. Ở chỗ các góc của các viên gạch gặp nhau tại một điểm, các góc của chúng lấp đầy một vòng quay trọn. Vì vậy $k$ góc bằng nhau $\alpha$ cho $k\alpha = 360^\circ$.

::: proposition prop:asum-three-tilings (Ba loại gạch đều)
Các bản sao của một đa giác đều có thể lấp đầy phần mặt phẳng quanh một điểm, không có khe hở và không chồng lên nhau, chỉ khi đa giác đó là tam giác đều, hình vuông hoặc lục giác đều.
:::

::: proof
Giả sử $k$ bản sao của một đa giác đều có $n$ cạnh gặp nhau tại một điểm, mỗi bản sao có góc trong $\alpha$. Khi đó $k\alpha = 360^\circ$. Mỗi góc trong của một đa giác đều ít nhất bằng $60^\circ$ và nhỏ hơn $180^\circ$. Vì vậy $k$ nhiều nhất bằng 6 và ít nhất bằng 3. Ta thử bốn số này.

- $k = 3$: $\alpha = 120^\circ$. Góc ngoài bằng $60^\circ = 360^\circ \div 6$, nên $n = 6$, lục giác.
- $k = 4$: $\alpha = 90^\circ$, góc ngoài bằng $90^\circ$, và $n = 4$, hình vuông.
- $k = 5$: $\alpha = 72^\circ$. Góc ngoài bằng $108^\circ$, và $360 \div 108$ không phải là một số tự nhiên. Không có đa giác đều nào có góc này.
- $k = 6$: $\alpha = 60^\circ$, góc ngoài bằng $120^\circ$, và $n = 3$, tam giác.
:::

@fig:asum-tiles cho thấy ba kiểu lát sàn. Loài ong xây tổ từ những ô có hình lục giác.

::: figure fig:asum-tiles {fig=s12-asum-tiles width=0.95}
Ba kiểu lát sàn bằng một loại gạch đều: 6 tam giác, 4 hình vuông hoặc 3 lục giác tại mỗi điểm.
:::

Ba ngũ giác đều tại một điểm cho $3 \times 108^\circ = 324^\circ$, và chúng để lại một khe hở $36^\circ$. Một ngũ giác thứ tư không vừa khe hở đó, vì $4 \times 108^\circ = 432^\circ$ lớn hơn một vòng quay trọn. @fig:asum-pentagons cho thấy khe hở này.

::: figure fig:asum-pentagons {fig=s12-asum-pentagons width=0.85}
(a) Ba ngũ giác đều tại một điểm để lại một khe hở $36^\circ$. (b) Hai bát giác đều và một hình vuông lấp đầy phần mặt phẳng quanh một điểm: $135^\circ + 135^\circ + 90^\circ = 360^\circ$.
:::

Với hai loại gạch, có thể lát được nhiều kiểu sàn hơn. Hai bát giác đều và một hình vuông lấp đầy quanh một điểm, như trong @fig:asum-pentagons (b). Nhiều sàn nhà cũ trong bếp và hành lang có kiểu lát này.

::: check chk:asum-walk
1. Hãy tìm mỗi góc ngoài và mỗi góc trong của một đa giác đều có 12 cạnh.
2. Mỗi góc ngoài của một đa giác đều bằng $24^\circ$. Nó có bao nhiêu cạnh?
3. Một rô-bốt lặp lại “đi thẳng $5$ cm, rẽ trái $45^\circ$”. Nó vẽ hình gì?
4. Một lục giác đều, hai hình vuông và một tam giác đều có lấp đầy được phần mặt phẳng quanh một điểm không?
:::
