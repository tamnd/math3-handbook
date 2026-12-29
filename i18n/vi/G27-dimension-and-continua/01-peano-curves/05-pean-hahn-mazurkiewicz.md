---
title: "Định lý Hahn-Mazurkiewicz"
source: content/G27-dimension-and-continua/01-peano-curves/05-pean-hahn-mazurkiewicz.md
source_hash: "b4ebde7e"
translator: agent
reviewed_by: ""
---

Hahn [@hahn1914] và Mazurkiewicz [@mazurkiewicz1920] đã tìm ra những không gian nào là ảnh liên tục của $I$. Mục 1.4 đã chứng minh rằng một không gian như vậy là một continuum Peano. Ở đây ta chứng minh điều ngược lại. Hai phần này cùng nhau tạo thành **định lý Hahn-Mazurkiewicz**. Chứng minh dùng ánh xạ từ tập Cantor ở Mục 1.3 và các cung nhỏ ở Mục 1.4. Ánh xạ đi theo $\varphi$ trên $C$ và băng qua mỗi khe hở của $C$ dọc theo một cung.

::: theorem thm:pean-hahn-mazurkiewicz (Hahn-Mazurkiewicz) {lean="none: Mathlib has no Peano continua; the tie waits for Math3/G27/Ch01Peano.lean"}
Một không gian Hausdorff $Y$ là một ảnh liên tục của $I$ khi và chỉ khi $Y$ là một continuum Peano.
:::

::: proof
Nếu $Y$ là một ảnh của $I$, thì nó là một continuum Peano theo @prop:pean-hausdorff-image.

Với điều ngược lại, ta làm theo một kế hoạch ba bước. Trước hết ta lấy một ánh xạ $\varphi$ từ $C$ lên $X$. Rồi ta nối ảnh của hai điểm đầu mút của mỗi khe hở bằng một cung có đường kính nhỏ. Cuối cùng ta kiểm tra tính liên tục bên trong các khe hở, tại các điểm đầu mút của chúng và tại các điểm khác của $C$.

Cho $X$ là một continuum Peano. Theo @thm:pean-alexandroff-hausdorff, có một ánh xạ $\varphi$ từ $C$ lên $X$. Tập $I \setminus C$ là hợp của một họ đếm được các khoảng mở rời nhau $(a, b)$ với $a, b \in C$, gọi là các khe hở của $C$. Tổng độ dài của chúng không quá $1$, nên với mỗi $\delta > 0$ chỉ có hữu hạn khe hở dài hơn $\delta$. Nếu $\varphi(a) = \varphi(b)$, cho $p_{ab}$ là đường đi hằng tại điểm này. Nếu không, theo @thm:pean-arcwise, có những cung tôpô trong $X$ có các điểm đầu mút $\varphi(a)$ và $\varphi(b)$. Cho $\eta(a, b)$ là cận dưới đúng của các đường kính của chúng, chọn một cung $A_{ab}$ như vậy có đường kính nhỏ hơn $\eta(a, b) + (b - a)$, và cho $p_{ab} \colon I \to A_{ab}$ là một phép đồng phôi với $p_{ab}(0) = \varphi(a)$ và $p_{ab}(1) = \varphi(b)$. Định nghĩa $F \colon I \to X$ bởi

$$ F(t) = \varphi(t) \ \text{ với } t \in C, \qquad F(t) = p_{ab} \Big( \frac{t - a}{b - a} \Big) \ \text{ với } t \in (a, b) . $$

Các khe hở ngắn nhận các cung nhỏ. Cho $\varepsilon > 0$, và lấy $\delta$ cho $\varepsilon$ như trong @lem:pean-small-arcs. Ánh xạ $\varphi$ liên tục đều trên tập compact $C$, nên có $\delta' > 0$ với $d(\varphi(s), \varphi(t)) < \delta$ khi $s, t \in C$ và $\lvert s - t \rvert < \delta'$. Một khe hở với $b - a < \min \{ \delta', \varepsilon \}$ có $p_{ab}$ hằng hoặc $\eta(a, b) < \varepsilon$, nên $p_{ab}$ có đường kính nhỏ hơn $2 \varepsilon$.

Ánh xạ $F$ liên tục trên mỗi khe hở, vì khe hở là tập mở. Cho $c \in C$ và $t_n \to c$. Chỉ cần tìm, trong mỗi dãy con, một dãy con của nó với $F(t_n) \to F(c)$. Nếu có vô hạn $t_n$ nằm trong $C$, ta dùng tính liên tục của $\varphi$ trên $C$. Nếu có vô hạn $t_n$ nằm trong một khe hở $(a, b)$, thì $c$ là $a$ hoặc $b$. Ánh xạ $p_{ab}$ liên tục tại $0$ và $1$, với $p_{ab}(0) = \varphi(a)$ và $p_{ab}(1) = \varphi(b)$, nên $F(t_n) \to F(c)$ cả tại các điểm đầu mút này. Nếu không, một dãy con nằm trong các khe hở phân biệt $(a_n, b_n)$, nên $b_n - a_n \to 0$ và $a_n \to c$. Khi đó

$$ d(F(t_n), F(c)) \le \operatorname{diam} p_{a_n b_n}(I) + d(\varphi(a_n), \varphi(c)) \to 0 . $$

Vậy $F$ là một ánh xạ liên tục từ $I$ lên $X$.
:::

::: corollary cor:pean-images-of-interval (Các khối lập phương là ảnh của đoạn) {lean="none: this library has not stated it yet"}
Với mỗi $n \ge 1$, khối lập phương $I^n$ là một ảnh liên tục của $I$, và khối lập phương Hilbert $Q$ cũng vậy. Đường cong sin của nhà tôpô thì không.
:::

::: proof
Khối lập phương $I^n$ compact, và các quả cầu của nó lồi. Một quả cầu của $Q$ cũng lồi, vì mêtric của $Q$ đến từ chuẩn $\sum_n 2^{-n} \lvert s_n \rvert$ và $Q$ lồi. Không gian $Q$ compact, vì nó đồng phôi với khối lập phương Hilbert $H$, mà $H$ compact theo @prop:cpt-hilbert-cube. Các tập lồi thì liên thông, nên $I^n$ và $Q$ liên thông và liên thông địa phương, và ta áp dụng được @thm:pean-hahn-mazurkiewicz. Đường cong sin không liên thông địa phương tại các điểm của $J$, nên @prop:pean-hausdorff-image loại nó ra.
:::

::: example ex:pean-lebesgue-curve (Đường cong Lebesgue)
Cho $\lambda \colon C \to I^2$ là ánh xạ của @eq:pean-lebesgue-map, và mở rộng nó một cách tuyến tính trên mỗi khe hở: với $t \in (a, b)$,

$$ L(t) = \frac{b - t}{b - a} \, \lambda(a) + \frac{t - a}{b - a} \, \lambda(b) . $$

Đoạn thẳng trên khe hở $(a, b)$ có độ dài $\lvert \lambda(a) - \lambda(b) \rvert$. Theo tính liên tục đều, độ dài này dần tới $0$ cùng với $b - a$, nên chứng minh ở trên chỉ ra rằng $L$ liên tục. Nó ánh xạ $I$ lên $I^2$, và nó tuyến tính trên mỗi khe hở, nên nó khả vi tại mọi điểm của $I \setminus C$. Lebesgue đưa ra đường cong này năm 1904 [@lebesgue1904, pp. 44-45]. @fig:pean-lebesgue vẽ hai giai đoạn đầu.
:::

::: figure fig:pean-lebesgue {fig=g27-pean-lebesgue width=0.9}
Đường cong Lebesgue với $n = 2$ và $n = 4$. Trên mỗi đoạn của $C_n$, đường cong lấp đầy một hình vuông nhị phân, và các hình vuông được đánh số theo thứ tự của các đoạn trên $I$. Các đoạn thẳng trên các khe hở của $C_n$ là một phần của $L$. Chúng được vẽ thành các mũi tên hơi lệch sang bên cạnh các đường của lưới mà chúng đi dọc theo. Mỗi mũi tên nối góc trên bên phải của một hình vuông với góc dưới bên trái của hình vuông kế tiếp, dọc theo một đường của lưới.
:::

::: check chk:pean-hahn-mazurkiewicz
1. Chứng minh điều ngược lại dùng tính liên thông địa phương của $X$ ở đâu?
2. Vì sao ta cho phép độ nới $b - a$ khi chọn $p_{ab}$?
3. Cho $G$ là bao đóng trong $\mathbb{R}^2$ của đồ thị của $x \sin(1/x)$ với $0 < x \le 1$. $G$ có phải là một ảnh liên tục của $I$ không?
:::
