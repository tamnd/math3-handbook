---
title: "Số lớp"
source: content/T3-analytic-number-theory/08-siegel-walfisz/07-ansg-class-number.md
source_hash: "7014bd0f"
translator: agent
reviewed_by: ""
---

## Đếm các dạng

Định lý Siegel ra đời để trả lời một câu hỏi cũ. Gauss nghiên cứu các dạng $a X^2 + b XY + c Y^2$ với các số nguyên $a, b, c$ và một biệt thức cố định $D = b^2 - 4ac$. Với $D < 0$ và $a > 0$, ông tìm được trong mỗi lớp dạng một dạng có hệ số nhỏ. Dạng như vậy được gọi là *rút gọn*. Các dạng rút gọn là các bộ ba $(a, b, c)$ với
$$ b^2 - 4ac = D , \qquad -a < b \le a \le c , \qquad \text{và } b \ge 0 \text{ nếu } a = c . $$ {#eq:ansg-reduced}
Cho $D < 0$ là một biệt thức cơ bản. *Số lớp* $h(D)$ là số các dạng rút gọn có biệt thức $D$. (Khi đó mọi dạng đều nguyên thủy. Thật vậy, nếu có $d > 1$ chia hết $a$, $b$ và $c$, thì $\frac{D}{d^2}$ cũng là một biệt thức, và điều này không thể xảy ra với một $D$ cơ bản.)

::: example ex:ansg-class-numbers (Hai số lớp tính bằng tay)
Từ $4ac = b^2 + |D| \le a^2 + |D|$ và $c \ge a$, ta được $a \le \sqrt{|D|/3}$.

*Với $D = -23$.* Ở đây $a \le 2$, và $b$ là số lẻ. Vậy $b = \pm 1$ và $ac = \frac{1 + 23}{4} = 6$. Các dạng rút gọn là $(1, 1, 6)$, $(2, 1, 3)$ và $(2, -1, 3)$, và $h(-23) = 3$.

*Với $D = -163$.* Ở đây $a \le 7$, nên $b = \pm 1, \pm 3, \pm 5, \pm 7$, và $ac = \frac{b^2 + 163}{4}$ là $41$, $43$, $47$ hoặc $53$. Đây là các số nguyên tố, nên $a = 1$. Chỉ còn lại $(1, 1, 41)$, và $h(-163) = 1$.
:::

Công thức giải tích cho số lớp của Dirichlet nối phép đếm này với một giá trị của hàm L. Với mọi biệt thức cơ bản $D < -4$
$$ L(1, \chi_D) = \frac{\pi \, h(D)}{\sqrt{|D|}} . $$ {#eq:ansg-class-formula}
Với $D = -3$ và $D = -4$, ta có $h(D) = 1$, và phải chia vế phải lần lượt cho $3$ và cho $2$. Ta trích dẫn công thức này. Với $D = -163$, nó cho $\frac{\pi}{\sqrt{163}} = 0.246069\dots$, và với $D = -23$, nó cho $\frac{3 \pi}{\sqrt{23}} = 1.965202\dots$ Gói Go so sánh hai vế với mười chữ số.

## Số lớp tiến ra vô cùng

::: corollary cor:ansg-class-number (Sự tăng của số lớp)
Với mỗi $\varepsilon > 0$, có một $C(\varepsilon) > 0$ sao cho với mọi biệt thức cơ bản $D < 0$
$$ h(D) \ge C(\varepsilon) \, |D|^{\frac12 - \varepsilon} . $$ {#eq:ansg-class-number}
Vậy $h(D) \to \infty$ khi $D \to -\infty$, và mỗi số $h$ là số lớp của chỉ hữu hạn $D$. Với $\varepsilon < \frac12$, hằng số này không hữu hiệu.
:::

::: proof
Theo @eq:ansg-class-formula, $h(D) \ge \frac{\sqrt{|D|}}{\pi} L(1, \chi_D)$ với mọi $D < 0$, và dấu bằng xảy ra khi $D < -4$. Đặc trưng $\chi_D$ là thực và nguyên thủy modulo $|D|$. Vậy @thm:ansg-siegel cho khẳng định.
:::

Theo chiều ngược lại, @exr:ansg-upper-l-one cho $h(D) \le \frac{\sqrt{|D|}}{\pi} (\log |D| + 2)$ với $D < -4$. Vậy $\log h(D) \sim \frac12 \log |D|$. @fig:ansg-class-number cho thấy sự tăng này.

::: figure fig:ansg-class-number {fig=t3-ansg-class-number width=0.95}
Số lớp $h(D)$ với các biệt thức cơ bản $-2000 \le D < 0$ (các chấm) và đường cong $\frac{\sqrt{|D|}}{\pi}$ (nét đứt). Một chấm nằm trên đường cong nếu $L(1, \chi_D) = 1$. Các vòng tròn đánh dấu chín biệt thức với $h(D) = 1$.
:::

## Một danh sách hữu hạn mà ta không khép lại được

Tới $|D| = 10^6$, số lớp bằng $1$ đúng tại chín số $D = -3, -4, -7, -8, -11, -19, -43, -67, -163$. Theo @cor:ansg-class-number, danh sách đầy đủ là hữu hạn. Nhưng hệ quả này không nói phải dừng ở đâu. Sau khi tìm tới một giới hạn bất kỳ, vẫn có thể còn một $D$ nữa nằm ngoài giới hạn đó.

Định lý Tatuzawa đến gần đích. Nếu $h(D) = 1$ và $D < -4$, thì $L(1, \chi_D) = \frac{\pi}{\sqrt{|D|}}$. Theo @thm:ansg-tatuzawa với $\varepsilon = \frac14$, số này ít nhất là $\frac{1}{64 \cdot 7776} |D|^{-1/4}$, trừ nhiều nhất một ngoại lệ. Vậy $|D| \le (64 \cdot 7776 \, \pi)^4 < 6 \cdot 10^{24}$, và ngoài giới hạn này có nhiều nhất một $D$ với số lớp $1$. Bằng những phương pháp khác, K. Heegner, A. Baker và H. Stark chứng minh rằng biệt thức đó không tồn tại [@heegner1952; @baker1966; @stark1967].

Ngày nay đã có một định lý hữu hiệu cho mọi số lớp. Năm 1976, D. Goldfeld chứng minh rằng ta có một cận dưới hữu hiệu cho mọi $h(D)$ nếu có một đường cong elliptic thích hợp. Hàm L của đường cong này phải có một không điểm cấp đủ cao tại điểm trung tâm của nó [@goldfeld1976]. B. Gross và D. Zagier tìm được một đường cong đủ tốt, với cấp $3$ [@gross1986].

::: theorem thm:ansg-goldfeld-gross-zagier (Goldfeld, Gross và Zagier)
Có một hằng số $C > 0$, mà ta tính được, sao cho với mọi biệt thức cơ bản $D < 0$
$$ h(D) \ge \frac1C \, \log |D| \, \prod_{\substack{p \mid D \\ p \neq P}} \Big( 1 - \frac{\lfloor 2 \sqrt p \rfloor}{p + 1} \Big) , $$ {#eq:ansg-goldfeld-gross-zagier}
trong đó $P$ là ước nguyên tố lớn nhất của $D$. Ta có thể lấy $C = 7000$.
:::

Ta không chứng minh định lý này. Phát biểu và hằng số có trong [@oesterle1985, Théorème 1 và Mục 5.1]. Cận này nhỏ hơn cận của Siegel rất nhiều: nó chỉ là một lôgarit, còn cận của Siegel gần bằng $\sqrt{|D|}$. Nhưng với nó, ta chỉ còn phải tìm trong một phạm vi hữu hạn. Với một cận như vậy và một số ý tưởng khác, M. Watkins tìm được mọi $D$ với $h(D) \le 100$ [@watkins2004].

::: check chk:ansg-class-number
1. Tìm mọi dạng rút gọn với $D = -15$.
2. Giả sử người ta đã chứng minh được $h(D) \ge \frac{1}{10} |D|^{1/4}$ với mọi biệt thức cơ bản $D < 0$. Phải tìm xa đến đâu để có mọi $D$ với $h(D) = 1$?
3. Vì sao tích trong @eq:ansg-goldfeld-gross-zagier dương?
:::
