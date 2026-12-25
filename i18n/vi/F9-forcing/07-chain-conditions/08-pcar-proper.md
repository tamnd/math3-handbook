---
title: "Forcing thích đáng"
source: content/F9-forcing/07-chain-conditions/08-pcar-proper.md
source_hash: "2a3d238b"
translator: agent
reviewed_by: ""
---

Các poset có ccc bảo toàn $\omega_1$, và các poset $\sigma$-đóng cũng vậy. Hai chứng minh trông khác nhau: một chứng minh đếm các phản xích, chứng minh kia lấy các cận dưới. Shelah tìm ra một tính chất bao gồm cả hai, và tính chất này giải thích vì sao $\omega_1$ vẫn là bản số. Cách làm là nhìn poset qua một mô hình con sơ cấp đếm được.

Trong mục này ta làm việc trong ZFC, và ta đọc các định nghĩa bên trong $M$ khi ta lấy một bộ lọc generic đối với $M$. Nhắc lại từ @sec:absm-axioms rằng $H(\theta)$ là tập mọi tập có lực lượng di truyền nhỏ hơn $\theta$. Với $X \preccurlyeq H(\theta)$ đếm được, ta dùng @prop:absm-submodels: ta có $\omega \subseteq X$, một phần tử đếm được của $X$ là một tập con của $X$, và $\delta_X = X \cap \omega_1$ là một số thứ tự giới hạn đếm được. Mỗi tập có thể định nghĩa được trong $H(\theta)$ từ các phần tử của $X$ đều thuộc $X$.

## Các điều kiện chủ

Cho $\mathbb{P} \in X$. Một bộ lọc generic $G$ đối với $M$ gặp mỗi tập trù mật $D \in X$. Nhưng $G$ có gặp $D$ *bên trong* $X$ không? Nếu có, thì các câu hỏi thuộc $X$ có câu trả lời thuộc $X$.

::: definition def:pcar-proper (Forcing thích đáng)
Cho $\mathbb{P}$ là một poset forcing, cho $\theta$ là một bản số chính quy không đếm được với $\mathcal{P}(\mathbb{P}) \in H(\theta)$, và cho $X \preccurlyeq H(\theta)$ đếm được với $\mathbb{P} \in X$.

1. Một điều kiện $q \in \mathbb{P}$ là một *điều kiện chủ* (master condition) của $X$ nếu với mỗi tập trù mật $D \in X$ của $\mathbb{P}$ và mỗi $r \le q$, có một $d \in D \cap X$ tương thích với $r$. Ta nói rằng $D \cap X$ *tiền trù mật dưới* $q$.
2. Poset $\mathbb{P}$ là *thích đáng* nếu với mọi $\theta$ và $X$ như vậy, mỗi $p \in \mathbb{P} \cap X$ có một mở rộng $q \le p$ là một điều kiện chủ của $X$. Cưỡng bức với một poset như vậy được gọi là **forcing thích đáng**.
:::

Điều kiện $q$ không nhất thiết phải thuộc $X$. Cho $q$ là một điều kiện chủ của $X$, cho $D \in X$ trù mật, và cho $G$ là một bộ lọc generic với $q \in G$. Tập các điều kiện nằm dưới một phần tử nào đó của $D \cap X$ là trù mật dưới $q$. Vậy $G$ gặp tập này, và vì $G$ đóng lên trên, $G$ gặp $D \cap X$. @fig:pcar-master cho thấy điều này.

::: figure fig:pcar-master {fig=f9-pcar-master width=0.9}
Một mô hình con đếm được $X$ và một poset $\mathbb{P} \in X$. Các dải là các tập trù mật $D_0, D_1, D_2 \in X$, và các chấm trong mỗi dải là các phần tử của $D_n \cap X$. Điều kiện chủ $q$ nằm dưới $p \in X$ và nằm ngoài $X$. Mỗi mở rộng $r$ của $q$ tương thích với một chấm trong mỗi dải.
:::

::: lemma lem:pcar-theta (Việc chọn θ)
Cho $\theta_0$ là bản số chính quy không đếm được nhỏ nhất với $\mathcal{P}(\mathbb{P}) \in H(\theta_0)$. Nếu yêu cầu trong phần 2 của @def:pcar-proper đúng với $\theta_0$ và mọi $X \preccurlyeq H(\theta_0)$, thì $\mathbb{P}$ là thích đáng.
:::

::: proof
Cho $\theta > \theta_0$, và cho $X \preccurlyeq H(\theta)$ đếm được với $\mathbb{P} \in X$. Bản số $\theta_0$ có thể định nghĩa được trong $H(\theta)$ từ $\mathbb{P}$, vì $H(\theta)$ chứa mọi hàm giữa các số thứ tự nhỏ hơn $\theta$. Vậy $H(\theta_0)$ là một tập con của $H(\theta)$ được định nghĩa trong đó với tham số $\mathbb{P}$. Đặt $X_0 = X \cap H(\theta_0)$. Ta chỉ ra rằng $X_0 \preccurlyeq H(\theta_0)$ bằng @thm:lsk-tarski-vaught. Nếu $\exists x\, \varphi(x, \bar{a})$ đúng trong $H(\theta_0)$ với $\bar{a}$ lấy trong $X_0$, thì $H(\theta)$ thỏa mãn “có một $x \in H(\theta_0)$ sao cho $\varphi(x, \bar{a})$ đúng trong $H(\theta_0)$”. Vì $X \preccurlyeq H(\theta)$, có một $x$ như vậy thuộc $X$, và do đó thuộc $X_0$.

Mỗi tập con của $\mathbb{P}$ thuộc $H(\theta_0)$. Vậy $X$ và $X_0$ chứa cùng các tập trù mật và cùng các điều kiện của $\mathbb{P}$. Do đó chúng có cùng các điều kiện chủ.
:::

Định nghĩa nói về mọi $\theta$. Vậy một chứng minh dùng một poset thích đáng có thể lấy một $\theta$ sao cho $H(\theta)$ chứa mọi tập mà chứng minh cần. Bổ đề giúp ta ở chiều ngược lại: để chứng minh rằng một poset là thích đáng, chỉ cần xem xét $\theta_0$.

## Định lý

::: theorem thm:pcar-proper (Các poset thích đáng)
1. Mỗi poset có ccc là thích đáng, và mỗi poset $\sigma$-đóng là thích đáng.
2. Cho $\mathbb{P} \in M$ là thích đáng trong $M$, cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$, cho $A \in M$, và cho $f \in M[G]$ là một hàm từ $\omega$ vào $A$. Khi đó có một tập $Y \in M$, đếm được trong $M$, chứa mọi giá trị của $f$. Nói riêng, $\omega_1^{M[G]} = \omega_1^M$.
3. Cho $\mathbb{P} \in M$ là thích đáng trong $M$, cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$, và cho $S \in M$ là một tập con dừng của $\omega_1$ trong $M$. Khi đó $S$ vẫn là một tập con dừng của $\omega_1$ trong $M[G]$.
:::

::: proof
Trong phần 2 và phần 3, một điều kiện chủ của một $X$ đếm được cưỡng bức rằng $G$ gặp các tập trù mật cần thiết bên trong $X$.

*Phần 1, ccc.* Cho $X \preccurlyeq H(\theta)$ như trong định nghĩa, và cho $D \in X$ trù mật. Theo @lem:fpos-maximal-antichain, có một phản xích tối đại $A \subseteq D$ của $\mathbb{P}$. Tập $A$ thuộc $H(\theta)$, và “$A \subseteq D$ là một phản xích tối đại của $\mathbb{P}$” có cùng ý nghĩa trong $H(\theta)$. Vì $X \preccurlyeq H(\theta)$, có một $A$ như vậy thuộc $X$. Phản xích này đếm được, nên $A \subseteq X$. Mỗi điều kiện tương thích với một phần tử của $A \subseteq D \cap X$. Vậy *mỗi* điều kiện là một điều kiện chủ của $X$.

*Phần 1, các poset đóng.* Cho $\mathbb{P}$ là $\sigma$-đóng, và cho $p \in \mathbb{P} \cap X$. Tập $X$ đếm được. Cho $D_0, D_1, \dots$ là một danh sách mọi tập trù mật của $\mathbb{P}$ thuộc $X$. Đặt $p_0 = p$. Nếu $p_n \in X$ đã cho, thì có một $d \in D_n$ với $d \le p_n$. Vì $X \preccurlyeq H(\theta)$, có một $d$ như vậy thuộc $X$, và ta gọi nó là $p_{n + 1}$. Cho $q$ là một cận dưới của dãy $(p_n)$. Khi đó $q \le p$. Nếu $r \le q$, thì $r \le p_{n + 1} \in D_n \cap X$ với mỗi $n$. Vậy $q$ là một điều kiện chủ.

*Phần 2.* Cho $\dot{f}$ là một tên của $f$, và cho $p_0 \in G$ cưỡng bức rằng $\dot{f}$ là một hàm từ $\check{\omega}$ vào $\check{A}$. Ta chỉ ra rằng tập các điều kiện $q$ có tính chất sau là trù mật dưới $p_0$: có một tập $Y \in M$, đếm được trong $M$, với $q \Vdash \dot{f}(\check{n}) \in \check{Y}$ với mọi $n$. Khi đó $G$ chứa một $q$ như vậy, và ta đã xong.

Cho $p \le p_0$. Ta làm việc trong $M$. Đặt
$$ E = \{(r, n, a) : r \le p, \ n \in \omega, \ a \in A, \ r \Vdash \dot{f}(\check{n}) = \check{a}\} . $$
Theo @thm:fnam-definability, đây là một tập thuộc $M$. Lấy $\theta$ đủ lớn để $\mathcal{P}(\mathbb{P})$ và $E$ thuộc $H(\theta)$, và lấy một $X \preccurlyeq H(\theta)$ đếm được với $\mathbb{P}, p, E \in X$ (@thm:lsk-downward). Cho $q \le p$ là một điều kiện chủ của $X$, và đặt $Y = X \cap A$.

Cho $G'$ là một bộ lọc generic đối với $M$ với $q \in G'$, và cho $n \in \omega$. Tập
$$ D_n = \{r \in \mathbb{P} : r \perp p, \text{ hoặc } (r, n, a) \in E \text{ với một } a\} $$
là trù mật theo @lem:fnam-decide. Tập này được định nghĩa từ $\mathbb{P}$, $p$, $E$ và $n$, nên nó thuộc $X$. Vì $q$ là một điều kiện chủ, có một $r \in G' \cap D_n \cap X$. Ta cũng có $p \in G'$, nên $r$ tương thích với $p$, và $(r, n, a) \in E$ với một $a$ nào đó. Phần tử $a$ này là duy nhất, nên nó được định nghĩa trong $H(\theta)$ từ $E$, $r$ và $n$, và nó thuộc $X$. Vậy $\dot{f}_{G'}(n) = a \in Y$. Như vậy ta đã chứng minh khẳng định trên.

Với câu cuối cùng, lấy $A = \omega_1^M$. Các giá trị của $f$ thuộc một tập đếm được trong $M$. Vậy $f$ không là ánh xạ lên $\omega_1^M$, và $\omega_1^M$ không đếm được trong $M[G]$.

*Phần 3.* Cho $\dot{C}$ là một tên, và cho $p_0 \in G$ cưỡng bức rằng $\dot{C}$ là một tập club trong $\check{\omega}_1$. Ta chỉ ra rằng tập các điều kiện cưỡng bức $\dot{C} \cap \check{S} \ne \emptyset$ là trù mật dưới $p_0$. Cho $p \le p_0$. Trong $M$, đặt
$$ E = \{(r, \beta, \gamma) : r \le p, \ \beta < \gamma < \omega_1, \ r \Vdash \check{\gamma} \in \dot{C}\} . $$
Lấy $\theta$ lớn. Theo phần 3 của @prop:absm-submodels, tập các $\delta_X$ với $X \preccurlyeq H(\theta)$ đếm được và $\mathbb{P}, p, E \in X$ nhận một tập club làm tập con. Tập $S$ là dừng trong $M$, nên có một $X$ như vậy với $\delta = \delta_X \in S$. Cho $q \le p$ là một điều kiện chủ của $X$. Ta khẳng định rằng $q \Vdash \check{\delta} \in \dot{C}$.

Cho $G'$ là một bộ lọc generic với $q \in G'$, và cho $\beta < \delta$, tức là $\beta \in X$. Tập các $r$ với $r \perp p$ hoặc $(r, \beta, \gamma) \in E$ với một $\gamma$ nào đó là trù mật, vì $p$ cưỡng bức rằng $\dot{C}$ không bị chặn. Tập này thuộc $X$. Vậy như trước, có $r \in G' \cap X$ và $\gamma$ với $(r, \beta, \gamma) \in E$. Vì $X \preccurlyeq H(\theta)$ và $r, \beta, E \in X$, ta có thể lấy $\gamma \in X$. Khi đó $\beta < \gamma < \delta$, và $\gamma \in \dot{C}_{G'}$. Vậy $\dot{C}_{G'} \cap \delta$ không bị chặn trong số thứ tự giới hạn $\delta$. Vì $\dot{C}_{G'}$ đóng, ta có $\delta \in \dot{C}_{G'}$.
:::

Chứng minh của phần 3 cho thấy rõ ích lợi của $X$. Phép co Mostowski của $X$ có $\delta$ là $\omega_1$ của nó. Điều kiện chủ làm cho $X$ nhìn thấy đủ nhiều về $\dot{C}$, để $\delta$ là một giới hạn của tập này.

::: remark rem:pcar-beyond-omega-one (Vượt ra ngoài ω₁)
Một poset thích đáng có thể làm sụp $\omega_2$, như @ex:pcar-lost cho thấy với một poset $\sigma$-đóng. Vậy tính thích đáng chỉ nói về $\omega_1$. Tính chất này được dùng chủ yếu trong các phép xây dựng dài, khi ta cưỡng bức nhiều lần liên tiếp. Shelah chứng minh rằng các phép lặp như vậy với giá đếm được bảo toàn tính thích đáng [@shelah1998]. Chương 9 trở lại vấn đề này với tiên đề forcing thích đáng.
:::

## Một tập club nằm trong một tập dừng

Phần nói về các tập dừng có cái giá của nó: một poset thích đáng không thể làm cho một tập dừng của $M$ trở thành không dừng. Một số poset có ích lại làm việc này. Các poset đó không thích đáng, và chúng vẫn có thể bảo toàn $\omega_1$.

Cho $S \subseteq \omega_1$ là một tập dừng. Ta có thể thêm một tập club $C \subseteq S$ hay không? Nếu $S$ nhận một tập club thuộc $M$ làm tập con, thì không có gì phải làm. Theo đoạn văn sau @thm:club-ulam, có $\aleph_1$ tập con dừng đôi một rời nhau của $\omega_1$. Phần bù của mỗi tập trong số đó nhận một tập khác trong số đó làm tập con, nên phần bù này cũng là dừng. Do đó có những tập dừng $S$ mà không có tập club nào nằm trong $S$. Ta cưỡng bức với các mẩu nhỏ của $C$. Cho $\mathbb{C}_S$ là tập mọi tập đóng đếm được $c \subseteq S$ có phần tử lớn nhất, cùng với $\emptyset$. Ở đây, đóng nghĩa là mỗi điểm giới hạn của $c$ thuộc $c$. Thứ tự là *mở rộng cuối*: ta có $d \le c$ nếu $c$ là một phần đầu của $d$, tức là $c \subseteq d$ và mọi phần tử của $d \setminus c$ lớn hơn mọi phần tử của $c$.

::: theorem thm:pcar-club-shooting (Baumgartner, Harrington và Kleinberg)
Cho $S \in M$ là một tập con dừng của $\omega_1$ trong $M$, và cho $G$ là một bộ lọc generic trên $\mathbb{C}_S^M$ đối với $M$. Đặt $C = \bigcup G$.

1. Mỗi hàm thuộc $M[G]$ từ $\omega$ vào một tập thuộc $M$ đều thuộc $M$. Vậy $\omega_1^{M[G]} = \omega_1^M$, và không có số thực mới nào.
2. Tập $C$ là một tập club trong $\omega_1$, và $C \subseteq S$.
3. Nếu $\omega_1 \setminus S$ là dừng trong $M$, thì tập này không là dừng trong $M[G]$, và $\mathbb{C}_S$ không thích đáng trong $M$.
:::

::: proof
Trong phần 1, ta xây dựng một dãy bên trong một $X$ đếm được có $\delta_X$ thuộc $S$, và ta đóng dãy này lại bằng $\delta_X$.

Với $\beta < \omega_1$, đặt $E_\beta = \{c \in \mathbb{C}_S : \max c > \beta\}$. Tập này mở. Điều kiện $\emptyset$ không có phần tử lớn nhất, và nó không thuộc $E_\beta$. Tập $E_\beta$ trù mật, vì $S$ không bị chặn: với $c$ đã cho, lấy một $s \in S$ với $s > \beta$ và $s > \max c$. Khi đó $c \cup \{s\}$ là một điều kiện thuộc $E_\beta$, và nó là một mở rộng cuối của $c$.

*Phần 1.* Ta chỉ ra trong $M$ rằng $\mathbb{C}_S$ là $\omega_1$-phân phối, và dùng @prop:pcar-distributive. Cho $D_0, D_1, \dots$ là các tập mở trù mật, và cho $p$ là một điều kiện. Theo @prop:absm-submodels và vì $S$ là dừng, có một $X \preccurlyeq H(\theta)$ đếm được, với một $\theta$ lớn, sao cho $S, \mathbb{C}_S, p, (D_n)_{n \in \omega} \in X$ và $\delta = \delta_X \in S$. Chọn các số thứ tự $\beta_0 < \beta_1 < \dots$ có cận trên nhỏ nhất là $\delta$. Các số thứ tự này thuộc $X$.

Đặt $p_0 = p$. Với $p_n \in X$ đã cho, có một $p_{n + 1} \le p_n$ thuộc $D_n \cap E_{\beta_n}$, vì cả hai tập đều mở và trù mật. Vì $X \preccurlyeq H(\theta)$, ta có thể lấy nó trong $X$. Khi đó $\max p_{n + 1} \in X \cap \omega_1 = \delta$, nên $\beta_n < \max p_{n + 1} < \delta$. Đặt
$$ q = \bigcup_{n \in \omega} p_n \cup \{\delta\} . $$
Đây là một tập con đếm được của $S$, vì $\delta \in S$. Phần tử lớn nhất của nó là $\delta$. Tập này đóng: cho $\gamma < \delta$ là một điểm giới hạn của $q$. Có một $n$ với $\max p_n > \gamma$. Mọi phần tử của $q$ nhỏ hơn $\gamma$ đều thuộc $p_n$, vì các tập sau là các mở rộng cuối của $p_n$. Vậy $\gamma \in p_n$. Do đó $q$ là một điều kiện, và $q \le p_n$ với mỗi $n$. Vậy $q \in D_n$ với mỗi $n$, và $q \le p$.

*Phần 2.* Mỗi $c \in G$ là một tập con của $S$, nên $C \subseteq S$. Vì các $E_\beta$ trù mật, tập $C$ không bị chặn trong $\omega_1$. Hai phần tử bất kỳ của $G$ có một mở rộng cuối chung, nên một phần tử là một phần đầu của phần tử kia. Do đó $C \cap (\max c + 1) = c$ với mỗi $c \in G$ không rỗng. Cho $\gamma < \omega_1$ là một điểm giới hạn của $C$. Lấy $c \in G$ với $\max c > \gamma$. Khi đó $\gamma$ là một điểm giới hạn của $c$, nên $\gamma \in c \subseteq C$.

*Phần 3.* Trong $M[G]$, tập $\omega_1 \setminus S$ không gặp tập club $C$. Vậy tập này không là dừng. Nếu $\mathbb{C}_S$ thích đáng trong $M$, thì ta sẽ có mâu thuẫn với phần 3 của @thm:pcar-proper.
:::

@fig:pcar-club cho thấy dãy trong phần 1.

::: figure fig:pcar-club {fig=f9-pcar-club width=0.92}
Các điều kiện của $\mathbb{C}_S$ trên đường thẳng $\omega_1$. Các vạch trên đường trên cùng biểu diễn $S$. Mỗi điều kiện là một tập đóng đếm được gồm các điểm của $S$, và điều kiện tiếp theo chỉ thêm các điểm ở cuối. Hợp của dãy có cận trên nhỏ nhất là $\delta$. Ta có thể đóng hợp này lại bằng cách thêm $\delta$, vì $\delta$ thuộc $S$.
:::

Poset $\mathbb{C}_S$ không là $\sigma$-đóng nếu $\omega_1 \setminus S$ là dừng. Một dãy có các phần tử lớn nhất hội tụ đến một điểm $\delta \notin S$ không có cận dưới. Chứng minh trên chọn dãy một cách cẩn thận, để tình huống này không xảy ra. Vậy $\mathbb{C}_S$ là một ví dụ về một poset phân phối mà không đóng.

::: check chk:pcar-proper
1. Cho $\mathbb{P}$ đếm được, và cho $X$ như trong @def:pcar-proper. Vì sao $\mathbb{P} \subseteq X$? Những điều kiện nào là các điều kiện chủ?
2. Cho $p$ là một phần tử của $X$, cho $\mathbb{P}$ là một poset không có nguyên tử và $\sigma$-đóng. Điều kiện $p$ có là một điều kiện chủ của $X$ không?
3. Chứng minh của @thm:pcar-club-shooting dùng ở đâu việc $S$ là dừng, chứ không chỉ là không bị chặn?
4. Cho $S$ là tập các số thứ tự giới hạn nhỏ hơn $\omega_1$. Poset $\mathbb{C}_S$ có thích đáng không?
:::
