---
title: "Quan hệ cưỡng bức"
source: content/F9-forcing/05-forcing-theorem/03-fnam-forcing.md
source_hash: "0af952d2"
translator: agent
reviewed_by: ""
---

Cho $\dot{c}$ là tên của tập mới gồm các số trong Mục 5.2, đối với poset $\operatorname{Fn}(\omega, 2)$. Bạn biết rằng điều kiện $p = \{(0, 1), (3, 0)\}$ thuộc bộ lọc $G$, và không biết gì khác. Bạn biết gì về $c = \dot{c}_G$?

Bạn biết rằng $0 \in c$ và $3 \notin c$, vì hàm $g = \bigcup G$ mở rộng $p$. Bạn không biết liệu $5 \in c$ hay không. Có những bộ lọc generic chứa $p$ và $\{(5, 1)\}$, và có những bộ lọc generic khác chứa $p$ và $\{(5, 0)\}$. Nhưng bạn biết rằng $c$ là vô hạn. Với mỗi $m$, tập
$$ D_m = \{q \in \mathbb{P} : q(n) = 1 \text{ với ít nhất một } n \ge m \text{ trong miền xác định của } q\} $$
thuộc $M$ và trù mật, nên mọi bộ lọc generic đều gặp tập này.

## Định nghĩa

::: definition def:fnam-forces (Quan hệ cưỡng bức)
Cho $M$ là một mô hình bắc cầu đếm được của ZFC và cho $\mathbb{P} \in M$ là một poset forcing. Cho $\varphi(x_1, \dots, x_n)$ là một công thức của lý thuyết tập hợp, cho $\tau_1, \dots, \tau_n \in M^{\mathbb{P}}$, và cho $p \in \mathbb{P}$. Ta nói rằng $p$ *cưỡng bức* $\varphi(\tau_1, \dots, \tau_n)$, và viết
$$ p \Vdash \varphi(\tau_1, \dots, \tau_n) , $$
nếu $\varphi((\tau_1)_G, \dots, (\tau_n)_G)$ đúng trong $M[G]$ với mỗi bộ lọc generic $G$ trên $\mathbb{P}$ đối với $M$ thỏa mãn $p \in G$. Quan hệ này giữa các điều kiện và các phát biểu là **quan hệ cưỡng bức**. Ta nói rằng $p$ *quyết định* một phát biểu nếu $p$ cưỡng bức phát biểu đó hoặc cưỡng bức phủ định của nó.
:::

Ta viết $\bar{\tau}$ cho một danh sách các tên và $\bar{\tau}_G$ cho danh sách các giá trị của chúng. Công thức $\varphi(\bar{\tau})$ với các tên ở vị trí của các biến là một phát biểu của *ngôn ngữ forcing*. Nếu chưa rõ mô hình hay poset nào được dùng, ta viết $\Vdash_{M, \mathbb{P}}$.

Định nghĩa nói về mọi bộ lọc generic chứa $p$. Vì $M$ đếm được, có ít nhất một bộ lọc như vậy (@cor:fpos-generic-exists). Do đó không bao giờ có chuyện một điều kiện cưỡng bức một phát biểu chỉ vì không có bộ lọc nào.

::: example ex:fnam-cohen-forces (Một điều kiện của Fn(ω, 2) cưỡng bức điều gì)
Cho $p = \{(0, 1), (3, 0)\}$ như trên. Khi đó $p$ cưỡng bức $\check{0} \in \dot{c}$ và $\check{3} \notin \dot{c}$, và không quyết định $\check{5} \in \dot{c}$. Điều kiện này cưỡng bức “$\dot{c}$ là vô hạn”. Phát biểu cuối này không cần đến $p$, nên $\mathbb{1}$ cũng cưỡng bức nó.

*Một phát biểu mà $\mathbb{1}$ không quyết định.* Phát biểu $\check{0} \in \dot{c}$ đúng trong $M[G]$ nếu $\{(0, 1)\} \in G$, và sai nếu $\{(0, 0)\} \in G$. Vậy $\mathbb{1}$ không quyết định phát biểu này. Nhưng mỗi bộ lọc generic chứa một trong hai điều kiện đó, vì tập các điều kiện có $0$ trong miền xác định là trù mật. Vậy mỗi bộ lọc generic quyết định phát biểu này.

*Một phát biểu về các tập cũ.* Với mỗi $x \in M$, điều kiện lớn nhất cưỡng bức $\dot{c} \ne \check{x}$, vì $c \notin M$.
:::

## Các quy tắc đầu tiên

Một số quy tắc suy ra ngay từ định nghĩa và không cần đến định lý nào.

::: lemma lem:fnam-forces-rules (Các quy tắc đầu tiên)
Cho $p, q \in \mathbb{P}$, cho $\varphi, \psi$ là các công thức, và cho các chữ $\tau$, $\bar{\tau}$ ký hiệu các tên trong $M^{\mathbb{P}}$.

1. Nếu $q \le p$ và $p \Vdash \varphi(\bar{\tau})$, thì $q \Vdash \varphi(\bar{\tau})$.
2. Không có điều kiện nào cưỡng bức cả $\varphi(\bar{\tau})$ lẫn $\neg \varphi(\bar{\tau})$.
3. Ta có $p \Vdash \varphi(\bar{\tau}) \wedge \psi(\bar{\tau})$ khi và chỉ khi $p \Vdash \varphi(\bar{\tau})$ và $p \Vdash \psi(\bar{\tau})$.
4. Ta có $p \Vdash \forall x\, \varphi(x, \bar{\tau})$ khi và chỉ khi $p \Vdash \varphi(\tau, \bar{\tau})$ với mỗi $\tau \in M^{\mathbb{P}}$.
5. Nếu $p$ cưỡng bức một số phát biểu và $\psi(\bar{\tau})$ suy ra được từ các phát biểu đó bằng logic, thì $p \Vdash \psi(\bar{\tau})$.
6. Cho $\varphi(\bar{x})$ là một công thức $\Delta_0$ và cho $\bar{x}$ là các tập trong $M$. Nếu $\varphi(\bar{x})$ đúng, thì $\mathbb{1} \Vdash \varphi(\check{\bar{x}})$. Nếu công thức này sai, thì $\mathbb{1} \Vdash \neg \varphi(\check{\bar{x}})$.
:::

::: proof
*Phần 1.* Một bộ lọc chứa $q$ thì cũng chứa $p$. *Phần 2.* Có một bộ lọc generic $G$ với $p \in G$, và trong $M[G]$ chỉ một trong hai phát biểu là đúng. *Phần 3 và 5.* Một hội là đúng trong $M[G]$ khi và chỉ khi cả hai phần của nó đúng, và hệ quả logic của các phát biểu đúng là đúng. *Phần 4.* Các phần tử của $M[G]$ là các giá trị $\tau_G$ với $\tau \in M^{\mathbb{P}}$. Vậy $\forall x\, \varphi(x, \bar{\tau}_G)$ đúng trong $M[G]$ khi và chỉ khi mọi $\varphi(\tau_G, \bar{\tau}_G)$ đúng trong mô hình này. *Phần 6.* Hai mô hình $M$ và $M[G]$ là bắc cầu, và các công thức $\Delta_0$ tuyệt đối đối với cả hai (@thm:absm-delta-zero). Các tên $\check{x}$ có giá trị $x$.
:::

Trong phần 6, $\check{\bar{x}}$ là danh sách các tên chính tắc. Chẳng hạn, nếu $x \in y$ trong $M$, thì $\mathbb{1} \Vdash \check{x} \in \check{y}$.

Các quy tắc cho $\wedge$ và $\forall$ đúng như ta mong đợi. Quy tắc cho $\vee$ thì không.

::: pitfall
Nếu $p$ cưỡng bức $\varphi \vee \psi$, thì $p$ không nhất thiết cưỡng bức $\varphi$ hay $\psi$. Điều kiện $\mathbb{1}$ của $\operatorname{Fn}(\omega, 2)$ cưỡng bức “$\check{0} \in \dot{c}$ hoặc $\check{0} \notin \dot{c}$”, nhưng không cưỡng bức phần nào trong hai phần. Tương tự, “$p$ không cưỡng bức $\varphi$” yếu hơn “$p$ cưỡng bức $\neg \varphi$”.
:::

## Hai sự kiện mà phương pháp cần đến

Giả sử ta muốn chứng minh tiên đề tách trong $M[G]$. Đặt $A = \{n \in \omega : \varphi(n) \text{ đúng trong } M[G]\}$. Ta cần một tên của $A$ trong $M$. Một ứng viên tốt là
$$ \dot{A} = \{(\check{n}, p) : n \in \omega,\ p \in \mathbb{P},\ p \Vdash \varphi(\check{n})\} . $$
Hai điều sau phải đúng.

*Tính đúng.* Nếu $n \in A$, thì một mục nào đó có $\check{n}$ phải được tính. Vậy phải có một điều kiện $p \in G$ cưỡng bức $\varphi(\check{n})$. Nói bằng lời: điều gì đúng trong $M[G]$ thì được một điều kiện của $G$ cưỡng bức.

*Tính định nghĩa được.* Tập $\dot{A}$ phải là một phần tử của $M$. Vậy người trong $M$ phải định nghĩa được quan hệ $p \Vdash \varphi(\check{n})$.

@fig:fnam-truth cho thấy sự kiện thứ nhất. Từ định nghĩa, cả hai sự kiện đều chưa rõ ràng. Tính đúng trong $M[G]$ phụ thuộc vào toàn bộ $G$, tức là một lượng thông tin vô hạn, còn $p$ chỉ là một điều kiện. Định nghĩa của $\Vdash$ nói về mọi bộ lọc generic trên $M$, và các bộ lọc này không thuộc $M$.

::: figure fig:fnam-truth {fig=f9-fnam-truth width=0.72}
Sự kiện thứ nhất. Bộ lọc $G$ là đường có màu trong poset gồm các dãy hữu hạn các số 0 và 1. Phát biểu $\varphi$ được cưỡng bức bởi các điều kiện trong những phần được tô bóng. Phát biểu này đúng trong $M[G]$, và lý do là một điều kiện $p$ của $G$. Dưới $p$, phát biểu cũng đúng với mỗi bộ lọc generic khác.
:::

Mục tiếp theo định nghĩa một quan hệ thứ hai, $p \Vdash^* \varphi$. Quan hệ này chỉ nói về các điều kiện và các tên, nên có thể đọc được trong $M$. Mục 5.5 chứng minh rằng hai quan hệ là một.

::: check chk:fnam-forcing
1. Điều kiện $\{(0, 1), (1, 1)\}$ quyết định những phát biểu nào trong các phát biểu sau: $\check{1} \in \dot{c}$; “$\dot{c}$ có ít nhất hai phần tử”; $\check{2} \in \dot{c}$; $\dot{c} = \check{\omega}$?
2. Cho $\mathbb{P} = \{\mathbb{1}, a, b\}$ và $\tau = \{(\emptyset, a)\}$. Những điều kiện nào cưỡng bức $\tau = \check{0}$, và những điều kiện nào cưỡng bức $\tau = \check{1}$?
3. Dùng định nghĩa, chỉ ra rằng: nếu $p \Vdash \varphi$ và $q \Vdash \neg \varphi$, thì $p \perp q$.
:::
