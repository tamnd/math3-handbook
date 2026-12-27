---
title: "Khe lớn đến mức nào?"
source: content/C7-combinatorial-optimization/12-travelling-salesman/07-trsp-gap.md
source_hash: "07a9123b"
translator: agent
reviewed_by: ""
---

Ta có hai số gần nhau, $\operatorname{sub} \le \operatorname{opt}$, và một lộ trình có chi phí nhiều nhất là $\frac32 \operatorname{sub}$. Còn hai câu hỏi. $\operatorname{opt}$ có thể cách $\operatorname{sub}$ bao xa? Và lộ trình của thuật toán có thể tệ đến mức nào? Với mỗi câu hỏi, ta vẽ một họ ví dụ.

## Ba đường đi dài

Lấy hình lăng trụ của @ex:trsp-prism và kéo dài nó ra. Hai tam giác được nối bằng ba đường đi, mỗi đường có $k$ cạnh. Mọi cạnh có độ dài 1. Với $k = 1$, đây là hình lăng trụ có 6 đỉnh, và với $k = 3$ thì có 12 đỉnh, như trong @fig:trsp-gap. Hãy thử đi qua mọi đỉnh của đồ thị thứ hai rồi trở về. Bạn sẽ cần nhiều hơn 12 bước.

::: proposition prop:trsp-gap-example (Khe gần bằng 4/3) {lean="none: Mathlib không có bài toán quy hoạch tuyến tính trên đồ thị; được kiểm tra bằng các phép thử Go với k = 1, 2, 3"}
Cho $k \ge 1$. Cho $G_k$ là đồ thị gồm hai tam giác $a_1 a_2 a_3$ và $b_1 b_2 b_3$ và ba đường đi $P_i$ từ $a_i$ đến $b_i$, mỗi đường có $k$ cạnh, ngoài ra không có đỉnh chung nào khác. Cho $c(uv)$ là số cạnh nhỏ nhất của một đường đi từ $u$ đến $v$ trong $G_k$. Khi đó, với $n = 3k + 3$ đỉnh này, ta có
$$ \operatorname{sub} = 3k + 3 \qquad \text{và} \qquad \operatorname{opt} = 4k + 2 . $$
Vậy các thương $\operatorname{opt} / \operatorname{sub}$ tiến tới $\frac43$ khi $k \to \infty$.
:::

::: proof
Với mỗi giá trị trong hai giá trị, ta chứng minh hai cận. *Bài toán nới lỏng có giá trị ít nhất $3k + 3$.* Mỗi cặp có chi phí ít nhất 1, và $x(E) = n$ với mỗi nghiệm. Vậy $cx \ge n = 3k + 3$.

*Bài toán nới lỏng có giá trị nhiều nhất $3k + 3$.* Đặt $x_e = 1$ trên $3k$ cạnh của các đường đi, $x_e = \frac12$ trên sáu cạnh của hai tam giác, và 0 ở các cặp khác. Chi phí là $3k + 3$. Các bậc là 2: một đỉnh ở bên trong một đường đi có $1 + 1$, và một đầu của một đường đi có $1 + \frac12 + \frac12$. Cho $\emptyset \neq U \subsetneq V$. Nếu $\delta(U)$ chứa hai cạnh của các đường đi, thì $x(\delta(U)) \ge 2$.

Giả sử $\delta(U)$ chứa đúng một cạnh của một đường đi, chẳng hạn của $P_1$. Khi đó $a_1$ và $b_1$ ở hai phía khác nhau, còn $a_2, b_2$ ở cùng một phía và $a_3, b_3$ ở cùng một phía. Vậy ba đỉnh $a_i$ hoặc ba đỉnh $b_i$ không cùng nằm ở một phía. Tam giác này có hai cạnh trong lát cắt, với tổng 1. Cùng với cạnh của đường đi, ta được ít nhất 2.

Giả sử $\delta(U)$ không chứa cạnh nào của các đường đi. Khi đó mỗi đường đi nằm ở một phía. Cả hai phía khác rỗng, nên trong mỗi tam giác có hai cạnh nằm trong lát cắt. Tổng là $1 + 1 = 2$. Vậy $x$ là một nghiệm của @eq:trsp-subtour.

*Một lộ trình với $4k + 2$.* Bỏ một cạnh $f$ của $P_3$, để nó tách thành một đoạn ở $a_3$ và một đoạn ở $b_3$. Đi từ $a_1$ dọc theo $P_1$ đến $b_1$ rồi đến $b_3$. Đi dọc theo đoạn ở $b_3$ rồi quay lại, sang $b_2$, rồi dọc theo $P_2$ đến $a_2$ và đến $a_3$. Đi dọc theo đoạn ở $a_3$ rồi quay lại, và sau đó về $a_1$. Cách này dùng $2k + 2(k - 1) + 4 = 4k + 2$ bước và ghé mọi đỉnh. Theo @prop:gopt-metric-closure, có một lộ trình với chi phí nhiều nhất bằng chi phí này.

*Không lộ trình nào ngắn hơn.* Cũng theo mệnh đề đó, một lộ trình tốt nhất cho một hành trình khép kín $W$ trong $G_k$ qua mọi đỉnh với $\operatorname{opt}$ bước. Gọi $m_e$ là số lần $W$ dùng cạnh $e$, và lấy $m_e$ bản sao của mỗi cạnh. Đa đồ thị $H$ này liên thông, chứa mọi đỉnh, và có các bậc chẵn. Nếu có một $m_e \ge 3$, hãy bỏ đi hai bản sao. Khi đó $H$ vẫn liên thông và vẫn có các bậc chẵn, và nó nhỏ đi. Vậy ta có thể giả sử mọi $m_e$ là 0, 1 hoặc 2. Ta chứng minh rằng $H$ có ít nhất $4k + 2$ cạnh.

Một đỉnh trong của một đường đi chỉ có hai đỉnh kề, nên các số $m_e$ của hai cạnh của nó có tổng chẵn. Vậy mọi $m_e$ trên một đường đi đều lẻ hoặc đều chẵn. Ta gọi đường đi đó là *lẻ* hoặc *chẵn*. Lấy từ mỗi đường đi một cạnh, ta được một lát cắt của $G_k$, và $H$ có một số chẵn cạnh trong mỗi lát cắt. Vậy số đường đi lẻ là 0 hoặc 2. Một đường đi lẻ có chi phí $k$. Một đường đi chẵn có $m_e \in \{0, 2\}$. Nhiều nhất một cạnh của nó có $m_e = 0$, vì nếu không thì các đỉnh giữa hai cạnh như vậy bị cắt rời. Vậy một đường đi chẵn có chi phí ít nhất $2k - 2$, và $2k$ nếu nó không có cạnh nào với $m_e = 0$.

*Trường hợp 1: hai đường đi lẻ,* chẳng hạn $P_1$ và $P_2$. Trong tam giác của các $a_i$, đỉnh $a_1$ nhận 1 cạnh từ đường đi của nó, nên nó có một số lẻ cạnh tam giác trong $H$, ít nhất một cạnh. Điều này cũng đúng với $a_2$, với $b_1$ và với $b_2$. Nếu $P_3$ không có cạnh nào với $m_e = 0$, thì $H$ có ít nhất $2k + 2k + 1 + 1 = 4k + 2$ cạnh. Nếu $P_3$ có một cạnh như vậy, thì $a_3$ và đoạn $P_3$ của nó chỉ nối với phần còn lại qua tam giác. Vậy $a_3$ có ít nhất một cạnh tam giác, và số cạnh đó chẵn, nên có ít nhất hai cạnh. Các bậc trong tam giác có tổng ít nhất là $1 + 1 + 2 = 4$, nên có ít nhất hai cạnh tam giác ở các $a_i$, và ở các $b_i$ cũng vậy. Tổng ít nhất là $2k + (2k - 2) + 4 = 4k + 2$.

*Trường hợp 2: mọi đường đi đều chẵn.* Gọi $z$ là số đường đi có một cạnh với $m_e = 0$. Với $z = 3$, các cạnh này lập thành một lát cắt không có cạnh nào của $H$, điều này không thể xảy ra. Với $z = 0$, tổng ít nhất là $6k \ge 4k + 2$. Với $z = 1$ hoặc $z = 2$, một đường đi có một cạnh như vậy cần các cạnh tam giác ở cả hai đầu. Ở đây mọi bậc trong tam giác là chẵn, nên mỗi tam giác có ít nhất hai cạnh trong $H$. Tổng ít nhất là $6k - 2z + 4 \ge 6k \ge 4k + 2$.
:::

::: figure fig:trsp-gap {fig=c7-trsp-gap width=0.95}
Đồ thị $G_3$ với 12 đỉnh. (a) Nghiệm của bài toán nới lỏng: 1 trên các cạnh đậm của các đường đi và $\frac12$ trên các cạnh nét đứt của hai tam giác. Giá trị là 12. (b) Một hành trình khép kín ngắn nhất qua mọi đỉnh với 14 bước. Các cặp đoạn song song là các cạnh mà nó dùng hai lần. Một cạnh của đường đi ở giữa không được dùng.
:::

Với $k = 1$, cả hai giá trị là 6: hình lăng trụ có một lộ trình ngay trong đồ thị của nó. Với $k = 2$, đó là 9 và 10, và với $k = 3$ là 12 và 14, với thương $\frac76$. Các chương trình trong các phép thử tìm được cùng các giá trị này. Thuật toán của Mục 12.3 trả về các độ dài 7, 11 và 15 cho ba đồ thị này.

## Giả thuyết

Vậy khe nguyên của bài toán nới lỏng theo lộ trình con ít nhất là $\frac43$, và theo @thm:trsp-milestone nó nhiều nhất là $\frac32$. Nó nằm ở đâu? *Giả thuyết 4/3* nói rằng nó là $\frac43$. Ngày 27 tháng 12 năm 2026, giả thuyết này vẫn còn mở trong các tài liệu đã qua bình duyệt. Cận trên tốt nhất chỉ dưới $\frac32$ một con số tí hon (Mục 12.9).

Người ta đã biết một số trường hợp. Với các đồ thị có độ dài đơn vị mà mỗi đỉnh có ba cạnh và không cạnh nào là cây cầu, có một lộ trình nhiều nhất $\frac43 n$ bước [@boydsitters2014; @momkesvensson2016]. Bạn chứng minh điều này trong @exr:trsp-cubic. Giả thuyết cũng đúng nếu có một nghiệm tốt nhất của bài toán nới lỏng với nhiều nhất $n + 6$ tọa độ khác 0 [@villa2026]. Với đồ thị $G_k$, nghiệm $x$ có $3k + 6 = n + 3$ tọa độ như vậy, nên trường hợp này chứa ví dụ của ta.

## Thuật toán ở mức tệ nhất

Trong ba đồ thị ở trên, câu trả lời của thuật toán chỉ dài hơn lộ trình tốt nhất một bước. Nó có thể tệ đến $\frac32$ không? Muốn vậy, cây phải đắt gần bằng một lộ trình, và cặp ghép phải tốn gần một nửa lộ trình. Thể hiện tiếp theo làm được cả hai việc. Đó là một con đường có cây trồng hai bên, và $v_0, v_1, v_2, \dots$ là các cây đó, lần lượt ở bên trái và bên phải.

::: proposition prop:trsp-tight (Tỉ số 3/2 đạt được ở giới hạn) {lean="none: phát biểu nói về một thuật toán; được kiểm tra bằng các phép thử Go với k từ 2 đến 12"}
Cho $k \ge 2$, cho $V = \{v_0, v_1, \dots, v_{2k}\}$, và cho $c(v_i v_j) = \lceil \lvert i - j \rvert / 2 \rceil$.

1. Các chi phí này thỏa mãn bất đẳng thức tam giác, và $\operatorname{opt} = 2k + 1$. @alg:trsp-christofides có thể trả về một lộ trình có chi phí $3k$, nếu ở bước 1 nó chọn không may giữa các cây rẻ bằng nhau.
2. Cho $0 < \varepsilon \le 1$, và cộng $\varepsilon$ vào chi phí của mỗi cặp với $\lvert i - j \rvert \ge 2$. Bất đẳng thức tam giác vẫn đúng, thuật toán trả về một lộ trình có chi phí $3k + \varepsilon$ trong mọi lần chạy, và $\operatorname{opt} \le 2k + 1 + (2k - 1) \varepsilon$.
:::

::: proof
*Bất đẳng thức tam giác.* Với các số nguyên $a, b \ge 0$, ta có $\lceil \frac{a + b}{2} \rceil \le \lceil \frac a2 \rceil + \lceil \frac b2 \rceil$. Cho ba đỉnh. Hiệu lớn nhất của các chỉ số của chúng là tổng của hai hiệu kia. Vậy chi phí lớn nhất trong ba chi phí nhiều nhất bằng tổng hai chi phí kia, và đây là bất đẳng thức duy nhất phải kiểm tra. Khi có $\varepsilon$, vế trái tăng thêm $\varepsilon$ nếu $a + b \ge 2$. Nếu $a \ge 2$ hoặc $b \ge 2$, vế phải cũng tăng thêm ít nhất $\varepsilon$. Nếu $a = b = 1$, bất đẳng thức là $1 + \varepsilon \le 2$.

*Giá trị tối ưu.* Lộ trình $v_0, v_2, v_4, \dots, v_{2k}, v_{2k-1}, v_{2k-3}, \dots, v_1$ đi qua các số chẵn và trở về qua các số lẻ. Các bước của nó có các hiệu 2 và 1, nên mỗi bước trong $2k + 1$ bước có chi phí 1. Không bước nào của một lộ trình rẻ hơn. Khi có $\varepsilon$, lộ trình này có hai bước với hiệu 1, từ $v_{2k}$ đến $v_{2k-1}$ và từ $v_1$ đến $v_0$. Mỗi bước trong $2k - 1$ bước còn lại có chi phí $1 + \varepsilon$.

*Thuật toán.* Một cây khung có $2k$ cạnh và có chi phí ít nhất $2k$. Đường đi zíc zắc $v_0, v_1, \dots, v_{2k}$ có chi phí này. Khi có $\varepsilon$, nó là cây rẻ nhất duy nhất, vì mọi cặp khác có chi phí ít nhất $1 + \varepsilon$. Các đỉnh bậc lẻ của nó là $v_0$ và $v_{2k}$. Cặp ghép có một cạnh $v_0 v_{2k}$ với chi phí $k$, hoặc $k + \varepsilon$. Đường đi và cạnh này lập thành một chu trình qua mọi đỉnh. Vậy chu trình Euler đã là một lộ trình, và các lối tắt không thay đổi gì. Lộ trình có chi phí $3k$, hoặc $3k + \varepsilon$.
:::

Với $k = 4$, giá trị tối ưu là 9 và câu trả lời là 12. Thương $3k / (2k + 1)$ tiến tới $\frac32$. Hãy so sánh điều này với cận của @thm:trsp-christofides khi $n = 2k + 1$:
$$ \Bigl( \frac32 - \frac{1}{2k + 1} \Bigr)(2k + 1) = 3k + \frac12 . $$
Vậy với các $n$ này, mức bảo đảm chỉ cao hơn nửa đơn vị. Không phân tích nào tốt hơn có thể cho thuật toán này một tỉ số dưới $\frac32$. Một tỉ số tốt hơn cần một thuật toán khác.

Trong họ này $\operatorname{sub} = \operatorname{opt}$, vì mỗi nghiệm của bài toán nới lỏng có chi phí ít nhất $n$. Vậy ở đây cận là hoàn hảo, còn thuật toán thì tệ. Trong họ $G_k$ thì ngược lại: các lộ trình tốt, còn cận thì yếu.

::: pitfall pit:trsp-worst-case (Trường hợp xấu nhất không phải là trường hợp thường gặp)
Dải các cây ấy được dựng lên để chống lại thuật toán. Với 40 điểm ngẫu nhiên của Mục 12.9, lộ trình dài hơn $\operatorname{sub}$ 8 phần trăm, và các thay đổi nhỏ như trong Mục 12.3 còn làm nó tốt hơn. Một tỉ số là một mức bảo đảm cho đầu vào xấu nhất. Nó không cho bạn biết bạn sẽ gặp gì vào sáng thứ Hai.
:::

::: check chk:trsp-gap
1. Vẽ một hành trình khép kín với 10 bước qua 9 đỉnh của $G_2$.
2. Vì sao một đồ thị liên thông có mọi bậc chẵn lại có một số chẵn cạnh trong mỗi lát cắt?
3. Với $k = 2$, viết năm chi phí của đường đi zíc zắc cùng với cạnh ghép của nó, và năm chi phí của lộ trình tốt nhất.
4. Với những $k$ nào thì $\operatorname{opt}/\operatorname{sub} \ge 1.3$ trong họ $G_k$?
:::
