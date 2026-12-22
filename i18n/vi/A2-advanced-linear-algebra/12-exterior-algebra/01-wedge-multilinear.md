---
title: Ánh xạ đa tuyến tính
source: content/A2-advanced-linear-algebra/12-exterior-algebra/01-wedge-multilinear.md
source_hash: "d19d02ce"
translator: agent
reviewed_by: ""
---

Chương 11 đã biến các ánh xạ của hai vectơ thành các ánh xạ tuyến tính. Định thức của một ma trận $n \times n$ là một ánh xạ của $n$ vectơ, các cột của nó, và tích hỗn hợp $u \cdot (v \times w)$ của A1 là một ánh xạ của ba vectơ. Mục này đưa ra khái niệm tổng quát, rồi đến lớp ánh xạ đặc biệt chứa định thức.

::: definition def:wedge-multilinear (Ánh xạ đa tuyến tính)
Cho $V_1, \dots, V_k$ và $W$ là các không gian vectơ trên một trường $F$. Một ánh xạ $f : V_1 \times \dots \times V_k \to W$ là một **ánh xạ đa tuyến tính**, hay một ánh xạ $k$-tuyến tính, nếu nó tuyến tính theo từng đối số khi các đối số khác được cố định: với mỗi $i$,
$$ f(\dots, v_i + v_i', \dots) = f(\dots, v_i, \dots) + f(\dots, v_i', \dots), \qquad f(\dots, c\, v_i, \dots) = c\, f(\dots, v_i, \dots), $$
trong đó các dấu chấm thay cho cùng các vectơ ở cả ba chỗ. Khi $W = F$, một ánh xạ đa tuyến tính là một dạng đa tuyến tính. Khi mọi $V_i$ là cùng một không gian $V$, ta viết $V^k$ cho $V \times \dots \times V$.
:::

::: lean def:wedge-multilinear
:::

Một ánh xạ song tuyến tính của @def:tp-bilinear là một ánh xạ 2-tuyến tính. Sau đây là thêm vài ví dụ, mỗi ví dụ trên một trường $F$.

::: example ex:wedge-multilinear-maps (Các ánh xạ đa tuyến tính)
1. Với các dạng tuyến tính $\varphi_1, \dots, \varphi_k$ trên $V$, ánh xạ $(v_1, \dots, v_k) \mapsto \varphi_1(v_1) \varphi_2(v_2) \cdots \varphi_k(v_k)$ là một dạng $k$-tuyến tính trên $V^k$.
2. Định thức của ma trận có các cột $v_1, \dots, v_n$ là một dạng $n$-tuyến tính trên $(F^n)^n$. Đây là quy tắc thứ nhất của @def:determinant, áp dụng cho ma trận chuyển vị (@prop:det-transpose).
3. Ánh xạ $(u, v) \mapsto u \otimes v$ của Chương 11 là song tuyến tính, và $(v_1, \dots, v_k) \mapsto v_1 \otimes \dots \otimes v_k$ là $k$-tuyến tính với giá trị trong tích tensor $V_1 \otimes \dots \otimes V_k$.
:::

Ví dụ cuối là ví dụ phổ dụng. Cách xây dựng của @sec:tp-construction dùng được cho $k$ thừa số mà không phải thay đổi gì. Mọi ánh xạ $k$-tuyến tính $f$ trên $V_1 \times \dots \times V_k$ là $L(v_1 \otimes \dots \otimes v_k)$ với đúng một ánh xạ tuyến tính $L$, và các tensor $e^{(1)}_{i_1} \otimes \dots \otimes e^{(k)}_{i_k}$ của các vectơ cơ sở lập thành một cơ sở. Vậy các dạng $k$-tuyến tính trên $V^k$, với $\dim V = n$, lập thành một không gian có số chiều $n^k$.

## Ánh xạ thay phiên

Định thức còn có hai tính chất nữa: nó bằng không khi hai cột bằng nhau, và nó đổi dấu khi hai cột đổi chỗ cho nhau. A1 lấy tính chất thứ nhất làm quy tắc và suy ra tính chất thứ hai. Ta cũng làm như vậy.

::: definition def:wedge-alternating (Ánh xạ thay phiên)
Một ánh xạ $k$-tuyến tính $f : V^k \to W$ là một **ánh xạ thay phiên** nếu $f(v_1, \dots, v_k) = 0$ mỗi khi $v_i = v_j$ với một cặp $i \ne j$ nào đó.
:::

::: lean def:wedge-alternating
:::

::: proposition prop:wedge-alternating-rules (Các quy tắc cho ánh xạ thay phiên)
Cho $f : V^k \to W$ là thay phiên.

1. Nếu hai đối số đổi chỗ cho nhau thì $f$ đổi dấu: $f(\dots, v_j, \dots, v_i, \dots) = -f(\dots, v_i, \dots, v_j, \dots)$.
2. Với mỗi hoán vị $\sigma$ của $\{1, \dots, k\}$, $f(v_{\sigma(1)}, \dots, v_{\sigma(k)}) = \operatorname{sgn} \sigma \; f(v_1, \dots, v_k)$.
3. Nếu cộng một bội của một đối số vào một đối số khác thì $f$ không đổi.
4. Nếu $v_1, \dots, v_k$ phụ thuộc tuyến tính thì $f(v_1, \dots, v_k) = 0$.
:::

::: proof
Với phần 1, chỉ viết các vị trí $i$ và $j$, và đặt $v_i + v_j$ vào cả hai vị trí đó. Ánh xạ là thay phiên, nên ta được 0, và tính tuyến tính ở từng vị trí trong hai vị trí cho
$$ 0 = f(v_i + v_j, v_i + v_j) = f(v_i, v_i) + f(v_i, v_j) + f(v_j, v_i) + f(v_j, v_j) = f(v_i, v_j) + f(v_j, v_i) . $$
Với phần 2, viết $\sigma$ thành một tích các chuyển vị. Mỗi chuyển vị đổi dấu theo phần 1, và số chuyển vị là chẵn đúng khi $\operatorname{sgn} \sigma = 1$ (@def:permutation-sign). Với phần 3, $f(\dots, v_i + c v_j, \dots, v_j, \dots) = f(\dots, v_i, \dots, v_j, \dots) + c f(\dots, v_j, \dots, v_j, \dots)$, và số hạng cuối bằng 0. Với phần 4, một trong các vectơ, chẳng hạn $v_i$, là một tổ hợp $\sum_{j \ne i} c_j v_j$ của các vectơ khác. Tính tuyến tính ở vị trí $i$ cho $f(v_1, \dots, v_k) = \sum_{j \ne i} c_j f(\dots, v_j, \dots)$, trong đó $v_j$ đứng ở vị trí $i$, và mỗi số hạng có $v_j$ ở hai vị trí, nên nó bằng 0.
:::

::: lean prop:wedge-alternating-rules
:::

@fig:wedge-dependent minh họa phần 4 cho thể tích trong không gian: khi cạnh thứ ba của một hộp rơi vào mặt phẳng của hai cạnh kia, hộp bị dẹt. Phần 4 cũng nói rằng một ánh xạ $k$-tuyến tính thay phiên trên một không gian có số chiều $n < k$ là ánh xạ không, vì $k$ vectơ trong một không gian như vậy luôn phụ thuộc.

::: figure fig:wedge-dependent {fig=a2-wedge-dependent width=0.95}
Các hộp dựng trên $u = (1.4, 0, 0)$, $v = (0.4, 1.3, 0)$ và $w = (0.3, 0.4, h)$ với $h = 1.2$, $0.6$ và $0$. Định thức $\det[u \; v \; w] = 1.82 h$ là một dạng thay phiên của ba cạnh. Trong (c), ba vectơ nằm trong một mặt phẳng, chúng phụ thuộc, và thể tích bằng 0.
:::

::: pitfall pit:wedge-antisymmetric (Đổi dấu không cho ánh xạ thay phiên trong đặc số 2)
Một ánh xạ $k$-tuyến tính có tính chất của phần 1 được gọi là phản đối xứng. Nếu $1 + 1 \ne 0$ trong $F$, nó là thay phiên, vì $f(v, v) = -f(v, v)$ cho $2 f(v, v) = 0$. Trên $\mathbb{F}_2$, dạng $f(x, y) = x_1 y_1$ là phản đối xứng, vì $-1 = 1$, nhưng $f(e_1, e_1) = 1$. Đây là lý do @def:wedge-alternating đòi giá trị không khi các đối số bằng nhau chứ không đòi sự đổi dấu.
:::

## Định thức như một dạng thay phiên

Các dạng $n$-tuyến tính thay phiên trên $F^n$ đều là bội của một dạng trong số đó. Đây là định lý duy nhất của A1 dưới một hình thức mới.

::: proposition prop:wedge-top-forms (Các dạng thay phiên của $n$ vectơ trong $F^n$)
Cho $D$ là một dạng $n$-tuyến tính thay phiên trên $(F^n)^n$. Khi đó $D(v_1, \dots, v_n) = D(e_1, \dots, e_n) \det[v_1 \; \cdots \; v_n]$ với mọi $v_1, \dots, v_n$. Vậy các dạng này lập thành một không gian một chiều, sinh bởi định thức.
:::

::: proof
Viết $v_j = \sum_i a_{ij} e_i$. Khai triển $D(v_1, \dots, v_n)$ theo tính tuyến tính ở từng vị trí:
$$ D(v_1, \dots, v_n) = \sum_{i_1, \dots, i_n} a_{i_1 1} a_{i_2 2} \cdots a_{i_n n} \, D(e_{i_1}, \dots, e_{i_n}) . $$
Một số hạng có hai chỉ số bằng nhau thì bằng 0, vì $D$ thay phiên. Trong các số hạng còn lại, $j \mapsto i_j$ là một hoán vị $\sigma$, và phần 2 của @prop:wedge-alternating-rules cho $D(e_{\sigma(1)}, \dots, e_{\sigma(n)}) = \operatorname{sgn} \sigma \, D(e_1, \dots, e_n)$. Vậy
$$ D(v_1, \dots, v_n) = D(e_1, \dots, e_n) \sum_{\sigma} \operatorname{sgn} \sigma \; a_{\sigma(1) 1} \cdots a_{\sigma(n) n} , $$
và theo @thm:det-formula và @prop:det-transpose, tổng này là định thức của ma trận $A = [a_{ij}]$.
:::

::: lean prop:wedge-top-forms
:::

Chứng minh đúng trên mọi trường, và nó cho thấy công thức với các hoán vị đến từ đâu: $n^n$ số hạng của khai triển rút lại còn $n!$ số hạng có các chỉ số phân biệt. Mục tiếp theo biến phép tính này thành một không gian.

::: check chk:wedge-multilinear
1. Ánh xạ $(u, v, w) \mapsto u \cdot (v \times w)$ trên $(\mathbb{R}^3)^3$ có thay phiên không? Ánh xạ $(u, v) \mapsto u \times v$ có thay phiên không?
2. Cho $f$ là một dạng 3-tuyến tính thay phiên với $f(e_1, e_2, e_3) = 2$. Hãy tìm $f(e_3, e_1, e_2)$ và $f(e_1 + e_2, e_2, e_3)$.
3. Số chiều của không gian mọi dạng 3-tuyến tính trên $(F^2)^3$ là bao nhiêu, và của không gian các dạng thay phiên là bao nhiêu?
:::
