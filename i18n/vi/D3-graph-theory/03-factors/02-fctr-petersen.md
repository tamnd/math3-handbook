---
title: Nhìn lại định lý Petersen
source: content/D3-graph-theory/03-factors/02-fctr-petersen.md
source_hash: "73e31698"
translator: agent
reviewed_by: ""
---

D1 đã chứng minh định lý Petersen: một đồ thị bậc ba không có cầu có một cặp ghép hoàn hảo (@thm:match-petersen). Chứng minh đếm các cạnh giữa một tập $S$ và các thành phần lẻ của $G - S$. Cùng phép đếm đó dùng được cho mọi đồ thị chính quy, và nó cho một cặp ghép hoàn hảo tránh một số cạnh cho trước.

## Đồ thị chính quy có độ liên thông cạnh cao

Như trong Chương 1, với một tập đỉnh $X$, $[X, \overline{X}]$ là tập các cạnh có đúng một đầu mút trong $X$.

::: theorem thm:fctr-regular-edge-connected (Plesník) {lean="none: needs Tutte's theorem with a count of the edges from odd components; the proof is long"}
Cho $r \ge 2$, và cho $G$ là một đồ thị $r$-chính quy, $(r - 1)$-liên thông cạnh, có số đỉnh chẵn. Khi đó với mọi tập $F$ gồm nhiều nhất $r - 1$ cạnh, đồ thị $G - F$ có một cặp ghép hoàn hảo.
:::

::: proof
Ta kiểm tra điều kiện của định lý Tutte (@thm:gmat-tutte) cho $G - F$. Cho $S$ là một tập đỉnh, và $q$ là số thành phần lẻ của $G - F - S$. Cho $K$ là tập đỉnh của một trong các thành phần đó. Tổng các bậc trong $G$ của các đỉnh của $K$ là $r \lvert K \rvert = 2 e(K) + \lvert [K, \overline{K}] \rvert$, trong đó $e(K)$ đếm các cạnh của $G$ nằm trong $K$. Vì $\lvert K \rvert$ lẻ, $\lvert [K, \overline{K}] \rvert \equiv r \pmod 2$.

Vì $n$ chẵn và $\lvert K \rvert$ lẻ, $K \ne V(G)$. Vậy $[K, \overline{K}]$ tách $K$ khỏi các đỉnh còn lại, và $\lvert [K, \overline{K}] \rvert \ge r - 1$ theo độ liên thông cạnh. Kết hợp với tính chẵn lẻ, $\lvert [K, \overline{K}] \rvert \ge r$.

Một cạnh của $[K, \overline{K}]$ hoặc có đầu mút trong $S$ hoặc nằm trong $F$, vì nếu không thì đầu mút còn lại của nó sẽ nằm trong $K$. Một cạnh của $F$ nằm trong nhiều nhất hai tập $[K, \overline{K}]$. Vậy có ít nhất $rq - 2 \lvert F \rvert$ cạnh nối $S$ với các thành phần lẻ. Các đỉnh của $S$ là đầu mút của đúng $r \lvert S \rvert$ cạnh, nên
$$ rq - 2(r - 1) \le rq - 2 \lvert F \rvert \le r \lvert S \rvert . $$
Từ đó $q \le \lvert S \rvert + 2 - 2/r < \lvert S \rvert + 2$. Số đỉnh của $G - F$ chẵn, nên $q \equiv \lvert S \rvert \pmod 2$, như trong @prop:gmat-deficiency-parity. Vậy $q \le \lvert S \rvert$, và định lý Tutte cho một cặp ghép hoàn hảo của $G - F$.
:::

Cả hai điều kiện đều cần thiết. Tập $F$ gồm $r$ cạnh tại một đỉnh làm cho đỉnh đó bị cô lập. Đồ thị của @fig:tutte-odd trong D1 là đồ thị bậc ba và liên thông, nhưng nó có một cầu, và nó không có cặp ghép hoàn hảo. @exr:fctr-plesnik-sharp mở rộng ví dụ này cho mọi $r$ lẻ.

## Đồ thị bậc ba

Với $r = 3$, định lý nói rằng một đồ thị bậc ba không có cầu vẫn giữ được một cặp ghép hoàn hảo sau khi bỏ đi hai cạnh bất kỳ. Kết quả này thuộc về Schönberger.

::: theorem thm:fctr-schonberger (Schönberger) {lean="none: a long proof on cubic graphs without bridges"}
Cho $G$ là một đồ thị bậc ba không có cầu, và cho $e$ và $f$ là hai cạnh của $G$. Khi đó $G$ có một cặp ghép hoàn hảo không chứa $e$ cũng không chứa $f$.
:::

::: proof
Một đồ thị bậc ba có $3n = 2m$, nên $n$ chẵn, và điều này cũng đúng với mỗi thành phần. Một thành phần không có cầu là 2-liên thông cạnh. Áp dụng @thm:fctr-regular-edge-connected với $r = 3$ cho mỗi thành phần $C$, với $F$ là tập các cạnh của $C$ nằm trong số $e$ và $f$. Hợp của các cặp ghép hoàn hảo là một cặp ghép hoàn hảo của $G$.
:::

Hai cạnh là nhiều nhất mà ta có thể đòi hỏi: một cặp ghép hoàn hảo của $K_4$ gặp mỗi tam giác (@exr:fctr-small). Định lý cũng đặt được một cặp ghép hoàn hảo đi qua một cạnh cho trước bất kỳ. Điều này trả lời @exr:gmat-edge-through.

::: theorem thm:fctr-every-edge (Mọi cạnh nằm trong một cặp ghép hoàn hảo) {lean="none: rests on thm:fctr-schonberger"}
Trong một đồ thị bậc ba không có cầu, mọi cạnh đều nằm trong một cặp ghép hoàn hảo nào đó.
:::

::: proof
Cho $xy$ là một cạnh, và cho $e$ và $f$ là hai cạnh còn lại tại $x$. Theo @thm:fctr-schonberger, có một cặp ghép hoàn hảo $M$ tránh $e$ và $f$. Nó phủ $x$, nên $xy \in M$.
:::

@fig:fctr-every-edge minh họa chứng minh trên đồ thị Petersen.

::: figure fig:fctr-every-edge {fig=d3-fctr-every-edge width=0.38}
Đồ thị Petersen. Để đưa cạnh được đánh dấu $xy$ vào một cặp ghép hoàn hảo, hãy tránh hai cạnh nét đứt tại $x$. Các cạnh đậm tạo thành một cặp ghép hoàn hảo làm được điều đó.
:::

Nếu $M$ là một cặp ghép hoàn hảo của một đồ thị bậc ba $G$, thì $G - M$ là 2-chính quy, nên nó là một 2-nhân tử. Vậy một đồ thị bậc ba không có cầu tách thành một 1-nhân tử và một 2-nhân tử. Khi 2-nhân tử chỉ có các chu trình chẵn, nó tách tiếp thành hai 1-nhân tử, và $G$ phân tích được thành 1-nhân tử. Chẳng hạn điều này đúng khi $G$ có một chu trình Hamilton (@exr:fctr-hamiltonian-cubic).

## Cầu

Một cầu cho kết quả ngược lại: nó buộc chính nó nằm trong mọi cặp ghép hoàn hảo.

::: proposition prop:fctr-bridge-no-matching (Cầu trong đồ thị bậc ba) {lean="none: needs the parity of the two sides of a bridge in a cubic graph; the proof is long"}
Cho $G$ là một đồ thị bậc ba có một cầu $e$. Khi đó mọi cặp ghép hoàn hảo của $G$ đều chứa $e$. Vậy $G$ không có phân tích 1-nhân tử.
:::

::: proof
Cho $X$ là tập đỉnh của thành phần của $G - e$ chứa một đầu mút của $e$. Khi đó $[X, \overline{X}] = \{e\}$, và $3 \lvert X \rvert = 2 e(X) + 1$. Vậy $\lvert X \rvert$ lẻ. Một cặp ghép hoàn hảo $M$ ghép cặp các đỉnh của $X$, nên có một đỉnh của $X$ được ghép với một đỉnh ngoài $X$, và $e \in M$. Ba nhân tử của một phân tích 1-nhân tử là các cặp ghép hoàn hảo rời nhau, và chúng không thể cùng chứa $e$.
:::

@fig:fctr-bridged-cubic cho thấy một đồ thị bậc ba có một cầu. Nó có một cặp ghép hoàn hảo, như @cor:gmat-petersen-again bảo đảm, nhưng không có phân tích 1-nhân tử. Với ba cầu tại một đỉnh, như trong @fig:tutte-odd, đồ thị hoàn toàn không có cặp ghép hoàn hảo.

::: figure fig:fctr-bridged-cubic {fig=d3-fctr-bridged-cubic width=0.55}
Một đồ thị bậc ba có một cầu $z z'$. Mỗi phía có năm đỉnh, một số lẻ, nên mọi cặp ghép hoàn hảo đều dùng cầu. Các cạnh đậm tạo thành một cặp ghép như vậy.
:::

::: check chk:fctr-petersen
1. Chứng minh của @thm:fctr-regular-edge-connected dùng $\lvert F \rvert \le r - 1$ ở đâu? Nó dùng độ liên thông cạnh ở đâu?
2. Trong @fig:fctr-bridged-cubic, đỉnh $z$ có thể được ghép với những đỉnh nào?
3. Tìm một cặp ghép hoàn hảo của đồ thị Petersen trong @fig:fctr-every-edge chứa cạnh $0\,1$.
:::
