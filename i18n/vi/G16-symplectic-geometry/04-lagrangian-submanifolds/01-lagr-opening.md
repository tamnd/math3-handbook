---
title: "Mọi thứ đều là đa tạp con Lagrange"
source: content/G16-symplectic-geometry/04-lagrangian-submanifolds/01-lagr-opening.md
source_hash: "f56886b5"
translator: agent
reviewed_by: ""
---

@fig:lagr-four cho thấy bốn đối tượng từ bốn phần của toán học. Ta tính dạng symplectic trên các không gian tiếp xúc của chúng. Lần nào nó cũng bằng không, và mỗi lần vì một lý do khác.

**Một đường cong trong mặt phẳng.** Không gian tiếp xúc của một đường cong là một đường thẳng. Hai vectơ trên một đường thẳng là các bội của một vectơ $v$, và $\omega_0(v, v) = 0$. Vậy dạng bằng không trên mỗi đường cong, không vì lý do nào khác ngoài số chiều.

**Mặt xuyến của hai con lắc.** Cho $H_j = \frac12p_j^2 - \cos q_j$ là năng lượng của con lắc $j$, và cho $L$ là tập hợp nơi $H_1 = c_1$ và $H_2 = c_2$ với $-1 < c_j < 1$. Ở đây $q_j$ là một góc, nên ta tính nó modulo $2\pi$. Khi đó mỗi điều kiện trong hai điều kiện cho một đường cong đóng, và $L$ là một mặt xuyến. Một vectơ tiếp xúc của $L$ là một cặp $u = (u_1, u_2)$ trong đó $u_j$ tiếp xúc với đường cong $j$. Với hai vectơ như vậy
$$ \omega_0(u, w) = \omega_0(u_1, w_1) + \omega_0(u_2, w_2) = 0 , $$
vì $u_j$ và $w_j$ nằm trên cùng một đường thẳng. Ở đây mỗi số hạng đều bằng không.

**Đồ thị của một gradient.** Cho $S$ là một hàm trên $\mathbb{R}^n$, và lấy động lượng $p = \nabla S(q)$ tại mỗi vị trí $q$. Các vectơ tiếp xúc của đồ thị là $(u, Au)$, trong đó $A$ là ma trận các đạo hàm bậc hai của $S$ tại $q$. Vậy
$$ \omega_0\bigl( (u, Au), (w, Aw) \bigr) = u \cdot Aw - Au \cdot w = 0 , $$ {#eq:lagr-opening-graph}
vì $A$ đối xứng. Với $n \ge 2$ các số hạng có chỉ số $i$ không nhất thiết bằng không. Chỉ tổng của chúng bằng không.

**Đồ thị của một ánh xạ giữ nguyên diện tích.** Cho $\varphi \colon \mathbb{R}^2 \to \mathbb{R}^2$ là một ánh xạ với $\varphi^*\omega_0 = \omega_0$. Đồ thị của nó là mặt gồm các điểm $(x, \varphi(x))$ trong $\mathbb{R}^2 \times \mathbb{R}^2$. Trên tích này ta lấy dạng $\omega_0$ trên nhân tử thứ nhất trừ đi $\omega_0$ trên nhân tử thứ hai. Với hai vectơ tiếp xúc $(v, d\varphi v)$ và $(w, d\varphi w)$ của đồ thị, giá trị là
$$ \omega_0(v, w) - \omega_0(d\varphi v, d\varphi w) = 0 . $$
Diện tích thứ nhất triệt tiêu diện tích thứ hai, và đó chính là ý nghĩa của "giữ nguyên diện tích".

Trong cả bốn trường hợp, đối tượng có một nửa số chiều của không gian, và dạng bằng không trên nó. Một đối tượng như vậy là một đa tạp con Lagrange. Weinstein rút ra từ đây một khẩu hiệu: mọi thứ đều là đa tạp con Lagrange [@cannasdasilva2001, Part II]. Khẩu hiệu này là một chương trình, không phải là một định lý. Nếu một bài toán nói về một hàm, một dạng đóng hoặc một ánh xạ, ta tìm đa tạp con Lagrange ở phía sau nó, và ta hỏi hình học của các đa tạp con nói gì.

Không phải mặt nào trong $\mathbb{R}^4$ cũng là Lagrange. Trên mặt phẳng của $(q_1, p_1)$, dạng là $dq_1 \wedge dp_1$, tức là một diện tích. Đồ thị của $p = (q_2, 0)$ cũng không là Lagrange. Các vectơ tiếp xúc của nó là $(u, Au)$ với một ma trận $A$ không đối xứng, và trường $(q_2, 0)$ không phải là một gradient.

Ta được lợi gì? Hãy lấy trường hợp cuối cùng. Một điểm bất động của $\varphi$ là một điểm mà tại đó đồ thị gặp đường chéo của $\mathbb{R}^2 \times \mathbb{R}^2$. Đường chéo là đồ thị của ánh xạ đồng nhất, nên nó cũng là Lagrange. Câu hỏi một ánh xạ phải có bao nhiêu điểm bất động trở thành một câu hỏi về hai đa tạp con Lagrange: chúng phải gặp nhau bao nhiêu lần? Nếu ta hiểu không gian ở gần một trong hai, ta có thể trả lời câu hỏi cho mỗi ánh xạ ở gần ánh xạ đồng nhất. Đây là con đường của @sec:lagr-near-identity.

::: check chk:lagr-opening
1. Mặt $q_2 = q_1$, $p_2 = -p_1$ trong $\mathbb{R}^4$ có phải là một mặt mà $\omega_0$ bằng không trên đó không? Còn $q_2 = q_1$, $p_2 = p_1$ thì sao?
2. Đồ thị của $p = (aq_1 + bq_2, cq_1 + dq_2)$ là một mặt phẳng trong $\mathbb{R}^4$. Với những $a, b, c, d$ nào thì $\omega_0$ bằng không trên nó, và hàm $S$ nào thuộc về nó?
3. Trong trường hợp hai con lắc, cho $c_1 = 1$. Vì sao khi đó không phải tại mọi điểm của nó tập $L$ đều là một mặt?
:::
