---
title: Biến ngẫu nhiên và kỳ vọng
source: content/D1-discrete-mathematics/15-probability/04-expectation-finite.md
source_hash: "b5a48e30"
translator: agent
reviewed_by: ""
---

Nhiều câu hỏi về một phép thử hỏi một con số: tổng của hai con xúc xắc, số lần ra mặt ngửa trong mười lần tung, số phép so sánh của một chương trình sắp xếp. Một biến ngẫu nhiên là một con số như vậy, và kỳ vọng của nó là giá trị trung bình của nó, có trọng số là các xác suất.

## Biến ngẫu nhiên

::: definition def:random-variable-finite (Biến ngẫu nhiên)
Một **biến ngẫu nhiên** trên một không gian xác suất hữu hạn $\Omega$ là một hàm $X \colon \Omega \to \mathbb{R}$.
:::

::: lean def:random-variable-finite
:::

Bản thân một biến ngẫu nhiên không có tính ngẫu nhiên; tính ngẫu nhiên nằm ở việc chọn kết cục. Với một giá trị $x$, ta viết $\{X = x\}$ cho biến cố $\{\omega \in \Omega : X(\omega) = x\}$, và $\mathbb{P}(X = x)$ cho xác suất của nó. Danh sách các giá trị của $X$ cùng với các xác suất này là phân phối của $X$. Tổng $S$ của hai con xúc xắc là một biến ngẫu nhiên trên 36 kết cục, với $\mathbb{P}(S = 7) = 6/36$ và $\mathbb{P}(S = 12) = 1/36$.

::: definition def:indicator-variable (Biến chỉ thị)
**Biến chỉ thị** của một biến cố $A$ là biến ngẫu nhiên $\chi_A$ với $\chi_A(\omega) = 1$ khi $\omega \in A$ và $\chi_A(\omega) = 0$ khi $\omega \notin A$.
:::

::: lean def:indicator-variable
:::

Đây là hàm chỉ thị của Chương 1, cho tập con $A$ của $\Omega$. Các biến chỉ thị biến phép đếm thành tổng. Nếu $X$ đếm xem có bao nhiêu biến cố trong số $A_1, \dots, A_n$ xảy ra, thì $X = \chi_{A_1} + \dots + \chi_{A_n}$, vì tại mỗi kết cục, vế phải cộng 1 cho mỗi biến cố chứa kết cục đó, như @fig:indicator-sum cho thấy.

::: figure fig:indicator-sum {fig=d1-indicator-sum width=0.9}
Một kết cục của mười lần tung một đồng xu, và các biến chỉ thị $\chi_{A_i}$ của các biến cố $A_i$ “lần tung thứ $i$ ra mặt ngửa”. Số lần ra mặt ngửa, ở đây là 6, là tổng của mười biến chỉ thị. Cùng đẳng thức đó đúng tại mọi kết cục, nên nó đúng với các biến ngẫu nhiên.
:::

## Kỳ vọng

::: definition def:expectation-finite (Kỳ vọng)
**Kỳ vọng**, hay giá trị trung bình, của một biến ngẫu nhiên $X$ trên một không gian xác suất hữu hạn là
$$ \mathbb{E}[X] = \sum_{\omega \in \Omega} p(\omega) \, X(\omega) . $$
:::

::: lean def:expectation-finite
:::

Tổng có một số hạng cho mỗi kết cục. Nếu nhóm các kết cục theo giá trị của $X$, ta được một tổng theo các giá trị.

::: proposition prop:dp-expectation-values (Kỳ vọng tính theo các giá trị)
$$ \mathbb{E}[X] = \sum_{x} x \, \mathbb{P}(X = x) , $$ {#eq:dp-mean-values}
trong đó $x$ chạy qua các giá trị của $X$.
:::

::: proof
Các biến cố $\{X = x\}$ với các giá trị $x$ khác nhau đôi một rời nhau, và hợp của chúng là $\Omega$. Vậy tổng trên $\Omega$ tách thành các tổng trên các biến cố này. Trên $\{X = x\}$, số hạng $p(\omega) X(\omega)$ là $p(\omega) \, x$, và tổng của $p(\omega)$ trên biến cố đó là $\mathbb{P}(X = x)$.
:::

::: lean prop:dp-expectation-values
:::

Với một con xúc xắc cân đối, @eq:dp-mean-values cho $\mathbb{E}[X] = (1 + 2 + \dots + 6)/6 = 7/2$. Kỳ vọng không nhất thiết là một giá trị của $X$; nó là khối tâm của phân phối, với trọng lượng $\mathbb{P}(X = x)$ đặt tại điểm $x$. Với một biến chỉ thị, $\mathbb{E}[\chi_A] = 1 \cdot \mathbb{P}(A) + 0 \cdot \mathbb{P}(A^c) = \mathbb{P}(A)$.

## Tính tuyến tính

Tính chất hữu ích nhất của kỳ vọng hoàn toàn không cần điều kiện gì về các biến ngẫu nhiên.

::: theorem thm:linearity-expectation-finite (Tính tuyến tính của kỳ vọng)
Với các biến ngẫu nhiên $X$ và $Y$ trên cùng một không gian hữu hạn và các số thực $a$ và $b$,
$$ \mathbb{E}[aX + bY] = a \, \mathbb{E}[X] + b \, \mathbb{E}[Y] . $$
Đặc biệt, $\mathbb{E}[X_1 + \dots + X_n] = \mathbb{E}[X_1] + \dots + \mathbb{E}[X_n]$.
:::

::: proof
Theo @def:expectation-finite, $\mathbb{E}[aX + bY] = \sum_\omega p(\omega) \bigl(a X(\omega) + b Y(\omega)\bigr)$. Tách tổng thành hai tổng và đưa $a$ và $b$ ra ngoài. Khẳng định thứ hai suy ra bằng quy nạp theo $n$.
:::

::: lean thm:linearity-expectation-finite
:::

Chứng minh chỉ có hai dòng, nhưng định lý mạnh vì $X$ và $Y$ có thể phụ thuộc vào nhau theo bất kỳ cách nào. Cùng với các biến chỉ thị, nó tính được kỳ vọng mà không cần phân phối: nếu $X$ đếm các biến cố trong số $A_1, \dots, A_n$ xảy ra, thì
$$ \mathbb{E}[X] = \mathbb{P}(A_1) + \dots + \mathbb{P}(A_n) . $$ {#eq:dp-count-mean}

::: example ex:dp-empty-boxes (Các hộp rỗng)
Ném $n$ quả bóng vào $n$ cái hộp, mỗi quả vào một hộp chọn ngẫu nhiên đều, một cách độc lập. Trung bình có bao nhiêu hộp còn rỗng? Hộp $i$ rỗng khi cả $n$ quả bóng đều trượt nó, với xác suất $(1 - 1/n)^n$. Theo @eq:dp-count-mean, số hộp rỗng kỳ vọng là $n (1 - 1/n)^n$. Với $n = 100$, số này khoảng $36.6$, gần với $n/e$. Phân phối của số hộp rỗng phức tạp, nhưng ta không hề cần đến nó.
:::

Tổng của hai con xúc xắc có trung bình $7/2 + 7/2 = 7$, và $n$ phép thử với xác suất thành công $q$ cho trung bình $nq$ lần thành công, vì đó là tổng của $n$ biến chỉ thị, mỗi biến có trung bình $q$.

## Các biến ngẫu nhiên độc lập

::: definition def:dp-independent-variables (Các biến ngẫu nhiên độc lập)
Các biến ngẫu nhiên $X$ và $Y$ trên cùng một không gian là độc lập khi $\mathbb{P}(X = x, Y = y) = \mathbb{P}(X = x) \, \mathbb{P}(Y = y)$ với mọi giá trị $x$ của $X$ và $y$ của $Y$.
:::

::: lean def:dp-independent-variables
:::

Ở đây $\mathbb{P}(X = x, Y = y)$ là xác suất của biến cố $\{X = x\} \cap \{Y = y\}$. Hai con xúc xắc là các biến ngẫu nhiên độc lập theo @prop:dp-product-independent. Tính tuyến tính đúng với mọi biến ngẫu nhiên; quy tắc tích dưới đây cần tính độc lập.

::: proposition prop:dp-product-mean (Trung bình của một tích)
Nếu $X$ và $Y$ độc lập, thì $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$.
:::

::: proof
Nhóm các kết cục theo cặp giá trị $(X, Y)$, như trong chứng minh của @prop:dp-expectation-values: $\mathbb{E}[XY] = \sum_{x, y} x y \, \mathbb{P}(X = x, Y = y)$. Theo tính độc lập, tổng kép là $\sum_x x \, \mathbb{P}(X = x) \cdot \sum_y y \, \mathbb{P}(Y = y)$.
:::

::: lean prop:dp-product-mean
:::

Với $X = Y = \chi_A$ và $0 < \mathbb{P}(A) < 1$, quy tắc không đúng: $\mathbb{E}[\chi_A \chi_A] = \mathbb{P}(A)$, nhưng $\mathbb{E}[\chi_A]^2 = \mathbb{P}(A)^2$.

## Ước lượng bằng mô phỏng

Một máy tính có thể chạy một phép thử nhiều lần nhờ một bộ sinh số ngẫu nhiên. Tỉ lệ các lần chạy mà trong đó một biến cố xảy ra ước lượng xác suất của nó, và trung bình các giá trị của một biến ngẫu nhiên ước lượng kỳ vọng của nó.

::: algorithm alg:simulate-finite (Ước lượng một xác suất bằng mô phỏng)
Đầu vào: một phép thử báo cho biết một biến cố $A$ có xảy ra hay không, và một số lần chạy $T$.

1. $h \gets 0$
2. với $t$ từ 1 đến $T$:
3. $\quad$ chạy phép thử một lần, với các số ngẫu nhiên mới
4. $\quad$ nếu $A$ xảy ra, $h \gets h + 1$
5. trả về $h / T$
:::

::: lean alg:simulate-finite
:::

Giá trị trả về là trung bình của $T$ biến chỉ thị của $A$ trong các lần chạy, nên kỳ vọng của nó là $\mathbb{P}(A)$ theo tính tuyến tính. Mục 5 chỉ ra rằng sai số của nó có bậc $1/\sqrt{T}$. Bản Go nhận phép thử dưới dạng một hàm và một bộ sinh có hạt giống, để một lần chạy với cùng hạt giống cho cùng một ước lượng.

```go file=examples/D1/simulate/simulate.go region=estimate
hits := 0
for t := 0; t < trials; t++ {
    if event(r) { // one run of the experiment
        hits++
    }
}
return float64(hits) / float64(trials)
```

::: check chk:dp-expectation
1. Một biến ngẫu nhiên nhận các giá trị $0, 1, 2$ với các xác suất $1/4, 1/2, 1/4$. Tìm kỳ vọng của nó.
2. Mười người, mỗi người gieo một con xúc xắc cân đối. Số người gieo được mặt 6 kỳ vọng là bao nhiêu?
3. Gọi $X$ là kết quả của một con xúc xắc cân đối. Tính $\mathbb{E}[X^2]$ và so sánh nó với $\mathbb{E}[X]^2$.
:::
