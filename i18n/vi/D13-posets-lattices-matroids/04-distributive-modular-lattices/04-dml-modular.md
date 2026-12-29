---
title: "Dàn môđula"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/04-dml-modular.md
source_hash: "a546b309"
translator: agent
reviewed_by: ""
---

@sec:dml-opening đã tìm ra luật môđula @eq:dml-modular, phần của luật phân phối còn đúng với các không gian con. Mục này chứng minh rằng luật đó đúng với mọi không gian con, tìm ra một dàn nhỏ duy nhất vi phạm nó, và nêu hệ quả chính của nó: hai đoạn có cùng hình dạng.

## Luật

::: definition def:dml-modular (Dàn môđula) {lean="none: Mathlib has the class `IsModularLattice` with one half of this law, and the other half always holds; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Một dàn $L$ là một **dàn môđula** nếu với mọi $x, y, z \in L$ có $x \le z$,

$$ x \vee (y \wedge z) = (x \vee y) \wedge z . $$
:::

Một nửa của luật đúng trong mọi dàn. Cho $x \le z$. Khi đó $x \le x \vee y$ và $x \le z$, nên $x \le (x \vee y) \wedge z$. Ngoài ra $y \wedge z \le y \le x \vee y$ và $y \wedge z \le z$, nên $y \wedge z \le (x \vee y) \wedge z$. Gộp lại,

$$ x \vee (y \wedge z) \le (x \vee y) \wedge z \qquad \text{với } x \le z , $$ {#eq:dml-modular-inequality}

trong mọi dàn. Vậy để chứng minh rằng $L$ là dàn môđula, bạn chỉ cần kiểm tra bất đẳng thức $\ge$. Mathlib định nghĩa `IsModularLattice` đúng theo cách này.

Luật môđula là đối ngẫu của chính nó. Luật đối ngẫu nói rằng: với $z \le x$, ta có $x \wedge (y \vee z) = (x \wedge y) \vee z$. Viết nó với phần tử nhỏ hơn $z$ ở bên trái: $z \vee (y \wedge x) = (z \vee y) \wedge x$ với $z \le x$. Đây là luật môđula với hai tên $x$ và $z$ đổi chỗ cho nhau. Vậy đối ngẫu của một dàn môđula là một dàn môđula.

::: proposition prop:dml-subspaces (Các không gian con lập thành một dàn môđula) {lean="none: Mathlib has the instance for `Submodule`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $V$ là một không gian vectơ trên một trường. Các không gian con của $V$ lập thành một dàn môđula, với $X \vee Y = X + Y$ và $X \wedge Y = X \cap Y$. Các nhóm con chuẩn tắc của một nhóm $G$ lập thành một dàn môđula, với $X \vee Y = XY$ và $X \wedge Y = X \cap Y$.
:::

::: proof
Giao $X \cap Y$ là một không gian con, và nó chứa mỗi không gian con nằm trong cả $X$ lẫn $Y$. Vậy nó là giao theo nghĩa của dàn. Tổng $X + Y = \{x + y : x \in X, y \in Y\}$ là một không gian con chứa $X$ và $Y$. Mỗi không gian con chứa $X$ và $Y$ thì chứa mọi tổng $x + y$. Vậy $X + Y$ là hội.

Cho $X \subseteq Z$, và cho $Y$ là một không gian con bất kỳ. Theo @eq:dml-modular-inequality, ta phải chỉ ra rằng $(X + Y) \cap Z \subseteq X + (Y \cap Z)$. Cho $v \in (X + Y) \cap Z$. Khi đó $v = x + y$ với $x \in X$ và $y \in Y$, và $v \in Z$. Vì $x \in X \subseteq Z$, nên $y = v - x$ thuộc $Z$, và do đó $y \in Y \cap Z$. Suy ra $v = x + y \in X + (Y \cap Z)$.

Với các nhóm con chuẩn tắc, cùng các bước đó vẫn đúng. Tích $XY = \{xy : x \in X, y \in Y\}$ của hai nhóm con chuẩn tắc là một nhóm con chuẩn tắc, và nó là nhóm con nhỏ nhất chứa $X$ và $Y$. Thật vậy, $xy \cdot x'y' = x (y x' y^{-1}) \cdot y y'$, và $(xy)^{-1} = (y^{-1} x^{-1} y) \, y^{-1}$. Ngoài ra $g (xy) g^{-1} = (g x g^{-1})(g y g^{-1})$. Cả ba phần tử này đều thuộc $XY$. Nếu $X \subseteq Z$ và $v = xy \in Z$, thì $y = x^{-1} v \in Z$.
:::

::: example ex:dml-f2-squared (Các không gian con của mặt phẳng trên trường hai phần tử)
Không gian $\mathbb{F}_2^2$ có bốn vectơ, $00$, $10$, $01$, $11$. Các không gian con của nó là $\{00\}$, ba đường thẳng $\{00, 10\}$, $\{00, 01\}$, $\{00, 11\}$, và toàn bộ không gian. Hai đường thẳng khác nhau cắt nhau tại $\{00\}$, và tổng của chúng chứa ba vectơ khác không, nên tổng đó là toàn bộ không gian. Vậy $L_2(2)$ là hình thoi $M_3$, và ba đường thẳng đóng vai trò của $U$, $W$, $Z$ trong @fig:dml-lines. Theo @prop:dml-subspaces, hình thoi là dàn môđula. Bạn cũng có thể kiểm tra điều này bằng tay trong @exr:dml-m3-modular.
:::

## Ngũ giác

::: theorem thm:dml-pentagon (Tiêu chuẩn Dedekind) {lean="none: Mathlib has no criterion with N_5 at commit fc4f59e577f; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Một dàn là dàn môđula khi và chỉ khi nó không có dàn con nào đẳng cấu với ngũ giác $N_5$.
:::

::: proof
Kế hoạch: trước hết ta chỉ ra rằng $N_5$ vi phạm luật. Sau đó ta chỉ ra rằng ba phần tử $a < c$ và $b$ sao cho $a$ và $c$ có cùng giao và cùng hội với $b$ cho một dàn con $N_5$. Cuối cùng, ta chỉ ra rằng nếu luật không đúng với một bộ ba nào đó, thì ta được ba phần tử như vậy.

Bước 1. Đặt tên các phần tử của $N_5$ như trong @ex:dml-five-lattices: $\hat{0} < a < c < \hat{1}$ và $b$. Khi đó $a \le c$, và

$$ a \vee (b \wedge c) = a \vee \hat{0} = a , \qquad (a \vee b) \wedge c = \hat{1} \wedge c = c \ne a . $$

Một dàn con $S$ của $L$ dùng các phép toán của $L$. Vậy nếu $S \cong N_5$, thì cùng ba phần tử đó vi phạm luật môđula trong $L$, và $L$ không phải là dàn môđula.

Bước 2. Cho $a < c$ và $b$ là các phần tử của $L$ với $a \wedge b = c \wedge b = o$ và $a \vee b = c \vee b = i$. Ta chỉ ra rằng $b$ không so sánh được với $a$ và cũng không so sánh được với $c$.

- Nếu $b \le a$, thì $b \le c$, nên $a \wedge b = b$ và $c \wedge b = b$. Khi đó $a \vee b = a$ và $c \vee b = c$, nên $a = c$.
- Nếu $a \le b$, thì $a \vee b = b$. Vậy $c \le c \vee b = a \vee b = b$, và $c = c \wedge b = a \wedge b = a$.
- Nếu $b \le c$, thì $b = c \wedge b = a \wedge b \le a$, đó là trường hợp thứ nhất.
- Nếu $c \le b$, thì $a \le b$, đó là trường hợp thứ hai.

Mỗi trường hợp cho $a = c$, mà điều này sai. Vậy $b$ không so sánh được với $a$ và với $c$. Do đó $o < a$, vì $o = a$ sẽ cho $a \le b$. Theo cùng cách, $c < i$, và $o < b < i$. Năm phần tử $o < a < c < i$ và $b$ đôi một khác nhau: $b$ khác $a$ và $c$ vì nó không so sánh được với chúng, và khác $o$ và $i$ vì $o < b < i$.

Chúng lập thành một dàn con. Hội và giao của hai phần tử so sánh được là một trong hai phần tử đó. Các cặp không so sánh được là $\{a, b\}$ và $\{c, b\}$, và giao và hội của chúng là $o$ và $i$. Vậy tập $\{o, a, b, c, i\}$ đóng đối với $\vee$ và $\wedge$. Thứ tự của nó là thứ tự của $N_5$, nên nó là một dàn con đẳng cấu với $N_5$, như trong @fig:dml-pentagon.

Bước 3. Cho $L$ không phải là dàn môđula. Khi đó có $x \le z$ và $y$ với $x \vee (y \wedge z) \ne (x \vee y) \wedge z$. Đặt

$$ a = x \vee (y \wedge z) , \qquad c = (x \vee y) \wedge z , \qquad b = y . $$

Theo @eq:dml-modular-inequality, $a \le c$, và do đó $a < c$. Ta tính bốn giao và hội.

- $c \wedge b = (x \vee y) \wedge z \wedge y = y \wedge z$, vì $y \le x \vee y$.
- $y \wedge z \le a$ và $y \wedge z \le b$, nên $y \wedge z \le a \wedge b \le c \wedge b = y \wedge z$. Vậy $a \wedge b = y \wedge z$.
- $a \vee b = x \vee (y \wedge z) \vee y = x \vee y$, vì $y \wedge z \le y$.
- $c \le x \vee y$ và $b \le x \vee y$, nên $x \vee y = a \vee b \le c \vee b \le x \vee y$. Vậy $c \vee b = x \vee y$.

Vậy $a \wedge b = c \wedge b$ và $a \vee b = c \vee b$, và Bước 2 cho một dàn con $N_5$.
:::

::: figure fig:dml-pentagon {fig=d13-dml-pentagon width=0.6}
Ngũ giác nhận được từ một bộ ba mà luật môđula không đúng. Với $x \le z$, các phần tử $a = x \vee (y \wedge z)$ và $c = (x \vee y) \wedge z$ thỏa mãn $a < c$, và cùng với $b = y$, $y \wedge z$ và $x \vee y$, chúng lập thành một dàn con $N_5$.
:::

Bước 2 cho một phép thử nhanh, và gói `examples/D13/lattice` dùng phép thử này. Với mỗi cặp $a < c$, vòng lặp tìm một phần tử $b$ có cùng giao và cùng hội với $a$ như với $c$.

```go file=examples/D13/lattice/lattice.go region=n5
for a = range l.N {
    for c = range l.N {
        if a == c || !l.Leq[a][c] {
            continue
        }
        for b = range l.N {
            if l.meet[a][b] == l.meet[c][b] && l.join[a][b] == l.join[c][b] {
                return a, b, c, true
            }
        }
    }
}
```

Theo Bước 2 và Bước 3, vòng lặp này tìm được một bộ ba khi và chỉ khi dàn không phải là dàn môđula. Các phép thử so sánh kết quả này với chính luật môđula trên cả 78 dàn có nhiều nhất 7 phần tử. Trong 53 dàn có 7 phần tử, có 16 dàn là dàn môđula.

::: example ex:dml-alternating (Các nhóm con không nhất thiết lập thành một dàn môđula)
Các nhóm con chuẩn tắc của một nhóm lập thành một dàn môđula, nhưng tất cả các nhóm con thì không nhất thiết. Lấy nhóm thay phiên $A_4$, nhóm con cấp 4 của nó là $V = \{e, (12)(34), (13)(24), (14)(23)\}$, nhóm con cấp 2 là $A = \{e, (12)(34)\}$, và nhóm con cấp 3 là $B$, sinh bởi $(123)$. Xét cấp của các nhóm, ta thấy $A \cap B = V \cap B = \{e\}$. Nhóm con sinh bởi $A$ và $B$ chứa $(12)(34)$ và phần tử liên hợp của nó $(123)(12)(34)(123)^{-1} = (14)(23)$, nên nó chứa $V$ và $B$. Khi đó cấp của nó là một bội của 4 và của 3, nên nhóm con đó là $A_4$. Theo cùng cách, $V \vee B = A_4$. Vậy $\{e\} < A < V < A_4$ và $B$ lập thành một dàn con $N_5$ của dàn các nhóm con của $A_4$, như trong Bước 2.
:::

## Hai đoạn có cùng hình dạng

Trong một dàn môđula, đoạn nằm dưới $a$ và nằm trên $a \wedge b$ có cùng hình dạng với đoạn nằm trên $b$ và nằm dưới $a \vee b$. Với các không gian con của một không gian có số chiều hữu hạn, hai đoạn này khi đó có cùng độ dài, và đây là quy tắc $\dim a - \dim (a \cap b) = \dim (a + b) - \dim b$ của A1.

::: theorem thm:dml-transposition (Phép chuyển vị) {lean="none: Mathlib has this isomorphism as `infIccOrderIsoIccSup`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $L$ là một dàn môđula, và cho $a, b \in L$. Các ánh xạ

$$ \begin{aligned} \varphi \colon [a \wedge b, \, a] &\to [b, \, a \vee b] , & x &\mapsto x \vee b , \\ \psi \colon [b, \, a \vee b] &\to [a \wedge b, \, a] , & y &\mapsto y \wedge a \end{aligned} $$

là các đẳng cấu dàn, và ánh xạ này là ánh xạ ngược của ánh xạ kia.
:::

::: proof
Các ánh xạ có giá trị trong đúng các đoạn đã nêu. Nếu $a \wedge b \le x \le a$, thì $b \le x \vee b \le a \vee b$. Nếu $b \le y \le a \vee b$, thì $a \wedge b \le y \wedge a \le a$. Cả hai ánh xạ đều bảo toàn thứ tự.

Cho $x \in [a \wedge b, a]$. Vì $x \le a$, luật môđula cho

$$ \psi(\varphi(x)) = (x \vee b) \wedge a = x \vee (b \wedge a) = x , $$

trong đó bước cuối dùng $a \wedge b \le x$. Cho $y \in [b, a \vee b]$. Vì $b \le y$, luật môđula với phần tử nhỏ hơn $b$ cho

$$ \varphi(\psi(y)) = (y \wedge a) \vee b = b \vee (a \wedge y) = (b \vee a) \wedge y = y , $$

trong đó bước cuối dùng $y \le a \vee b$. Vậy $\varphi$ và $\psi$ là hai song ánh ngược nhau, bảo toàn thứ tự theo cả hai chiều. Theo @sec:dml-operations, chúng là các đẳng cấu dàn.
:::

::: pitfall pit:dml-transposition-n5 (Phép chuyển vị không đúng khi không có luật môđula)
Trong $N_5$, với các tên của @ex:dml-five-lattices, lấy $c$ và $b$. Khi đó $c \wedge b = \hat{0}$ và $c \vee b = \hat{1}$. Đoạn $[\hat{0}, c] = \{\hat{0}, a, c\}$ có ba phần tử, nhưng $[b, \hat{1}] = \{b, \hat{1}\}$ có hai phần tử. Ánh xạ $x \mapsto x \vee b$ cho cả $a$ lẫn $c$ tương ứng với $\hat{1}$.
:::

::: example ex:dml-f2-cubed (Một phép chuyển vị trong ba chiều)
Trong $\mathbb{F}_2^3$, lấy mặt phẳng $a = \{000, 100, 010, 110\}$ và đường thẳng $b = \{000, 001\}$. Khi đó $a \wedge b = \{000\}$ và $a \vee b = \mathbb{F}_2^3$. Đoạn $[\{000\}, a]$ chứa $\{000\}$, ba đường thẳng của $a$, và $a$. Đoạn $[b, \mathbb{F}_2^3]$ chứa $b$, ba mặt phẳng chứa $001$, và $\mathbb{F}_2^3$. Cả hai đều là hình thoi $M_3$. Ánh xạ $x \mapsto x + b$ cho ba đường thẳng tương ứng với ba mặt phẳng:

$$ \begin{aligned} \{000, 100\} &\mapsto \{000, 100, 001, 101\} , \\ \{000, 010\} &\mapsto \{000, 010, 001, 011\} , \\ \{000, 110\} &\mapsto \{000, 110, 001, 111\} . \end{aligned} $$

Ánh xạ $y \mapsto y \cap a$ đưa mỗi mặt phẳng về đường thẳng của nó. @fig:dml-transposition vẽ hai đoạn này bên trong $L_3(2)$.
:::

::: figure fig:dml-transposition {fig=d13-dml-transposition width=0.8}
Phép chuyển vị của @ex:dml-f2-cubed. Đoạn dưới $[a \wedge b, a]$ và đoạn trên $[b, a \vee b]$ đều là hình thoi. Ánh xạ $x \mapsto x \vee b$ cho mỗi phần tử của hình thoi dưới tương ứng với phần tử ở cùng vị trí trong hình thoi trên, và $y \mapsto y \wedge a$ đưa nó trở lại.
:::

Trong một dàn môđula, @thm:dml-transposition có một hệ quả đầu tiên về quan hệ phủ. Nếu $a \wedge b \lessdot a$, tức là $[a \wedge b, a]$ có đúng hai phần tử, thì $[b, a \vee b]$ cũng có hai phần tử, và $b \lessdot a \vee b$. Ở đây ta viết $x \lessdot y$ khi $y$ phủ $x$ theo nghĩa của Chương 9 của D2: $x < y$, và không có $z$ nào với $x < z < y$. @sec:dml-semimodular phát triển tiếp từ điều kiện về quan hệ phủ này.

::: check chk:dml-modular

1. Trong dàn các không gian con của $\mathbb{R}^3$, lấy $x$ là một đường thẳng, $z$ là một mặt phẳng chứa $x$, và $y$ là một đường thẳng không nằm trong $z$. Tính cả hai vế của luật môđula.
2. Xích $C_3$ có phải là dàn môđula không? Hãy dùng @thm:dml-pentagon.
3. Trong $D_{12}$, lấy $a = 4$ và $b = 6$. Liệt kê các đoạn $[a \wedge b, a]$ và $[b, a \vee b]$ và ánh xạ $x \mapsto x \vee b$.
:::
