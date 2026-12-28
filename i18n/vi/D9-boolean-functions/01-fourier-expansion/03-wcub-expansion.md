---
title: "Các đặc trưng và khai triển"
source: content/D9-boolean-functions/01-fourier-expansion/03-wcub-expansion.md
source_hash: "8e9f253d"
translator: agent
reviewed_by: ""
---

Đa thức của hàm đa số trong @sec:wcub-opening là một tổng các tích của các tọa độ. Các tích này là những viên gạch xây nên mọi hàm trên hình lập phương.

::: definition def:wcub-character (Đặc trưng của hình lập phương Boole) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Với một tập $S \subseteq [n]$, **đặc trưng của hình lập phương Boole** $\chi_S \colon \{-1, 1\}^n \to \{-1, 1\}$ là tích các tọa độ trong $S$:

$$ \chi_S(x) = \prod_{i \in S} x_i . $$

Tích rỗng bằng $1$, nên $\chi_\emptyset$ là hàm hằng $1$.
:::

Có $2^n$ đặc trưng, mỗi đặc trưng ứng với một tập con của $[n]$. Mỗi đặc trưng là một hàm Boole. Theo các bit, $\chi_S(x) = -1$ đúng khi một số lẻ các bit trong $S$ bằng $1$. Vậy $\chi_S$ là hàm chẵn lẻ của các bit trong $S$, và $\chi_{\{i\}}(x) = x_i$ là tọa độ thứ $i$. @fig:wcub-characters cho thấy tám đặc trưng trên ba bit.

::: figure fig:wcub-characters {fig=d9-wcub-characters width=0.9}
Tám đặc trưng $\chi_S$ trên $\{-1, 1\}^3$, mỗi tập $S$ một hình lập phương. Một đỉnh tô kín có giá trị $-1$ và một đỉnh rỗng có giá trị $1$. Đỉnh ở phía trước, bên trái và phía dưới, là $(1, 1, 1)$. Mỗi đặc trưng khác $\chi_\emptyset$ có bốn đỉnh tô kín và bốn đỉnh rỗng.
:::

Với hai tập $S$ và $T$, tập $S \triangle T = (S \setminus T) \cup (T \setminus S)$ là hiệu đối xứng của chúng.

::: lemma lem:wcub-characters (Tích và trung bình của các đặc trưng) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Cho $S, T \subseteq [n]$.

1. $\chi_S \chi_T = \chi_{S \triangle T}$.
2. $\mathbb{E}[\chi_S] = 1$ nếu $S = \emptyset$, và $\mathbb{E}[\chi_S] = 0$ nếu $S \ne \emptyset$.
3. $\langle \chi_S, \chi_T \rangle = 1$ nếu $S = T$, và $\langle \chi_S, \chi_T \rangle = 0$ nếu $S \ne T$.
:::

::: proof

1. Trong tích $\chi_S(x) \chi_T(x)$, mỗi $x_i$ với $i \in S \cap T$ xuất hiện hai lần, và $x_i^2 = 1$. Các thừa số còn lại là các $x_i$ với $i$ thuộc đúng một trong hai tập, tức là với $i \in S \triangle T$.

2. Với $S = \emptyset$, hàm này bằng $1$. Với $S \ne \emptyset$, các tọa độ của một điểm có phân phối đều thì độc lập với nhau, nên $\mathbb{E}[\chi_S] = \prod_{i \in S} \mathbb{E}[x_i]$, và mỗi thừa số bằng $\frac{1}{2} \cdot 1 + \frac{1}{2} \cdot (-1) = 0$.

3. Theo phần 1, $\langle \chi_S, \chi_T \rangle = \mathbb{E}[\chi_{S \triangle T}]$, và $S \triangle T = \emptyset$ đúng khi $S = T$. Phần 2 kết thúc chứng minh.
:::

Phần 3 nói rằng các đặc trưng là một danh sách [[orthonormal-basis|trực chuẩn]] theo nghĩa của @def:orthonormal. Một danh sách gồm $2^n$ vectơ trực chuẩn trong một không gian có số chiều $2^n$ là một cơ sở. Điều này cho định lý chính của chương.

Một *đa thức đa tuyến tính* của $x_1, \dots, x_n$ là một tổng $\sum_S c_S \prod_{i \in S} x_i$ với các số thực $c_S$, mỗi số ứng với một $S \subseteq [n]$. Không biến nào xuất hiện với số mũ lớn hơn 1. Mỗi đa thức đa tuyến tính là một hàm trên hình lập phương, đó là hàm $\sum_S c_S \chi_S$.

::: theorem thm:wcub-expansion (Khai triển Fourier trên hình lập phương Boole) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
$2^n$ đặc trưng là một cơ sở trực chuẩn của không gian các hàm $\{-1, 1\}^n \to \mathbb{R}$. Mỗi hàm $f$ như vậy là

$$ f = \sum_{S \subseteq [n]} \hat{f}(S) \, \chi_S , \qquad \text{với} \qquad \hat{f}(S) = \langle f, \chi_S \rangle = \mathbb{E}[f \chi_S] . $$ {#eq:wcub-expansion}

Nếu các số thực $c_S$ thỏa mãn $\sum_S c_S \chi_S(x) = f(x)$ tại mỗi điểm $x$, thì $c_S = \hat{f}(S)$ với mỗi $S$. Vậy có đúng một đa thức đa tuyến tính có các giá trị của $f$.
:::

::: proof
Kế hoạch: các vectơ trực chuẩn thì độc lập, và số các vectơ này bằng số chiều. Các hệ số có được từ tích trong với các đặc trưng.

Trước hết, các đặc trưng độc lập tuyến tính. Cho $\sum_S c_S \chi_S = 0$. Lấy tích trong của hai vế với $\chi_T$. Theo phần 3 của @lem:wcub-characters, chỉ còn lại số hạng $S = T$, nên $c_T = 0$, và điều này đúng với mỗi $T$.

Không gian này có số chiều $2^n$ (@sec:wcub-cube), và $2^n$ đặc trưng thì độc lập, nên chúng là một cơ sở. Khi đó mỗi $f$ bằng $\sum_S c_S \chi_S$ với các số thực $c_S$ nào đó, và các số này là duy nhất. Tích trong với $\chi_T$ cho

$$ \langle f, \chi_T \rangle = \sum_S c_S \langle \chi_S, \chi_T \rangle = c_T . $$

Vậy $c_T = \hat{f}(T)$. Điều này chứng minh @eq:wcub-expansion, và tính duy nhất của các $c_S$ là khẳng định cuối của định lý.
:::

Tổng @eq:wcub-expansion là **khai triển Fourier trên hình lập phương Boole** của $f$, và $\hat{f}(S)$ là *hệ số Fourier* của $f$ tại $S$. Đại số tuyến tính cũng có ý tưởng này: các [[fourier-coefficient|hệ số Fourier]] trong A1 là các hệ số của một vectơ trong một cơ sở trực chuẩn. Ở đây cơ sở là danh sách các đặc trưng. Khai triển Fourier là tuyến tính: các hệ số của $f + g$ là $\hat{f}(S) + \hat{g}(S)$, và các hệ số của $c f$ là $c \hat{f}(S)$.

*Bậc* $\deg f$ của một hàm $f$ khác không là kích thước lớn nhất $|S|$ với $\hat{f}(S) \ne 0$. Đó là bậc của đa thức đa tuyến tính của $f$. Một tọa độ $x_i$ có bậc 1, hàm đa số của ba bit có bậc 3, và $\chi_S$ có bậc $|S|$.

## Hai cách tìm các hệ số

Có hai cách tìm khai triển của một hàm cho trước. Cách thứ nhất dùng công thức $\hat{f}(S) = \mathbb{E}[f \chi_S]$. Cách thứ hai viết $f$ bằng các hàm chỉ thị của các điểm. Với một điểm $a$,

$$ 1_{\{a\}}(x) = \prod_{i=1}^n \frac{1 + a_i x_i}{2} , $$ {#eq:wcub-point}

vì mỗi thừa số bằng $1$ khi $x_i = a_i$ và bằng $0$ khi $x_i \ne a_i$. Khi đó $f = \sum_a f(a) 1_{\{a\}}$, và ta nhân các tích này ra. Đây là phép nội suy qua $2^n$ giá trị.

::: example ex:wcub-majority-expansion (Hàm đa số của ba bit)
Ta tính $\hat{f}(S) = \frac{1}{8} \sum_x \mathrm{Maj}_3(x) \chi_S(x)$ với $f = \mathrm{Maj}_3$. Bốn điểm cho $1$ và bốn điểm cho $-1$, nên $\hat{f}(\emptyset) = 0$. Với $S = \{1\}$, giá trị $\mathrm{Maj}_3(x)$ bằng $x_1$ tại sáu điểm và khác $x_1$ tại hai điểm, nên $\hat{f}(\{1\}) = \frac{6 - 2}{8} = \frac{1}{2}$. Điều tương tự đúng với $\{2\}$ và $\{3\}$.

Với $S = \{1, 2\}$, hãy đổi mọi dấu. Hàm đa số đổi dấu còn $x_1 x_2$ thì không. Vậy hai điểm $x$ và $-x$ cho hai số hạng đối nhau, và $\hat{f}(\{1, 2\}) = 0$, cũng như với hai cặp còn lại. Với $S = \{1, 2, 3\}$, hãy xếp các điểm theo số dấu $-1$. Số các điểm là 1, 3, 3, 1, các giá trị của $\chi_S$ là $1, -1, 1, -1$, và các giá trị của hàm đa số là $1, 1, -1, -1$. Vậy $\hat{f}(\{1, 2, 3\}) = \frac{1 - 3 - 3 + 1}{8} = -\frac{1}{2}$. Ta được $\mathrm{Maj}_3 = \frac{1}{2} x_1 + \frac{1}{2} x_2 + \frac{1}{2} x_3 - \frac{1}{2} x_1 x_2 x_3$, công thức của @sec:wcub-opening.
:::

::: example ex:wcub-and-two (AND trên hai bit)
Hàm $\mathrm{AND}_2$ chỉ bằng $-1$ tại $(-1, -1)$. Theo @eq:wcub-point,

$$ \mathrm{AND}_2(x) = 1 - 2 \cdot 1_{\{(-1, -1)\}}(x) = 1 - \frac{(1 - x_1)(1 - x_2)}{2} = \frac{1}{2} + \frac{1}{2} x_1 + \frac{1}{2} x_2 - \frac{1}{2} x_1 x_2 . $$

Hãy kiểm tra các dấu. Tại $(-1, -1)$, giá trị là $\frac{1}{2} - \frac{1}{2} - \frac{1}{2} - \frac{1}{2} = -1$. Tại $(1, -1)$, giá trị là $\frac{1}{2} + \frac{1}{2} - \frac{1}{2} + \frac{1}{2} = 1$, và tại $(-1, 1)$ cũng vậy do tính đối xứng. Tại $(1, 1)$, giá trị là $\frac{1}{2} + \frac{1}{2} + \frac{1}{2} - \frac{1}{2} = 1$.
:::

::: pitfall pit:wcub-zero-one-polynomial (Đa thức phụ thuộc vào cách mã hóa)
Theo các bit có giá trị $0$ và $1$, hàm AND trên hai bit là đa thức $a_1 a_2$, có một số hạng. Theo các dấu, nó có bốn số hạng. Mọi hệ số $\hat{f}(S)$ trong chương này là cho các đầu vào trong $\{-1, 1\}$, còn các giá trị của $f$ có thể là số thực bất kỳ. Với một hàm $F$ có giá trị trong $\{0, 1\}$, hàm $1 - 2F$ là dạng Boole của nó theo các dấu, và $\widehat{1 - 2F}(S) = 1_{S = \emptyset} - 2 \hat{F}(S)$.
:::

::: check chk:wcub-expansion

1. Tính $\chi_{\{1, 2\}} \chi_{\{2, 3\}}$ và $\mathbb{E}[\chi_{\{1, 2\}} \chi_{\{2, 3\}}]$.
2. Viết $x_1^2 x_2 + 3 x_1 x_2^3 x_3^2$ thành một đa thức đa tuyến tính trên hình lập phương, và cho biết bậc của nó.
3. Tìm khai triển của $f(x) = 1_{\{(1, 1)\}}(x)$ trên hai bit bằng @eq:wcub-point.
:::
