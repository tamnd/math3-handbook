---
title: "Quan hệ bên trong mô hình"
source: content/F9-forcing/05-forcing-theorem/04-fnam-star.md
source_hash: "6a3c27b8"
translator: agent
reviewed_by: ""
---

Lấy poset $\{\mathbb{1}, a, b\}$ và tên $\tau = \{(\emptyset, a), (\emptyset, b)\}$. Điều kiện $\mathbb{1}$ cưỡng bức $\emptyset \in \tau$, vì mỗi bộ lọc generic chứa $a$ hoặc $b$. Nhưng trong $\tau$ không có mục $(\emptyset, \mathbb{1})$. Làm sao một người trong $M$ thấy được rằng $\mathbb{1}$ cưỡng bức phát biểu này, mà không dùng từ “bộ lọc”?

Người ấy xem các điều kiện mạnh hơn. Dưới $\mathbb{1}$ luôn có một điều kiện mạnh hơn làm cho một mục được tính. Các điều kiện $a$ và $b$ tạo thành một tập trù mật. Vậy ta thay “với mỗi bộ lọc generic” bằng “với một tập trù mật các điều kiện”.

## Định nghĩa

::: definition def:fnam-star (Quan hệ ⊩*)
Cho $\mathbb{P}$ là một poset forcing. Với $p \in \mathbb{P}$, với các $\mathbb{P}$-tên $\sigma, \tau, \pi, \bar{\tau}$ và với các công thức được xây dựng từ $=$, $\in$, $\neg$, $\wedge$ và $\forall$, quan hệ $p \Vdash^* \varphi(\bar{\tau})$ được định nghĩa bởi các điều khoản sau.

1. Ta có $p \Vdash^* \sigma = \tau$ khi và chỉ khi với mọi $\pi \in \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$ và mọi $q \le p$, ta có: $q \Vdash^* \pi \in \sigma$ khi và chỉ khi $q \Vdash^* \pi \in \tau$.
2. Ta có $p \Vdash^* \pi \in \tau$ khi và chỉ khi tập các $q \le p$ có tính chất sau là trù mật dưới $p$: có một mục $(\sigma, r) \in \tau$ với $q \le r$ và $q \Vdash^* \pi = \sigma$.
3. Ta có $p \Vdash^* \neg \varphi(\bar{\tau})$ khi và chỉ khi không có $q \le p$ nào thỏa mãn $q \Vdash^* \varphi(\bar{\tau})$.
4. Ta có $p \Vdash^* \varphi(\bar{\tau}) \wedge \psi(\bar{\tau})$ khi và chỉ khi $p \Vdash^* \varphi(\bar{\tau})$ và $p \Vdash^* \psi(\bar{\tau})$.
5. Ta có $p \Vdash^* \forall x\, \varphi(x, \bar{\tau})$ khi và chỉ khi $p \Vdash^* \varphi(\tau, \bar{\tau})$ với mỗi $\mathbb{P}$-tên $\tau$.

Khi $\mathbb{P} \in M$, ta đọc định nghĩa này trong $M$. Lúc đó các tên là các tên thuộc $M^{\mathbb{P}}$.
:::

Ta đọc $\varphi \vee \psi$ là $\neg(\neg \varphi \wedge \neg \psi)$, đọc $\varphi \to \psi$ là $\neg(\varphi \wedge \neg \psi)$ và đọc $\exists x\, \varphi$ là $\neg \forall x\, \neg \varphi$. Định nghĩa không dùng mô hình nào và không dùng bộ lọc nào. Định nghĩa này có nghĩa cho mọi poset trong $\mathbf{V}$.

*Đây có phải là một định nghĩa không?* Hai điều khoản đầu gọi lẫn nhau, nên ta phải kiểm tra rằng quá trình này kết thúc. Thay điều khoản 2 vào điều khoản 1. Để xác định $\sigma = \tau$, ta đặt các câu hỏi về $\pi \in \sigma$ và $\pi \in \tau$ với $\pi \in \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$. Mỗi câu hỏi này lại đặt các câu hỏi $\pi = \rho$, trong đó $\rho$ thuộc $\operatorname{dom}(\sigma)$ hoặc $\operatorname{dom}(\tau)$. Vậy câu hỏi cho $(\sigma, \tau)$ chỉ gọi các cặp $(\pi, \rho)$ gồm các tên thuộc $\operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$. Tầng lớn hơn trong hai tầng trở nên nhỏ hơn:
$$ \max(\operatorname{level}(\pi), \operatorname{level}(\rho)) < \max(\operatorname{level}(\sigma), \operatorname{level}(\tau)) . $$ {#eq:fnam-levels}
Do đó quan hệ “được gọi bởi” giữa các cặp tên là bị chặn dưới tốt, và các cặp mà một cặp gọi tạo thành một tập. Theo phần 1 của @thm:absm-recursion, có đúng một hàm lớp biến $(\sigma, \tau)$ thành tập $\{p : p \Vdash^* \sigma = \tau\}$. Sau đó điều khoản 2 định nghĩa $\Vdash^*$ cho $\in$, và các điều khoản từ 3 đến 5 đi theo cách xây dựng công thức. @fig:fnam-star cho thấy phép đệ quy này.

::: figure fig:fnam-star {fig=f9-fnam-star width=0.85}
Phép đệ quy cho đẳng thức. Câu hỏi cho cặp $(\sigma, \tau)$ hỏi về quan hệ thuộc của các tên $\pi$ từ hai miền xác định, và mỗi câu hỏi này hỏi về đẳng thức của hai tên từ các miền xác định. Các tầng giảm dần, nên phép đệ quy kết thúc ở tên rỗng.
:::

Phép đệ quy cho $=$ và $\in$ là một định nghĩa duy nhất. Các điều khoản từ 3 đến 5 là một phép đệ quy trên các công thức ở bên ngoài lý thuyết: với mỗi công thức $\varphi$, ta nhận được một công thức khác, “$p \Vdash^* \varphi(\bar{\tau})$”, với các biến tự do $p$, $\bar{\tau}$ và poset. Trong điều khoản 5, lượng từ của công thức mới chạy trên mọi tên. Mục 5.5 nói vì sao không thể có một công thức duy nhất cho mọi $\varphi$.

::: example ex:fnam-star-computation (Một phép tính với ba điều kiện)
Cho $\mathbb{P} = \{\mathbb{1}, a, b\}$, $\tau = \{(\emptyset, a)\}$ và $\check{1} = \{(\emptyset, \mathbb{1})\}$. Những điều kiện nào thỏa mãn $p \Vdash^* \tau = \check{1}$?

*Tầng 0.* Với $\sigma = \tau = \emptyset$, điều khoản 1 không hỏi gì. Vậy mọi điều kiện thỏa mãn $p \Vdash^* \emptyset = \emptyset$.

*Quan hệ thuộc.* Điều kiện $q$ thỏa mãn $q \Vdash^* \emptyset \in \tau$ khi và chỉ khi $\{q' \le q : q' \le a\}$ trù mật dưới $q$. Điều này đúng với $q = a$. Nó sai với $q = b$, và sai với $q = \mathbb{1}$, vì $b$ không có mở rộng nào nằm dưới $a$. Mọi điều kiện thỏa mãn $q \Vdash^* \emptyset \in \check{1}$.

*Đẳng thức.* Tên $\pi$ duy nhất là $\emptyset$. Với $p = a$, hai phát biểu về quan hệ thuộc cho cùng kết quả với mọi $q \le a$. Với $p = b$ và $p = \mathbb{1}$, chúng cho kết quả khác nhau tại $q = b$. Vậy chỉ có $a$ thỏa mãn $p \Vdash^* \tau = \check{1}$, đúng như bảng trong Mục 5.1 cho biết.
:::

## Các quy tắc

::: lemma lem:fnam-star-rules (Các quy tắc cho ⊩*)
Cho $\varphi$ là một công thức và cho $\bar{\tau}$ là các $\mathbb{P}$-tên. Ta viết $\varphi$ thay cho $\varphi(\bar{\tau})$.

1. Nếu $p \Vdash^* \varphi$ và $q \le p$, thì $q \Vdash^* \varphi$.
2. Nếu tập $\{q \le p : q \Vdash^* \varphi\}$ trù mật dưới $p$, thì $p \Vdash^* \varphi$.
3. Hoặc $p \Vdash^* \varphi$, hoặc một $q \le p$ nào đó thỏa mãn $q \Vdash^* \neg \varphi$.
4. Không có $p$ nào thỏa mãn cả $p \Vdash^* \varphi$ lẫn $p \Vdash^* \neg \varphi$.
:::

Vậy một điều kiện thỏa mãn $p \Vdash^* \varphi$ trừ khi một điều kiện mạnh hơn nói điều ngược lại.

::: proof
Ta chứng minh phần 1 và phần 2 bằng quy nạp theo công thức, và trước hết cho $\in$.

*Quan hệ thuộc.* Với $q \le p$, đặt $E_q$ là tập trong điều khoản 2 ứng với điều kiện $q$. Khi đó $E_q = \{s \in E_p : s \le q\}$. Nếu $E_p$ trù mật dưới $p$, thì $E_q$ trù mật dưới $q$. Đây là phần 1. Với phần 2, cho $s \le p$. Có một $q \le s$ với $q \Vdash^* \pi \in \tau$, và vì vậy có một $t \le q$ thuộc $E_q \subseteq E_p$. Do đó $E_p$ trù mật dưới $p$.

*Đẳng thức.* Phần 1 là rõ ràng, vì điều khoản 1 nói về mọi $q \le p$. Với phần 2, giả sử $D = \{s \le p : s \Vdash^* \sigma = \tau\}$ trù mật dưới $p$. Cho $\pi \in \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$ và $q \le p$ với $q \Vdash^* \pi \in \sigma$. Ta phải chỉ ra rằng $q \Vdash^* \pi \in \tau$. Với mỗi $s \le q$ có một $t \le s$ với $t \in D$. Theo phần 1 cho $\in$, ta có $t \Vdash^* \pi \in \sigma$, và từ $t \in D$ suy ra $t \Vdash^* \pi \in \tau$. Vậy tập các $t$ này trù mật dưới $q$, và theo phần 2 cho $\in$, ta có $q \Vdash^* \pi \in \tau$. Chiều kia cũng như vậy.

*Phủ định.* Phần 1 là rõ ràng từ điều khoản 3. Với phần 2, giả sử $D = \{q \le p : q \Vdash^* \neg \varphi\}$ trù mật dưới $p$. Giả sử một $q \le p$ nào đó thỏa mãn $q \Vdash^* \varphi$. Lấy $r \le q$ thuộc $D$. Khi đó $r \Vdash^* \varphi$ theo phần 1 cho $\varphi$, mâu thuẫn với $r \Vdash^* \neg \varphi$.

*Hội và $\forall$.* Cả hai phần chuyển từ các thành phần của công thức sang công thức. Nếu $\{q \le p : q \Vdash^* \forall x\, \varphi(x)\}$ trù mật dưới $p$, thì với mỗi tên $\tau$, tập lớn hơn $\{q \le p : q \Vdash^* \varphi(\tau)\}$ cũng trù mật dưới $p$. Vậy $p \Vdash^* \varphi(\tau)$ với mỗi $\tau$.

*Phần 3 và 4.* Giả sử $p \Vdash^* \varphi$ là sai. Theo phần 2, có một $q \le p$ sao cho không có $r \le q$ nào thỏa mãn $r \Vdash^* \varphi$. Điều này nói rằng $q \Vdash^* \neg \varphi$. Phần 4 là điều khoản 3 với $q = p$.
:::

::: lemma lem:fnam-star-derived (Các ký hiệu logic khác)
Với cùng các chữ như trên, các khẳng định sau đúng:

1. ta có $p \Vdash^* \varphi \vee \psi$ khi và chỉ khi $\{q \le p : q \Vdash^* \varphi \text{ hoặc } q \Vdash^* \psi\}$ trù mật dưới $p$;
2. ta có $p \Vdash^* \varphi \to \psi$ khi và chỉ khi mỗi $q \le p$ với $q \Vdash^* \varphi$ thỏa mãn $q \Vdash^* \psi$;
3. ta có $p \Vdash^* \exists x\, \varphi(x)$ khi và chỉ khi $\{q \le p : q \Vdash^* \varphi(\tau) \text{ với ít nhất một tên } \tau\}$ trù mật dưới $p$.
:::

::: proof
*Phần 1.* Vế trái nói rằng không có $q \le p$ nào thỏa mãn cả $q \Vdash^* \neg \varphi$ lẫn $q \Vdash^* \neg \psi$. Giả sử như vậy, và cho $q \le p$. Một trong hai quan hệ không đúng tại $q$, chẳng hạn quan hệ thứ nhất. Khi đó một $r \le q$ nào đó thỏa mãn $r \Vdash^* \varphi$. Vậy tập này trù mật dưới $p$. Với chiều ngược lại, giả sử tập này trù mật dưới $p$, và giả sử $q \le p$ thỏa mãn cả hai quan hệ. Một $r \le q$ nào đó thuộc tập này, mâu thuẫn với phần 4 của @lem:fnam-star-rules.

*Phần 2.* Vế trái nói rằng không có $q \le p$ nào thỏa mãn $q \Vdash^* \varphi$ và $q \Vdash^* \neg \psi$. Giả sử như vậy, và cho $q \le p$ với $q \Vdash^* \varphi$. Không có $r \le q$ nào thỏa mãn $r \Vdash^* \neg \psi$, nên $q \Vdash^* \psi$ theo phần 3 của @lem:fnam-star-rules. Chiều ngược lại suy ra từ phần 4.

*Phần 3.* Chứng minh giống như chứng minh của phần 1, với một phát biểu $\varphi(\tau)$ cho mỗi tên $\tau$ thay cho hai phát biểu.
:::

::: remark rem:fnam-kripke (Cùng một từ trong logic trực giác)
Các mô hình của Kripke cho logic trực giác [@kripke1965] cũng dùng từ “cưỡng bức”. Trong các mô hình đó, $p$ là một giai đoạn của hiểu biết, và $q \le p$ là một giai đoạn sau đó. Điều khoản cho phủ định vẫn như cũ: $p$ cưỡng bức $\neg \varphi$ nếu không có giai đoạn nào sau đó cưỡng bức $\varphi$. Nhưng trong các mô hình đó, một giai đoạn cưỡng bức $\varphi \vee \psi$ chỉ khi nó cưỡng bức một trong hai công thức, và cưỡng bức $\exists x\, \varphi$ chỉ khi nó có một nhân chứng. Vì vậy $\varphi \vee \neg \varphi$ có thể không đúng. Ở chương này, “trù mật dưới $p$” là đủ, và nhờ đó logic là logic cổ điển: theo phần 3 của @lem:fnam-star-rules, mỗi điều kiện thỏa mãn $p \Vdash^* \varphi \vee \neg \varphi$.
:::

::: check chk:fnam-star
1. Cho $\mathbb{P} = \{\mathbb{1}, a, b\}$. Dùng các điều khoản để tìm mọi $p$ với $p \Vdash^* \{(\emptyset, a)\} = \{(\emptyset, b)\}$ và mọi $p$ với $p \Vdash^* \neg\, (\{(\emptyset, a)\} = \{(\emptyset, b)\})$.
2. Chỉ ra rằng $p \Vdash^* \sigma = \sigma$ với mọi tên. Từ đó suy ra: nếu $(\sigma, r) \in \tau$ và $p \le r$, thì $p \Vdash^* \sigma \in \tau$.
3. Chỉ ra rằng $p \Vdash^* \neg \neg \varphi$ khi và chỉ khi $p \Vdash^* \varphi$.
:::
