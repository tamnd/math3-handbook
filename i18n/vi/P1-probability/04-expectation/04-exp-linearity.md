---
title: Tính tuyến tính và kỳ vọng của một hàm
source: content/P1-probability/04-expectation/04-exp-linearity.md
source_hash: "823b0262"
translator: agent
reviewed_by: ""
---

Trong một bữa tiệc, $n$ vị khách gửi mũ ở cửa. Cuối buổi, các chiếc mũ được trả lại theo một thứ tự ngẫu nhiên: mỗi thứ tự trong $n!$ thứ tự đều có cùng khả năng. Trung bình có bao nhiêu vị khách nhận lại đúng mũ của mình? Phân phối của số này không đơn giản: xác suất để không ai nhận đúng mũ của mình liên quan đến các hoán vị không điểm bất động của D1. Nhưng giá trị trung bình bằng 1, với mọi $n$, và chứng minh chỉ cần hai dòng. Nó dùng quy tắc hữu ích nhất của chương này: kỳ vọng của một tổng bằng tổng các kỳ vọng.

## Tính tuyến tính và tính đơn điệu

::: theorem thm:linearity-expectation (Tính tuyến tính và tính đơn điệu)
Cho $X$ và $Y$ là các biến ngẫu nhiên khả tích trên cùng một không gian xác suất, và cho $a, b \in \mathbb{R}$. Khi đó $aX + bY$ khả tích, và
$$ \mathbb{E}[aX + bY] = a \, \mathbb{E}[X] + b \, \mathbb{E}[Y] . $$
Nếu $X \le Y$ tại mọi kết cục thì $\mathbb{E}[X] \le \mathbb{E}[Y]$.
:::

::: proof
Chứng minh gồm ba bước. Bước thứ nhất được trình bày đầy đủ ở đây. Bước thứ hai dùng phần 1 của @thm:exp-general-agrees, được chứng minh ở N6.

Bước 1: hữu hạn giá trị. Cho $X$ có các giá trị $s \in S$ và $Y$ có các giá trị $t \in T$, với $S$ và $T$ hữu hạn. Các biến cố $A_{st} = \{X = s, Y = t\}$ rời nhau, và hợp của chúng là $\Omega$. Vậy $\mathbb{P}(X = s) = \sum_{t} \mathbb{P}(A_{st})$ và $\mathbb{E}[X] = \sum_{s, t} s \, \mathbb{P}(A_{st})$, và tương tự $\mathbb{E}[Y] = \sum_{s, t} t \, \mathbb{P}(A_{st})$. Biến $Z = aX + bY$ nhận giá trị $z$ trên hợp của các biến cố $A_{st}$ với $as + bt = z$. Do đó
$$ \mathbb{E}[Z] = \sum_{z} z \sum_{as + bt = z} \mathbb{P}(A_{st}) = \sum_{s, t} (as + bt) \, \mathbb{P}(A_{st}) = a \, \mathbb{E}[X] + b \, \mathbb{E}[Y] . $$

Bước 2: $X, Y \ge 0$ và $a, b \ge 0$. Đặt $X_n = \psi_n(X)$ và $Y_n = \psi_n(Y)$. Các biến $a X_n + b Y_n$ nhận hữu hạn giá trị, không âm, và tăng tới $aX + bY$. Theo phần 1 của @thm:exp-general-agrees và theo Bước 1,
$$ \mathbb{E}[aX + bY] = \lim_n \mathbb{E}[a X_n + b Y_n] = \lim_n \big(a \, \mathbb{E}[X_n] + b \, \mathbb{E}[Y_n]\big) = a \, \mathbb{E}[X] + b \, \mathbb{E}[Y] , $$
kể cả khi một số giá trị bằng $\infty$. Đặc biệt, $0 \le X \le Y$ cho $\mathbb{E}[Y] = \mathbb{E}[X] + \mathbb{E}[Y - X] \ge \mathbb{E}[X]$.

Bước 3: trường hợp tổng quát. Từ $|aX + bY| \le |a| \, |X| + |b| \, |Y|$ và Bước 2, ta có $\mathbb{E}[|aX + bY|] \le |a| \, \mathbb{E}[|X|] + |b| \, \mathbb{E}[|Y|] < \infty$, nên $aX + bY$ khả tích. Với $a = -1$: $(-X)^+ = X^-$ và $(-X)^- = X^+$, nên $\mathbb{E}[-X] = -\mathbb{E}[X]$. Với $a > 0$: $(aX)^\pm = a X^\pm$, nên $\mathbb{E}[aX] = a \, \mathbb{E}[X]$ theo Bước 2. Với tổng, viết $Z = X + Y$. Khi đó $Z^+ - Z^- = X^+ - X^- + Y^+ - Y^-$, nên
$$ Z^+ + X^- + Y^- = Z^- + X^+ + Y^+ . $$
Cả hai vế đều là tổng của các biến không âm khả tích. Bước 2 cho $\mathbb{E}[Z^+] + \mathbb{E}[X^-] + \mathbb{E}[Y^-] = \mathbb{E}[Z^-] + \mathbb{E}[X^+] + \mathbb{E}[Y^+]$, và mọi số này đều hữu hạn. Chuyển vế: $\mathbb{E}[Z] = \mathbb{E}[X] + \mathbb{E}[Y]$. Cuối cùng, nếu $X \le Y$ thì $Y - X \ge 0$, nên $\mathbb{E}[Y] - \mathbb{E}[X] = \mathbb{E}[Y - X] \ge 0$.
:::

::: lean thm:linearity-expectation
:::

Bằng quy nạp, $\mathbb{E}[X_1 + \cdots + X_n] = \mathbb{E}[X_1] + \cdots + \mathbb{E}[X_n]$ với các biến khả tích $X_1, \ldots, X_n$. Ngoài ra $\mathbb{E}[X + c] = \mathbb{E}[X] + c$ với một hằng số $c$, và $|\mathbb{E}[X]| \le \mathbb{E}[|X|]$, suy ra từ $-|X| \le X \le |X|$. Không cần tính độc lập: các biến có thể phụ thuộc lẫn nhau theo bất kỳ cách nào.

::: example ex:exp-hats (Ví dụ mẫu: những chiếc mũ)
Gọi $I_k$ là hàm chỉ thị của biến cố “khách $k$ nhận đúng mũ của mình”. Mỗi chiếc mũ có cùng khả năng đến tay mỗi vị khách, nên $\mathbb{E}[I_k] = \mathbb{P}(I_k = 1) = \frac1n$. Số khách nhận đúng mũ của mình là $N = I_1 + \cdots + I_n$. Theo tính tuyến tính,
$$ \mathbb{E}[N] = \sum_{k=1}^{n} \mathbb{E}[I_k] = n \cdot \frac1n = 1 . $$
Các biến cố này không độc lập: nếu $n - 1$ vị khách nhận đúng mũ của mình thì vị khách cuối cùng cũng nhận đúng mũ. Tính tuyến tính không bận tâm đến điều đó.
:::

Tương tự, số lần ra mặt ngửa trong $n$ lần tung một đồng xu có xác suất ra mặt ngửa $p$ là tổng của $n$ hàm chỉ thị, mỗi hàm có giá trị trung bình $p$. Vậy giá trị trung bình của nó là $np$. Chương 5 thu được kết quả này từ các xác suất nhị thức, với nhiều công sức hơn.

## Kỳ vọng của một hàm của X

Cho $X$ là một con xúc xắc cân đối. $\mathbb{E}[X^2]$ bằng bao nhiêu? Biến $Y = X^2$ nhận các giá trị 1, 4, 9, 16, 25, 36, mỗi giá trị với xác suất $\frac16$, nên $\mathbb{E}[Y] = \frac{91}{6}$. Ta không cần phân phối của $Y$: ta có thể lấy các giá trị $x^2$ với trọng số là các xác suất $p_X(x)$ của $X$. Khi $g$ không phải là đơn ánh, nhiều giá trị của $X$ cho cùng một giá trị của $g(X)$, và các xác suất của chúng cộng lại, như ở @fig:exp-lotus. Các nhà thống kê đã dùng quy tắc này từ rất lâu trước khi có người chứng minh nó, và vì thế nó mang tên “luật của nhà thống kê vô thức”.

::: figure fig:exp-lotus {fig=p1-lotus width=1}
Luật của nhà thống kê vô thức với $X$ có phân phối đều trên $\{-2, -1, 0, 1, 2\}$ và $g(x) = x^2$. (a) Hàm khối xác suất của $X$, với các mũi tên đến các giá trị của $g$. (b) Hàm khối xác suất của $Y = X^2$: mỗi cột tại 1 và tại 4 gộp hai cột lại. Cả hai cách đều cho $\mathbb{E}[X^2] = 2$.
:::

::: theorem thm:lotus (Luật của nhà thống kê vô thức)
Cho $X$ là một biến ngẫu nhiên và $g : \mathbb{R} \to \mathbb{R}$ là một hàm sao cho $g(X)$ là một biến ngẫu nhiên.

1. Nếu $X$ rời rạc với các giá trị $x \in S$, thì $g(X)$ khả tích khi và chỉ khi $\sum_{x \in S} |g(x)| \, p_X(x) < \infty$, và khi đó
$$ \mathbb{E}[g(X)] = \sum_{x \in S} g(x) \, p_X(x) . $$
2. Nếu $X$ có mật độ $f_X$ và $g$ liên tục từng khúc, thì $g(X)$ khả tích khi và chỉ khi $\int_{-\infty}^{\infty} |g(x)| f_X(x) \, dx < \infty$, và khi đó
$$ \mathbb{E}[g(X)] = \int_{-\infty}^{\infty} g(x) \, f_X(x) \, dx . $$
:::

::: proof
Phần 1. Biến $Y = g(X)$ rời rạc, với các giá trị $y \in g(S)$. Biến cố $\{Y = y\}$ là hợp rời của các biến cố $\{X = x\}$ với $g(x) = y$, nên $p_Y(y) = \sum_{x : g(x) = y} p_X(x)$. Một tổng các số hạng không âm có thể nhóm theo bất kỳ cách nào, nên
$$ \sum_{y} |y| \, p_Y(y) = \sum_{y} \sum_{x : g(x) = y} |g(x)| \, p_X(x) = \sum_{x \in S} |g(x)| \, p_X(x) . $$
Điều này chứng minh điều kiện. Khi các tổng hữu hạn, ta nhóm các số hạng có $g(x) > 0$ và các số hạng có $g(x) < 0$ theo cùng cách đó, rồi trừ cho nhau.

Phần 2. Chứng minh tổng quát ở N6. Ta chứng minh trường hợp $g$ khả vi trên một khoảng mở $J$ chứa các giá trị của $X$, với $g' > 0$ và $g'$ liên tục. Khi đó $g$ tăng ngặt, và theo @thm:density-transform, biến $Y = g(X)$ có mật độ $f_Y(y) = f_X(h(y)) \, h'(y)$ trên $g(J)$, trong đó $h$ là hàm ngược của $g$. Phép đổi biến $y = g(x)$, $x = h(y)$ cho
$$ \int_{g(J)} |y| \, f_Y(y) \, dy = \int_{g(J)} |y| \, f_X(h(y)) \, h'(y) \, dy = \int_J |g(x)| \, f_X(x) \, dx , $$
và đẳng thức tương tự khi không có dấu giá trị tuyệt đối.
:::

::: lean thm:lotus
:::

::: example ex:exp-lotus-examples (Kỳ vọng của các hàm)
1. Với $X$ có phân phối đều trên $[0, 1]$: $\mathbb{E}[X^2] = \int_0^1 x^2 \, dx = \frac13$, và $\mathbb{E}[X^2]$ không bằng $\mathbb{E}[X]^2 = \frac14$.
2. Với $X$ có phân phối mũ với cường độ $\lambda$ và $t < \lambda$: $\mathbb{E}[e^{tX}] = \int_0^\infty e^{tx} \lambda e^{-\lambda x} \, dx = \frac{\lambda}{\lambda - t}$. Khi $t \ge \lambda$, tích phân phân kỳ, và $e^{tX}$ không khả tích.
3. Với số lần tung $N$ đến mặt ngửa đầu tiên của một đồng xu cân đối: $\mathbb{E}[2^{-N}] = \sum_n 2^{-n} 2^{-n} = \frac13$.
:::

Một phản ví dụ: kỳ vọng không có tính nhân. Cho $X$ bằng $1$ hoặc $-1$, mỗi giá trị với xác suất $\frac12$, và cho $Y = X$. Khi đó $\mathbb{E}[X] \, \mathbb{E}[Y] = 0$, nhưng $XY = X^2 = 1$, nên $\mathbb{E}[XY] = 1$. Chương 7 chứng minh rằng $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$ đúng với các biến độc lập.

::: pitfall pit:exp-g-of-mean (Trung bình của g(X) không phải là g của trung bình)
Nói chung $\mathbb{E}[g(X)] \ne g(\mathbb{E}[X])$. Phân phối đều cho $\mathbb{E}[X^2] = \frac13$ và $\mathbb{E}[X]^2 = \frac14$. Một chiếc xe chạy nửa quãng đường với tốc độ 30 km/h và nửa còn lại với 90 km/h thì không có tốc độ trung bình 60 km/h. Thời gian là trung bình của $1/v$, chứ không phải $1/$ trung bình của $v$. Đẳng thức đúng với $g(x) = ax + b$, theo tính tuyến tính. Với một hàm lồi $g$, @sec:exp-jensen cho biết vế nào lớn hơn.
:::

::: check chk:exp-linearity
1. Tìm giá trị trung bình của tổng hai con xúc xắc cân đối theo hai cách: từ 36 kết cục, và bằng tính tuyến tính.
2. Gieo mười con xúc xắc cân đối. Tìm số mặt 6 kỳ vọng.
3. Cho $X$ có phân phối đều trên $\{1, 2, 3\}$. Tìm $\mathbb{E}[1/X]$ và so sánh nó với $1/\mathbb{E}[X]$.
:::
