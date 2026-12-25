---
title: "Định lý forcing"
source: content/F9-forcing/05-forcing-theorem/05-fnam-theorem.md
source_hash: "65f3bef4"
translator: agent
reviewed_by: ""
---

Với các tên của @ex:fnam-star-computation, ta đã tính được rằng chỉ có điều kiện $a$ thỏa mãn $a \Vdash^* \tau = \check{1}$. Và $a$ cũng là điều kiện duy nhất cưỡng bức $\tau = \check{1}$. Sự trùng khớp này đúng cho mọi công thức, mọi poset và mọi tên.

Trong mục này, $M$ là một mô hình bắc cầu đếm được của ZFC, $\mathbb{P} \in M$ là một poset forcing, và $\Vdash^*$ được đọc trong $M$. Một bộ lọc $G$ luôn là một tập con của $\mathbb{P}$ trong $\mathbf{V}$.

## Từ quan hệ đến tính đúng

::: lemma lem:fnam-star-truth (Tính đúng và ⊩*)
Cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$, cho $\varphi(\bar{x})$ là một công thức, và cho $\bar{\tau}$ là các tên trong $M^{\mathbb{P}}$. Khi đó
$$ \varphi(\bar{\tau}_G) \text{ đúng trong } M[G] \iff p \Vdash^* \varphi(\bar{\tau}) \text{ với ít nhất một } p \in G . $$ {#eq:fnam-star-truth}
:::

Đây là trung tâm kỹ thuật của chương. Chứng minh có hai phần: đẳng thức và quan hệ thuộc bằng quy nạp theo tầng của các tên, rồi các công thức khác bằng quy nạp theo công thức. Cả hai phần dùng cùng một phương pháp. Để đi từ tính đúng đến một điều kiện, ta dựng trong $M$ một tập trù mật mà mỗi phần tử của nó quyết định vấn đề, và $G$ gặp tập này. Ở lần đọc đầu, bạn có thể bỏ qua bước 2 của trường hợp nguyên tử và đọc bước cho phủ định trước.

::: proof
Mọi tập điều kiện trong chứng minh này được định nghĩa từ $\Vdash^*$ bằng tiên đề tách trong $M$. Vậy chúng là các phần tử của $M$. Khái niệm “trù mật” là tuyệt đối.

*Công thức nguyên tử, bước 1.* Cho $\sigma, \tau \in M^{\mathbb{P}}$ và $S = \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$. Ta giả sử @eq:fnam-star-truth đúng cho $\pi = \rho$ với mọi $\pi, \rho \in S$. Ta chỉ ra rằng tương đương này cũng đúng cho $\pi \in \nu$, trong đó $\pi \in S$ và $\nu$ là $\sigma$ hoặc $\tau$.

Cho $\pi_G \in \nu_G$. Khi đó có một mục $(\rho, r) \in \nu$ với $r \in G$ và $\pi_G = \rho_G$. Theo giả thiết, một $s \in G$ nào đó thỏa mãn $s \Vdash^* \pi = \rho$. Lấy $p \in G$ là một mở rộng chung của $r$ và $s$. Khi đó mỗi $q \le p$ thỏa mãn $q \le r$ và $q \Vdash^* \pi = \rho$. Vậy tập trong điều khoản 2 chứa mọi $q \le p$, và $p \Vdash^* \pi \in \nu$.

Bây giờ cho $p \in G$ và $p \Vdash^* \pi \in \nu$. Tập các $q \le p$ thỏa mãn $q \le r$ và $q \Vdash^* \pi = \rho$ với một mục $(\rho, r) \in \nu$ nào đó là trù mật dưới $p$. Theo @prop:fpos-dense-below, có một $q$ như vậy trong $G$. Khi đó $r \in G$, vì $q \le r$. Vậy $\rho_G \in \nu_G$, và $\pi_G = \rho_G$ theo giả thiết. Do đó $\pi_G \in \nu_G$.

*Công thức nguyên tử, bước 2.* Với cùng giả thiết đó, ta chỉ ra rằng @eq:fnam-star-truth đúng cho $\sigma = \tau$.

Cho $p \in G$ và $p \Vdash^* \sigma = \tau$. Lấy một phần tử của $\sigma_G$. Phần tử này là $\pi_G$ với một $\pi \in \operatorname{dom}(\sigma)$ nào đó. Theo bước 1, một $s \in G$ nào đó thỏa mãn $s \Vdash^* \pi \in \sigma$. Lấy $q \in G$ là một mở rộng chung của $p$ và $s$. Khi đó $q \Vdash^* \pi \in \sigma$, và từ $q \le p$ suy ra $q \Vdash^* \pi \in \tau$. Theo bước 1, ta có $\pi_G \in \tau_G$. Vậy $\sigma_G \subseteq \tau_G$, và theo cùng cách đó, ta có $\tau_G \subseteq \sigma_G$.

Bây giờ cho $\sigma_G = \tau_G$. Đặt $D$ là tập các điều kiện $r$ có một trong ba tính chất sau:

- ta có $r \Vdash^* \sigma = \tau$;
- có một $\pi \in S$ với $r \Vdash^* \pi \in \sigma$ và $r \Vdash^* \neg\, \pi \in \tau$;
- có một $\pi \in S$ với $r \Vdash^* \pi \in \tau$ và $r \Vdash^* \neg\, \pi \in \sigma$.

Tập $D$ trù mật. Thật vậy, cho $p \in \mathbb{P}$, và giả sử $p \Vdash^* \sigma = \tau$ là sai. Theo điều khoản 1, có $\pi \in S$ và $q \le p$ sao cho $q$ thỏa mãn đúng một trong hai phát biểu về quan hệ thuộc, chẳng hạn $q \Vdash^* \pi \in \sigma$. Khi đó $q \Vdash^* \pi \in \tau$ là sai, và theo phần 3 của @lem:fnam-star-rules, một $r \le q$ nào đó thỏa mãn $r \Vdash^* \neg\, \pi \in \tau$. Vậy $r \in D$.

Vì $G$ là generic, có một $r \in G \cap D$. Giả sử $r$ có tính chất thứ hai. Khi đó $\pi_G \in \sigma_G = \tau_G$ theo bước 1, và cũng theo bước 1, một $s \in G$ nào đó thỏa mãn $s \Vdash^* \pi \in \tau$. Một mở rộng chung của $r$ và $s$ thỏa mãn cả $\pi \in \tau$ lẫn phủ định của nó, mâu thuẫn với phần 4 của @lem:fnam-star-rules. Theo cùng cách đó, tính chất thứ ba là không thể có. Vậy $r \Vdash^* \sigma = \tau$.

*Công thức nguyên tử, mọi tên.* Theo @eq:fnam-levels, các cặp lấy từ $S$ có giá trị lớn nhất của các tầng nhỏ hơn so với $(\sigma, \tau)$. Vậy bước 2 chứng minh khẳng định cho mọi đẳng thức bằng quy nạp theo giá trị lớn nhất này. Bây giờ giả thiết của bước 1 đúng cho mọi tên. Do đó bước 1 chứng minh khẳng định cho mọi phát biểu $\pi \in \tau$: ta dùng bước này cho $\sigma = \{(\pi, \mathbb{1})\}$ và $\tau$, để có $\pi \in S$.

*Phủ định.* Giả sử khẳng định đúng cho $\varphi$, và viết $\varphi$ thay cho $\varphi(\bar{\tau})$. Tập
$$ D = \{p \in \mathbb{P} : p \Vdash^* \varphi \text{ hoặc } p \Vdash^* \neg \varphi\} $$
trù mật theo phần 3 của @lem:fnam-star-rules. Vậy một $p \in G$ nào đó thuộc $D$. Không thể có một phần tử của $G$ thỏa mãn $\varphi$ và một phần tử khác thỏa mãn $\neg \varphi$, vì khi đó một mở rộng chung sẽ thỏa mãn cả hai. Vậy có đúng một trong hai trường hợp xảy ra trong $G$. Nếu một phần tử nào đó của $G$ thỏa mãn $p \Vdash^* \varphi$, thì $\varphi$ đúng trong $M[G]$. Nếu không có phần tử nào như vậy, thì $\varphi$ sai trong $M[G]$. Do đó $\neg \varphi$ đúng trong $M[G]$ khi và chỉ khi một $p \in G$ nào đó thỏa mãn $p \Vdash^* \neg \varphi$.

*Hội.* Nếu $p, q \in G$ thỏa mãn $p \Vdash^* \varphi$ và $q \Vdash^* \psi$, thì một mở rộng chung trong $G$ thỏa mãn $\varphi \wedge \psi$. Chiều ngược lại là rõ ràng.

*Lượng từ.* Cho $p \in G$ và $p \Vdash^* \forall x\, \varphi(x)$. Khi đó $p \Vdash^* \varphi(\tau)$ với mỗi $\tau \in M^{\mathbb{P}}$, nên mỗi $\varphi(\tau_G)$ đúng trong $M[G]$. Mọi phần tử của $M[G]$ đều là các giá trị như vậy. Vậy $\forall x\, \varphi(x)$ đúng trong $M[G]$. Với chiều ngược lại, đặt $D$ là tập các điều kiện $p$ sao cho $p \Vdash^* \forall x\, \varphi(x)$, hoặc $p \Vdash^* \neg \varphi(\tau)$ với một $\tau \in M^{\mathbb{P}}$ nào đó. Tập này trù mật: nếu $p \Vdash^* \forall x\, \varphi(x)$ là sai, thì $p \Vdash^* \varphi(\tau)$ là sai với một $\tau$ nào đó, và một $r \le p$ nào đó thỏa mãn $r \Vdash^* \neg \varphi(\tau)$. Lấy $p \in G \cap D$. Nếu $p \Vdash^* \neg \varphi(\tau)$, thì $\varphi(\tau_G)$ sai trong $M[G]$ theo bước cho phủ định. Điều này không thể xảy ra nếu $\forall x\, \varphi(x)$ đúng trong $M[G]$. Vậy $p \Vdash^* \forall x\, \varphi(x)$.
:::

Hãy nhìn lại xem chứng minh dùng những gì về $G$. Tập $G$ là một bộ lọc, và nó gặp một số tập trù mật nhất định trong $M$. Nếu không có tập trù mật $D$ trong bước cho phủ định, một phát biểu có thể đúng trong $M[G]$ mà không được phần tử nào của $G$ cưỡng bức.

## Hai định lý

::: theorem thm:fnam-truth (Tính đúng trong mở rộng)
Cho $\varphi(\bar{x})$ là một công thức, cho $\bar{\tau}$ là các tên trong $M^{\mathbb{P}}$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$. Khi đó $\varphi(\bar{\tau}_G)$ đúng trong $M[G]$ khi và chỉ khi có một $p \in G$ với $p \Vdash \varphi(\bar{\tau})$.
:::

::: theorem thm:fnam-definability (Tính định nghĩa được của quan hệ cưỡng bức)
Cho $\varphi(\bar{x})$ là một công thức. Với mỗi mô hình bắc cầu đếm được $M$ của ZFC, mỗi poset forcing $\mathbb{P} \in M$, mỗi $p \in \mathbb{P}$ và mọi $\bar{\tau}$ trong $M^{\mathbb{P}}$, ta có
$$ p \Vdash \varphi(\bar{\tau}) \iff p \Vdash^* \varphi(\bar{\tau}) \text{ đúng trong } M . $$ {#eq:fnam-definability}
Vậy quan hệ $p \Vdash \varphi(\bar{\tau})$ giữa $p$ và $\bar{\tau}$ được định nghĩa trong $M$ bởi một công thức với tham số $\mathbb{P}$. Nói riêng, ta có $\{p \in \mathbb{P} : p \Vdash \varphi(\bar{\tau})\} \in M$.
:::

Hai định lý này hợp lại là **định lý forcing**. Ta chứng minh định lý thứ hai trước.

::: proof
*Chứng minh @thm:fnam-definability.* Cho $p \Vdash^* \varphi(\bar{\tau})$, và cho $G$ là một bộ lọc generic với $p \in G$. Theo @lem:fnam-star-truth, công thức $\varphi(\bar{\tau}_G)$ đúng trong $M[G]$. Vậy $p \Vdash \varphi(\bar{\tau})$.

Bây giờ giả sử $p \Vdash^* \varphi(\bar{\tau})$ là sai. Theo phần 3 của @lem:fnam-star-rules, một $q \le p$ nào đó thỏa mãn $q \Vdash^* \neg \varphi(\bar{\tau})$. Vì $M$ đếm được, có một bộ lọc generic $G$ với $q \in G$ (@cor:fpos-generic-exists). Khi đó $p \in G$, và $\varphi(\bar{\tau}_G)$ sai trong $M[G]$ theo @lem:fnam-star-truth. Vậy $p$ không cưỡng bức $\varphi(\bar{\tau})$.

*Chứng minh @thm:fnam-truth.* Nếu $p \in G$ và $p \Vdash \varphi(\bar{\tau})$, thì $\varphi(\bar{\tau}_G)$ đúng trong $M[G]$ theo định nghĩa. Nếu $\varphi(\bar{\tau}_G)$ đúng trong $M[G]$, thì @lem:fnam-star-truth cho một $p \in G$ với $p \Vdash^* \varphi(\bar{\tau})$. Theo @thm:fnam-definability, ta có $p \Vdash \varphi(\bar{\tau})$.
:::

Từ đây trở đi, ta viết $\Vdash$ cho cả hai quan hệ.

::: corollary cor:fnam-rules (Các quy tắc cho quan hệ cưỡng bức)
Cho $\varphi, \psi$ là các phát biểu của ngôn ngữ forcing với các tên trong $M^{\mathbb{P}}$.

1. Ta có $p \Vdash \varphi$ khi và chỉ khi $\{q \le p : q \Vdash \varphi\}$ trù mật dưới $p$.
2. Ta có $p \Vdash \neg \varphi$ khi và chỉ khi không có $q \le p$ nào cưỡng bức $\varphi$.
3. Ta có $p \Vdash \varphi \vee \psi$ khi và chỉ khi tập các $q \le p$ cưỡng bức $\varphi$ hoặc cưỡng bức $\psi$ là trù mật dưới $p$.
4. Ta có $p \Vdash \varphi \to \psi$ khi và chỉ khi mỗi $q \le p$ mà cưỡng bức $\varphi$ thì cũng cưỡng bức $\psi$.
5. Ta có $p \Vdash \exists x\, \varphi(x)$ khi và chỉ khi tập các $q \le p$ thỏa mãn $q \Vdash \varphi(\tau)$ với một $\tau \in M^{\mathbb{P}}$ nào đó là trù mật dưới $p$.
6. Mỗi điều kiện có một mở rộng quyết định $\varphi$.
:::

::: proof
Theo @thm:fnam-definability, đây là các quy tắc của @lem:fnam-star-rules, điều khoản 3 của @def:fnam-star và @lem:fnam-star-derived.
:::

::: example ex:fnam-rules-used (Một chứng minh không dùng bộ lọc)
Ta chỉ ra lại rằng $\mathbb{1}$ cưỡng bức “$\dot{c}$ là vô hạn” với tên $\dot{c}$ của @ex:fnam-cohen-name, lần này bằng các quy tắc. Nếu $q \Vdash \tau \in \check{\omega}$, thì theo điều khoản 2 của @def:fnam-star, các điều kiện $r$ thỏa mãn $r \Vdash \tau = \check{m}$ với một $m \in \omega$ nào đó là trù mật dưới $q$. Vậy theo quy tắc 1 của @cor:fnam-rules, chỉ cần chỉ ra điều sau với mỗi $m \in \omega$: điều kiện $\mathbb{1}$ cưỡng bức rằng $\dot{c}$ có một phần tử $n \ge m$. Theo quy tắc 5 của @cor:fnam-rules, dưới mỗi điều kiện $p$ ta cần một điều kiện $q$ và một số $n \ge m$ với $q \Vdash \check{n} \in \dot{c}$. Lấy $n \ge m$ nằm ngoài miền xác định của $p$, và đặt $q = p \cup \{(n, 1)\}$. Mục $(\check{n}, \{(n, 1)\})$ của $\dot{c}$ cho $q \Vdash \check{n} \in \dot{c}$.
:::

Các chứng minh như vậy diễn ra trong $M$. Chúng chỉ nói về các điều kiện và các tên. Phần lớn các lập luận forcing đi theo cách này.

## Một lược đồ, và vì sao

Hai định lý trên không phải là hai định lý đơn lẻ. Với mỗi công thức $\varphi$, ta có một định lý, và chứng minh của nó đi theo cách xây dựng $\varphi$. Với mỗi $\varphi$, công thức “$p \Vdash^* \varphi(\bar{\tau})$” trong @eq:fnam-definability là một công thức khác.

Không thể có một công thức $\Phi(p, \ulcorner \varphi \urcorner, x)$ làm được việc này trong $M$ cho mọi $\varphi$ cùng một lúc. Lấy poset $\{\mathbb{1}\}$. Bộ lọc duy nhất của nó là $\{\mathbb{1}\}$, và $M[G] = M$. Khi đó $\mathbb{1} \Vdash \varphi(\check{x})$ nói rằng $\varphi(x)$ đúng trong $M$. Vậy $\Phi$ sẽ định nghĩa tính đúng trong $M$ bằng một công thức trong $M$. Điều này là không thể theo định lý Tarski về chân lý: @thm:inc-tarski phát biểu định lý này cho số học, và cùng chứng minh đó dùng được cho $M$.

Với các công thức *nguyên tử*, có một định nghĩa duy nhất bằng đệ quy. Điều này cũng đúng cho tất cả các công thức $\Delta_0$ cùng một lúc (@exr:fnam-delta-zero), và cho các công thức có không quá $n$ khối các lượng từ, với mỗi $n$ cố định.

::: check chk:fnam-theorem
1. Trong bước cho phủ định, chính xác ở chỗ nào ta dùng việc $G$ gặp một tập trù mật, và đó là tập nào?
2. Cho $\{\mathbb{1}\}$ là bộ lọc trên $\{\mathbb{1}, a, b\}$ có $\mathbb{1}$ là phần tử duy nhất. Bộ lọc này không phải là generic. Tìm một phát biểu với tên $\{(\emptyset, a)\}$ sao cho phát biểu này đúng với các giá trị, nhưng $\mathbb{1}$ không cưỡng bức nó.
3. Phần nào của chứng minh @thm:fnam-definability cần đến việc $M$ đếm được?
4. Cho $p \Vdash \varphi \to \psi$ và cho $q \Vdash \varphi$ với $q$ tương thích với $p$. Có điều kiện nào cưỡng bức $\psi$ không?
:::
