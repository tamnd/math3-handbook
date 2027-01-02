---
title: "Hàm đối xứng sắc độ"
source: content/D6-algebraic-combinatorics/05-quasisymmetric-functions/08-qsym-chromatic.md
source_hash: "23a00a9c"
translator: agent
reviewed_by: ""
---

Một cách tô màu đúng của một đồ thị dùng mỗi màu một số lần nào đó. Stanley ghi lại các số này trong một hàm đối xứng duy nhất [@stanley1995]. Trong mục này, ta khai triển hàm đó theo các cơ sở $p_\lambda$ và $F_\alpha$. Sau đó ta phát biểu định lý của Stanley và Stembridge về khai triển của nó theo cơ sở $e_\lambda$.

## Cách tô màu và chuỗi $X_G$

Cho $G$ là một đồ thị đơn hữu hạn với tập đỉnh $V$ và tập cạnh $E$, và đặt $n = \lvert V \rvert \ge 1$. Một cách tô màu đúng của $G$ là một ánh xạ $\kappa \colon V \to \{1, 2, 3, \dots\}$ với $\kappa(u) \ne \kappa(v)$ cho mỗi cạnh $uv$. Vì $V$ hữu hạn, $\kappa$ chỉ dùng hữu hạn màu, nên nó là một [[coloring|cách tô màu]] như trong @def:coloring.

::: definition def:qsym-chromatic (Hàm đối xứng sắc độ) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
**Hàm đối xứng sắc độ** của $G$ là

$$ X_G = \sum_\kappa \prod_{v \in V} x_{\kappa(v)} , $$ {#eq:qsym-chromatic}

với tổng lấy theo mọi cách tô màu đúng $\kappa$ của $G$.
:::

Một hoán vị của các màu biến các cách tô màu đúng thành các cách tô màu đúng. Vậy $X_G$ là đối xứng, và nó nằm trong $\Lambda^n$. Hệ số của $m_\lambda$ là số các cách tô màu đúng dùng màu $i$ đúng $\lambda_i$ lần. Tam giác có $X_G = 6 e_3$, vì ba màu của nó phải khác nhau. Đường đi $a - b - c$ có $X_G = m_{21} + 6 m_{111} = e_{21} + 3 e_3$: màu lặp lại duy nhất phải nằm ở $a$ và $c$.

Hình sao với tâm $0$ và ba lá $1, 2, 3$ cũng được gọi là vuốt. @fig:qsym-star vẽ nó cùng với một cách tô màu đúng. Chương trình của chúng tôi đếm các cách tô màu của nó. Chương trình tìm thấy các hệ số $1$, $6$ và $24$ của $m_{31}$, $m_{211}$ và $m_{1111}$, và hệ số $0$ cho $m_{22}$ và $m_4$. Theo các cơ sở $e_\lambda$ và $p_\lambda$, kết quả này là

$$ X_G = e_{211} - 2 e_{22} + 5 e_{31} + 4 e_4 = p_{1111} - 3 p_{211} + 3 p_{31} - p_4 . $$ {#eq:qsym-claw}

::: figure fig:qsym-star {fig=d6-qsym-star width=0.97}
Hình sao có ba lá. Tâm có màu $1$, và các lá có các màu $2$, $2$, $3$. Bên phải là hàm đối xứng sắc độ của nó theo cơ sở $e_\lambda$. Hệ số của $e_{22}$ là âm.
:::

## Ba khai triển

Với $S \subseteq E$, đồ thị $(V, S)$ có các thành phần liên thông $C_1, \dots, C_r$. Gọi $\lambda(S)$ là phân hoạch của $n$ có các phần $\lvert C_1 \rvert, \dots, \lvert C_r \rvert$.

Một định hướng $o$ của $G$ gán một hướng cho mỗi cạnh. Định hướng này là không chu trình nếu nó không có chu trình có hướng nào. Khi đó quan hệ $u <_o v$, định nghĩa bởi điều kiện có một đường đi có hướng từ $u$ đến $v$, cho một tập sắp thứ tự $P_o$ trên $V$. Đây là song ánh của chứng minh tiếp theo trên một ví dụ. Tô màu đường đi $a - b - c$ bằng $\kappa(a) = 2$, $\kappa(b) = 1$, $\kappa(c) = 3$, và định hướng mỗi cạnh từ màu nhỏ hơn đến màu lớn hơn. Điều này cho $b \to a$ và $b \to c$, và $P_o$ là tập sắp thứ tự $V$ của @fig:qsym-poset với $b$ ở dưới cùng. Cách tô màu tăng ngặt dọc theo $P_o$. Ngược lại, mỗi ánh xạ tăng ngặt dọc theo $P_o$ là một cách tô màu đúng với định hướng này.

::: theorem thm:qsym-chromatic (Các khai triển của hàm đối xứng sắc độ) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Cho $G$ là một đồ thị đơn hữu hạn với $n \ge 1$ đỉnh và tập cạnh $E$.

1. Trong cơ sở các tổng lũy thừa,
$$ X_G = \sum_{S \subseteq E} (-1)^{\lvert S \rvert} p_{\lambda(S)} . $$ {#eq:qsym-chromatic-p}
2. Với mỗi định hướng không chu trình $o$, chọn một cách gán nhãn ngặt $\theta_o$ của $P_o$. Khi đó
$$ X_G = \sum_{o} K_{P_o, \theta_o} = \sum_o \sum_{w \in \mathcal{L}(P_o, \theta_o)} F_{n, \operatorname{Des}(w)} , $$ {#eq:qsym-chromatic-fund}
với tổng lấy theo các định hướng không chu trình $o$ của $G$. Vậy $X_G$ có các hệ số $\ge 0$ trong cơ sở $F_\alpha$.
3. $\langle X_G, h_1^n \rangle = n!$.
:::

::: proof
Chứng minh có bốn bước:

1. lấy tổng theo mọi ánh xạ $V \to \{1, 2, \dots\}$ với các dấu, bằng bao hàm loại trừ theo các cạnh có hai đầu cùng màu;
2. cho các cách tô màu đúng tương ứng với các cặp gồm một định hướng không chu trình và một ánh xạ tăng ngặt;
3. chọn một cách gán nhãn ngặt và áp dụng bổ đề cơ bản;
4. đọc ra hệ số của $x_1 \cdots x_n$.

Bước 1. Với mỗi ánh xạ $\kappa \colon V \to \{1, 2, \dots\}$, gọi $S(\kappa)$ là tập các cạnh có hai đầu cùng màu. Khi đó $\kappa$ là đúng khi và chỉ khi $S(\kappa) = \varnothing$. Với một tập $A$, tổng $\sum_{S \subseteq A} (-1)^{\lvert S \rvert}$ bằng $1$ nếu $A = \varnothing$ và bằng $0$ trong trường hợp còn lại. Vậy

$$ X_G = \sum_\kappa x^\kappa \sum_{S \subseteq S(\kappa)} (-1)^{\lvert S \rvert} = \sum_{S \subseteq E} (-1)^{\lvert S \rvert} \sum_{\kappa \colon S \subseteq S(\kappa)} x^\kappa , $$

với $x^\kappa = \prod_v x_{\kappa(v)}$. Điều kiện $S \subseteq S(\kappa)$ nói rằng $\kappa$ là hằng trên mỗi thành phần $C_i$ của $(V, S)$. Các ánh xạ như vậy chọn một màu cho mỗi thành phần, nên tổng của chúng là $\prod_i (x_1^{\lvert C_i \rvert} + x_2^{\lvert C_i \rvert} + \cdots) = p_{\lambda(S)}$. Điều này chứng minh phần 1.

Bước 2. Cho $\kappa$ là một cách tô màu đúng, và định hướng mỗi cạnh từ đầu có màu nhỏ hơn đến đầu có màu lớn hơn. Các màu tăng ngặt dọc theo mỗi đường đi có hướng, nên định hướng $o$ này là không chu trình, và $u <_o v$ kéo theo $\kappa(u) < \kappa(v)$. Ngược lại, cho $o$ là một định hướng không chu trình, và cho $\kappa$ thỏa mãn $\kappa(u) < \kappa(v)$ mỗi khi $u <_o v$. Hai đầu của mỗi cạnh so sánh được trong $P_o$, nên $\kappa$ là đúng, và định hướng của nó là $o$. Do đó các cách tô màu đúng tương ứng một đối một với các cặp $(o, \kappa)$ thuộc loại này.

Bước 3. Một cách gán nhãn ngặt của $P_o$ tồn tại: lấy một mở rộng tuyến tính $t_1, \dots, t_n$ của $P_o$ và đặt $\theta_o(t_j) = n + 1 - j$. Với một cách gán nhãn ngặt, các $(P_o, \theta_o)$-phân hoạch chính là các ánh xạ với $\kappa(u) < \kappa(v)$ mỗi khi $u <_o v$. Vậy bước 2 cho $X_G = \sum_o K_{P_o, \theta_o}$, và @thm:qsym-fundamental-lemma khai triển mỗi số hạng. Điều này chứng minh phần 2.

Bước 4. Theo @def:hinn-hall-inner-product và tính đối xứng của dạng (@cor:hinn-isometry), $\langle X_G, h_1^n \rangle$ là hệ số của $m_{1 \cdots 1}$ trong $X_G$, tức là hệ số của $x_1 x_2 \cdots x_n$. Hệ số này đếm các cách tô màu đúng dùng mỗi màu $1, \dots, n$ một lần. Mỗi song ánh $V \to \{1, \dots, n\}$ là một cách tô màu đúng, nên số đếm là $n!$.
:::

Đường đi $a - b - c$ có bốn định hướng không chu trình. Hai đường đi có hướng là các xích với các cách gán nhãn ngặt, và mỗi xích cho $F_{3, \{1, 2\}}$. Định hướng với $b$ ở dưới cùng cho tập sắp thứ tự $V$ với một cách gán nhãn ngặt, nên cho $F_{3, \{1\}} + F_{3, \{1, 2\}}$. Định hướng với $b$ ở trên cùng có các mở rộng tuyến tính $a, c, b$ và $c, a, b$. Với $\theta(a), \theta(c), \theta(b) = 3, 2, 1$, chúng cho các từ $321$ và $231$. Vậy

$$ X_G = F_{3, \{1\}} + F_{3, \{2\}} + 4 F_{3, \{1, 2\}} , $$

và sáu số hạng khớp với phần 3. Theo @eq:qsym-shuffle-example, đây lại là $e_2 e_1 + 3 e_3$, vì $e_2 = F_{2, \{1\}}$ và $e_3 = F_{3, \{1, 2\}}$. Phần 3 cũng nói rằng tổng các số mở rộng tuyến tính của các tập sắp thứ tự $P_o$ bằng $n!$, vì mỗi $F_{n, D}$ chứa $x_1 \cdots x_n$ đúng một lần. Với vuốt, @eq:qsym-claw cho $\langle X_G, h_1^4 \rangle = 24$. Phần 1 cho khai triển theo $p$ của vuốt từ tập rỗng, ba cạnh đơn lẻ, ba cặp cạnh và cả ba cạnh.

Gói lập tập sắp thứ tự của mỗi định hướng không chu trình và gán nhãn cho nó như trong bước 3.

```go file=examples/D6/quasi/graphs.go region=orientations
p := OrientationPoset(g.N, arcs)
ext := p.LinearExtensions()[0]
theta := make([]int, g.N)
for j, t := range ext {
    theta[t] = g.N - j
}
r = r.Add(p.ByLinearExtensions(theta), 1)
```

Phép thử của gói so sánh tổng này với một phép đếm trực tiếp các cách tô màu, cho mọi đồ thị trên nhiều nhất bốn đỉnh cho trước.

## Định lý của Stanley và Stembridge

Vuốt cho thấy $X_G$ có thể có một hệ số âm trong cơ sở $e_\lambda$. Một lớp đồ thị mà điều này không thể xảy ra đến từ các tập sắp thứ tự. *Đồ thị không so sánh được* $\operatorname{inc}(P)$ của một tập sắp thứ tự hữu hạn $P$ có tập đỉnh $P$. Nó có một cạnh giữa $s \ne t$ khi $s$ và $t$ không so sánh được. Gọi $\mathbf{3} + \mathbf{1}$ là tập sắp thứ tự gồm một xích có ba phần tử (@def:mob-chain) và thêm một phần tử không so sánh được với phần tử nào trong ba phần tử đó. Một tập sắp thứ tự $P$ là không chứa $(\mathbf{3} + \mathbf{1})$ nếu không có bốn phần tử nào của $P$ tạo thành một tập sắp thứ tự con đẳng cấu với $\mathbf{3} + \mathbf{1}$.

Vuốt là $\operatorname{inc}(\mathbf{3} + \mathbf{1})$. Thật vậy, phần tử thêm vào không so sánh được với ba phần tử kia, và ba phần tử của xích so sánh được với nhau. Vậy vuốt không thỏa mãn điều kiện của định lý tiếp theo, và @eq:qsym-claw không mâu thuẫn với định lý.

::: theorem thm:qsym-stanley-stembridge (Định lý Stanley-Stembridge, chỉ phát biểu) {lean="none: Mathlib không có vành các hàm đối xứng; chỉ phát biểu, không chứng minh"}
Cho $P$ là một tập sắp thứ tự hữu hạn không chứa $(\mathbf{3} + \mathbf{1})$. Khi đó mọi hệ số của $X_{\operatorname{inc}(P)}$ trong cơ sở $e_\lambda$ đều $\ge 0$.
:::

Stanley và Stembridge phát biểu giả thuyết này trong một bài báo về immanant của các ma trận Jacobi-Trudi [@stanleystembridge1993, Conjecture 5.5]. Stanley cho nó dạng ở trên, thành một khẳng định về $X_G$ [@stanley1995, Conjecture 5.1]. Gọi $\mathbf{2} + \mathbf{2}$ là tập sắp thứ tự gồm hai xích, mỗi xích có hai phần tử, và không có quan hệ nào giữa hai xích. Guay-Paquet đưa giả thuyết về các tập sắp thứ tự vừa không chứa $(\mathbf{3} + \mathbf{1})$ vừa không chứa $(\mathbf{2} + \mathbf{2})$, tức là các thứ tự khoảng đơn vị [@guaypaquet2013]. Hikita chứng minh giả thuyết cho các tập sắp thứ tự này, và do đó cho trường hợp tổng quát [@hikita2026, Corollaries 1.7 and 1.8]. Chứng minh của ông xuất hiện trên arXiv năm 2024 và trên tạp chí Journal of the American Mathematical Society năm 2026. Chúng tôi không trình bày chứng minh.

::: check chk:qsym-chromatic
1. Tìm $X_G$ cho đồ thị có hai đỉnh và một cạnh, theo các cơ sở $p_\lambda$, $e_\lambda$ và $F_\alpha$.
2. Tam giác có bao nhiêu định hướng không chu trình? Kiểm tra @eq:qsym-chromatic-fund cho tam giác.
3. Đường đi $a - b - c$ có phải là đồ thị không so sánh được của một tập sắp thứ tự không chứa $(\mathbf{3} + \mathbf{1})$ không? Tìm một tập sắp thứ tự như vậy, hoặc chỉ ra rằng không có tập nào như vậy.
:::
