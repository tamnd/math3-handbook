---
title: Sự tương ứng của các iđêan
source: content/A4-rings/02-quotient-rings/03-rquo-correspondence.md
source_hash: "30b1dbd3"
translator: agent
reviewed_by: ""
---

Các iđêan của một thương $R/I$ đến từ các iđêan của $R$ chứa $I$. Các chứng minh của mục này lặp lại các chứng minh cho nhóm trong A3, thêm một dòng về các tích.

## Ảnh và nghịch ảnh của iđêan

::: proposition prop:rquo-image-preimage (Ảnh và nghịch ảnh)
Cho $\varphi : R \to S$ là một đồng cấu vành.

1. Nếu $J$ là một iđêan của $S$ thì $\varphi^{-1}(J)$ là một iđêan của $R$, và nó chứa $\ker\varphi$.
2. Nếu $\varphi$ là toàn ánh và $I$ là một iđêan của $R$ thì $\varphi(I)$ là một iđêan của $S$.
:::

::: proof
1. Nghịch ảnh của một nhóm con là một nhóm con. Nếu $a \in \varphi^{-1}(J)$ và $r \in R$ thì $\varphi(ra) = \varphi(r)\varphi(a) \in J$, vì $J$ hấp thụ các tích, và tương tự $\varphi(ar) \in J$. Vậy $\varphi^{-1}(J)$ là một iđêan. Nó chứa $\ker\varphi = \varphi^{-1}(\{0\})$, vì $0 \in J$.
2. Ảnh của một nhóm con là một nhóm con. Cho $s \in S$ và $b \in \varphi(I)$, chẳng hạn $b = \varphi(a)$ với $a \in I$. Vì $\varphi$ là toàn ánh, $s = \varphi(r)$ với một $r$ nào đó, và $sb = \varphi(ra) \in \varphi(I)$. Tương tự $bs \in \varphi(I)$.
:::

::: lean prop:rquo-image-preimage
:::

Phần 2 cần $\varphi$ là toàn ánh. Phép nhúng $\mathbb{Z} \to \mathbb{Q}$ ánh xạ iđêan $2\mathbb{Z}$ tới $2\mathbb{Z}$, không phải là một iđêan của $\mathbb{Q}$, vì nó không chứa $\tfrac12 \cdot 2 = 1$.

## Định lý tương ứng

::: theorem thm:rquo-correspondence (Định lý tương ứng cho vành)
Cho $I$ là một iđêan của $R$, và cho $\pi : R \to R/I$ là ánh xạ thương. Quy tắc $J \mapsto J/I = \pi(J)$ là một song ánh từ các iđêan $J$ của $R$ với $I \subseteq J$ tới các iđêan của $R/I$. Ánh xạ ngược của nó là $K \mapsto \pi^{-1}(K)$, và cả hai ánh xạ đều giữ quan hệ bao hàm: $J_1 \subseteq J_2$ khi và chỉ khi $J_1/I \subseteq J_2/I$.
:::

::: proof
Theo @thm:hom-correspondence cho các nhóm cộng, $J \mapsto \pi(J)$ là một song ánh từ các nhóm con của $(R, +)$ chứa $I$ tới các nhóm con của $(R/I, +)$, với ánh xạ ngược $K \mapsto \pi^{-1}(K)$, và cả hai ánh xạ đều giữ quan hệ bao hàm. Theo @prop:rquo-image-preimage, $\pi$ ánh xạ iđêan thành iđêan, vì nó là toàn ánh, và $\pi^{-1}$ ánh xạ iđêan thành iđêan. Vậy song ánh này thu hẹp thành một song ánh giữa các iđêan.
:::

::: lean thm:rquo-correspondence
:::

::: example ex:rquo-z12 (Các iđêan của $\mathbb{Z}/12$)
Theo @thm:rng-ideals-of-z, các iđêan của $\mathbb{Z}$ là các tập $d\mathbb{Z}$ với $d \geq 0$. Iđêan $d\mathbb{Z}$ chứa $12\mathbb{Z}$ khi và chỉ khi $d$ chia hết 12. Vậy $\mathbb{Z}/12$ có sáu iđêan, mỗi iđêan ứng với một trong các giá trị $d = 1, 2, 3, 4, 6, 12$. Iđêan ứng với $d$ là tập $(\bar d)$ các bội của $\bar d$, và nó có $12/d$ phần tử. Chẳng hạn, $(\bar 8) = \{\bar 0, \bar 4, \bar 8\} = (\bar 4)$, vì $\gcd(8, 12) = 4$. @fig:rquo-correspondence vẽ hai dàn iđêan.
:::

::: figure fig:rquo-correspondence {fig=a4-rquo-correspondence width=0.95}
Bên trái: các iđêan $d\mathbb{Z}$ của $\mathbb{Z}$ chứa $12\mathbb{Z}$, với một đường nối từ mỗi iđêan lên các iđêan chứa nó. Bên phải: các iđêan $(\bar d)$ của $\mathbb{Z}/12$, mỗi iđêan kèm số phần tử của nó. Hai sơ đồ có cùng hình dạng.
:::

## Thương của thương

::: proposition prop:rquo-third-isomorphism (Định lý đẳng cấu thứ ba cho vành)
Cho $I \subseteq J$ là các iđêan của $R$. Khi đó $J/I$ là một iđêan của $R/I$, và
$$ (R/I)/(J/I) \cong R/J, \qquad (a + I) + J/I \mapsto a + J . $$
:::

::: lean prop:rquo-third-isomorphism
:::

Chứng minh là @exr:rquo-third-proof. Áp dụng @prop:rquo-universal cho ánh xạ thương $R \to R/J$, rồi áp dụng @thm:rquo-first-isomorphism. Chẳng hạn, $(\mathbb{Z}/12)/(\bar 4) \cong \mathbb{Z}/4$: rút gọn modulo 12 rồi modulo 4 cũng là rút gọn modulo 4.

Định lý cho phép lấy thương theo hai bước, theo thứ tự nào cũng được. Sau đây là một trường hợp mà @sec:rquo-adjoin sẽ dùng.

::: example ex:rquo-two-steps (Lại là số nguyên Gauss modulo 3)
Cho $J = (3, x^2 + 1)$ trong $\mathbb{Z}[x]$. Ta lấy thương $\mathbb{Z}[x]/J$ theo hai thứ tự.

Đầu tiên triệt tiêu $x^2 + 1$. Theo @ex:rquo-integer-adjoin, $\mathbb{Z}[x]/(x^2 + 1) \cong \mathbb{Z}[i]$ với $x \mapsto i$. Qua ánh xạ này $J$ đi tới iđêan sinh bởi $3$ và $i^2 + 1 = 0$, tức là tới $(3)$. Vậy $\mathbb{Z}[x]/J \cong \mathbb{Z}[i]/(3)$ theo @prop:rquo-third-isomorphism.

Giờ triệt tiêu $3$ trước. Phép rút gọn các hệ số modulo 3 ánh xạ $\mathbb{Z}[x]$ lên $\mathbb{F}_3[x]$, và hạt nhân của nó là $(3)$, các đa thức có mọi hệ số là bội của 3. Qua ánh xạ này $J$ đi tới iđêan $(x^2 + 1)$ của $\mathbb{F}_3[x]$. Vậy $\mathbb{Z}[x]/J \cong \mathbb{F}_3[x]/(x^2 + 1)$.

Gộp lại, $\mathbb{Z}[i]/(3) \cong \mathbb{F}_3[x]/(x^2 + 1)$. Chín lớp của @fig:rquo-gaussian-classes là chín lớp $a + b\alpha$ với $a$, $b$ thuộc $\mathbb{F}_3$ và $\alpha^2 = -1$.
:::

## Một vành con và một iđêan

::: proposition prop:rquo-second-isomorphism (Định lý đẳng cấu thứ hai cho vành)
Cho $S$ là một vành con của $R$ và $I$ là một iđêan của $R$. Khi đó $S + I = \{s + a : s \in S, a \in I\}$ là một vành con của $R$, tập $S \cap I$ là một iđêan của $S$, và
$$ S/(S \cap I) \cong (S + I)/I, \qquad s + S \cap I \mapsto s + I . $$
:::

::: proof
Tập $S + I$ chứa 1 và đóng với phép trừ. Nó đóng với phép nhân, vì
$$ (s + a)(s' + a') = ss' + (sa' + as' + aa') $$
với $ss' \in S$ và biểu thức trong ngoặc thuộc $I$. Cho $\psi : S \to R/I$ là $\psi(s) = s + I$, ánh xạ thương thu hẹp trên $S$. Nó là một đồng cấu vành với hạt nhân $S \cap I$, và do đó hạt nhân này là một iđêan của $S$. Ảnh của nó là tập các lớp $s + I$, và mỗi lớp $(s + a) + I$ với $a \in I$ là một trong các lớp đó. Vậy ảnh là $(S + I)/I$, và @thm:rquo-first-isomorphism cho đẳng cấu.
:::

::: lean prop:rquo-second-isomorphism
:::

::: example ex:rquo-second-z5 (Nhìn lại $\mathbb{Z}[i]/(2 + i)$)
Cho $R = \mathbb{Z}[i]$, $S = \mathbb{Z}$ và $I = (2 + i)$. Mỗi $a + bi$ bằng $b(2 + i) + (a - 2b)$, nên $S + I = R$.

Giờ tìm $S \cap I$. Nó chứa $5 = (2 + i)(2 - i)$. Ngược lại, cho $n$ là một số nguyên thuộc $I$, chẳng hạn $n = (2 + i)(c + di)$. Lấy bình phương giá trị tuyệt đối: $n^2 = 5(c^2 + d^2)$. Vậy 5 chia hết $n^2$, và vì 5 là số nguyên tố nên nó chia hết $n$. Vậy $S \cap I = 5\mathbb{Z}$, và $\mathbb{Z}/5 \cong \mathbb{Z}[i]/(2 + i)$. Trong @fig:rquo-opening, mỗi lớp cắt trục thực theo một lớp của $\mathbb{Z}$ modulo 5.
:::

::: check chk:rquo-correspondence
1. Liệt kê các iđêan của $\mathbb{Z}/18$ và số phần tử của chúng.
2. Iđêan nào của $\mathbb{Z}$ tương ứng với iđêan $(\bar 6)$ của $\mathbb{Z}/20$?
3. Dùng @prop:rquo-third-isomorphism để đồng nhất $(\mathbb{Z}/30)/(\bar 6)$.
4. Cho $S = \mathbb{Z}$ và $I = (3)$ trong $\mathbb{Z}[i]$. Tìm $S \cap I$ và $S + I$.
:::
