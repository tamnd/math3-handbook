---
title: "Từ hệ nghiệm đến đại số Lie"
source: content/A9-lie-algebras/09-dynkin-classification/07-dynk-isomorphism.md
source_hash: "0236f966"
translator: agent
reviewed_by: ""
---


Mọi đại số Lie nửa đơn cho một hệ nghiệm. Ta có thể đi ngược lại không? Trước hết ta tìm trong đại số những hệ thức chỉ dùng ma trận Cartan.

## Các phần tử sinh của một đại số nửa đơn

Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$ với một đại số con xuyến tối đại $H$, hệ nghiệm $\Phi$ và một cơ sở nghiệm $\alpha_1, \dots, \alpha_n$ của $\Phi$. Với mỗi $i$ ta lấy bản sao của $\mathfrak{sl}_2$ ứng với nghiệm $\alpha_i$ (@thm:rtsp-sl2-of-root):
$$ e_i \in L_{\alpha_i}, \qquad f_i \in L_{-\alpha_i}, \qquad h_i = h_{\alpha_i} = [e_i, f_i] . $$
Theo Chương 6, $\beta(h_i) = \langle\beta, \alpha_i\rangle$ với mọi nghiệm $\beta$. Vậy $h_i$ tác động lên $L_{\alpha_j}$ bằng phép nhân với số $\langle\alpha_j, \alpha_i\rangle = c_{ji}$. Hãy để ý thứ tự của các chỉ số: chỉ số của $h$ là chỉ số thứ hai.

::: definition def:dynk-serre-relations (Các hệ thức Serre)
Cho $C = (c_{ij})$ là ma trận Cartan của một cơ sở nghiệm có $n$ phần tử. Theo định nghĩa, các **hệ thức Serre** của $C$ là các hệ thức sau cho $3n$ phần tử $e_i, f_i, h_i$, với mọi $i$ và $j$ từ $1$ đến $n$.

- (S1) $[h_i, h_j] = 0$.
- (S2) $[e_i, f_i] = h_i$, và $[e_i, f_j] = 0$ với $i \neq j$.
- (S3) $[h_i, e_j] = c_{ji}e_j$ và $[h_i, f_j] = -c_{ji}f_j$.
- (S4) $(\operatorname{ad} e_i)^{1 - c_{ji}}(e_j) = 0$ và $(\operatorname{ad} f_i)^{1 - c_{ji}}(f_j) = 0$ với $i \neq j$.

Ta viết $L(C)$ cho đại số Lie trên $\mathbb{C}$ với các phần tử sinh $e_i, f_i, h_i$ và các hệ thức này (@def:pbw-relations).
:::

::: lean def:dynk-serre-relations
:::

Ở đây $c_{ji} = \langle\alpha_j, \alpha_i\rangle \leq 0$ với $i \neq j$, nên số mũ $1 - c_{ji}$ là $1$, $2$, $3$ hoặc $4$. Với $c_{ji} = 0$ hệ thức (S4) nói rằng $[e_i, e_j] = 0$. Tổng quát, nó nói rằng dây của $\alpha_j$ dọc theo $\alpha_i$ kết thúc ở $\alpha_j - c_{ji}\alpha_i$.

::: proposition prop:dynk-serre-hold (Các hệ thức đúng trong $L$) {lean="none: needs the standard generators of a semisimple Lie algebra; Mathlib has the relations only in its own construction"}
Các phần tử $e_i, f_i, h_i$ của $L$ thỏa mãn các hệ thức Serre của ma trận Cartan của $\Phi$, và chúng sinh ra đại số Lie $L$.
:::

::: proof
(S1) đúng vì $H$ abel, và (S3) đúng vì $e_j \in L_{\alpha_j}$, $f_j \in L_{-\alpha_j}$ và $\alpha_j(h_i) = c_{ji}$. Phần đầu của (S2) là cách chọn $f_i$. Với $i \neq j$ ta có $[e_i, f_j] \in L_{\alpha_i - \alpha_j}$. Theo (B2), $\alpha_i - \alpha_j$ không là nghiệm, và nó khác $0$. Vậy móc này bằng $0$.

Với (S4) hãy xét dây của $\alpha_j$ dọc theo $\alpha_i$. Vì $\alpha_j - \alpha_i$ không là nghiệm, $r = 0$, và $q = -\langle\alpha_j, \alpha_i\rangle = -c_{ji}$ theo @prop:rsys-strings. Vậy $\alpha_j + (1 - c_{ji})\alpha_i$ không là nghiệm. Nó cũng khác $0$, nên không gian nghiệm của nó là $0$, và không gian này chứa $(\operatorname{ad} e_i)^{1 - c_{ji}}(e_j)$. Với các $f_i$ hãy thay mỗi nghiệm bằng nghiệm đối của nó.

*Chúng sinh ra $L$.* Cho $K$ là đại số con mà chúng sinh ra. Phần tử $h_\alpha$ là một bội của $t_\alpha$, và các $\alpha_i$ tạo thành một cơ sở của $H^*$. Vậy các $h_i$ tạo thành một cơ sở của $H$, và $H \subseteq K$. Ta chứng minh $L_\beta \subseteq K$ với mọi nghiệm dương $\beta$ bằng quy nạp theo chiều cao. Với một nghiệm đơn $L_{\alpha_i} = \mathbb{C}e_i$. Nếu $\beta$ không là nghiệm đơn, thì $\beta = \beta' + \alpha_i$ với một nghiệm dương $\beta'$ theo @prop:rsys-add-simple. Theo phần 3 của @prop:rtsp-string, $L_\beta = [L_{\alpha_i}, L_{\beta'}] \subseteq K$. Cùng lập luận ấy với các $f_i$ cho $L_{-\beta} \subseteq K$. Vậy $K = L$.
:::

::: example ex:dynk-serre-sp4 (Thứ tự của các chỉ số trong $\mathfrak{sp}_4$)
Trong $\mathfrak{sp}_4$ lấy cơ sở nghiệm $\alpha_1 = \varepsilon_1 - \varepsilon_2$ và $\alpha_2 = 2\varepsilon_2$ của $C_2$. Với $1' = 3$ và $2' = 4$ như trong Chương 6, ta chọn
$$ e_1 = E_{12} - E_{43}, \quad e_2 = E_{24}, \quad f_1 = E_{21} - E_{34}, \quad f_2 = E_{42} . $$
Khi đó $h_1 = E_{11} - E_{22} - E_{33} + E_{44}$ và $h_2 = E_{22} - E_{44}$. Ta tính được $[h_1, e_2] = -2e_2$ và $[h_2, e_1] = -e_1$. Ma trận Cartan có $c_{12} = \langle\alpha_1, \alpha_2\rangle = -1$ và $c_{21} = \langle\alpha_2, \alpha_1\rangle = -2$. Vậy $h_1$ tác động lên $e_2$ bằng $c_{21}$, chứ không bằng $c_{12}$.

Cùng thứ tự ấy xuất hiện trong (S4). Ta có $[e_1, e_2] = E_{14} + E_{23}$ và $[e_1, [e_1, e_2]] = 2E_{13}$, khác $0$. Móc thứ ba với $e_1$ là $0$. Vậy số mũ cho $i = 1$, $j = 2$ là $3 = 1 - c_{21}$. Với $\mathfrak{sl}_3$ cả hai phần tử là $-1$, và một thứ tự sai sẽ không lộ ra.
:::

## Định lý Serre

Theo @prop:pbw-free-universal có một đồng cấu từ đại số Lie tự do trên $3n$ phần tử sinh đến $L$ gửi các phần tử sinh đến các phần tử $e_i, f_i, h_i$ của $L$. Các phần tử này thỏa mãn các hệ thức và sinh ra $L$, nên ta được một toàn cấu $L(C) \to L$. Nó có là một đẳng cấu không? Đại số $L(C)$ là một thương của một đại số Lie tự do, và nó có thể lớn hơn $L$. Nó thậm chí có thể có số chiều vô hạn. Định lý sau nói rằng điều này không xảy ra, và nó hoàn toàn không cần đến đại số $L$. Đó là **định lý Serre về phần tử sinh và hệ thức**, và ta phát biểu nó mà không chứng minh.

::: theorem thm:dynk-serre (Định lý Serre, không chứng minh) {lean="none: Mathlib does not prove Serre's theorem, and the book gives no proof"}
Cho $\Phi$ là một hệ nghiệm với một cơ sở nghiệm $\alpha_1, \dots, \alpha_n$ và ma trận Cartan $C$. Khi đó $L(C)$ là một đại số Lie nửa đơn hữu hạn chiều. Các phần tử $h_1, \dots, h_n$ tạo thành một cơ sở của một đại số con xuyến tối đại $H$ của $L(C)$. Cho $\alpha'_j \in H^*$ là hàm tuyến tính với $\alpha'_j(h_i) = c_{ji}$. Khi đó $\alpha'_1, \dots, \alpha'_n$ là một cơ sở nghiệm của hệ nghiệm của $L(C)$ đối với $H$, với ma trận Cartan $C$. Vậy hệ nghiệm này đẳng cấu với $\Phi$.
:::

Các chứng minh nằm trong [@serre1966, Chapter VI, Appendix] và trong [@humphreys1972, Section 18]. Câu cuối cùng suy ra từ @thm:dynk-cartan-determines. Điểm chính là $L(C)$ không quá lớn và cũng không quá nhỏ.

Với $C = (2)$ các hệ thức là các hệ thức của $\mathfrak{sl}_2$, và định lý là @prop:pbw-sl2-presentation. Với các kiểu cổ điển khác ta đã biết một đại số $L$ có hệ nghiệm $\Phi$, và điều mới là các hệ thức đủ để định nghĩa nó. Với $E_6$, $E_7$, $E_8$, $F_4$ và $G_2$ điều mới là có một đại số như vậy. Với $E_8$ nó có $24$ phần tử sinh, và không ai phải viết ra các ma trận $248 \times 248$ của nó.

Định lý sai với các ma trận không có kiểu hữu hạn. Với ma trận có các hàng $(2, -2)$ và $(-2, 2)$ các hệ thức vẫn có nghĩa, nhưng đại số có số chiều vô hạn.

## Các hệ nghiệm đẳng cấu cho các đại số đẳng cấu

::: theorem thm:dynk-isomorphism (Định lý đẳng cấu) {lean="none: Mathlib has no isomorphism theorem for semisimple Lie algebras"}
Cho $L$ và $L'$ là các đại số Lie nửa đơn trên $\mathbb{C}$ với các đại số con xuyến tối đại $H$ và $H'$ và các hệ nghiệm $\Phi$ và $\Phi'$. Cho $\varphi$ là một đẳng cấu từ $\Phi$ đến $\Phi'$. Khi đó có một đẳng cấu $g \colon L \to L'$ của các đại số Lie với $g(H) = H'$ và $g(L_\beta) = L'_{\varphi(\beta)}$ với mọi $\beta \in \Phi$.
:::

Ta chứng minh nó từ định lý Serre.

::: proof
Cho $\alpha_1, \dots, \alpha_n$ là một cơ sở nghiệm của $\Phi$. Khi đó $\varphi(\alpha_1), \dots, \varphi(\alpha_n)$ là một cơ sở nghiệm của $\Phi'$, và cả hai có cùng ma trận Cartan $C$, vì $\varphi$ giữ nguyên các phép ghép cặp. Ta chọn các phần tử sinh $e_i, f_i, h_i$ của $L$ và $e'_i, f'_i, h'_i$ của $L'$ như trên. Theo @prop:dynk-serre-hold và @prop:pbw-free-universal có các toàn cấu $\pi \colon L(C) \to L$ và $\pi' \colon L(C) \to L'$ gửi các phần tử sinh đến những phần tử này.

Theo phân tích không gian nghiệm và @thm:rtsp-dim-one, một đại số nửa đơn có số chiều bằng số chiều của một đại số con xuyến tối đại cộng với số nghiệm của nó. Với $L$ và $L'$ đó là $n + |\Phi|$. Theo @thm:dynk-serre nó cũng là $n + |\Phi|$ với $L(C)$. Vậy $\pi$ và $\pi'$ là các đẳng cấu, và $g = \pi' \circ \pi^{-1}$ là một đẳng cấu từ $L$ đến $L'$.

Ta có $g(h_i) = h'_i$, và các phần tử này sinh ra $H$ và $H'$. Vậy $g(H) = H'$. Với $x \in L_\beta$ ta có $[h_i, x] = \langle\beta, \alpha_i\rangle x$. Vậy $[h'_i, g(x)] = \langle\beta, \alpha_i\rangle g(x) = \langle\varphi(\beta), \varphi(\alpha_i)\rangle g(x)$ với mọi $i$. Vậy $g(x)$ thuộc không gian nghiệm của $\varphi(\beta)$. Cả hai không gian có số chiều $1$, nên $g(L_\beta) = L'_{\varphi(\beta)}$.
:::

Chứng minh chỉ dùng số chiều trong định lý Serre. Các chứng minh khác của định lý đẳng cấu không cần đến các hệ thức [@humphreys1972, Section 14]. Cũng có những cách dựng đại số từ hệ nghiệm mà tránh được đại số Lie tự do. Geck viết ra các ma trận cho $e_i$ và $f_i$ trên một không gian có một cơ sở gồm $n + |\Phi|$ phần tử, và mọi phần tử của các ma trận ấy là số nguyên $\geq 0$ [@geck2017].

::: check chk:dynk-isomorphism
1. Viết ra các hệ thức (S4) cho $G_2$ với $\alpha_1$ ngắn.
2. Cho $\Phi$ là một hệ nghiệm. Chứng tỏ rằng một đại số Lie nửa đơn $L$ với hệ nghiệm $\Phi$ có một tự đẳng cấu đưa $L_\beta$ đến $L_{-\beta}$ với mọi nghiệm $\beta$.
3. Hệ thức nào của $\mathfrak{sp}_4$ sai nếu ta đặt $1 - c_{ij}$ vào chỗ của $1 - c_{ji}$ trong (S4)?
:::
