---
title: "Ba đường thẳng"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/01-dml-opening.md
source_hash: "e131128e"
translator: agent
reviewed_by: ""
---

Lấy ba số, chẳng hạn $a = 12$, $b = 8$ và $c = 18$. Khi đó $\operatorname{lcm}(b, c) = 72$ và $\gcd(a, 72) = 12$. Mặt khác, $\gcd(a, b) = 4$, $\gcd(a, c) = 6$ và $\operatorname{lcm}(4, 6) = 12$. Hai kết quả trùng nhau, và chúng trùng nhau với mọi số nguyên dương:

$$ \gcd(a, \operatorname{lcm}(b, c)) = \operatorname{lcm}(\gcd(a, b), \gcd(a, c)) . $$ {#eq:dml-gcd}

Lý do nằm ở các số mũ. Với một số nguyên tố $p$, gọi số mũ của $p$ trong $a$, $b$, $c$ lần lượt là $\alpha$, $\beta$, $\gamma$. Khi đó số mũ của $p$ trong vế trái là $\min(\alpha, \max(\beta, \gamma))$, và trong vế phải là $\max(\min(\alpha, \beta), \min(\alpha, \gamma))$. Với các số trên trục số, hai giá trị này bằng nhau. Hãy kiểm tra các trường hợp $\alpha \le \beta \le \gamma$, $\beta \le \alpha \le \gamma$ và các trường hợp còn lại.

Theo ngôn ngữ ở Chương 9 của D2, các ước của $n$ lập thành [[divisor-lattice|dàn ước]] $D_n$, với hội $a \vee b = \operatorname{lcm}(a, b)$ và giao $a \wedge b = \gcd(a, b)$. Khi đó @eq:dml-gcd là luật

$$ x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z) , $$ {#eq:dml-distributive}

cũng là luật mà phép giao và phép hợp tuân theo trên các tập hợp.

## Ba đường thẳng trong mặt phẳng

Bây giờ lấy dàn $L_2(\mathbb{R})$ gồm các không gian con của mặt phẳng $\mathbb{R}^2$, với $U \vee W = U + W$ và $U \wedge W = U \cap W$. Các phần tử của nó là không gian con không $\{\mathbf{0}\}$, các đường thẳng đi qua gốc tọa độ và chính mặt phẳng. Lấy ba đường thẳng khác nhau $U$, $W$ và $Z$, như trong @fig:dml-lines. Khi đó $W + Z = \mathbb{R}^2$, nên

$$ U \cap (W + Z) = U , \qquad (U \cap W) + (U \cap Z) = \{\mathbf{0}\} + \{\mathbf{0}\} = \{\mathbf{0}\} . $$

Vậy @eq:dml-distributive không đúng với các không gian con. Ba đường thẳng, cùng với $\{\mathbf{0}\}$ và $\mathbb{R}^2$, lập thành một dàn có năm phần tử, đó là hình thoi $M_3$ ở bên phải hình vẽ.

::: figure fig:dml-lines {fig=d13-dml-lines width=0.85}
Bên trái: ba đường thẳng $U$, $W$, $Z$ đi qua gốc tọa độ của mặt phẳng. Tổng của hai đường thẳng bất kỳ trong ba đường là cả mặt phẳng, và giao của hai đường thẳng bất kỳ trong ba đường là gốc tọa độ. Bên phải: năm không gian con $\{\mathbf{0}\}$, $U$, $W$, $Z$, $\mathbb{R}^2$ vẽ thành một biểu đồ Hasse. Dàn này là hình thoi $M_3$.
:::

Phần nào của luật còn lại? Hãy nhìn lại @eq:dml-distributive ở dạng đối ngẫu $x \vee (y \wedge z) = (x \vee y) \wedge (x \vee z)$, và chỉ đòi hỏi nó khi $x \le z$. Khi đó $x \vee z = z$, và luật trở thành

$$ x \vee (y \wedge z) = (x \vee y) \wedge z \qquad \text{với } x \le z . $$ {#eq:dml-modular}

Với các không gian con, đây là đẳng thức $X + (Y \cap Z) = (X + Y) \cap Z$ khi $X \subseteq Z$. Trong hình thoi, luật này đúng, vì ở đó mỗi cặp $x < z$ có $x = \{\mathbf{0}\}$ hoặc $z = \mathbb{R}^2$, và khi đó một phép kiểm tra ngắn cho thấy hai vế bằng nhau. Với $X = Z$, cả hai vế đều là $X$. Trong @sec:dml-modular ta chứng minh rằng luật này đúng với mọi không gian con của mọi không gian vectơ. Một dàn có luật này được gọi là dàn *môđula*.

## Kế hoạch của chương

Hai luật @eq:dml-distributive và @eq:dml-modular, cùng với một luật thứ ba về hạng, phân loại các dàn của chương này.

1. @sec:dml-operations xem một dàn như một tập với hai phép toán, và @sec:dml-closure lấy các dàn từ các họ tập đóng.
2. @sec:dml-modular chứng minh rằng ngũ giác $N_5$ của @fig:dml-five là vật cản duy nhất của luật môđula. @sec:dml-distributive chứng minh rằng $N_5$ và $M_3$ là các vật cản duy nhất của luật phân phối.
3. @sec:dml-semimodular chứng minh rằng một dàn hữu hạn thỏa mãn một điều kiện về quan hệ phủ thì phân bậc, với một bất đẳng thức về hạng. Các dàn phân hoạch là ví dụ chính.
4. @sec:dml-decompositions viết các phần tử thành hội của các phần tử bất khả quy đối với hội, và tìm xem những dàn nào có phần bù.
5. @sec:dml-free đếm những gì ba phần tử sinh ra theo từng luật.

::: check chk:dml-opening

1. Kiểm tra @eq:dml-gcd với $a = 10$, $b = 4$, $c = 25$.
2. Trong hình thoi $M_3$ của @fig:dml-lines, tính cả hai vế của @eq:dml-modular với $x = \{\mathbf{0}\}$, $y = W$, $z = U$.
3. Tìm ba tập con $X \subseteq Z$ và $Y$ của $\{1, 2, 3\}$ sao cho $X \cup Y$ không phải là tập con của $Z$, và kiểm tra @eq:dml-modular cho chúng.
:::
