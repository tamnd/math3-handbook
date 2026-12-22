---
title: Nhân tử và phân tích nhân tử
source: content/D3-graph-theory/03-factors/01-fctr-factors.md
source_hash: "e580a516"
translator: agent
reviewed_by: ""
---

Một cặp ghép hoàn hảo là một đồ thị con bao trùm trong đó mỗi đỉnh có bậc 1. Mục này đặt tên cho các đồ thị con bao trùm có bậc cố định và các cách chia một đồ thị thành chúng.

## Nhân tử

::: definition def:fctr-factor (Nhân tử)
Một **nhân tử** của một đồ thị $G$ là một đồ thị con bao trùm của $G$, tức là một đồ thị con $H$ với $V(H) = V(G)$.
:::

::: lean def:fctr-factor
:::

Một nhân tử được cho bởi tập cạnh của nó, và ta thường đồng nhất hai thứ đó.

::: definition def:fctr-k-factor ($k$-nhân tử)
Cho $k \ge 0$. Một **k-nhân tử** của $G$ là một nhân tử của $G$ trong đó mọi đỉnh có bậc $k$.
:::

::: lean def:fctr-k-factor
:::

Các cạnh của một 1-nhân tử tạo thành một cặp ghép hoàn hảo, và mỗi cặp ghép hoàn hảo là tập cạnh của một 1-nhân tử. Một 2-nhân tử là một tập các chu trình rời nhau cùng nhau đi qua mọi đỉnh. Một chu trình Hamilton là một 2-nhân tử chỉ có một chu trình. Một $k$-nhân tử của một đồ thị có $n$ đỉnh có $kn/2$ cạnh, nên $kn$ chẵn. Nói riêng, một đồ thị có số đỉnh lẻ không có 1-nhân tử.

::: definition def:fctr-factorization (Phân tích nhân tử)
Một *phân tích nhân tử* của $G$ là một tập các nhân tử của $G$ có các tập cạnh phân hoạch $E(G)$. Một **phân tích 1-nhân tử** là một phân tích nhân tử thành các 1-nhân tử, và một **phân tích 2-nhân tử** là một phân tích nhân tử thành các 2-nhân tử. Một đồ thị là *phân tích được thành 1-nhân tử* hay *phân tích được thành 2-nhân tử* khi nó có một phân tích như vậy.
:::

::: lean def:fctr-factorization
:::

Một đồ thị có một phân tích $k$-nhân tử thì chính quy, và bậc của nó là một bội của $k$. Một phân tích 1-nhân tử của một đồ thị $r$-chính quy cũng chính là một cách tô màu cạnh bằng $r$ màu: mỗi lớp màu là một cặp ghép hoàn hảo. Vậy một đồ thị $r$-chính quy $G$ phân tích được thành 1-nhân tử khi và chỉ khi $\chi'(G) = r$. Chương 6 nghiên cứu tô màu cạnh dưới góc nhìn này.

## Đồ thị đầy đủ và đồ thị hai phía

Giải đấu của @fig:fctr-opening là một phân tích 1-nhân tử của $K_6$. Cùng cách dựng đó dùng được cho mọi đồ thị đầy đủ có số đỉnh chẵn.

::: theorem thm:fctr-complete-one-factorization (Đồ thị đầy đủ có cấp chẵn) {lean="none: Mathlib has no 1-factorizations; the explicit construction is long"}
Với mọi $n \ge 1$, đồ thị đầy đủ $K_{2n}$ có một phân tích 1-nhân tử.
:::

::: proof
@prop:col-round-robin cho một cách tô màu cạnh của $K_{2n}$ bằng $2n - 1$ màu. Mỗi lớp màu là một cặp ghép, nên có nhiều nhất $n$ cạnh. Có $n(2n - 1)$ cạnh trong $2n - 1$ lớp, nên mỗi lớp có đúng $n$ cạnh và là một cặp ghép hoàn hảo.

Đây là cách tô màu ở dạng tường minh. Lấy các đỉnh $\infty$ và $0, 1, \dots, 2n - 2$, với phép tính modulo $2n - 1$. Nhân tử $F_i$ với $i = 0, \dots, 2n - 2$ có cạnh $\infty i$ và các cạnh $\{i - j, i + j\}$ với $j = 1, \dots, n - 1$. Một cạnh $ab$ với $a, b \ne \infty$ nằm trong $F_i$ khi $a + b \equiv 2i$. Vì $2n - 1$ lẻ, 2 có nghịch đảo modulo $2n - 1$, nên có đúng một $i$ như vậy. Cạnh $\infty a$ chỉ nằm trong $F_a$.
:::

Chứng minh của định lý tiếp theo lần lượt bỏ đi từng cặp ghép hoàn hảo.

::: theorem thm:fctr-regular-bipartite (Kőnig) {lean="none: Mathlib has Hall's theorem, but the induction on k that removes one perfect matching at a time is long"}
Cho $k \ge 1$. Mọi đồ thị hai phía $k$-chính quy đều có một phân tích 1-nhân tử.
:::

::: proof
Quy nạp theo $k$. Theo @cor:match-regular, đồ thị $G$ có một cặp ghép hoàn hảo $M$. Khi đó $G - M$ là một đồ thị hai phía $(k - 1)$-chính quy. Với $k = 1$ nó không có cạnh nào, và $\{M\}$ là phân tích cần tìm. Với $k \ge 2$ nó có một phân tích 1-nhân tử theo giả thiết quy nạp, và $M$ bổ sung cho đủ.
:::

Chứng minh của @cor:match-regular đếm cạnh và không dùng việc đồ thị là đơn. Vậy định lý cũng đúng cho các đa đồ thị hai phía.

Một đồ thị chính quy không hai phía không nhất thiết phân tích được thành 1-nhân tử, ngay cả khi nó có một 1-nhân tử. Đồ thị Petersen của @fig:fctr-every-edge là đồ thị bậc ba và có một cặp ghép hoàn hảo, nhưng không có phân tích 1-nhân tử. Chương 6 chứng minh điều này bằng tô màu cạnh. Trong @sec:fctr-petersen, một cầu cho một vật cản đơn giản hơn.

::: check chk:fctr-factors
1. Viết ra vòng đấu của @fig:fctr-opening chứa cạnh $5\,2$.
2. Cho $G$ là một đồ thị hai phía $k$-chính quy với hai phía $X$ và $Y$ và $k \ge 1$. Chứng minh rằng $\lvert X \rvert = \lvert Y \rvert$.
3. Với những $n$ và $r$ nào thì một đồ thị $r$-chính quy có $n$ đỉnh có thể có một 1-nhân tử?
:::
