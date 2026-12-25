---
title: "Container cho các đồ thị không chứa H"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/05-hcon-main.md
source_hash: "621186f0"
translator: agent
reviewed_by: ""
---

## Dùng bổ đề nhiều lần

Bổ đề container làm $V$ nhỏ đi một phần nhỏ. Ta lại áp dụng bổ đề cho siêu đồ thị nằm bên trong container, và cứ tiếp tục như vậy, chừng nào còn đủ nhiều cạnh. Hệ quả sau đây thực hiện việc này. Trong hệ quả, $E$ là số cạnh mà ta chấp nhận khi kết thúc.

::: corollary cor:hcon-iterate (Container có ít cạnh)
Cho $k \ge 2$, cho $\mathcal{H}$ là một siêu đồ thị $k$-đều có tập đỉnh $V$ gồm $N \ge 1$ phần tử, và cho $E > 0$ là một số thực. Cho $b$ và $r$ là các số nguyên dương thỏa mãn
$$ \Delta_\ell(\mathcal{H}) \le \Big( \frac bN \Big)^{\ell - 1} \frac Er \qquad \text{với } \ell = 1, 2, \dots, k . $$ {#eq:hcon-iterate-condition}
Khi đó có một hàm $f$ từ các tập con của $V$ đến các tập con của $V$ sao cho mỗi tập độc lập $I$ của $\mathcal{H}$ có một tập con $S$ thỏa mãn
$$ \lvert S \rvert \le 2^{k(k+1)} (k-1)\, \frac{b N}{r} \qquad \text{và} \qquad S \subseteq I \subseteq f(S) , $$
và $\mathcal{H}[f(S)]$ có ít hơn $E$ cạnh.
:::

::: proof
Ta định nghĩa các tập $A_0 \supseteq A_1 \supseteq \dots$ chứa $I$. Đặt $A_0 = V$. Giả sử đã có $A_j$. Nếu $\mathcal{H}[A_j]$ có ít hơn $E$ cạnh, thì dừng lại. Nếu không, đặt $N_j = \lvert A_j \rvert$. Vì $N_j \le N$ và $e(\mathcal{H}[A_j]) \ge E$, ta có
$$ \Delta_\ell(\mathcal{H}[A_j]) \le \Delta_\ell(\mathcal{H}) \le \Big( \frac bN \Big)^{\ell-1} \frac Er \le \Big( \frac{b}{N_j} \Big)^{\ell-1} \frac{e(\mathcal{H}[A_j])}{r} . $$
Vậy @lem:hcon-container áp dụng được cho $\mathcal{H}[A_j]$ với cùng các số $b$ và $r$. Ta dùng thứ tự của $V$ cho cả các tập con của nó. Tập $I$ độc lập trong $\mathcal{H}[A_j]$. Bổ đề cho dấu vân tay $S_j$ và container $A_{j+1} \subseteq A_j$ của $I$.

Mỗi bước bỏ đi ít nhất $\delta r$ đỉnh, trong đó $\delta = 2^{-k(k+1)}$. Vậy có không quá $N/(\delta r)$ bước. Gọi $S$ là hợp của tất cả các tập $S_j$. Khi đó $S \subseteq I$ và
$$ \lvert S \rvert \le (k-1) b \cdot \frac{N}{\delta r} . $$

Còn phải chứng minh rằng tập $A_j$ cuối cùng chỉ phụ thuộc vào $S$. Ta thực hiện cùng các bước đó với $S$ thay cho $I$. Ta khẳng định rằng các tập $A_j$ vẫn như cũ. Khẳng định đúng với $A_0$. Giả sử khẳng định đúng với $A_j$. Ta có $S_j \subseteq S \subseteq I$. Vậy tính chất 3 của @lem:hcon-container nói rằng trong $\mathcal{H}[A_j]$, tập $S$ cũng có dấu vân tay $S_j$. Khi đó $S$ cũng có cùng container $A_{j+1}$. Vậy tập cuối cùng là kết quả của một quá trình chỉ dùng $S$, và ta gọi tập đó là $f(S)$. Với mọi tập $S$ khác, ta đặt $f(S) = \emptyset$.
:::

Chứng minh này nói nhiều hơn là “có một dãy các dấu vân tay”. Hợp $S$ không có dấu hiệu nào cho biết phần tử nào thuộc bước nào. Tính chất 3 cho thấy ta không cần các dấu hiệu như vậy.

## 2-mật độ

Ta muốn dùng hệ quả này cho siêu đồ thị của các bản sao của một đồ thị $H$ trong $K_n$. Khi đó ta cần biết có bao nhiêu bản sao chứa một tập cho trước gồm $\ell$ cạnh. Số này phụ thuộc vào số đỉnh mà $\ell$ cạnh của $H$ phải phủ.

::: definition def:hcon-two-density (2-mật độ)
Cho $H$ là một đồ thị với $v(H) \ge 3$ và có ít nhất một cạnh. **2-mật độ** của $H$ là
$$ m_2(H) = \max \Big\{ \frac{e(F) - 1}{v(F) - 2} : F \text{ là một đồ thị con của } H, \ v(F) \ge 3 \Big\} . $$ {#eq:hcon-two-density}
:::

::: example ex:hcon-two-densities (Bốn 2-mật độ)
*Tam giác.* Bản thân đồ thị cho $\frac{3-1}{3-2} = 2$. Các đồ thị con khác có ba đỉnh có ít cạnh hơn. Vậy $m_2(K_3) = 2$.

*Chu trình độ dài 4.* Bản thân đồ thị cho $\frac{4-1}{4-2} = \frac32$. Một đồ thị con có ba đỉnh có không quá hai cạnh và cho giá trị không vượt quá 1. Vậy $m_2(C_4) = \frac32$.

*Đồ thị $K_4$.* Đồ thị này cho $\frac{6-1}{4-2} = \frac52$, và các tam giác trong nó cho 2. Vậy $m_2(K_4) = \frac52$.

*Chu trình độ dài 6.* Đồ thị này cho $\frac{6-1}{6-2} = \frac54$. Một đồ thị con nhỏ hơn có $v$ đỉnh có không quá $v - 1$ cạnh và cho giá trị không vượt quá $\frac{v-2}{v-2} = 1$. Vậy $m_2(C_6) = \frac54$.
:::

@fig:hcon-two-density cho thấy bốn đồ thị này và thêm một đồ thị nữa, đồ thị thứ tư. Với đồ thị thứ tư, giá trị lớn nhất đạt được tại một đồ thị con thực sự.

::: figure fig:hcon-two-density {fig=d7-hcon-two-density width=1}
Năm đồ thị cùng với 2-mật độ của chúng. Các cạnh nét đậm tạo thành một đồ thị con đạt giá trị lớn nhất trong @eq:hcon-two-density. Trong đồ thị thứ tư, đó chỉ là tam giác. Dòng cuối cùng cho lũy thừa $n^{-1/m_2(H)}$, là mật độ của các dấu vân tay trong @thm:hcon-containers.
:::

Nếu $H$ có một đỉnh bậc ít nhất là 2, thì một đường đi có hai cạnh cho $m_2(H) \ge \frac{2-1}{3-2} = 1$. Nếu bậc lớn nhất là 1, thì một đồ thị con có $s \ge 1$ cạnh có ít nhất $2s$ đỉnh. Vậy thương của đồ thị con đó không vượt quá $\frac12$. Bổ đề sau đây là lý do của định nghĩa này.

::: lemma lem:hcon-codegrees (Các bản sao chứa những cạnh cho trước)
Cho $H$ là một đồ thị không có đỉnh cô lập và có một đỉnh bậc ít nhất là 2. Đặt $h = v(H)$, $k = e(H)$ và $m = m_2(H)$. Với $n \ge 1$, gọi $\mathcal{H}_n$ là siêu đồ thị $k$-đều có các đỉnh là các cặp trong $[n]$ và có các cạnh là các tập cạnh của các bản sao của $H$ trong $K_n$. Khi đó
$$ \Delta_\ell(\mathcal{H}_n) \le h^h\, n^{h - 2 - (\ell-1)/m} \qquad \text{với } 1 \le \ell \le k . $$
:::

::: proof
Cho $T$ là một tập gồm $\ell$ cặp nằm trong một bản sao nào đó của $H$. Các cặp trong $T$ tạo thành một đồ thị $F$ không có đỉnh cô lập, và $F$ đẳng cấu với một đồ thị con của $H$. Ta khẳng định rằng
$$ v(F) \ge 2 + \frac{\ell - 1}{m} . $$ {#eq:hcon-span}
Với $\ell = 1$, cả hai vế đều bằng 2. Với $\ell \ge 2$, ta có $v(F) \ge 3$, nên $\frac{\ell - 1}{v(F) - 2} \le m$ theo định nghĩa của $m$. Đó là @eq:hcon-span.

Mỗi bản sao của $H$ chứa $T$ là ảnh của $H$ qua một đơn ánh $V(H) \to [n]$ có ảnh chứa $V(F)$. Với mỗi đỉnh của $F$, ta chọn đỉnh của $H$ được đưa đến đỉnh đó. Có không quá $h^{v(F)} \le h^h$ cách chọn. Với $h - v(F)$ đỉnh còn lại của $H$, có không quá $n^{h - v(F)}$ cách chọn các ảnh. Vậy có không quá $h^h n^{h - v(F)}$ bản sao, và @eq:hcon-span cho cận cần tìm.
:::

## Định lý container

::: theorem thm:hcon-containers (Container cho các đồ thị không chứa $H$)
Cho $H$ là một đồ thị có một đỉnh bậc ít nhất là 2, và cho $\varepsilon > 0$. Có một hằng số $C$ chỉ phụ thuộc vào $H$ và $\varepsilon$. Với mỗi $n \ge 1$, có một hàm $f$ từ các đồ thị trên $[n]$ đến các đồ thị trên $[n]$ với hai tính chất.

1. Mỗi đồ thị $G$ trên $[n]$ không chứa $H$ có một đồ thị con $S$ trên $[n]$ với không quá $C n^{2 - 1/m_2(H)}$ cạnh sao cho $S \subseteq G \subseteq f(S)$.
2. Với mỗi đồ thị $S$ trên $[n]$, đồ thị $f(S)$ có ít hơn $\varepsilon n^{v(H)}$ bản sao của $H$.
:::

::: proof
*Các đỉnh cô lập.* Gọi $H'$ là đồ thị $H$ sau khi bỏ đi các đỉnh cô lập, và đặt $h' = v(H')$. Một bản sao của $H$ trong một đồ thị trên $[n]$ gồm một bản sao của $H'$ và $v(H) - h'$ đỉnh khác. Vậy một đồ thị có ít hơn $\varepsilon n^{h'}$ bản sao của $H'$ thì có ít hơn $\varepsilon n^{v(H)}$ bản sao của $H$. Nếu $n \ge v(H)$, thì một đồ thị trên $[n]$ không chứa $H$ khi và chỉ khi nó không chứa $H'$. Nếu $n < v(H)$, thì không có bản sao nào của $H$ trên $[n]$. Khi đó $S = G$ và $f(S) = S$ có hai tính chất trên nếu $C \ge v(H)^2$. Giá trị lớn nhất trong @eq:hcon-two-density ít nhất là 1, nên nó đạt được tại một đồ thị con có ít nhất hai cạnh. Nếu ta bỏ các đỉnh cô lập của đồ thị con này, thì thương không nhỏ đi. Vậy $m_2(H') = m_2(H)$. Do đó chỉ cần chứng minh định lý cho các đồ thị không có đỉnh cô lập.

*Các số.* Cho $H$ không có đỉnh cô lập, và đặt $h = v(H)$, $k = e(H) \ge 2$, $m = m_2(H) \ge 1$ và $c = h^h$. Gọi $\mathcal{H}_n$ là siêu đồ thị của @lem:hcon-codegrees. Siêu đồ thị này có $N = \binom n2$ đỉnh.

Trước hết, cho $\varepsilon n^2 < c$. Ta lấy $S = G$, và lấy $f(S) = S$ nếu $S$ không chứa $H$. Trong trường hợp này, $e(S) \le \frac12 n^2 \le \frac{c}{2\varepsilon}$. Với mọi đồ thị $S$ khác, cho $f(S)$ là đồ thị không có cạnh. Cả hai tính chất đều đúng nếu $C \ge \frac{c}{2 \varepsilon}$, vì $n^{2 - 1/m} \ge 1$.

Bây giờ cho $\varepsilon n^2 \ge c$. Khi đó $n \ge 2$, nếu ta lấy $\varepsilon < 1$, và ta được phép làm như vậy. Đặt
$$ E = \varepsilon n^h , \qquad r = \Big\lfloor \frac{\varepsilon n^2}{c} \Big\rfloor , \qquad b = \big\lceil n^{2 - 1/m} \big\rceil . $$ {#eq:hcon-choice}
Khi đó $\frac Er \ge c\, n^{h-2}$ và $\frac bN \ge \frac{2 b}{n^2} \ge n^{-1/m}$. Theo @lem:hcon-codegrees
$$ \Delta_\ell(\mathcal{H}_n) \le c\, n^{h-2} \big( n^{-1/m} \big)^{\ell - 1} \le \Big( \frac bN \Big)^{\ell - 1} \frac Er \qquad (1 \le \ell \le k) . $$
Vậy @cor:hcon-iterate áp dụng được cho $\mathcal{H}_n$. Một đồ thị $G$ trên $[n]$ không chứa $H$ là một tập độc lập của $\mathcal{H}_n$. Hệ quả cho $S \subseteq G \subseteq f(S)$, trong đó $f(S)$ chứa ít hơn $E = \varepsilon n^h$ cạnh của $\mathcal{H}_n$, tức là các bản sao của $H$. Với các tập $S$ không phải là dấu vân tay, $f(S)$ là rỗng và không có bản sao nào.

*Cỡ của $S$.* Ta có $r \ge \frac{\varepsilon n^2}{2c}$, $b \le 2 n^{2-1/m}$ và $N \le \frac12 n^2$. Do đó
$$ \lvert S \rvert \le 2^{k(k+1)} (k-1) \cdot \frac{2 n^{2 - 1/m} \cdot \frac12 n^2 \cdot 2c}{\varepsilon n^2} = 2^{k(k+1) + 1} (k-1)\, \frac{c}{\varepsilon}\, n^{2 - 1/m} . $$
Cận này bao gồm cả trường hợp $n$ nhỏ, vì $\frac{c}{2\varepsilon}$ nhỏ hơn hệ số trong cận này.
:::

Điều gì làm cho phép lặp tiếp tục được? Tại mỗi bước, container hiện tại có ít nhất $\varepsilon n^h$ bản sao của $H$, và bổ đề chỉ cần có vậy. Ta không dùng định lý nào về các số cực trị. Số bước không vượt quá $N/(\delta r) \le 2^{k(k+1)} c/\varepsilon$, và cận này không phụ thuộc vào $n$. @fig:hcon-iteration cho thấy một ví dụ nhỏ.

::: figure fig:hcon-iteration {fig=d7-hcon-iteration width=1}
Các container của @cor:hcon-iterate cho chín bộ ba $\{x, y, x + y\}$ trong $[7]$ (@ex:hcon-link), với $b = 4$, $r = 1$ và $E = 5$, do một chương trình tìm ra. Độ cao của một điểm là số bộ ba trong container, và đường nét đứt có độ cao $E = 5$. Lần dùng bổ đề thứ nhất cho bảy container thay cho $[7]$. Hai container trong số đó vẫn còn 5 bộ ba (các điểm rỗng), nên bổ đề được dùng thêm một lần nữa cho mỗi container này. Mười container cuối cùng (các điểm tô đặc) có ít hơn 5 bộ ba và chứa tất cả 61 tập độc lập.
:::

## Hai hệ quả

::: corollary cor:hcon-number (Số container)
Cho $H$ và $\varepsilon$ như trong @thm:hcon-containers. Có một hằng số $C'$ với tính chất sau. Với mỗi $n \ge 2$, có một danh sách gồm không quá $n^{C' n^{2 - 1/m_2(H)}}$ đồ thị trên $[n]$, mỗi đồ thị có ít hơn $\varepsilon n^{v(H)}$ bản sao của $H$. Mỗi đồ thị trên $[n]$ không chứa $H$ là đồ thị con của một đồ thị trong danh sách.
:::

::: proof
Lấy các đồ thị $f(S)$ với mọi đồ thị $S$ trên $[n]$ có không quá $s = C n^{2-1/m_2(H)}$ cạnh. Theo @eq:hcon-number-of-containers, số các đồ thị này không vượt quá $\big( \binom n2 + 1 \big)^s \le n^{2s}$. Vậy $C' = 2C$ là đủ.
:::

Với tam giác, $2 - \frac{1}{m_2} = \frac32$. Ta được danh sách ngắn mà ta muốn có trong @sec:hcon-opening.

Các container có ít bản sao của $H$. Các container này có ít cạnh hay không? Đây là chỗ ta cần [[supersaturation|siêu bão hòa]]. Ta viết $\pi(H)$ cho [[turan-density|mật độ Turán]] (@def:tur-turan-density).

::: corollary cor:hcon-few-edges (Container có ít cạnh)
Cho $H$ là một đồ thị có một đỉnh bậc ít nhất là 2, và cho $\varepsilon > 0$. Có các hằng số $C$ và $n_0$ sao cho với mỗi $n \ge n_0$, có một hàm $f$ từ các đồ thị trên $[n]$ đến các đồ thị trên $[n]$ có tính chất 1 của @thm:hcon-containers và thỏa mãn
$$ e(f(S)) \le (\pi(H) + \varepsilon) \binom n2 \qquad \text{với mỗi } S . $$
:::

::: proof
Theo @thm:esst-supersaturation với $k = 2$, có $\delta > 0$ và $n_0$ sao cho mỗi đồ thị có $n \ge n_0$ đỉnh và ít nhất $(\pi(H) + \varepsilon) \binom n2$ cạnh có ít nhất $\delta n^{v(H)}$ bản sao của $H$. Ta dùng @thm:hcon-containers với $\delta$ thay cho $\varepsilon$. Khi đó $f(S)$ có ít hơn $\delta n^{v(H)}$ bản sao, nên nó có ít hơn $(\pi(H) + \varepsilon) \binom n2$ cạnh.
:::

::: pitfall pit:hcon-large-constant (Hằng số $C$ rất lớn)
Với tam giác, $k = 3$ và $c = 27$. Chứng minh cho $C = 2^{13} \cdot 2 \cdot 27/\varepsilon$, lớn hơn $400\,000/\varepsilon$. Một đồ thị trên $[n]$ có ít hơn $\frac12 n^2$ cạnh, và số này nhỏ hơn $C n^{3/2}$ chừng nào $\sqrt n < 2C$. Vậy định lý không cho thông tin gì với $n < 10^{11}$. Đây là một định lý về tốc độ tăng của các số, không phải là một phương pháp để lập danh sách khi $n$ nhỏ.
:::

::: check chk:hcon-main
1. Tính $m_2$ của đồ thị gồm một chu trình độ dài 4 và một đường chéo của nó.
2. Trong @cor:hcon-iterate, $S$ và $f(S)$ là gì nếu $\mathcal{H}$ có ít hơn $E$ cạnh?
3. Cho $H = C_4$. Lũy thừa nào của $n$ chặn trên số cạnh của các dấu vân tay trong @thm:hcon-containers? So sánh lũy thừa này với số cạnh mà một đồ thị trên $[n]$ không chứa chu trình độ dài 4 có thể có.
:::
