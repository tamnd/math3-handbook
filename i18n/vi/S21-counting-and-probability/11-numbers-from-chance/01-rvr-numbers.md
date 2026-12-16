---
title: "Một số cho mỗi kết quả"
source: content/S21-counting-and-probability/11-numbers-from-chance/01-rvr-numbers.md
source_hash: "103b8164"
translator: agent
reviewed_by: ""
---

Gieo một con xúc xắc đỏ và một con xúc xắc xanh. Không gian mẫu $\Omega$ của Chương 7 có 36 cặp $(r, b)$. Trong nhiều trò chơi, chỉ một số là quan trọng: tổng $r + b$. Tổng không phải là một kết quả. Nó là một số mà ta tính từ kết quả. Kết quả $(2, 5)$ cho tổng 7, và kết quả $(6, 6)$ cho tổng 12.

## Biến ngẫu nhiên

::: definition def:rvr-variable (Biến ngẫu nhiên) {lean="none: the school name for a real function on a finite sample space, a measurable map to the reals in Mathlib"}
Cho $\Omega$ là không gian mẫu của một phép thử. Một **biến ngẫu nhiên** $X$ là một quy tắc gán một số $X(\omega)$ cho mỗi kết quả $\omega$ trong $\Omega$.
:::

Ta viết các biến ngẫu nhiên bằng chữ in hoa, như $X$, $Y$ và $S$. Với hai con xúc xắc, tổng là biến ngẫu nhiên $S$ với $S(r, b) = r + b$. Các biến ngẫu nhiên khác trên cùng không gian mẫu là số lớn hơn $M(r, b) = \max(r, b)$, hiệu $D(r, b) = |r - b|$, và số mặt 6.

Cái tên này không tốt. Một biến ngẫu nhiên không ngẫu nhiên, và nó cũng không phải là một biến. Nó là một quy tắc cố định, một hàm trên $\Omega$. Chỉ có kết quả là ngẫu nhiên. Mỗi lần ta gieo xúc xắc, sự ngẫu nhiên chọn kết quả $\omega$, và quy tắc cho số $X(\omega)$.

::: example ex:rvr-coins (Bốn đồng xu)
Tung bốn đồng xu. Không gian mẫu có $2^4 = 16$ chuỗi bốn chữ cái H và T, tất cả đồng khả năng. Gọi $X$ là số mặt ngửa. Khi đó $X(\mathrm{HHTH}) = 3$, $X(\mathrm{TTTT}) = 0$ và $X(\mathrm{HTHT}) = 2$. Biến ngẫu nhiên $Y$, số mặt sấp, có $Y(\omega) = 4 - X(\omega)$ với mỗi kết quả $\omega$.
:::

## Các biến cố từ một biến ngẫu nhiên

Một biến ngẫu nhiên cho các biến cố mới. Biến cố “$X = 2$” là tập các kết quả $\omega$ với $X(\omega) = 2$:
$$ \{X = 2\} = \{\omega \in \Omega : X(\omega) = 2\}. $$
Với bốn đồng xu, nó là tập $\{\mathrm{HHTT}, \mathrm{HTHT}, \mathrm{HTTH}, \mathrm{THHT}, \mathrm{THTH}, \mathrm{TTHH}\}$. Một chuỗi có 2 mặt ngửa là một cách chọn 2 vị trí từ 4 vị trí, nên tập này có $\binom{4}{2} = 6$ phần tử, và $P(X = 2) = \frac{6}{16} = \frac{3}{8}$.

Tương tự, “$X \ge 3$” là biến cố $\{\omega : X(\omega) \ge 3\}$, và “$X$ lẻ” là biến cố $\{\omega : X(\omega) \text{ lẻ}\}$. Ta bỏ dấu ngoặc nhọn trong một xác suất, và viết $P(X = 2)$ và $P(X \ge 3)$.

::: example ex:rvr-sum (Tổng của hai con xúc xắc)
Với tổng $S$ của hai con xúc xắc, biến cố $S = 9$ là $\{(3, 6), (4, 5), (5, 4), (6, 3)\}$, nên $P(S = 9) = \frac{4}{36} = \frac{1}{9}$. Biến cố $S \ge 11$ là $\{(5, 6), (6, 5), (6, 6)\}$, nên $P(S \ge 11) = \frac{3}{36} = \frac{1}{12}$.
:::

## Các biến ngẫu nhiên mới từ các biến ngẫu nhiên cũ

Các biến ngẫu nhiên trên cùng một không gian mẫu có thể được cộng và nhân với nhau, theo từng kết quả. Nếu $X$ và $Y$ là các biến ngẫu nhiên trên $\Omega$, thì $X + Y$ là biến ngẫu nhiên có giá trị $X(\omega) + Y(\omega)$ tại $\omega$. Tương tự, $3X$, $X - 2$, $X^2$ và $XY$ là các biến ngẫu nhiên. Với hai con xúc xắc, gọi $R(r, b) = r$ là số trên xúc xắc đỏ và $B(r, b) = b$ là số trên xúc xắc xanh. Khi đó $S = R + B$.

::: example ex:rvr-game (Một trò chơi ở hội chợ)
Một gian hàng ở hội chợ lấy 3 cho mỗi lần chơi. Người chơi gieo hai con xúc xắc và thắng 10 nếu tổng ít nhất là 10. Gọi $W$ là số tiền thắng và $G$ là tiền lãi, tức là số tiền thắng trừ giá chơi. Khi đó $W = 10$ trên 6 kết quả có tổng 10, 11 hoặc 12, và $W = 0$ trên 30 kết quả còn lại. Tiền lãi là biến ngẫu nhiên $G = W - 3$. Nó có giá trị 7 trên 6 kết quả và giá trị $-3$ trên 30 kết quả.
:::

::: pitfall pit:rvr-value (Một giá trị không phải là một kết quả)
Pia nói: “Tổng của hai con xúc xắc có 11 giá trị, từ 2 đến 12, nên $P(S = 7) = \frac{1}{11}$.” 11 giá trị này không đồng khả năng. Giá trị 7 đến từ 6 trong 36 kết quả đồng khả năng, và giá trị 2 chỉ đến từ $(1, 1)$. Vậy $P(S = 7) = \frac{6}{36} = \frac{1}{6}$ và $P(S = 2) = \frac{1}{36}$. Để tìm $P(X = x)$, hãy quay lại các kết quả, và cộng các xác suất của các kết quả cho giá trị $x$.
:::

::: check chk:rvr-numbers
1. Gieo hai con xúc xắc, và $D$ là hiệu của hai số, số lớn hơn trừ số nhỏ hơn. Tìm $D(2, 5)$, $D(4, 4)$ và $D(6, 1)$. Viết biến cố $D = 4$ thành một tập kết quả.
2. Tung ba đồng xu, và $X$ là số mặt ngửa trừ số mặt sấp. $X$ có thể nhận những giá trị nào? Tìm $P(X = 1)$.
3. Một túi có 3 quả bóng đỏ và 2 quả bóng xanh. Lấy ra hai quả bóng mà không trả lại quả thứ nhất. Gọi $X$ là số quả bóng đỏ được lấy ra. Liệt kê các kết quả dưới dạng các cặp quả bóng có thứ tự và tìm $P(X = 1)$.
4. Trong @ex:rvr-game, viết $G$ dưới dạng $aW + b$, và tìm $P(G > 0)$.
:::
