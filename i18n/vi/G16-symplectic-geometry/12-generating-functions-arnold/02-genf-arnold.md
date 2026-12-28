---
title: "Giả thuyết của Arnold"
source: content/G16-symplectic-geometry/12-generating-functions-arnold/02-genf-arnold.md
source_hash: "8e00ee34"
translator: agent
reviewed_by: ""
---

Một hàm trên một đa tạp đóng có các điểm tới hạn vì những lý do tôpô. Một ánh xạ Hamilton đến từ các hàm. Năm 1965 Arnold đặt ra một câu hỏi đầu tiên thuộc loại này, cho các ánh xạ của $T^n \times B^n$ với một hình cầu $B^n$ [@arnold1965]. Về sau ông hỏi liệu một ánh xạ Hamilton của một đa tạp đóng có thừa hưởng các điểm tới hạn này dưới dạng các điểm bất động hay không. Mục này phát biểu giả thuyết ở các dạng mạnh và yếu của nó, và nói những gì đã biết.

## Ta đếm những điểm bất động nào

Cho $(M, \omega)$ là một đa tạp symplectic đóng liên thông và $\varphi = \varphi_H \in \operatorname{Ham}(M)$. Nếu $H$ không phụ thuộc vào $t$, thì mỗi điểm tới hạn của $H$ là một quỹ đạo hằng, nên nó bất động dưới $\varphi$. Quỹ đạo của nó là một vòng chỉ gồm một điểm. Giả thuyết nói về các điểm bất động có quỹ đạo giống các quỹ đạo này.

::: definition def:genf-nondegenerate (Điểm bất động co rút được và điểm bất động không suy biến) {lean="none: Mathlib has no Hamiltonian flows on manifolds"}
Cho $\varphi = \varphi_H$, và cho $z$ là một điểm bất động của $\varphi$.

1. Điểm $z$ là *co rút được* đối với $H$ nếu vòng $t \mapsto \varphi_H^t(z)$, $0 \le t \le 1$, co rút được trong $M$.
2. Điểm $z$ là một **điểm bất động không suy biến** nếu ánh xạ tuyến tính $d\varphi_z - 1$ của $T_zM$ khả nghịch, tức là nếu $1$ không phải là một trị riêng của $d\varphi_z$. Ánh xạ $\varphi$ là *không suy biến* nếu mọi điểm bất động co rút được của nó đều không suy biến.
:::

Một điểm bất động không suy biến là cô lập, theo định lý hàm ngược cho $w \mapsto \varphi(w) - w$ trong một bản đồ. Vậy một ánh xạ không suy biến của một đa tạp đóng có hữu hạn điểm bất động co rút được. (Giới hạn của một dãy các điểm đó sẽ là một điểm bất động co rút được không cô lập.) Trên $T^{2n}$ từ co rút được không phụ thuộc vào $H$, theo @prop:genf-lift dưới đây.

Cho $z$ là một điểm tới hạn của một hàm nhỏ $H$ không phụ thuộc vào $t$. Khi đó $d\varphi_z = e^{A}$, trong đó $A$ là tích của một ma trận khả nghịch với ma trận các đạo hàm cấp hai của $H$. Nếu $A$ nhỏ thì $e^A - 1$ khả nghịch khi và chỉ khi $A$ khả nghịch. Vậy từ này phù hợp với cách dùng của nó cho các điểm tới hạn.

## Hai dạng mạnh

Cho $\operatorname{crit}(M)$ là số điểm tới hạn ít nhất mà một hàm trơn trên $M$ có thể có. Một *hàm Morse* là một hàm chỉ có các điểm tới hạn không suy biến, tức là có các ma trận đạo hàm cấp hai khả nghịch. Cho $\operatorname{crit}^*(M)$ là số điểm tới hạn ít nhất mà một hàm Morse trên $M$ có thể có. **Giả thuyết Arnold** có hai dạng mạnh:

- (A) mỗi $\varphi \in \operatorname{Ham}(M)$ có ít nhất $\operatorname{crit}(M)$ điểm bất động;
- (B) mỗi $\varphi \in \operatorname{Ham}(M)$ không suy biến có ít nhất $\operatorname{crit}^*(M)$ điểm bất động.

Dạng (A) là dạng tổng quát mà Arnold đưa ra về sau, cùng với một chứng minh cho các ánh xạ ở gần ánh xạ đồng nhất [@arnold1989, Appendix 9]. Với một chuyển động nhỏ thì cả hai dạng đều đúng, vì theo @thm:lagr-small-fixed-points các điểm bất động là các điểm tới hạn của một hàm $f$ trên $M$. Với (B) ta còn dùng rằng một điểm bất động là không suy biến khi và chỉ khi nó không suy biến đối với $f$. Cả hai điều đều có nghĩa là đồ thị của $\varphi$ hoành với đường chéo. Đối đồng điều cho các cận dưới của $\operatorname{crit}(M)$ và $\operatorname{crit}^*(M)$, và các cận này dẫn đến hai dạng yếu hơn. Ta cố định một trường hệ số $F$.

::: definition def:genf-cup-length (Độ dài cup) {lean="none: Mathlib has no cup product in singular cohomology"}
Cho $X$ là một không gian khác rỗng. **Độ dài cup** $\operatorname{cl}(X; F)$ là số $l$ lớn nhất sao cho có các lớp $\alpha_1, \dots, \alpha_l$ có bậc dương trong $H^*(X; F)$ với $\alpha_1 \smile \dots \smile \alpha_l \ne 0$. Nó bằng $0$ nếu không có lớp nào có bậc dương ngoài lớp không, và bằng $\infty$ nếu không có số lớn nhất.
:::

Số này phụ thuộc vào trường. Với mặt phẳng xạ ảnh thực, nó bằng $2$ trên $\mathbb{F}_2$ và bằng $0$ trên $\mathbb{Q}$.

Một hàm trên một đa tạp đóng liên thông có ít nhất $\operatorname{cl}(M; F) + 1$ điểm tới hạn. Đây là một định lý của Lusternik và Schnirelmann, và @rem:genf-compact chứng minh nó với $F = \mathbb{F}_2$. Một hàm Morse có ít nhất $\sum_i \dim H^i(M; F)$ điểm tới hạn, theo các bất đẳng thức Morse. Chứng minh cho $T^m$ nằm trong @sec:genf-morse. Vậy các dạng yếu hơn của giả thuyết đòi hỏi

- (a) ít nhất $\operatorname{cl}(M; F) + 1$ điểm bất động với mỗi $\varphi$;
- (b) ít nhất $\sum_i \dim H^i(M; F)$ điểm bất động với mỗi $\varphi$ không suy biến.

::: example ex:genf-four-numbers (Các số của xuyến và của mặt cầu)
Với $T^{2n}$, tích của $2n$ lớp bậc $1$ khác không (@prop:cup-tn), và không có lớp nào có bậc lớn hơn $2n$. Vậy $\operatorname{cl}(T^{2n}; F) = 2n$. Số chiều của các nhóm đối đồng điều là các số $\binom{2n}{i}$, và tổng của chúng là $4^n$. Vậy (a) đòi hỏi $2n + 1$ điểm và (b) đòi hỏi $4^n$ điểm. Hàm $\sum_j(\cos 2\pi x_j + \cos 2\pi y_j)$ là một hàm Morse có $4^n$ điểm tới hạn. Do đó $\operatorname{crit}^*(T^{2n}) = 4^n$, và hai dạng (B) và (b) trùng nhau.

Với $S^2$, độ dài cup là $1$ và tổng các số chiều là $2$. Hàm độ cao có hai điểm tới hạn. Vậy cả bốn dạng đều đòi hỏi hai điểm bất động trên $S^2$. Một phép quay có đúng hai điểm.
:::

## Những gì đã biết

Chương này chứng minh (a) và (b) cho xuyến. Với các đa tạp khác, định lý tổng quát tốt nhất là dạng (b) trên $\mathbb{Q}$.

::: theorem thm:genf-arnold-betti (Cận theo các số Betti hữu tỉ) {lean="none: Mathlib has no symplectic manifolds"}
Cho $(M, \omega)$ là một đa tạp symplectic đóng, và cho $\varphi \in \operatorname{Ham}(M)$ sao cho mọi điểm bất động co rút được của $\varphi$ đều không suy biến. Khi đó số các điểm này ít nhất là $\sum_i \dim H^i(M; \mathbb{Q})$.
:::

Ta phát biểu định lý này mà không chứng minh. Fukaya và Ono [@fukayaono1999] và Liu và Tian [@liutian1998] chứng minh nó bằng cách đếm các đường cong chỉnh hình theo một nghĩa suy rộng. Với các ánh xạ suy biến, định lý không nói gì, và các số hữu tỉ không thấy được phần xoắn.

Với các dạng nói về mọi ánh xạ, người ta biết ít hơn. Dạng (a) với $F = \mathbb{F}_2$ là một định lý của Floer nếu $\pi_2(M) = 0$ [@floer1989b]. Cũng trong trường hợp này Rudyak và Oprea hoàn tất chứng minh của dạng mạnh (A) [@rudyakoprea1999]. Xuyến thuộc trường hợp này.

Các dạng mạnh trong trường hợp tổng quát là chuyện khác. Tính đến tháng 12 năm 2026, một số bản thảo tuyên bố có phản ví dụ, và chưa bản thảo nào trong số đó được bình duyệt.

| Bản thảo | Điều được tuyên bố |
| --- | --- |
| OpenAI, ngày 23 tháng 9 năm 2026 [@openai2026ce] | một ánh xạ không suy biến của một đa tạp đóng có số chiều $12$ với ít hơn $\operatorname{crit}^*(M)$ điểm bất động, trái với (B) |
| OpenAI, ngày 23 tháng 9 năm 2026 [@openai2026cf] | một ánh xạ của mặt bậc hai phức có số chiều $3$ với đúng ba điểm bất động, trong đó $\operatorname{crit}(M) = 4$ và $\operatorname{cl}(M; \mathbb{Q}) = 3$, trái với (A) và (a) |
| Jiao, ngày 27 tháng 9 năm 2026 [@jiao2026] | một ánh xạ của $S^2 \times S^2$ với hai điểm bất động, trong đó độ dài cup là $2$, trái với (A) và (a) |
| Blakey và Krutowski, ngày 6 tháng 11 năm 2026 [@blakeykrutowski2026] | các ánh xạ suy biến của các đa tạp cờ với ít hơn $\operatorname{crit}(M)$ điểm bất động, trái với (A) |

Không tuyên bố nào trong số này đụng đến @thm:genf-arnold-betti hay đến xuyến.

::: check chk:genf-arnold
1. Tính độ dài cup và tổng các số Betti của $S^2 \times T^2$ trên $\mathbb{Q}$. (a) và (b) đòi hỏi bao nhiêu điểm bất động?
2. Ánh xạ đồng nhất của $M$ thuộc $\operatorname{Ham}(M)$. Nó có không suy biến không? Vì sao @thm:genf-arnold-betti không áp dụng cho nó?
3. Cho một ánh xạ của $T^2$ trong $\operatorname{Ham}(T^2)$ có một điểm bất động không co rút được.
:::
