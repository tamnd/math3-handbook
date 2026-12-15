---
title: Phương trình Pell âm và phương trình Pell tổng quát
source: content/T1-elementary-number-theory/08-pell/06-pell-general.md
source_hash: "6db7b53f"
translator: agent
reviewed_by: ""
---

## Phương trình âm

Phương trình $x^2 - d y^2 = -1$ là **phương trình Pell âm**. Với $d = 2$ nó có nghiệm $(1, 1)$, còn với $d = 3$ nó không có nghiệm: một số chính phương đồng dư với $0$ hoặc $1$ theo môđun 3, nên $x^2 \equiv -1 \pmod 3$ là không thể. Liên phân số quyết định mọi trường hợp.

::: theorem thm:pell-negative (Phương trình Pell âm)
Phương trình $x^2 - d y^2 = -1$ có nghiệm nguyên khi và chỉ khi chu kỳ của $\sqrt d$ có độ dài $k$ lẻ. Khi đó nghiệm dương nhỏ nhất $\eta = p_{k-1} + q_{k-1}\sqrt d$ của nó thỏa mãn $\eta^2 = \varepsilon$.
:::

::: proof
Một nghiệm có $y \neq 0$, nên đổi dấu ta được một nghiệm dương. Theo @thm:pell-from-cf, các nghiệm dương của $\pm 1$ là $(p_{jk-1}, q_{jk-1})$ với dấu $(-1)^{jk}$. Nếu $k$ chẵn thì mọi dấu đều là $+1$, và không có nghiệm của $-1$. Nếu $k$ lẻ, $j = 1$ cho nghiệm dương nhỏ nhất $\eta$ của $-1$, và $j = 2$ cho $\varepsilon$. Bây giờ $\eta^2 > 1$ có chuẩn $(-1)^2 = 1$, nên $\eta^2 = \varepsilon^n$ với $n \geq 1$ theo @thm:pell-all-solutions. Vì $1 < \eta < \varepsilon$, ta được $\eta^2 < \varepsilon^2$, nên $n = 1$.
:::

Với $d = 61$, điều này cho $\eta = 29718 + 3805\sqrt{61}$ và $\eta^2 = 1766319049 + 226153980\sqrt{61}$. @fig:pell-period-parity cho thấy các $d \leq 100$ có chu kỳ lẻ. Một điều kiện đơn giản loại bỏ được nhiều giá trị.

::: figure fig:pell-period-parity {fig=t1-pell-period-parity width=0.95}
Các số $d \leq 100$ mà $x^2 - d y^2 = -1$ có nghiệm, màu cam, và các số chính phương, màu xám. Số nhỏ trong mỗi ô là độ dài chu kỳ của $\sqrt d$; nó lẻ khi và chỉ khi ô có màu cam. Mọi số nguyên tố $p \equiv 1 \pmod 4$ đều có màu cam.
:::

Nếu $x^2 - d y^2 = -1$, thì $x^2 \equiv -1$ theo môđun mỗi số nguyên tố $p \mid d$. Theo luật bổ sung (@thm:qres-supplements), $-1$ là số chính phương theo môđun một số nguyên tố lẻ $p$ chỉ khi $p \equiv 1 \pmod 4$. Ngoài ra $x^2 \equiv -1 \pmod 4$ là không thể. Vậy một $d$ với $4 \mid d$, hoặc có một ước nguyên tố $p \equiv 3 \pmod 4$, không có nghiệm. Chiều ngược lại sai: $d = 34 = 2 \cdot 17$ vượt qua phép thử này, nhưng $\sqrt{34} = [5; \overline{1, 4, 1, 10}]$ có chu kỳ chẵn. Với một số nguyên tố $d = p \equiv 1 \pmod 4$ thì luôn có nghiệm (@exr:pell-prime-negative).

## Phương trình tổng quát

Bây giờ cho $N \neq 0$ là một số nguyên bất kỳ và xét $x^2 - d y^2 = N$. Nhân một nghiệm $\beta = x + y\sqrt d$ với một nghiệm $\varepsilon^n$ của phương trình Pell cho một nghiệm khác, vì $N(\beta \varepsilon^n) = N(\beta)$. Ta gọi hai nghiệm có chuẩn $N$ là tương đương nếu thương của chúng là $\pm\varepsilon^n$. Mỗi lớp chứa một nghiệm trong một cửa sổ có kích thước bị chặn.

::: proposition prop:pell-general-classes (Các lớp nghiệm)
Cho $N \neq 0$. Mọi nghiệm $\alpha > 0$ của $N(\alpha) = N$ trong $\mathbb{Z}[\sqrt d]$ đều bằng $\beta \varepsilon^n$ với một $n \in \mathbb{Z}$ duy nhất và một nghiệm $\beta$ duy nhất có
$$
\sqrt{|N|} \leq \beta < \varepsilon \sqrt{|N|} .
$$
Một $\beta = u + v\sqrt d$ như vậy có $|u| \leq (\varepsilon + 1)\sqrt{|N|}/2$ và $|v| \leq (\varepsilon + 1)\sqrt{|N|}/(2\sqrt d)$. Vậy có hữu hạn lớp, và cửa sổ cho một nghiệm trong mỗi lớp.
:::

::: proof
Như trong @thm:pell-all-solutions, có duy nhất một $n$ với $\varepsilon^n \sqrt{|N|} \leq \alpha < \varepsilon^{n+1} \sqrt{|N|}$. Đặt $\beta = \alpha \varepsilon^{-n}$; nó có chuẩn $N$ và nằm trong cửa sổ. Khi đó $|\beta'| = |N|/\beta$ nằm trong $(\sqrt{|N|}/\varepsilon, \sqrt{|N|}]$. Vậy $|u| = |\beta + \beta'|/2$ và $|v| = |\beta - \beta'|/(2\sqrt d)$ không vượt quá $(\varepsilon + 1)\sqrt{|N|}/2$ và $(\varepsilon + 1)\sqrt{|N|}/(2\sqrt d)$. Hai nghiệm trong cửa sổ sai khác nhau một nhân tử $\varepsilon^j$ thì có $j = 0$, vì cửa sổ ngắn hơn một nhân tử $\varepsilon$.
:::

Để tìm mọi nghiệm, liệt kê hữu hạn cặp $(u, v)$ thỏa mãn các chặn, giữ lại các cặp có chuẩn $N$, và nhân mỗi cặp với $\pm\varepsilon^n$. Nếu danh sách rỗng, phương trình không có nghiệm.

::: example ex:pell-general-7 (Phương trình $x^2 - 2y^2 = 7$)
Ở đây $\varepsilon = 3 + 2\sqrt 2 \approx 5.83$ và $\sqrt 7 \approx 2.65$, nên $|v| \leq 6.83 \cdot 2.65/(2\sqrt 2) < 6.4$. Thử $v = 0, \dots, 6$, các số $7 + 2v^2$ là số chính phương chỉ với $v = 1$ và $v = 3$. Cửa sổ $[2.65, 15.42)$ chứa $3 + \sqrt 2 \approx 4.41$ và $5 + 3\sqrt 2 \approx 9.24$, nhưng không chứa $3 - \sqrt 2$ hay $5 - 3\sqrt 2$. Vậy có hai lớp, và mọi nghiệm đều là $\pm(3 + \sqrt 2)\varepsilon^n$ hoặc $\pm(5 + 3\sqrt 2)\varepsilon^n$. @fig:pell-general cho thấy chúng.
:::

::: figure fig:pell-general {fig=t1-pell-general width=0.7}
Nhánh phải của $x^2 - 2y^2 = 7$ cùng các điểm nguyên của nó. Lớp của $3 + \sqrt 2$ có màu xanh và lớp của $5 + 3\sqrt 2$ có màu cam; các đại diện trong cửa sổ $(3, 1)$ và $(5, 3)$ được vẽ lớn hơn. Đi lên dọc theo nhánh, các màu xen kẽ nhau.
:::

Liên hợp của một lớp cũng là một lớp: $3 - \sqrt 2 = (5 + 3\sqrt 2)\varepsilon^{-1}$, nên ở đây hai lớp là liên hợp của nhau. Với $N = \pm 1$ chỉ có một lớp, theo @thm:pell-all-solutions. Chương 9 gặp các phương trình bậc 2 khác, và T2 giải thích các lớp qua các iđêan trong các trường bậc hai.

::: check chk:pell-general
1. Chứng tỏ rằng $x^2 - 7y^2 = -1$ không có nghiệm theo hai cách: theo môđun 7, và bằng chu kỳ của $\sqrt 7$.
2. $\sqrt{17}$ có chu kỳ lẻ không? Tìm nghiệm dương nhỏ nhất của $x^2 - 17y^2 = -1$.
3. Tìm chặn cửa sổ cho $|v|$ với $x^2 - 3y^2 = -2$.
:::
